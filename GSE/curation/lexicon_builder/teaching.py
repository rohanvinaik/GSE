"""Hub teaching by a bounded typed teacher (Rohan's decision of 2026-11-27; F078; SSL 2.5).

F078: the teacher gets "not a LITERAL question, but a simple set of empty fields ... the output is just those fields
filled in with +/-1, 0, or <empty>". F080: no raw gloss text is ever sent. TrialLedger: "Defaults have declared
applicability and defeaters"; the declared applicability of a hub's value is EVERY kind under the hub.

This module never calls a model or an API. It writes request files and reads answer files; the billed calls are run
by the lead, outside the build, and the key never reaches it.

1. `curriculum` ranks hubs by their potential reach (`measure.HubReach`, SSL 2.5: marginal coverage over the IS-A
   neighbourhood, hubs first).
2. `request` builds one typed request per hub: the synset id, its lemma names and part of speech, its ancestor
   chains, up to 20 lemma names of its direct kinds, its decided banks, the NSM-bound content in its subtree, and one
   field per open bank with that bank's legal states, null meaning abstain. `write_batch` emits a prompt file per hub,
   the fixed `HEADER` followed by the request.
3. `parse` reads an answer strictly: one JSON object, exactly the request's fields, each a legal state or null.
   Anything else is refused, and a refused answer writes nothing.
4. `premises` turns the accepted values into teaching premises on the hub's readings, family `teacher`, rooted at
   the answer's receipt id. They act only in the interpolated layer (`inheritance.settle(...,
   interpolated_premises=)`): inheritance carries content and 0 to the kinds, never SILENT, and a conflict suspends.
5. `audit` checks every taught value that reaches an NSM-explicated reading against the explication
   (`nsm_audit`), per hub and bank.
6. `summary` is the batch receipt for `docs/verification/`: hubs, fields asked, answered, abstained and refused,
   cells reached, H before and after. Raw answers stay under `data/lexicon_builder/rebuild/teaching/` (ignored).
"""

from __future__ import annotations

import hashlib
import json
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from GSE.curation.schema import BIPOLAR_PAIRS

from . import nsm_audit
from .cells import _POPCOUNT, BANK_INDEX, BANKS, BIT_NAMES, State
from .inheritance import InterpolatedPremises
from .measure import HubReach

TEACHING_DIR = Path("data/lexicon_builder/rebuild/teaching")
FORMAT = "GSE.teaching-request/1"
FAMILY = "teacher"
STATE_NAMES = {name: bit for bit, name in BIT_NAMES.items()}  # "+1", "-1", "0", "SILENT"
MAX_KINDS = 20

HEADER = f"""You fill typed fields for one WordNet synset, the hub. Reply with one JSON object and nothing else: exactly \
the keys listed under "fields", each set to one of that field's legal states, or null.

A value must hold for EVERY kind under this hub, at every depth. If any kind could differ, the value is null. null \
means abstain.
"+1": every kind's definition has this component. "-1": every kind's definition has its negative pole.
"0": the bank is orthogonal: impossible for every kind.
"SILENT": no kind's definition addresses this bank.

The field names are the lexicon's banks: Natural Semantic Metalanguage primes and a few derived banks. A bipolar \
bank's -1 is its negative pole: {", ".join(f"{a}/{b}" for a, b in BIPOLAR_PAIRS)}."""


# ------------------------------------------------------------------------------------------------- curriculum


@dataclass(frozen=True)
class Hub:
    rank: int
    node: int
    synset: str
    readings_below: int
    total_reach: int
    guaranteed_reach: int
    open_banks: tuple[str, ...]


def curriculum(state: State, graph, top: int, reach: HubReach | None = None) -> list[Hub]:
    """The `top` hubs by potential reach on `state` (the known layer), largest first."""
    reach = HubReach(state, graph) if reach is None else reach
    out = []
    for rank, i in enumerate(reach.ranked()[:top].tolist(), 1):
        v = int(reach.hubs[i])
        below = reach.descendants(v)
        out.append(
            Hub(
                rank=rank,
                node=v,
                synset=graph.keys[v],
                readings_below=int(reach.size[list(below)].sum()) if below else 0,
                total_reach=int(reach.total[i]),
                guaranteed_reach=int(reach.guaranteed_total[i]),
                open_banks=tuple(BANKS[c] for c in np.flatnonzero(reach.open[v])),
            )
        )
    return out


# -------------------------------------------------------------------------------------------------- requests


@dataclass
class Context:
    """What requests are built from: the known layer, its graph and reach, the NSM explications, and WordNet."""

    state: State
    graph: object
    reach: HubReach
    explications: tuple = ()
    wn: object = None
    _node_of_row: np.ndarray | None = field(default=None, repr=False)

    def __post_init__(self):
        if self.wn is None:
            from nltk.corpus import wordnet as wn

            self.wn = wn
        self._node_of_row = np.full(len(self.state.readings), -1, dtype=np.int64)
        self._node_of_row[self.graph.rows] = self.graph.node_of


def _names(synset) -> list[str]:
    return [lemma.replace("_", " ") for lemma in synset.lemma_names()]


