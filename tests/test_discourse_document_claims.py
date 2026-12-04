"""claim_records: the claims channel SquishOS's voice probe reads, adapted from GSE's own claim decisions."""

import json

import pytest

from GSE.api import GSEEncoder
from GSE.discourse.document import claim_records
from GSE.discourse.speech import encode_document_utterance_events

# The fields the voice profile contract requires of every claim.
REQUIRED = ("id", "utterance_id", "source_sentence_id", "kind", "node", "scopes", "commitment", "polarity", "claim_key", "derivation")
COMMITMENTS = {"committed", "non_committed", "abstained", "in_question", "unresolved"}


@pytest.fixture(scope="module")
def events():
    with GSEEncoder() as enc:
        text = ["A trout is a fish.", "A whale is not a fish.", "Might a whale be a fish?"]
        yield [e for e in encode_document_utterance_events(enc, text) if e["type"] == "utterance"]


def _records(event):
    return claim_records(event["tree"], event)


def test_records_carry_the_fields_the_voice_probe_reads(events):
    all_records = [r for e in events if e["state"] == "read" for r in _records(e)]
    assert all_records
    for record in all_records:
        for field in REQUIRED:
            assert field in record, field
        assert record["commitment"] in COMMITMENTS
        assert {"state", "sign"} <= set(record["polarity"])
        assert {"state", "key"} <= set(record["claim_key"])
        assert {"state", "source_ids"} <= set(record["derivation"])
        assert all({"mode", "owner_kind", "field", "owner"} <= set(s) for s in record["scopes"])
    json.dumps(all_records, allow_nan=False, default=list)  # the probe's transport is strict JSON


def test_ids_are_located_by_utterance_and_unique(events):
    ids = [r["id"] for e in events if e["state"] == "read" for r in _records(e)]
    assert len(ids) == len(set(ids))
    first = _records(events[0])
    assert first[0]["id"] == f"{events[0]['utterance_id']}:c0"
    assert first[0]["source_sentence_id"] == events[0]["source_sentence_id"]


def test_signs_follow_the_shared_decisions(events):
    trout, whale = _records(events[0])[0], _records(events[1])[0]
    assert trout["commitment"] == whale["commitment"] == "committed"
    assert (trout["polarity"]["sign"], whale["polarity"]["sign"]) == (1, -1)


def test_unread_utterance_has_no_tree_and_no_claims():
    assert claim_records(None, {}) == []
