"""Senses: the homonym and coherence collapse of a word's definitions (design E10; rebuild task 10.0).

Rohan, 2026-11-25 01:53: the 44 definitions of "lock" are "splintered from a much smaller set of *actual*
definitions"; "parse out the definitions of a word to each of the genuinely unique homynyms", each with "a central,
coherent, 'platonic ideal' version that encapsulates the *meaning* of the idea over the noise of specific
instantiations". 03:28: "They're the same sense of the word if they resolve to the same bank encodings across the
ones that are of high salience, that are definitional across the load-bearing banks". 05:30: "If a single input
completely destroys the coherence model, then that's an out-of-variance exception". 20:20: no frequency-defined
"main sense".

For each lemma and part of speech, over the round's closed state:

1. Coherence is the default (F167, F235). Evidenced definitions are one sense unless they destructively interfere: a
   load-bearing bank where their known states share no state. Equality is not asked of them (03:28's "same bank
   encodings" read as equality was the brittle failure F235 names, and it splintered "went" and "lock" into
   hundreds of senses); compatibility is, and a bank one leaves open interferes with nothing.
2. Homonyms are the fewest groups such that no group's members interfere (the exact search of the earlier
   collapse, with its node budget as a named guard on time). A member that could stand in more than one group is a
   residual over the groups it could join: no member's placement is a choice.
3. A prime reading's sense (a reading bound to a prime profile, and the readings of its synset) is its own: its
   statements are confined to that reading, so it absorbs nothing. The prime readings are grouped among themselves,
   the others among themselves.
4. A definition with no evidence of its own (every cell at its starting mask, or narrowed only by a law that its
   part of speech alone selects) joins its word's core when the word has exactly one evidenced sense other than a
   prime reading's and its exceptions, and receives the sense's encoding at interpolated standing (TrialLedger:
   assumed until overruled). With several, it stays a residual listing them. With none (only a prime reading's
   sense, or no evidence at all), the evidence-free definitions form one sense of their own.
5. One evidenced definition alone against a core of two or more is an out-of-variance exception: kept apart as its
   own record, with its interfering banks named, never averaged in.
6. A sense's encoding, per bank, is the intersection over the members that narrow the bank by a load-bearing warrant
   (the constructive combination); a bank no member narrows stays open. Each such bank carries its STANDING:
   "confirmed" when two or more members state it from roots in datasets sharing nothing (the test of
   `coherence._independent`), "single" otherwise. Only stated observations are a dataset: a law's derivation, a
   forced obligation, an admitted rule, an identity copy and an inherited default never confirm. A bank where deciding members share no state
   is a recorded conflict, written as the empty mask (possible in the interpolated layer). There is no count, ratio
   or score.
7. Load-bearing banks: the banks narrowed in the known layer, on a definition (decided or not: two masks that share
   no state interfere, {+1,-1} against {0}), by a stated warrant (stated premises,
   profile derivations, lenses, NSM, located obligations, stated identities), a law beyond the part-of-speech laws,
   or an admitted rule. Confined statements count (the lead's ruling of 2026-11-27): the prime profile's confinement
   forbids generalizing to other words, and homonymy is about the word's own readings. Inherited values never
   separate senses, because they are interpolated: the grouping reads the known layer only.
8. Every part of speech present keeps at least one sense. Senses are numbered by their least member reading id:
   there is no main sense and no frequency.

The sense encodings are then closed under the authored laws, over the facts every evidenced member holds.
"""

from __future__ import annotations

import time
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from . import guards, laws
from .cells import BANKS, BIT_NAMES, NEG, POS, SILENT, START, ZERO, State
from .closure import close
from .coherence import datasets
from .inventory import Reading

# The scopes `guards` derives from the part of speech alone: a law over one of them is a part-of-speech consequence.
POS_SCOPES = frozenset({"own_role=lexical_predicate", "own_role=modifier_property_only"})
# Known-layer warrants, as the round runner names them (`scripts/rebuild_lexicon.py`, CLASSES).
STATED_WARRANTS = frozenset(
    {"stated", "wordnet_root", "profile_derivation", "lens", "nsm", "forced_obligation", "stated_identity", "admitted"}
)
# The classes whose cells rest on a stated observation of a dataset. A law's derivation, a forced obligation, an
# admitted rule, a profile derivation, an identity copy and an inherited default are not a source family.
SOURCE_CLASSES = frozenset({"stated", "wordnet_root", "lens", "nsm"})
LOAD_BEARING_WARRANTS = STATED_WARRANTS | {"law"}
SEARCH_BUDGET = 200_000  # nodes of the exact partition search per word: a guard on time, reported when reached
PRIME_ROOT = "stated:prime_profile:"  # the rule of a cell a prime profile states (`lexicon_rebuild_discovery`)
_STATES = (POS, NEG, ZERO, SILENT)
_POPCOUNT = np.array([bin(i).count("1") for i in range(16)], dtype=np.uint8)


