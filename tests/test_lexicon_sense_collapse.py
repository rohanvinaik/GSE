"""The homonym and coherence collapse (rebuild task 10.0; design E10). The words and facts are synthetic."""

from __future__ import annotations

import numpy as np

from GSE.curation.lexicon_builder import senses
from GSE.curation.lexicon_builder.cells import BANK_INDEX, NEG, POS, START, ZERO
from GSE.curation.lexicon_builder.inventory import Reading

CLASS_NAMES = (
    "untouched",
    "stated",
    "profile_derivation",
    "law",
    "lens",
    "nsm",
    "forced_obligation",
    "admitted",
    "inherited",
    "inherited_consequence",
    "stated_identity",
)
POS_LAW = "law:VERB_HEADS_NO_SUBSTANTIVE"  # selected by the part of speech alone


class World:
    """A synthetic round: readings with known cells (and their warrants) and interpolated cells."""

    def __init__(self):
        self.readings, self.known, self.interp, self.cls, self.rule = [], [], [], [], []
        self.rule_ids = [POS_LAW, "stated:t", "stated:prime_profile:T"]

    def add(self, lemma, pos, known=None, inherited=None, pos_law=None, prime=False, root=None):
        row = len(self.readings)
        code = 2 if prime else 1
        if root is not None:
            if root not in self.rule_ids:
                self.rule_ids.append(root)
            code = self.rule_ids.index(root)
        self.readings.append(Reading(f"t:{lemma}:{pos}:{row:03d}", lemma, pos, ""))
        k, c, r = START.copy(), np.zeros(len(START), np.uint8), np.full(len(START), -1, np.int32)
        for bank, state in (known or {}).items():
            k[BANK_INDEX[bank]], c[BANK_INDEX[bank]], r[BANK_INDEX[bank]] = state, 1, code
        for bank, state in (pos_law or {}).items():
            k[BANK_INDEX[bank]], c[BANK_INDEX[bank]], r[BANK_INDEX[bank]] = state, 3, 0
        i = k.copy()
        for bank, state in (inherited or {}).items():
            i[BANK_INDEX[bank]] = state
        self.known.append(k), self.interp.append(i), self.cls.append(c), self.rule.append(r)
        return row

    def collapse(self):
        rnd = senses.Round(
            readings=tuple(self.readings),
            known=np.array(self.known),
            interpolated=np.array(self.interp),
            known_class=np.array(self.cls),
            known_rule=np.array(self.rule),
            rule_ids=tuple(self.rule_ids),
            class_names=CLASS_NAMES,
        )
        return senses.collapse(rnd)


def _word(result, lemma, pos):
    return next(w for w in result.words if (w.lemma, w.pos) == (lemma, pos))


def _sense(result, sense_id):
    return next(s for s in result.senses if s.sense_id == sense_id)


def _members(result, sense_id, world):
    return {world.readings[r].reading_id for r in _sense(result, sense_id).members}


def test_fasteners_and_hair_split_on_interference_and_compatible_definitions_stay_one_sense():
    w = World()
    hair = [w.add("lock", "noun", {"BODY": POS}) for _ in range(2)]
    fastener = [w.add("lock", "noun", {"BODY": ZERO, "TOUCH": POS}) for _ in range(2)]
    canal = w.add("lock", "noun", {"BODY": ZERO, "WHERE": POS})  # compatible with the fasteners: not equal, one sense
    verbs = [w.add("lock", "verb", pos_law={"SOMEONE": ZERO}) for _ in range(3)]
    result = w.collapse()
    noun = _word(result, "lock", "noun")
    assert len(noun.senses) == 2 and not noun.exceptions and not noun.residuals
    groups = {frozenset(_sense(result, s).members) for s in noun.senses}
    assert groups == {frozenset(hair), frozenset([*fastener, canal])}
    hair_id = next(s for s in noun.senses if set(_sense(result, s).members) == set(hair))
    fastener_id = next(s for s in noun.senses if canal in _sense(result, s).members)
    assert _sense(result, hair_id).splits[fastener_id] == {"interfering": ["BODY"]}
    joined = _sense(result, fastener_id)
    assert joined.known[BANK_INDEX["TOUCH"]] == POS and joined.known[BANK_INDEX["WHERE"]] == POS  # constructive
    verb = _word(result, "lock", "verb")
    assert len(verb.senses) == 1 and set(_sense(result, verb.senses[0]).members) == set(verbs)


