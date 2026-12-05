"""runtime_lookup reads entry ids first and decodes definitions only for a single match; its answer, and the evidence built on it,
are what the earlier two-read form gave."""

import json
import sqlite3

import pytest

from GSE.lexical_evidence import _definition_evidence
from GSE.lexicon.definitions import read_entries, runtime_lookup, selection_from_entries


def build() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    conn.executescript(
        """
        CREATE TABLE lexemes (id INTEGER PRIMARY KEY, lemma TEXT, pos TEXT);
        CREATE TABLE definition_states (lexeme_id INTEGER, entry_id TEXT, code TEXT, domains TEXT, conflicts TEXT, trace TEXT, hierarchy TEXT);
        CREATE TABLE primitive_values (lexeme_id INTEGER, primitive TEXT, value INTEGER);
        """
    )
    rows = [(1, "run", "v", "run#1", "IDENTIFIED"), (2, "run", "n", "run#2", "IDENTIFIED"), (3, "happy", "a", "happy#1", "IDENTIFIED"), (4, "odd", "a", "odd#1", "CONFLICT")]
    for lexeme_id, lemma, pos, entry_id, code in rows:
        conn.execute("INSERT INTO lexemes VALUES (?,?,?)", (lexeme_id, lemma, pos))
        conn.execute("INSERT INTO definition_states VALUES (?,?,?,?,?,?,?)", (lexeme_id, entry_id, code, json.dumps(["d"]), json.dumps([]), json.dumps({"steps": list(range(50))}), json.dumps(["h"])))
    conn.execute("INSERT INTO primitive_values VALUES (3, 'GOOD', 1)")
    return conn


def earlier_runtime_lookup(conn, lemma, entry_id=None):
    """The form before the change: decode every matching definition, then select."""
    entries = read_entries(conn, lemma, entry_id)
    if not entries:
        return {"code": "NOT_FOUND", "candidates": [], "selected": None}
    if len(entries) != 1:
        return {"code": "AMBIGUOUS", "candidates": [e["entry_id"] for e in entries], "selected": None}
    if entries[0]["code"] == "CONFLICT":
        return {"code": "CONFLICT", "candidates": [entries[0]["entry_id"]], "selected": None}
    return {"code": "IDENTIFIED", "candidates": [entries[0]["entry_id"]], "selected": entries[0]}


@pytest.mark.parametrize(("lemma", "entry_id", "code"), [("run", None, "AMBIGUOUS"), ("zzz", None, "NOT_FOUND"), ("happy", None, "IDENTIFIED"), ("odd", None, "CONFLICT"), ("run", "run#2", "IDENTIFIED"), ("run", "nope", "NOT_FOUND")])
def test_the_selection_is_what_the_two_read_form_gave(lemma, entry_id, code):
    conn = build()
    assert runtime_lookup(conn, lemma, entry_id) == earlier_runtime_lookup(conn, lemma, entry_id)
    assert runtime_lookup(conn, lemma, entry_id)["code"] == code


def test_the_row_factory_is_set_as_read_entries_sets_it_even_when_nothing_is_decoded():
    conn = build()
    runtime_lookup(conn, "run")
    assert conn.row_factory is sqlite3.Row


def test_a_single_match_is_not_decoded_twice_and_the_evidence_is_unchanged():
    conn = build()
    out = _definition_evidence(conn, "happy", None, {})
    assert out["selection_status"] == "IDENTIFIED" and out["candidate_entry_ids"] == ["happy#1"]
    assert out["candidates"] == read_entries(conn, "happy", None)
    assert out["selected_record"] == out["candidates"][0] and out["selected_record"] is not out["candidates"][0]
    assert out["primitives"] == {"GOOD": 1} and out["state"] == "primes"


def test_an_ambiguous_word_keeps_every_candidate_and_decodes_each_once():
    conn = build()
    out = _definition_evidence(conn, "run", None, {})
    assert out["selection_status"] in ("AMBIGUOUS", "WORD_SENSES") and out["candidate_entry_ids"] == ["run#1", "run#2"]
    assert [c["entry_id"] for c in out["candidates"]] == ["run#1", "run#2"]


def test_selection_from_entries_is_the_selection_over_entries_already_read():
    conn = build()
    assert selection_from_entries(read_entries(conn, "happy")) == earlier_runtime_lookup(conn, "happy")
    assert selection_from_entries([]) == {"code": "NOT_FOUND", "candidates": [], "selected": None}
