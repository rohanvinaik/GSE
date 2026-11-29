"""Hub teaching by a bounded typed teacher (`teaching.py`). The transport is fake: answers are written by the test,
never by a model. Graphs and readings are written for the test; synset names are WordNet's, for the request's names."""

from __future__ import annotations

import json

import numpy as np
import pytest

from GSE.curation.lexicon_builder import cells, lineage, teaching
from GSE.curation.lexicon_builder import inheritance as inh
from GSE.curation.lexicon_builder.cells import POS, SILENT, ZERO, State
from GSE.curation.lexicon_builder.nsm_audit import Explication

B = cells.BANK_INDEX
IDS = [
    "wordnet:animal:animal.n.01",
    "wordnet:beast:animal.n.01",
    "wordnet:dog:dog.n.01",
    "wordnet:cat:cat.n.01",
    "wordnet:plant:plant.n.02",
]
GROUPS = {"animal.n.01": [0, 1], "dog.n.01": [2], "cat.n.01": [3], "plant.n.02": [4]}
LINKS = [("hypernym", "animal.n.01", "dog.n.01"), ("hypernym", "animal.n.01", "cat.n.01")]


def _wordnet():
    try:
        from nltk.corpus import wordnet as wn

        wn.synset("animal.n.01")
    except LookupError:
        pytest.skip("WordNet data is not installed")
    return wn


def _get(state, row, bank):
    return int(state.masks[row, B[bank]])


def _setup(links=LINKS):
    s = State.opening(IDS)
    s.masks[0:2, B["MOVE"]] = POS  # the hub's decided bank
    graph = inh.build(GROUPS, links)
    return s, graph


def _req(fields):
    return {"request_id": "batch-t/001-animal.n.01", "hub": {"synset": "animal.n.01"}, "fields": fields}


FIELDS = {
    "FEEL": {"legal": ["+1", "0", "SILENT"], "value": None},
    "GOOD": {"legal": ["+1", "-1", "0", "SILENT"], "value": None},
}


def test_curriculum_ranks_hubs_by_reach_and_a_request_has_typed_fields_and_no_gloss():
    wn = _wordnet()
    s, graph = _setup()
    reach = teaching.HubReach(s, graph)
    hubs = teaching.curriculum(s, graph, top=5, reach=reach)
    assert [h.synset for h in hubs] == ["animal.n.01"]
    assert hubs[0].readings_below == 2 and hubs[0].total_reach > 0
    context = teaching.Context(s, graph, reach, wn=wn)
    req = teaching.request(hubs[0], context, "batch-t")
    assert req["request_id"] == "batch-t/001-animal.n.01"
    assert req["hub"] == {
        "synset": "animal.n.01",
        "lemmas": [lm.replace("_", " ") for lm in wn.synset("animal.n.01").lemma_names()],
        "pos": "n",
    }
    assert req["decided"] == {"MOVE": "+1"} and "MOVE" not in req["fields"]
    assert req["fields"]["FEEL"] == {"legal": ["+1", "0", "SILENT"], "value": None}
    assert req["fields"]["GOOD"]["legal"] == ["+1", "-1", "0", "SILENT"]
    assert any(step["synset"] == "organism.n.01" for chain in req["ancestors"] for step in chain)
    assert len(req["kinds"]["lemmas"]) <= teaching.MAX_KINDS and req["kinds"]["direct"] > 0
    text = teaching.prompt(req)
    assert text.startswith(teaching.HEADER)
    assert wn.synset("animal.n.01").definition() not in text  # F080: no gloss text


def test_parse_accepts_exactly_the_fields_with_legal_states_or_null():
    ok = teaching.parse(json.dumps({"FEEL": "+1", "GOOD": None}), _req(FIELDS))
    assert ok.refused is None and ok.answered == {"FEEL": "+1"} and ok.values == {"FEEL": "+1", "GOOD": None}
    refusals = {
        "extra": json.dumps({"FEEL": "+1", "GOOD": None, "MOVE": "+1"}),
        "missing": json.dumps({"FEEL": "+1"}),
        "illegal": json.dumps({"FEEL": "-1", "GOOD": None}),  # FEEL has no negative pole
        "type": json.dumps({"FEEL": 1, "GOOD": None}),
        "malformed": '{"FEEL": "+1", "GOOD": }',
        "fenced": '```json\n{"FEEL": "+1", "GOOD": null}\n```',
        "prose": 'Here it is: {"FEEL": "+1", "GOOD": null}',
        "duplicate": '{"FEEL": "+1", "FEEL": "0", "GOOD": null}',
        "list": "[]",
    }
    for name, text in refusals.items():
        answer = teaching.parse(text, _req(FIELDS))
        assert answer.refused is not None, name
        assert answer.values == {} and answer.answered == {}


def test_a_refused_answer_writes_nothing():
    _, graph = _setup()
    refused = teaching.parse("not json", _req(FIELDS))
    out = teaching.premises([refused], graph)
    assert out.rows.size == 0 and out.roots == ()


