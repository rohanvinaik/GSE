"""lookup_lexeme is memoized per lexicon signature; every result stays what an uncached read gives."""

import copy
import os
import sqlite3

import pytest

from GSE import lexical_evidence as le
from GSE.lexical_evidence import _lookup_lexeme_uncached, close_lexical_connections, lookup_lexeme


def build(path, lemma="happy", prime="GOOD", value=1):
    with sqlite3.connect(path) as conn:
        conn.execute("CREATE TABLE lexemes (id INTEGER PRIMARY KEY, lemma TEXT, pos TEXT);")
        conn.execute("CREATE TABLE primitive_values (id INTEGER PRIMARY KEY, lexeme_id INTEGER, primitive TEXT, value INTEGER);")
        conn.execute("INSERT INTO lexemes (id, lemma, pos) VALUES (1, ?, 'a');", (lemma,))
        conn.execute("INSERT INTO primitive_values (lexeme_id, primitive, value) VALUES (1, ?, ?);", (prime, value))


@pytest.fixture(autouse=True)
def fresh():
    close_lexical_connections()
    le._digest.cache_clear()
    yield
    close_lexical_connections()


def test_results_equal_the_uncached_read_for_every_state(tmp_path):
    db = tmp_path / "l.db"
    build(db)
    for word, pos in [("happy", None), ("Happy", "a"), ("happy", "n"), ("absent", None)]:
        expected = _lookup_lexeme_uncached(word, db, pos=pos)
        assert lookup_lexeme(word, db, pos=pos) == expected
        assert lookup_lexeme(word, db, pos=pos) == expected  # the memoized read


def test_second_read_does_not_touch_the_database(tmp_path, monkeypatch):
    db = tmp_path / "l.db"
    build(db)
    first = lookup_lexeme("happy", db)
    monkeypatch.setattr(le, "_lookup_lexeme_uncached", lambda *a, **k: pytest.fail("read the database"))
    assert lookup_lexeme("happy", db) == first


def test_callers_get_copies(tmp_path):
    db = tmp_path / "l.db"
    build(db)
    first = lookup_lexeme("happy", db)
    pristine = copy.deepcopy(first)
    first["primitives"]["EVIL"] = 1
    first["candidates"].clear()
    assert lookup_lexeme("happy", db) == pristine


def test_replaced_lexicon_invalidates(tmp_path):
    db = tmp_path / "l.db"
    build(db)
    assert lookup_lexeme("happy", db)["primitives"] == {"GOOD": 1}
    other = tmp_path / "o.db"
    build(other, prime="BAD", value=-1)
    os.replace(other, db)
    assert lookup_lexeme("happy", db)["primitives"] == {"BAD": -1}


def test_unread_is_never_kept(tmp_path):
    db = tmp_path / "l.db"
    assert lookup_lexeme("happy", db)["state"] == "unread"
    build(db)
    assert lookup_lexeme("happy", db)["state"] == "primes"


def test_distinct_pos_entry_and_allowed_are_distinct_keys(tmp_path):
    db = tmp_path / "l.db"
    build(db)
    assert lookup_lexeme("happy", db, pos="n") == _lookup_lexeme_uncached("happy", db, pos="n")
    assert lookup_lexeme("happy", db, pos="a") == _lookup_lexeme_uncached("happy", db, pos="a")
    assert lookup_lexeme("happy", db, entry_id="x") == _lookup_lexeme_uncached("happy", db, entry_id="x")
    assert lookup_lexeme("happy", db, allowed=frozenset({"GOOD"})) == _lookup_lexeme_uncached("happy", db, allowed=frozenset({"GOOD"}))