def label(mask: int) -> str:
    return "|".join(BIT_NAMES[s] for s in _STATES if int(mask) & s) or "conflict"


@dataclass
class Round:
    """What the collapse reads from a round: the readings, both layers' masks, each known cell's warrant class and
    rule, and the known layer's guard facts."""

    readings: tuple
    known: np.ndarray
    interpolated: np.ndarray
    known_class: np.ndarray
    known_rule: np.ndarray
    rule_ids: tuple[str, ...]
    class_names: tuple[str, ...]
    facts: dict[str, np.ndarray] = field(default_factory=dict)


def load_round(path: Path, readings) -> Round:
    """The runner's persisted final state (`data/lexicon_builder/rebuild/round-final.npz`)."""
    data = np.load(path, allow_pickle=True)
    ids = tuple(data["readings"].tolist())
    if ids != tuple(r.reading_id for r in readings):
        raise ValueError("ROUND_READINGS_DIFFER_FROM_COHORT")
    facts = {}
    if "fact_names" in data:
        bits = np.unpackbits(data["known_facts"], axis=1, count=len(ids)).astype(bool)
        facts = {str(name): bits[i] for i, name in enumerate(data["fact_names"].tolist())}
    return Round(
        readings=tuple(readings),
        known=data["known_masks"],
        interpolated=data["interpolated_masks"],
        known_class=data["known_class"],
        known_rule=data["known_rule"],
        rule_ids=tuple(data["rule_ids"].tolist()),
        class_names=tuple(data["classes"].tolist()),
        facts=facts,
    )


@dataclass
class Sense:
    """One sense of a word: its member readings, those with evidence of their own, the word's load-bearing banks,
    both layers' encodings (closed under the laws), and its conflicts and splits."""

    sense_id: str
    lemma: str
    pos: str
    kind: str  # "sense" or "exception"
    members: tuple[int, ...]
    evidenced: tuple[int, ...]
    load_bearing: tuple[str, ...]
    known: np.ndarray
    interpolated: np.ndarray
    prime: bool = False  # a prime reading's sense
    roots: dict[str, list[str]] = field(default_factory=dict)  # load-bearing bank -> the rules that decided it
    standing: dict[str, str] = field(default_factory=dict)  # cell -> confirmed, single, derived or interpolated
    conflicts: dict[str, dict[str, list[str]]] = field(default_factory=dict)
    splits: dict[str, dict[str, list[str]]] = field(default_factory=dict)  # other sense -> interfering banks
    against_core: list[str] = field(default_factory=list)  # an exception's banks incompatible with the core

    def record(self, readings) -> dict:
        def encoding(masks):
            return {BANKS[b]: label(m) for b, m in enumerate(masks.tolist()) if m != int(START[b])}

        return {
            "sense": self.sense_id,
            "lemma": self.lemma,
            "pos": self.pos,
            "kind": self.kind,
            "prime": self.prime,
            "members": [readings[r].reading_id for r in self.members],
            "evidenced": [readings[r].reading_id for r in self.evidenced],
            "load_bearing": list(self.load_bearing),
            "roots": self.roots,
            "standing": self.standing,
            "absorbed": [readings[r].reading_id for r in self.members if r not in self.evidenced],
            "absorbed_standing": "interpolated",
            "known": encoding(self.known),
            "interpolated": encoding(self.interpolated),
            "conflicts": self.conflicts,
            "splits": self.splits,
            "against_core": self.against_core,
        }


@dataclass
class Word:
    """A lemma and part of speech: its senses, exceptions, residual definitions with the senses each could join."""

    lemma: str
    pos: str
    senses: list[str]
    exceptions: list[str]
    residuals: list[dict]
    search: str = "trivial"  # the partition search: "trivial", "exact" or "budget"