def test_a_taught_value_acts_only_in_the_interpolated_layer_and_silence_does_not_carry():
    s, graph = _setup()
    answer = teaching.parse(json.dumps({"FEEL": "+1", "GOOD": "SILENT"}), _req(FIELDS))
    taught = teaching.premises([answer], graph)
    assert taught.family == "teacher" and set(taught.roots) == {teaching.receipt_id(answer)}
    out = inh.settle(s, graph, interpolated_premises=taught)
    for row in (0, 1, 2, 3):
        assert _get(out.known, row, "FEEL") == int(cells.START[B["FEEL"]])  # never in the known layer
        assert _get(out.state, row, "FEEL") == POS
    assert _get(out.state, 0, "GOOD") == SILENT and _get(out.state, 2, "GOOD") == int(cells.START[B["GOOD"]])
    assert _get(out.state, 4, "FEEL") == int(cells.START[B["FEEL"]])  # outside the hub's subtree
    origins = out.origins()
    found = {
        (int(r), cells.BANKS[c], out.graph.keys[o], int(f))
        for r, c, o, f in zip(origins["rows"], origins["cols"], origins["origin"], origins["family"])
    }
    assert (0, "FEEL", "animal.n.01", lineage.PREMISE_HOP) in found
    assert (2, "FEEL", "animal.n.01", 0) in found  # carried to the kind by hypernym, rooted at the hub
    assert out.premise_roots[(out.graph.keys.index("animal.n.01"), B["FEEL"])][0] == teaching.receipt_id(answer)


def test_conflicting_taught_values_are_suspended():
    # dog is a kind of both hubs; the teacher answers FEEL +1 at one and 0 at the other. A value against the known
    # state at its own hub is suspended too.
    s, graph = _setup([*LINKS, ("hypernym", "plant.n.02", "dog.n.01")])
    s.masks[4, B["HEAR"]] = ZERO
    one = teaching.parse(json.dumps({"FEEL": "+1"}), _req({"FEEL": FIELDS["FEEL"]}))
    other = teaching.Answer("batch-t/002-plant.n.02", "plant.n.02", {"FEEL": "0", "SEE": "+1"}, None, "f" * 64)
    out = inh.settle(s, graph, interpolated_premises=teaching.premises([one, other], graph))
    dog = out.graph.keys.index("dog.n.01")
    assert _get(out.state, 2, "FEEL") == int(cells.START[B["FEEL"]])
    assert out.reasons[dog, B["FEEL"]] & inh.DISAGREE
    assert _get(out.state, 3, "FEEL") == POS  # cat has only one taught parent
    against = teaching.Answer("batch-t/003-plant.n.02", "plant.n.02", {"HEAR": "+1"}, None, "e" * 64)
    clash = inh.settle(s, graph, interpolated_premises=teaching.premises([against], graph))
    assert _get(clash.state, 4, "HEAR") == ZERO
    assert clash.reasons[clash.graph.keys.index("plant.n.02"), B["HEAR"]] & inh.KNOWN


def test_the_audit_catches_a_planted_disagreement():
    s, graph = _setup()
    answer = teaching.parse(json.dumps({"FEEL": "+1", "GOOD": None}), _req(FIELDS))
    out = inh.settle(s, graph, interpolated_premises=teaching.premises([answer], graph))
    # Planted: dog's explication (written for the test) mentions MOVE and GOOD but never FEEL.
    dog = Explication("T:1-9", "dog", "noun", np.array([2]), {"MOVE": POS, "GOOD": POS})
    report = teaching.audit(out, [answer], [dog], expressible={"MOVE", "GOOD", "FEEL"})
    assert report["disagreements"] == {"animal.n.01": {"FEEL": ["dog (T:1-9): wordnet:dog:dog.n.01"]}}


def test_a_batch_round_trips_through_files_with_a_fake_transport(tmp_path):
    wn = _wordnet()
    s, graph = _setup()
    reach = teaching.HubReach(s, graph)
    context = teaching.Context(s, graph, reach, wn=wn)
    requests = [teaching.request(h, context, "batch-t") for h in teaching.curriculum(s, graph, 5, reach)]
    manifest = teaching.write_batch(tmp_path, requests)
    entry = manifest["requests"][0]
    assert (tmp_path / "header.txt").read_text().strip() == teaching.HEADER
    assert (tmp_path / entry["prompt"]).read_text().startswith(teaching.HEADER)

    def fake_transport(req):  # what a teacher might return: abstain everywhere but FEEL
        return json.dumps({bank: ("+1" if bank == "FEEL" else None) for bank in req["fields"]})

    req = json.loads((tmp_path / entry["request"]).read_text())
    (tmp_path / entry["answer"]).write_text(fake_transport(req))
    [answer] = teaching.read_answers(tmp_path)
    assert answer.refused is None and answer.answered == {"FEEL": "+1"}
    before = inh.settle(s, graph)
    after = inh.settle(s, graph, interpolated_premises=teaching.premises([answer], graph))
    receipt = teaching.summary("batch-t", [answer], before, after)
    assert receipt["fields_answered"] == 1 and receipt["fields_abstained"] == receipt["fields_asked"] - 1
    assert receipt["cells_reached"] == 4  # the hub's two readings and its two kinds, on FEEL
    assert receipt["H_marginal"]["after"] < receipt["H_marginal"]["before"]