def _ancestor_chains(synset) -> list[list[dict]]:
    chains = {tuple(s.name() for s in path[:-1]): path[:-1] for path in synset.hypernym_paths() if len(path) > 1}
    return [[{"synset": s.name(), "lemmas": _names(s)} for s in chains[key]] for key in sorted(chains)]


def _nsm_in_subtree(hub: Hub, context: Context) -> dict:
    nodes = context.reach.descendants(hub.node) | {hub.node}
    out: dict[str, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
    for ex in context.explications:
        rows = np.asarray(ex.rows, dtype=np.int64)
        if rows.size != 1 or int(context._node_of_row[rows[0]]) not in nodes:
            continue
        for bank, states in sorted(ex.states.items()):
            for bit, name in BIT_NAMES.items():
                if states & bit:
                    out[bank][name].append(f"{ex.lemma} ({ex.key})")
    return {bank: {k: sorted(v) for k, v in sorted(states.items())} for bank, states in sorted(out.items())}


def request(hub: Hub, context: Context, batch: str) -> dict:
    """The typed request for one hub. No gloss text: identities, names, structure and states only (F080)."""
    synset = context.wn.synset(hub.synset)
    mask = context.reach.node_masks[hub.node]
    kinds = sorted(synset.hyponyms() + synset.instance_hyponyms(), key=lambda s: s.name())
    decided = {BANKS[c]: BIT_NAMES[int(m)] for c, m in enumerate(mask.tolist()) if _POPCOUNT[m] == 1}
    fields = {
        BANKS[c]: {"legal": [name for bit, name in BIT_NAMES.items() if m & bit], "value": None}
        for c, m in enumerate(mask.tolist())
        if _POPCOUNT[m] >= 2
    }
    return {
        "format": FORMAT,
        "request_id": f"{batch}/{hub.rank:03d}-{hub.synset}",
        "hub": {"synset": hub.synset, "lemmas": _names(synset), "pos": synset.pos()},
        "ancestors": _ancestor_chains(synset),
        "kinds": {"direct": len(kinds), "lemmas": [_names(s)[0] for s in kinds[:MAX_KINDS]]},
        "readings_below": hub.readings_below,
        "decided": decided,
        "nsm_in_subtree": _nsm_in_subtree(hub, context),
        "fields": fields,
    }


def prompt(req: dict) -> str:
    return HEADER + "\n\n" + json.dumps(req, indent=1, ensure_ascii=False) + "\n"


def _stem(req: dict) -> str:
    return req["request_id"].split("/", 1)[1]


def write_batch(directory: Path, requests: list[dict]) -> dict:
    """The batch's files: the header, a prompt and a request file per hub, and the manifest naming the answer file
    each one expects."""
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "header.txt").write_text(HEADER + "\n", encoding="utf-8")
    entries = []
    for req in requests:
        stem = _stem(req)
        text = prompt(req)
        (directory / f"{stem}.prompt.txt").write_text(text, encoding="utf-8")
        (directory / f"{stem}.request.json").write_text(json.dumps(req, indent=1, ensure_ascii=False), encoding="utf-8")
        entries.append(
            {
                "request_id": req["request_id"],
                "synset": req["hub"]["synset"],
                "fields": len(req["fields"]),
                "prompt": f"{stem}.prompt.txt",
                "request": f"{stem}.request.json",
                "answer": f"{stem}.answer.txt",
                "prompt_sha256": hashlib.sha256(text.encode()).hexdigest(),
            }
        )
    manifest = {"format": "GSE.teaching-batch/1", "requests": entries, "header_sha256": _sha(HEADER)}
    (directory / "manifest.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
    return manifest


def _sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


# ---------------------------------------------------------------------------------------------------- answers


@dataclass(frozen=True)
class Answer:
    request_id: str
    synset: str
    values: dict  # every field: a state name, or None to abstain; empty when refused
    refused: str | None
    sha256: str

    @property
    def answered(self) -> dict[str, str]:
        return {bank: v for bank, v in self.values.items() if v is not None}


def _no_duplicates(pairs):
    keys = [k for k, _ in pairs]
    if len(set(keys)) != len(keys):
        raise ValueError("DUPLICATE_KEY")
    return dict(pairs)


def parse(answer_text: str, req: dict) -> Answer:
    """A strict reading: one JSON object, exactly the request's fields, each a legal state or null."""
    digest = _sha(answer_text)

    def refuse(reason: str) -> Answer:
        return Answer(req["request_id"], req["hub"]["synset"], {}, reason, digest)

    text = answer_text.strip()
    if not text.startswith("{") or not text.endswith("}"):
        return refuse("NOT_A_JSON_OBJECT")
    try:
        data = json.loads(text, object_pairs_hook=_no_duplicates)
    except ValueError as error:
        return refuse(f"MALFORMED: {error}")
    if not isinstance(data, dict):
        return refuse("NOT_A_JSON_OBJECT")
    fields = req["fields"]
    extra, missing = sorted(set(data) - set(fields)), sorted(set(fields) - set(data))
    if extra:
        return refuse(f"EXTRA_FIELDS {extra}")
    if missing:
        return refuse(f"MISSING_FIELDS {missing}")
    for bank, value in data.items():
        if value is not None and (not isinstance(value, str) or value not in fields[bank]["legal"]):
            return refuse(f"ILLEGAL_STATE {bank}={value!r}")
    return Answer(req["request_id"], req["hub"]["synset"], dict(sorted(data.items())), None, digest)


def read_answers(directory: Path) -> list[Answer]:
    """Every answer file the manifest names and the batch holds, parsed against its request."""
    directory = Path(directory)
    manifest = json.loads((directory / "manifest.json").read_text(encoding="utf-8"))
    out = []
    for entry in manifest["requests"]:
        path = directory / entry["answer"]
        if path.exists():
            req = json.loads((directory / entry["request"]).read_text(encoding="utf-8"))
            out.append(parse(path.read_text(encoding="utf-8"), req))
    return out


def receipt_id(answer: Answer) -> str:
    return f"{FAMILY}:{answer.request_id}#{answer.sha256[:12]}"


def premises(answers, graph) -> InterpolatedPremises:
    """Each accepted value as a premise on every reading of its hub, rooted at the answer's receipt id. A refused
    answer gives nothing."""
    node = {k: i for i, k in enumerate(graph.keys)}
    rows, cols, states, roots = [], [], [], []
    for a in answers:
        if a.refused is not None or not a.answered:
            continue
        members = graph.members(node[a.synset])
        for bank, value in a.answered.items():
            rows.extend(members.tolist())
            cols.extend([BANK_INDEX[bank]] * members.size)
            states.extend([STATE_NAMES[value]] * members.size)
            roots.extend([receipt_id(a)] * members.size)
    return InterpolatedPremises(
        np.array(rows, dtype=np.int64),
        np.array(cols, dtype=np.int64),
        np.array(states, dtype=np.uint8),
        tuple(roots),
        FAMILY,
    )


# ------------------------------------------------------------------------------------------------ audit, receipt


def audit(settlement, answers, explications, expressible=None) -> dict:
    """Every taught value that reaches an NSM-explicated reading, against the explication: definite disagreements
    and conditional ones (a binding still over several candidates), per hub and bank."""
    taught = {(a.synset, bank) for a in answers if a.refused is None for bank in a.answered}
    report = nsm_audit.audit_against_nsm(settlement, explications, expressible)
    definite: dict = defaultdict(lambda: defaultdict(list))
    conditional: dict = defaultdict(lambda: defaultdict(list))
    for d in report["details"]:
        for r in d["readings"]:
            for o in r["origins"]:
                if (o["origin"], d["bank"]) in taught:
                    definite[o["origin"]][d["bank"]].append(f"{d['lemma']} ({d['explication']}): {r['reading']}")
    for d in report["conditional"]["details"]:
        for o in d["origins"]:
            if (o["origin"], d["bank"]) in taught:
                conditional[o["origin"]][d["bank"]].append(f"{d['lemma']} ({d['explication']}): {d['reading']}")
    return {
        "taught_cells_audited": len(taught),
        "disagreements": {h: dict(b) for h, b in sorted(definite.items())},
        "conditional": {h: dict(b) for h, b in sorted(conditional.items())},
    }


def summary(batch: str, answers, before, after, relations=None) -> dict:
    """The batch receipt: hubs, fields asked, answered, abstained and refused, values by state, cells the taught
    values reached, their suspensions, and H before and after (marginal; joint too with `relations`)."""
    from . import measure

    accepted = [a for a in answers if a.refused is None]
    asked = sum(len(a.values) for a in accepted)
    answered = sum(len(a.answered) for a in accepted)
    origins = after.origins()
    taught_nodes = {}
    node = {k: i for i, k in enumerate(after.graph.keys)}
    for a in accepted:
        for bank in a.answered:
            taught_nodes[(node[a.synset], BANK_INDEX[bank])] = a.synset
    keys = set()
    for r, c, o in zip(origins["rows"], origins["cols"], origins["origin"]):
        if (int(o), int(c)) in taught_nodes:
            keys.add((int(r), int(c)))
    suspended = Counter()
    if after.seeds is not None:
        for v, c in zip(*np.nonzero(after.seeds)):
            if after.reasons[v, c]:
                suspended[after.graph.keys[v]] += 1
    out = {
        "batch": batch,
        "hubs": len(answers),
        "refused": {a.request_id: a.refused for a in answers if a.refused is not None},
        "fields_asked": asked,
        "fields_answered": answered,
        "fields_abstained": asked - answered,
        "values": dict(Counter(v for a in accepted for v in a.answered.values())),
        "cells_reached": len(keys),
        "taught_values_suspended_by_hub": dict(suspended),
        "H_marginal": {"before": before.state.bits(), "after": after.state.bits()},
    }
    if relations is not None:
        out["H_joint"] = {
            "before": measure.joint(before.state, relations, before.scopes)["joint_bits"],
            "after": measure.joint(after.state, relations, after.scopes)["joint_bits"],
        }
    return out