@dataclass
class Senses:
    senses: list[Sense]
    words: list[Word]
    sense_of: np.ndarray  # reading row -> index into `senses`, or -1 for a residual
    known: State
    interpolated: State
    receipt: dict
    scopes: dict[str, np.ndarray] = field(default_factory=dict)  # the laws' guard scopes over the senses

    def columns(self, readings) -> dict[str, np.ndarray]:
        """Per sense, as `measure.census` takes a population: both layers' masks, lemma, part of speech, kind, and
        source (the member readings' source families, sorted and joined by "+")."""
        return {
            "known": self.known.masks,
            "interpolated": self.interpolated.masks,
            "lemma": np.array([s.lemma for s in self.senses], dtype=object),
            "pos": np.array([s.pos for s in self.senses], dtype=object),
            "kind": np.array([s.kind for s in self.senses], dtype=object),
            "source": np.array(
                ["+".join(sorted({readings[r].source for r in s.members})) for s in self.senses], dtype=object
            ),
        }


# --- The collapse of one word -------------------------------------------------------------------------------------


def _pos_law_rules(rule_ids) -> np.ndarray:
    pos_laws = {r.rule_id for r in laws.compile_laws() if r.scope in POS_SCOPES}
    return np.array([r in pos_laws for r in rule_ids], dtype=bool)


def _combine(masks: np.ndarray) -> np.ndarray:
    return np.bitwise_and.reduce(masks, axis=0) if masks.shape[0] else START.copy()


def _decides(masks: np.ndarray) -> np.ndarray:
    """The cells a member decides in a layer: one state left."""
    return _POPCOUNT[masks] == 1