def test_members_deciding_different_banks_with_confident_zeros_on_each_others_banks_split():
    w = World()
    moving = w.add("went", "verb", {"MOVE": POS, "CAUSE": ZERO, "DO": ZERO})
    causing = w.add("went", "verb", {"MOVE": ZERO, "CAUSE": POS, "DO": ZERO})
    doing = w.add("went", "verb", {"MOVE": ZERO, "CAUSE": ZERO, "DO": POS})
    free = w.add("went", "verb")
    result = w.collapse()
    word = _word(result, "went", "verb")
    assert len(word.senses) == 3  # each destructively interferes with the others on a confident 0
    for row, bank in ((moving, "MOVE"), (causing, "CAUSE"), (doing, "DO")):
        sense = result.senses[result.sense_of[row]]
        assert sense.members == (row,) and sense.known[BANK_INDEX[bank]] == POS
        assert len(sense.splits) == 2 and all(x["interfering"] for x in sense.splits.values())
    (residual,) = word.residuals
    assert residual["reason"] == "NO_EVIDENCE_SEVERAL_SENSES" and residual["candidates"] == word.senses
    assert result.sense_of[free] == -1


def test_the_same_members_without_those_zeros_stay_one_sense_each_bank_single():
    w = World()
    moving, causing, doing = (w.add("go", "verb", {bank: POS}) for bank in ("MOVE", "CAUSE", "DO"))
    free = w.add("go", "verb")
    result = w.collapse()
    word = _word(result, "go", "verb")
    assert len(word.senses) == 1 and not word.residuals
    sense = _sense(result, word.senses[0])
    assert set(sense.members) == {moving, causing, doing, free} and set(sense.evidenced) == {moving, causing, doing}
    for bank in ("MOVE", "CAUSE", "DO"):
        assert sense.known[BANK_INDEX[bank]] == POS  # the constructive combination of the deciders
        assert sense.standing[bank] == "single"  # one member, one family each
    assert sense.record(w.readings)["absorbed_standing"] == "interpolated"
    assert [w.readings[r].reading_id for r in (free,)] == sense.record(w.readings)["absorbed"]


def test_a_bank_decided_from_roots_in_disjoint_source_families_is_confirmed():
    w = World()
    w.add("run", "verb", {"MOVE": POS}, root="stated:usas:A"), w.add("run", "verb", {"MOVE": POS}, root="lens:VN_A")
    w.add("dash", "verb", {"MOVE": POS}, root="lens:VN_A"), w.add("dash", "verb", {"MOVE": POS}, root="lens:VN_B")
    w.add("hop", "verb", {"MOVE": POS}, root="stated:usas+framenet:A")
    w.add("hop", "verb", {"MOVE": POS}, root="stated:usas:B")  # usas+framenet shares USAS with usas
    result = w.collapse()
    move = BANK_INDEX["MOVE"]
    assert _sense(result, "sense:run:verb:1").standing["MOVE"] == "confirmed"
    assert _sense(result, "sense:dash:verb:1").standing["MOVE"] == "single"  # two VerbNet lenses: one family
    assert _sense(result, "sense:hop:verb:1").standing["MOVE"] == "single"
    assert _sense(result, "sense:run:verb:1").known[move] == POS


def test_a_cell_no_member_decided_carries_the_laws_or_interpolated_standing():
    w = World()
    w.add("hop", "verb", {"MOVE": POS}, inherited={"GOOD": POS})
    result = w.collapse()
    sense = result.senses[0]
    assert sense.standing["MOVE"] == "single"
    assert sense.standing["SOMETHING"] == "derived"  # the verb head law, closed over the sense
    assert sense.standing["GOOD"] == "interpolated"


def test_an_evidence_free_definition_never_joins_a_prime_readings_sense():
    w = World()
    prime = w.add("want", "verb", {"WANT": POS, "DO": 8}, prime=True)  # 8: SILENT, confined to the prime reading
    ordinary = w.add("want", "verb", {"DO": POS, "CAUSE": POS})
    free = [w.add("want", "verb"), w.add("want", "verb")]
    result = w.collapse()
    word = _word(result, "want", "verb")
    assert len(word.senses) == 2 and not word.residuals and not word.exceptions
    prime_sense, ordinary_sense = result.senses[result.sense_of[prime]], result.senses[result.sense_of[ordinary]]
    assert prime_sense.prime and prime_sense.members == (prime,)
    assert not ordinary_sense.prime and set(ordinary_sense.members) == {ordinary, *free}
    only_prime = World()
    alone = only_prime.add("see", "verb", {"SEE": POS}, prime=True)
    rest = [only_prime.add("see", "verb"), only_prime.add("see", "verb")]
    result = only_prime.collapse()
    assert len(_word(result, "see", "verb").senses) == 2
    assert result.senses[result.sense_of[rest[0]]].members == tuple(rest)  # their own sense, not the prime's
    assert result.senses[result.sense_of[alone]].members == (alone,)


