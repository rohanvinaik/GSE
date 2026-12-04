"""propose() checks activation and the protected dictionary once; its output does not change."""

from contextlib import nullcontext

import pytest

from GSE.nlp import spellcheck
from GSE.nlp.spellcheck import _DEFAULT_LEXICON as LX
from GSE.nlp.spellcheck import propose

WORDS = ["recieve", "seperate", "maintainance", "xqzptv", "teh", "gvrnmnt"]


def _shape(cands):
    return [(c.word, c.edit_cost, c.prior, c.confusion_pos, c.score) for c in cands]


@pytest.mark.parametrize("word", WORDS)
def test_propose_identical_with_and_without_the_scope(word, monkeypatch):
    scoped = _shape(propose(word))
    monkeypatch.setattr(type(LX), "settled", lambda self: nullcontext(self))
    assert _shape(propose(word)) == scoped


def test_grounds_agrees_inside_and_outside_scope():
    words = ["dog", "recieve", "xqzptv", "the", "Genesis"]
    outside = [LX.grounds(w) for w in words]
    with LX.settled():
        inside = [LX.grounds(w) for w in words]
    assert inside == outside


def test_activation_and_dictionary_read_once_per_propose(monkeypatch):
    from GSE.curation import personal_dictionary as pd

    calls = {"resolve": 0, "entries": 0}
    real_resolve, real_entries = spellcheck.resolve_lexicon_path, pd.entries

    def resolve(*a, **k):
        calls["resolve"] += 1
        return real_resolve(*a, **k)

    def entries(*a, **k):
        calls["entries"] += 1
        return real_entries(*a, **k)

    monkeypatch.setattr(spellcheck, "resolve_lexicon_path", resolve)
    monkeypatch.setattr(pd, "entries", entries)
    propose("xqzptv")  # no grounded candidate: every edit-2 candidate is tested
    assert calls["resolve"] <= 2
    assert calls["entries"] <= 1


def test_protected_dictionary_member_still_grounds(tmp_path, monkeypatch):
    from GSE.curation import personal_dictionary as pd

    store = tmp_path / "pd.json"
    monkeypatch.setattr(pd, "DEFAULT_PATH", store)
    assert pd.learn({"surface": "Qzxvtn", "aliases": ["qzxvtns"]}, path=store)["ok"]
    with LX.settled():
        assert LX.grounds("qzxvtn") and LX.grounds("QZXVTNS")
    assert LX.grounds("qzxvtn")