def _constructive(masks: np.ndarray, decides: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """The members' constructive combination: on each bank the intersection over the members that decide it, open (the
    starting mask) where none does, and empty where the deciders share no state (a recorded conflict). Returns the
    encoding and the conflicting banks."""
    if not masks.shape[0]:
        return START.copy(), np.zeros(len(START), dtype=bool)
    shared = np.bitwise_and.reduce(np.where(decides, masks, np.uint8(15)), axis=0)
    out = np.where(decides.any(axis=0), shared, START).astype(np.uint8)
    return out, out == 0


def _conflicts(masks: np.ndarray, decides: np.ndarray, rows, readings) -> dict[str, list[str]]:
    _, disagree = _constructive(masks, decides)
    out = {}
    for b in np.flatnonzero(disagree).tolist():
        out[BANKS[b]] = sorted(
            {f"{readings[r].reading_id}:{label(m)}" for r, m, d in zip(rows, masks[:, b].tolist(), decides[:, b]) if d}
        )
    return out


def root_family(rule_id: str) -> str | None:
    """The dataset a cell's rule states through, from its rule id: the dataset of a `stated:` rule (a WordNet root
    row is the `wordnet` dataset), VerbNet for a `VN_` lens, `nsm` for an explication. None for anything that is not a
    stated observation: a law or its derivation, a forced obligation, an admitted rule, an identity copy."""
    kind, _, rest = rule_id.partition(":")
    if kind == "stated":
        dataset = rest.partition(":")[0]
        return "wordnet" if dataset == "wordnet_root" else dataset
    if kind == "lens" and rest.startswith("VN_"):
        return "verbnet"
    return "nsm" if kind == "nsm" else None


def _confirmed(families: list[str]) -> bool:
    """Two of the supporting families share no dataset (`coherence._independent`)."""
    return any(not datasets(a) & datasets(b) for i, a in enumerate(families) for b in families[i + 1 :])


@dataclass
class _Group:
    members: list[int]
    evidenced: list[int]


def _fits(acc: np.ndarray, mask: np.ndarray) -> bool:
    return bool(((acc & mask) != 0).all())


def _minimum_partition(masks: np.ndarray, budget: int) -> tuple[list[list[int]], bool]:
    """The fewest groups of the rows of `masks` (classes x banks) whose intersection is non-empty on every bank.

    Exact branch and bound over a canonical order (most constrained first, then the masks themselves); returns the
    groups and whether the search finished within `budget` nodes."""
    k = masks.shape[0]
    conflicts = np.array([[not _fits(masks[i], masks[j]) for j in range(k)] for i in range(k)])
    order = sorted(range(k), key=lambda i: (-int(conflicts[i].sum()), masks[i].tolist()))
    groups: list[list[int]] = []
    inters: list[np.ndarray] = []
    nodes = 0
    for i in order:  # a first solution, greedy in the same order, bounds the search
        for g, acc in enumerate(inters):
            if _fits(acc, masks[i]):
                groups[g].append(i)
                inters[g] = acc & masks[i]
                break
        else:
            groups.append([i])
            inters.append(masks[i].copy())
    best = [list(g) for g in groups]
    groups, inters = [], []

    def search(pos: int) -> None:
        nonlocal best, nodes
        nodes += 1
        if nodes > budget or len(groups) >= len(best):
            return
        if pos == k:
            best = [list(g) for g in groups]
            return
        i = order[pos]
        for g in range(len(groups)):
            if _fits(inters[g], masks[i]):
                saved = inters[g]
                groups[g].append(i)
                inters[g] = saved & masks[i]
                search(pos + 1)
                groups[g].pop()
                inters[g] = saved
        groups.append([i])
        inters.append(masks[i].copy())
        search(pos + 1)
        groups.pop()
        inters.pop()

    search(0)
    return best, nodes <= budget


def _homonyms(sub: np.ndarray, budget: int) -> tuple[list[list[int]], list[tuple[int, list[int]]], str]:
    """The homonym groups of definitions whose load-bearing masks are the rows of `sub` (a bank a definition does not
    decide by a load-bearing warrant is open there): groups of row indices, the rows that could stand in several
    groups with the groups they fit, and the search status."""
    n = sub.shape[0]
    clash = (sub[:, None, :] & sub[None, :, :]) == 0
    interfere = clash.any(axis=2)
    if not interfere.any():
        return [list(range(n))], [], "trivial"
    involved = np.flatnonzero(interfere.any(axis=1))
    split_banks = np.flatnonzero(clash.any(axis=(0, 1)))
    keys, key_of = np.unique(sub[involved][:, split_banks], axis=0, return_inverse=True)
    parts, finished = _minimum_partition(keys, budget)
    key_of = key_of.ravel()
    groups = [[int(i) for k in part for i in involved[key_of == k]] for part in parts]
    # Placement must be forced: a member that also fits another group is a residual over the groups it fits.
    residual: dict[int, list[int]] = {}
    for g, members in enumerate(groups):
        for i in members:
            also = [h for h, other in enumerate(groups) if h != g and _fits(_combine(sub[other]), sub[i])]
            if also:
                residual[i] = sorted([g, *also])
    firm = [[i for i in g if i not in residual] for g in groups]
    for i in (i for i in range(n) if i not in set(involved.tolist())):
        fits = [h for h, g in enumerate(firm) if g and _fits(_combine(sub[g]), sub[i])]
        if len(fits) == 1:
            firm[fits[0]].append(i)
        elif fits:
            residual[i] = fits
        else:
            firm.append([i])
    kept = [h for h, g in enumerate(firm) if g]
    new_index = {h: k for k, h in enumerate(kept)}
    firm = [firm[h] for h in kept]
    residuals = []
    for i, candidates in sorted(residual.items()):
        mapped = sorted({new_index[h] for h in candidates if h in new_index})
        if len(mapped) == 1:
            firm[mapped[0]].append(i)
        elif not mapped:
            firm.append([i])
        else:
            residuals.append((i, mapped))
    return firm, residuals, "exact" if finished else "budget"


def collapse_word(
    rows: np.ndarray, rnd: Round, evidence: np.ndarray, bearing: np.ndarray, prime: np.ndarray, budget: int
):
    """The groups of one lemma and part of speech: (groups, exception indices, residuals, load-bearing banks, the
    indices of prime readings' groups, the search status). Residual candidates are group indices."""
    has = evidence[rows]
    load = np.flatnonzero(bearing[rows].any(axis=0))
    evidenced, free = rows[has], rows[~has]
    if not evidenced.size:
        return [_Group(rows.tolist(), [])], [], [], load, set(), "trivial"
    groups: list[_Group] = []
    primes: set[int] = set()
    residuals: list[dict] = []
    searched = {"trivial"}
    for is_prime in (True, False):  # a prime reading's sense absorbs nothing: the two kinds are grouped apart
        part = evidenced[prime[evidenced] == is_prime]
        if not part.size:
            continue
        sub = np.where(bearing[part][:, load], rnd.known[part][:, load], START[load])
        firm, loose, status = _homonyms(sub, budget)
        searched.add(status)
        base = len(groups)
        for k, g in enumerate(firm):
            groups.append(_Group([int(part[i]) for i in g], [int(part[i]) for i in g]))
            if is_prime:
                primes.add(base + k)
        residuals += [
            {"row": int(part[i]), "candidates": [base + c for c in cands], "reason": "FITS_SEVERAL_HOMONYMS"}
            for i, cands in loose
        ]
    ordinary = [g for g in range(len(groups)) if g not in primes]
    cores = [g for g in ordinary if len(groups[g].evidenced) >= 2]
    exceptions = [g for g in ordinary if len(groups[g].evidenced) == 1] if len(cores) == 1 else []
    joinable = [g for g in ordinary if g not in exceptions]
    if free.size:
        if len(joinable) == 1:
            groups[joinable[0]].members.extend(free.tolist())
        elif not joinable:
            groups.append(_Group(free.tolist(), []))
        else:
            residuals += [
                {"row": int(r), "candidates": joinable, "reason": "NO_EVIDENCE_SEVERAL_SENSES"} for r in free.tolist()
            ]
    status = "budget" if "budget" in searched else "exact" if "exact" in searched else "trivial"
    return groups, exceptions, residuals, load, primes, status


# --- The whole cohort ---------------------------------------------------------------------------------------------


def prime_readings(rnd: Round) -> np.ndarray:
    """Per reading, whether it is a prime reading: bound to a prime profile (a cell the profile states), or a WordNet
    reading of the same synset as one (one definition)."""
    from . import inheritance

    codes = [i for i, rule in enumerate(rnd.rule_ids) if rule.startswith(PRIME_ROOT)]
    out = np.isin(rnd.known_rule, codes).any(axis=1) if codes else np.zeros(len(rnd.readings), dtype=bool)
    for rows in inheritance.wordnet_groups(rnd.readings).values():
        if out[rows].any():
            out[rows] = True
    return out


def evidence_masks(rnd: Round) -> tuple[np.ndarray, np.ndarray]:
    """Per reading, whether it has evidence of its own (known); per cell, whether it is load-bearing: narrowed in the
    known layer by a load-bearing warrant, decided or not (a narrowed mask still interferes with a mask that shares no
    state with it)."""
    code = {name: i for i, name in enumerate(rnd.class_names)}
    cls = rnd.known_class
    pos_law = _pos_law_rules(rnd.rule_ids)
    rule = rnd.known_rule
    by_pos_law = np.zeros(rule.shape, dtype=bool)
    on = rule >= 0
    by_pos_law[on] = pos_law[rule[on]]
    narrowed = rnd.known != START[None, :]
    stated = np.isin(cls, [code[n] for n in STATED_WARRANTS if n in code])
    lawful = cls == code.get("law", -1)
    evidence = (narrowed & (stated | (lawful & ~by_pos_law))).any(axis=1)
    bearing = narrowed & np.isin(cls, [code[n] for n in LOAD_BEARING_WARRANTS if n in code]) & ~by_pos_law
    return evidence, bearing


def _sense_facts(senses: list[Sense], facts: dict[str, np.ndarray]) -> dict[str, np.ndarray]:
    """A guard fact holds of a sense when it holds of every evidenced member (of every member, if none is)."""
    out = {}
    for name, mask in facts.items():
        held = np.zeros(len(senses), dtype=bool)
        for i, s in enumerate(senses):
            rows = list(s.evidenced) or list(s.members)
            held[i] = bool(rows) and bool(mask[rows].all())
        if held.any():
            out[name] = held
    return out


def lift(result: Senses, reading_scopes: dict[str, np.ndarray]) -> dict[str, np.ndarray]:
    """Reading-level scopes as sense-level ones, as the guard facts are: a scope holds of a sense when it holds of
    every evidenced member (of every member, if none is). An empty lifted scope is kept, so every name resolves."""
    out = {}
    for name, mask in reading_scopes.items():
        held = np.zeros(len(result.senses), dtype=bool)
        for i, s in enumerate(result.senses):
            rows = list(s.evidenced) or list(s.members)
            held[i] = bool(rows) and bool(np.asarray(mask)[rows].all())
        out[name] = held
    return out


def sense_scopes(senses: list[Sense], facts: dict[str, np.ndarray]) -> dict[str, np.ndarray]:
    """The laws' guard scopes over the senses: their part of speech, and the facts every evidenced member holds."""
    readings = tuple(Reading(s.sense_id, s.lemma, s.pos, "") for s in senses)
    return guards.scopes(readings, {r.scope for r in laws.compile_laws()}, facts)


def _close(senses: list[Sense], masks: np.ndarray, scopes: dict[str, np.ndarray]) -> State:
    state = State(tuple(s.sense_id for s in senses), masks.copy())
    close(state, laws.compile_laws(), scopes)
    return state


def collapse(rnd: Round, budget: int = SEARCH_BUDGET) -> Senses:
    """Every lemma and part of speech of the round collapsed into its senses, closed under the laws."""
    started = time.perf_counter()
    readings = rnd.readings
    evidence, bearing = evidence_masks(rnd)
    prime = prime_readings(rnd)
    by_word: dict[tuple[str, str], list[int]] = defaultdict(list)
    for row, r in enumerate(readings):
        by_word[(r.lemma, r.pos)].append(row)
    senses: list[Sense] = []
    words: list[Word] = []
    sense_of = np.full(len(readings), -1, dtype=np.int64)
    known_rows, interpolated_rows = [], []
    for (lemma, pos), word_rows in sorted(by_word.items()):
        rows = np.array(sorted(word_rows, key=lambda r: readings[r].reading_id), dtype=np.int64)
        groups, exceptions, residuals, load, primes, search = collapse_word(rows, rnd, evidence, bearing, prime, budget)
        order = sorted(range(len(groups)), key=lambda g: min(readings[r].reading_id for r in groups[g].members))
        first = len(senses)
        number = {g: first + n for n, g in enumerate(order)}
        load_names = tuple(BANKS[b] for b in load.tolist())
        for n, g in enumerate(order):
            group = groups[g]
            members = tuple(sorted(group.members, key=lambda r: readings[r].reading_id))
            evid = tuple(sorted(group.evidenced, key=lambda r: readings[r].reading_id))
            basis = list(evid) or list(members)
            k_masks, i_masks = rnd.known[basis], rnd.interpolated[basis]
            k_decides = bearing[basis] if evid else _decides(k_masks)
            i_decides = _decides(i_masks)
            roots = {
                BANKS[b]: sorted({rnd.rule_ids[int(rnd.known_rule[r, b])] for r in evid if bearing[r, b]})
                for b in load.tolist()
                if bearing[list(evid), b].any()
            }
            sense = Sense(
                sense_id=f"sense:{lemma}:{pos}:{n + 1}",
                lemma=lemma,
                pos=pos,
                kind="exception" if g in exceptions else "sense",
                prime=g in primes,
                members=members,
                evidenced=evid,
                load_bearing=load_names,
                known=_constructive(k_masks, k_decides)[0],
                interpolated=_constructive(i_masks, i_decides)[0],
                roots=roots,
                standing={
                    BANKS[b]: "confirmed"
                    if _confirmed(
                        [
                            f
                            for r in evid
                            if bearing[r, b]
                            and rnd.class_names[int(rnd.known_class[r, b])] in SOURCE_CLASSES
                            and (f := root_family(rnd.rule_ids[int(rnd.known_rule[r, b])])) is not None
                        ]
                    )
                    else "single"
                    for b in load.tolist()
                    if bearing[list(evid), b].any()
                },
                conflicts={
                    k: v
                    for k, v in (
                        ("known", _conflicts(k_masks, k_decides, basis, readings)),
                        ("interpolated", _conflicts(i_masks, i_decides, basis, readings)),
                    )
                    if v
                },
            )
            senses.append(sense)
            sense_of[list(members)] = first + n
            known_rows.append(sense.known)
            interpolated_rows.append(sense.interpolated)
        word_senses = senses[first:]
        for a in word_senses:
            for b in word_senses:
                if a is not b and a.evidenced and b.evidenced:
                    a.splits[b.sense_id] = {
                        "interfering": [BANKS[x] for x in load.tolist() if not (a.known[x] & b.known[x])]
                    }
        cores = [s for s in word_senses if s.kind == "sense" and not s.prime and len(s.evidenced) >= 2]
        for s in word_senses:
            if s.kind == "exception" and len(cores) == 1:
                s.against_core = [BANKS[x] for x in load.tolist() if not (s.known[x] & cores[0].known[x])]
        words.append(
            Word(
                lemma,
                pos,
                [s.sense_id for s in word_senses if s.kind == "sense"],
                [s.sense_id for s in word_senses if s.kind == "exception"],
                [
                    {
                        "reading": readings[x["row"]].reading_id,
                        "candidates": [senses[i].sense_id for i in sorted(number[c] for c in x["candidates"])],
                        "reason": x["reason"],
                    }
                    for x in residuals
                ],
                search,
            )
        )
    known = np.array(known_rows, dtype=np.uint8).reshape(-1, len(BANKS))
    interpolated = np.array(interpolated_rows, dtype=np.uint8).reshape(-1, len(BANKS))
    scopes = sense_scopes(senses, _sense_facts(senses, rnd.facts))
    known_state, interpolated_state = _close(senses, known, scopes), _close(senses, interpolated, scopes)
    for i, s in enumerate(senses):
        s.known, s.interpolated = known_state.masks[i], interpolated_state.masks[i]
        for b, bank in enumerate(BANKS):  # a cell no member decided is the law's, or the interpolated layer's alone
            if bank not in s.standing and s.known[b] != START[b]:
                s.standing[bank] = "derived"
            elif bank not in s.standing and s.interpolated[b] != START[b]:
                s.standing[bank] = "interpolated"
    out = Senses(senses, words, sense_of, known_state, interpolated_state, {}, scopes)
    out.receipt = census(out, readings) | {"seconds": round(time.perf_counter() - started, 2)}
    return out


IDENTITY_COPY = "identity:stated"  # a value a stated identity copied from another reading: not a root of its own


def stability(result: Senses, readings, examples: int = 20) -> dict:
    """Which encodings are stable across their instantiations (03:28; TrialLedger's load-bearing question).

    `single`: senses whose load-bearing values come from one evidenced member while they also hold evidence-free
    members. `standing`: for every cell a member decides, whether it is "confirmed" (two or more members decide it from
    roots in different source families) or "single" (one family supports it), by bank, and the senses whose cells are
    all, some or none confirmed. A root is the rule that decided the cell; a value copied by a stated identity is not
    a root of its own."""
    single = [s for s in result.senses if s.kind == "sense" and len(s.evidenced) == 1 and len(s.members) > 1]
    held = [s for s in result.senses if any(v in ("confirmed", "single") for v in s.standing.values())]
    cells = {"confirmed": Counter(), "single": Counter()}
    kinds = Counter()
    for sense in held:
        flags = [v == "confirmed" for v in sense.standing.values() if v in ("confirmed", "single")]
        kinds["all" if all(flags) else "some" if any(flags) else "none"] += 1
        for bank, v in sense.standing.items():
            if v in cells:
                cells[v][bank] += 1
    shown = sorted(single, key=lambda x: (x.lemma != "see", -len(x.members), x.lemma, x.pos))[:examples]
    return {
        "single": {
            "senses": len(single),
            "absorbed_members": sum(len(x.members) - 1 for x in single),
            "cells": sum(len(x.roots) for x in single),
            "by_bank": dict(Counter(b for x in single for b in x.roots).most_common()),
            "examples": [
                {
                    "word": f"{x.lemma}/{x.pos}",
                    "sense": x.sense_id,
                    "evidenced": readings[x.evidenced[0]].reading_id,
                    "absorbed": len(x.members) - 1,
                    "values": {b: label(int(x.known[BANKS.index(b)])) for b in x.roots},
                    "roots": x.roots,
                }
                for x in shown
            ],
        },
        "standing": {
            "senses": len(held),
            "by_confirmation": dict(sorted(kinds.items())),
            "cells_confirmed": sum(cells["confirmed"].values()),
            "cells_single": sum(cells["single"].values()),
            "confirmed_by_bank": dict(cells["confirmed"].most_common()),
            "single_by_bank": dict(cells["single"].most_common()),
        },
    }


def census(result: Senses, readings) -> dict:
    """Senses by part of speech and kind, homonym splits, exceptions, residuals, and both layers' census."""
    by_pos = Counter(s.pos for s in result.senses if s.kind == "sense")
    words_by_pos = Counter(w.pos for w in result.words)
    split_words = [w for w in result.words if len(w.senses) > 1]
    return {
        "words": len(result.words),
        "words_by_pos": dict(sorted(words_by_pos.items())),
        "senses": sum(by_pos.values()),
        "senses_by_pos": dict(sorted(by_pos.items())),
        "exceptions": sum(len(w.exceptions) for w in result.words),
        "words_with_several_senses": len(split_words),
        "prime_senses": sum(1 for s in result.senses if s.prime),
        "evidence_free_senses": sum(1 for s in result.senses if not s.evidenced),
        "splits_by_interfering_bank": dict(
            sorted(
                Counter(b for s in result.senses for split in s.splits.values() for b in split["interfering"]).items()
            )
        ),
        "residual_definitions": sum(len(w.residuals) for w in result.words),
        "search": dict(sorted(Counter(w.search for w in result.words).items())),
        "residuals_by_reason": dict(sorted(Counter(x["reason"] for w in result.words for x in w.residuals).items())),
        "readings_in_a_sense": int((result.sense_of >= 0).sum()),
        "readings": len(readings),
        "senses_with_conflicts": {
            layer: sum(1 for s in result.senses if layer in s.conflicts) for layer in ("known", "interpolated")
        },
        "known": result.known.census(),
        "interpolated": result.interpolated.census(),
        "stability": stability(result, readings),
    }


# --- The artifact writer's input ----------------------------------------------------------------------------------

ROUND = Path("data/lexicon_builder/rebuild/round-final.npz")
COHORT = Path("data/lexicon_builder/rebuild/cohort.jsonl")
OUT = Path("data/lexicon_builder/rebuild/senses.npz")
RECORDS = Path("data/lexicon_builder/rebuild/senses.jsonl")
RECEIPT = Path("docs/verification/2026-11-27-rebuild-senses.json")


def persist(result: Senses, readings, path: Path = OUT, records: Path = RECORDS) -> dict:
    """The senses as the artifact writer reads them: `path` holds the arrays (sense ids, lemma, part of speech, kind,
    both layers' closed masks over the 56 banks, and each reading's sense, -1 for a residual); `records` holds one
    JSON line per sense (members, evidenced members, load-bearing banks, encodings, conflicts, splits) and one per
    word with residuals."""
    import json

    path.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(
        path,
        sense_ids=np.array([s.sense_id for s in result.senses], dtype=object),
        lemmas=np.array([s.lemma for s in result.senses], dtype=object),
        pos=np.array([s.pos for s in result.senses], dtype=object),
        kinds=np.array([s.kind for s in result.senses], dtype=object),
        known=result.known.masks,
        interpolated=result.interpolated.masks,
        sense_of=result.sense_of,
        readings=np.array([r.reading_id for r in readings], dtype=object),
        banks=np.array(BANKS, dtype=object),
    )
    with records.open("w", encoding="utf-8") as out:
        for sense in result.senses:
            out.write(json.dumps({"type": "sense"} | sense.record(readings), ensure_ascii=False) + "\n")
        for word in result.words:
            if word.residuals or word.exceptions or len(word.senses) > 1:
                line = {"type": "word", "lemma": word.lemma, "pos": word.pos, "senses": word.senses}
                line |= {"exceptions": word.exceptions, "residuals": word.residuals, "search": word.search}
                out.write(json.dumps(line, ensure_ascii=False) + "\n")
    return {"path": str(path), "records": str(records), "senses": len(result.senses)}


def main(argv=None) -> dict:
    import argparse
    import json

    from . import inventory

    parser = argparse.ArgumentParser(description="Collapse the round's definitions into senses (design E10).")
    parser.add_argument("--round", type=Path, default=ROUND)
    parser.add_argument("--cohort", type=Path, default=COHORT)
    parser.add_argument("--receipt", type=Path, default=RECEIPT)
    parser.add_argument("--out", type=Path, default=OUT)
    parser.add_argument("--records", type=Path, default=RECORDS)
    args = parser.parse_args(argv)
    readings = inventory.load(args.cohort)
    result = collapse(load_round(args.round, readings))
    persisted = persist(result, readings, args.out, args.records)
    receipt = {"format": "GSE.rebuild-senses/1", "census": result.receipt, "persisted": persisted}
    args.receipt.write_text(json.dumps(receipt, indent=1, default=int) + "\n")
    return receipt


if __name__ == "__main__":
    print(main()["census"])