def test_an_unlinked_definition_joins_its_core_without_changing_it():
    w = World()
    linked = [w.add("widget", "noun", {"MOVE": POS, "TOUCH": POS}) for _ in range(2)]
    alone = World()
    for r in linked:
        alone.add(
            "widget", "noun", {b: w.known[r][BANK_INDEX[b]] for b in ("MOVE", "TOUCH") if w.cls[r][BANK_INDEX[b]]}
        )
    unlinked = w.add("widget", "noun")
    result, without = w.collapse(), alone.collapse()
    (sense_id,) = _word(result, "widget", "noun").senses
    sense = _sense(result, sense_id)
    assert unlinked in sense.members and unlinked not in sense.evidenced
    assert np.array_equal(sense.known, without.senses[0].known)


def test_an_interfering_pair_separates_with_the_bank_named():
    w = World()
    a, b = w.add("bank", "noun", {"GOOD": POS}), w.add("bank", "noun", {"GOOD": NEG})
    result = w.collapse()
    word = _word(result, "bank", "noun")
    assert len(word.senses) == 2 and not word.exceptions  # two definitions, neither a core: two homonyms
    first, second = word.senses
    assert _sense(result, first).splits == {second: {"interfering": ["GOOD"]}}
    assert {_sense(result, s).members for s in word.senses} == {(a,), (b,)}


def test_an_out_of_variance_definition_is_kept_apart_and_not_averaged_in():
    w = World()
    core = [w.add("fob", "noun", {"SAME": POS, "TOUCH": POS}) for _ in range(3)]
    odd = w.add("fob", "noun", {"SAME": NEG})
    wider = w.add("fob", "noun", {"SAME": POS, "TOUCH": POS, "MOVE": POS})  # compatible: joins the core
    result = w.collapse()
    word = _word(result, "fob", "noun")
    assert len(word.senses) == 1 and len(word.exceptions) == 1
    assert wider in result.senses[result.sense_of[wider]].members and result.sense_of[wider] != result.sense_of[odd]
    exception = _sense(result, word.exceptions[0])
    assert exception.members == (odd,) and exception.kind == "exception" and exception.against_core == ["SAME"]
    kept = _sense(result, word.senses[0])
    assert set(kept.members) == {*core, wider}
    assert kept.known[BANK_INDEX["SAME"]] == POS  # the core keeps its state; nothing is averaged


def test_a_part_of_speech_with_only_evidence_free_definitions_keeps_one_sense():
    w = World()
    rows = [w.add("zing", "verb", pos_law={"SOMEONE": ZERO}), w.add("zing", "verb")]
    result = w.collapse()
    (sense_id,) = _word(result, "zing", "verb").senses
    sense = _sense(result, sense_id)
    assert set(sense.members) == set(rows) and not sense.evidenced
    assert sense.known[BANK_INDEX["SOMEONE"]] == ZERO  # what the rules establish, closed under the laws
    assert sense.known[BANK_INDEX["SOMETHING"]] == ZERO  # the verb head law, applied to the sense


def test_inherited_values_never_separate_homonyms_and_their_disagreement_is_a_conflict():
    w = World()
    w.add("tor", "noun", inherited={"GOOD": POS}), w.add("tor", "noun", inherited={"GOOD": NEG})
    result = w.collapse()
    (sense_id,) = _word(result, "tor", "noun").senses
    sense = _sense(result, sense_id)
    assert "GOOD" in sense.conflicts["interpolated"] and sense.interpolated[BANK_INDEX["GOOD"]] == 0
    assert result.receipt["senses_by_pos"] == {"noun": 1}


def test_the_senses_persist_for_the_artifact_writer(tmp_path):
    import json

    w = World()
    w.add("bank", "noun", {"GOOD": POS}), w.add("bank", "noun", {"GOOD": NEG}), w.add("bank", "verb")
    result = w.collapse()
    out = senses.persist(result, w.readings, tmp_path / "senses.npz", tmp_path / "senses.jsonl")
    data = np.load(tmp_path / "senses.npz", allow_pickle=True)
    assert out["senses"] == len(data["sense_ids"]) == 3
    assert np.array_equal(data["known"], result.known.masks) and data["sense_of"].tolist() == result.sense_of.tolist()
    lines = [json.loads(x) for x in (tmp_path / "senses.jsonl").read_text().splitlines()]
    assert {x["type"] for x in lines} == {"sense", "word"}
    assert next(x for x in lines if x["type"] == "word")["senses"] == ["sense:bank:noun:1", "sense:bank:noun:2"]


def test_the_encoding_is_the_intersection_over_the_members_that_narrow_and_the_part_of_speech_law_is_no_difference():
    w = World()
    a = w.add("hop", "verb", {"MOVE": POS}, pos_law={"SOMEONE": ZERO})
    b = w.add("hop", "verb", {"MOVE": POS, "GOOD": POS | NEG})  # GOOD narrowed, not decided: nothing to interfere with
    result = w.collapse()
    (sense_id,) = _word(result, "hop", "verb").senses
    sense = _sense(result, sense_id)
    assert set(sense.evidenced) == {a, b}  # the part-of-speech law's zero is not a load-bearing difference
    assert sense.known[BANK_INDEX["MOVE"]] == POS
    assert sense.known[BANK_INDEX["GOOD"]] == POS | NEG  # the one member that narrows it; the other leaves it open


def test_a_prime_readings_sense_absorbs_nothing_even_a_compatible_definition():
    w = World()
    prime = w.add("see", "verb", {"SEE": POS}, prime=True)
    ordinary = [w.add("see", "verb", {"SEE": POS}), w.add("see", "verb", {"SEE": POS, "TOUCH": POS})]
    result = w.collapse()
    word = _word(result, "see", "verb")
    assert len(word.senses) == 2
    assert result.senses[result.sense_of[prime]].members == (prime,) and result.senses[result.sense_of[prime]].prime
    assert set(result.senses[result.sense_of[ordinary[0]]].members) == set(ordinary)


def test_stability_reports_single_members_and_the_standing_of_each_decided_cell():
    w = World()
    w.add("see", "verb", {"MOVE": POS}, root="lens:VN_ESCORT")
    w.add("see", "verb"), w.add("see", "verb")
    w.add("run", "verb", {"MOVE": POS}, root="stated:usas:A"), w.add("run", "verb", {"MOVE": POS}, root="lens:VN_B")
    w.add("dash", "verb", {"MOVE": POS}, root="lens:VN_A"), w.add("dash", "verb", {"MOVE": POS}, root="identity:stated")
    result = w.collapse()
    measured = result.receipt["stability"]
    assert measured["single"]["senses"] == 1 and measured["single"]["absorbed_members"] == 2
    (example,) = measured["single"]["examples"]
    assert example["word"] == "see/verb" and example["values"] == {"MOVE": "+1"}
    standing = measured["standing"]
    assert standing["by_confirmation"] == {"all": 1, "none": 2}  # run: two families; see, dash: one (a copy is no root)
    assert standing["confirmed_by_bank"] == {"MOVE": 1} and standing["single_by_bank"] == {"MOVE": 2}


def test_two_masks_that_share_no_state_interfere_even_when_neither_is_decided():
    w = World()
    wide = [w.add("pale", "adj", {"GOOD": POS | NEG}) for _ in range(2)]
    none = [w.add("pale", "adj", {"GOOD": ZERO}) for _ in range(2)]
    result = w.collapse()
    word = _word(result, "pale", "adj")
    assert len(word.senses) == 2  # {+1,-1} against {0}
    assert {frozenset(_sense(result, s).members) for s in word.senses} == {frozenset(wide), frozenset(none)}
    first, second = word.senses
    assert _sense(result, first).splits[second] == {"interfering": ["GOOD"]}


def test_derivations_forced_obligations_and_copies_never_confirm_and_one_dataset_stays_single():
    w = World()
    w.add("a", "verb", {"MOVE": POS}, root="stated:usas:A"), w.add("a", "verb", {"MOVE": POS}, root="law:SOME_LAW")
    w.add("b", "verb", {"MOVE": POS}, root="stated:usas:A"), w.add("b", "verb", {"MOVE": POS}, root="forced:G1")
    w.add("c", "verb", {"MOVE": POS}, root="stated:usas:A"), w.add("c", "verb", {"MOVE": POS}, root="stated:verbnet:B")
    w.add("d", "verb", {"MOVE": POS}, root="stated:wordnet_root:x:MOVE")
    w.add("d", "verb", {"MOVE": POS}, root="stated:wordnet:y")  # two stated rules of one dataset
    result = w.collapse()
    stand = {s.lemma: s.standing["MOVE"] for s in result.senses}
    assert stand == {"a": "single", "b": "single", "c": "confirmed", "d": "single"}
