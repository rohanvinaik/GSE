"""The USAS verb contracts Rohan approved on 2026-11-27 (`bank_laws.json` source_rules; `projection._usas_lens`).

Each rule fires on its positive witness and not on its must_not. The fixtures are written for the test: the USAS
tags and FrameNet frames are the contracts' own examples, every word has one reading unless a test says so, and a
word's morphological bases are given by hand where a test needs them (the build uses WordNet morphy).
"""

from __future__ import annotations

import json

from GSE.curation.external_sources.framenet import FrameNetEntry
from GSE.curation.external_sources.usas import USASEntry
from GSE.curation.lexicon_builder import laws
from GSE.curation.lexicon_builder.cells import BANKS, NEG, POS
from GSE.curation.lexicon_builder.inventory import Reading
from GSE.curation.lexicon_builder.projection import Sources, competence, project

UPOS_TO_COHORT = {"VERB": "verb", "ADJ": "adj", "NOUN": "noun"}
FN_POS = {"VERB": "v", "ADJ": "a", "NOUN": "n"}


def _unit(word, pos, frame):
    return FrameNetEntry(word=word, pos=FN_POS[pos], frame_name=frame, frame_id=0, core_fes=[], is_core_lu=True)


def _lens(*words, bases=None, framenet=None):
    """`words`: (lemma, USAS pos, tag, FrameNet frame of the word or None[, readings]). One reading unless given.
    `bases`: {word: base forms}; `framenet`: extra units by word (a base form's)."""
    readings, usas, units = [], {}, {w: list(us) for w, us in (framenet or {}).items()}
    for lemma, pos, tag, frame, *n in words:
        for i in range(n[0] if n else 1):
            readings.append(Reading(f"test:{lemma}:{pos}:{i}", lemma, UPOS_TO_COHORT[pos], ""))
        usas.setdefault(lemma, []).append(USASEntry(lemma, pos, [tag]))
        if frame:
            units.setdefault(lemma, []).append(_unit(lemma, pos, frame))
    table = bases or {}
    sources = Sources(usas=usas, framenet=units, bases=lambda word, pos: table.get(word, ()))
    return tuple(readings), project(tuple(readings), sources)


def _written(readings, lens, rule_id):
    """{(lemma, bank): mask} the rule restricts."""
    r = lens.restrictions
    return {
        (readings[row].lemma, BANKS[col]): int(mask)
        for row, col, mask, rule in zip(r.rows, r.cols, r.allowed, r.rules)
        if r.rule_ids[rule] == rule_id
    }


def _premises(lens, rule_id):
    r = lens.restrictions
    return {r.premise_ids[p] for p, rule in zip(r.premises, r.rules) if r.rule_ids[rule] == rule_id}


def test_m1_verbs_move_where_framenet_corroborates_the_word_or_its_base_or_does_not_cover_it():
    readings, lens = _lens(
        ("arrive", "VERB", "M1", "Arriving"),
        ("arrived", "VERB", "M1", None),  # an inflected form: FrameNet covers its base, in a motion frame
        ("scoot", "VERB", "M1", None),  # FrameNet has neither it nor a base: USAS alone
        ("rise", "VERB", "M1", "Change_position_on_a_scale"),  # covered, outside the motion frames
        ("rose", "VERB", "M1", None),  # its base is covered only outside the motion frames
        ("arrival", "NOUN", "M1", "Arriving"),
        ("halt", "VERB", "M1-", "Halt"),
        bases={"arrived": ("arrive",), "rose": ("rise",)},
    )
    written = _written(readings, lens, "USAS_VERB_MOVING")
    assert written == {("arrive", "MOVE"): POS, ("arrived", "MOVE"): POS, ("scoot", "MOVE"): POS}
    assert "usas:arrived:VERB:M1;framenet:arrive.v:Arriving" in _premises(lens, "USAS_VERB_MOVING")


def test_e_category_verbs_feel_whatever_the_sign_and_violence_outside_the_emotion_frames_does_not():
    readings, lens = _lens(
        ("adore", "VERB", "E2+", "Experiencer_focus"),
        ("detest", "VERB", "E2-", "Experiencer_focus"),
        ("care", "VERB", "E6-", "Desiring"),
        ("beat", "VERB", "E3-", "Cause_harm"),
        ("battering", "VERB", "E3-", None),
        ("cheerful", "ADJ", "E4.1+", "Emotion_directed"),
        bases={"battering": ("batter",)},
        framenet={"batter": [_unit("batter", "VERB", "Cause_harm")]},
    )
    written = _written(readings, lens, "USAS_VERB_FEELING")
    assert written == {("adore", "FEEL"): POS, ("detest", "FEEL"): POS, ("care", "FEEL"): POS}
    r = lens.restrictions
    assert not any(BANKS[c] == "GOOD" and readings[row].lemma == "care" for row, c in zip(r.rows, r.cols))


def test_happy_sad_verbs_take_the_experiencers_felt_pole_and_a_causative_or_unframed_verb_takes_none():
    readings, lens = _lens(
        ("mourn", "VERB", "E4.1-", "Experiencer_focus"),
        ("enjoy", "VERB", "E4.1+", "Emotions_of_mental_activity"),
        ("cheer", "VERB", "E4.1+", "Experiencer_obj"),
        ("glow", "VERB", "E4.1", "Experiencer_focus"),
        ("arse", "VERB", "E4.1+", None),
    )
    written = _written(readings, lens, "USAS_VERB_HAPPY_SAD_POLE")
    assert written == {
        ("mourn", "GOOD"): NEG,
        ("mourn", "FEEL"): POS,
        ("enjoy", "GOOD"): POS,
        ("enjoy", "FEEL"): POS,
    }
    feeling = _written(readings, lens, "USAS_VERB_FEELING")
    assert feeling[("cheer", "FEEL")] == feeling[("glow", "FEEL")] == feeling[("arse", "FEEL")] == POS


def test_l1_gives_alive_by_sign_on_verbs_only():
    readings, lens = _lens(
        ("live", "VERB", "L1+", "Dead_or_alive"),
        ("kill", "VERB", "L1-", "Killing"),
        ("buried", "VERB", "L1-", None),  # its base is covered only outside the life frames
        ("fatal", "ADJ", "L1-", "Killing"),
        ("dead", "ADJ", "L1-", "Dead_or_alive"),
        ("biological", "VERB", "L1", None),
        ("bereavement", "NOUN", "L1-", "Death"),
        bases={"buried": ("bury",)},
        framenet={"bury": [_unit("bury", "VERB", "Burying")]},
    )
    written = _written(readings, lens, "USAS_VERB_LIFE_POLE")
    assert written == {("live", "ALIVE"): POS, ("kill", "ALIVE"): NEG}


def test_q2_verbs_say_and_a_negative_tag_or_a_gesture_frame_does_not():
    readings, lens = _lens(
        ("chat", "VERB", "Q2.1", "Chatting"),
        ("announce", "VERB", "Q2.2", "Statement"),
        ("clam", "VERB", "Q2.1-", None),
        ("nod", "VERB", "Q2.2", "Gesture"),
        ("speech", "NOUN", "Q2.1", "Statement"),
    )
    written = _written(readings, lens, "USAS_VERB_SPEECH")
    assert written == {("chat", "SAY"): POS, ("announce", "SAY"): POS}


def test_x3_verbs_take_the_perception_rules_modes_and_need_an_experiencer_perception_frame():
    readings, lens = _lens(
        ("glimpse", "VERB", "X3.4", "Punctual_perception"),
        ("overhear", "VERB", "X3.2", "Perception_experience"),
        ("clank", "VERB", "X3.2", "Make_noise"),
        ("hum", "VERB", "X3.2", "Perception_body"),
        ("twang", "VERB", "X3.2", None),  # FrameNet lacks it, and the function must be located: nothing
        ("blind", "VERB", "X3.4-", "Perception_experience"),
        ("sniff", "VERB", "X3.5", "Perception_active"),  # smell has no prime
    )
    written = _written(readings, lens, "USAS_VERB_PERCEPTION_MODE")
    assert written == {("glimpse", "SEE"): POS, ("overhear", "HEAR"): POS}
    assert lens.dispositions["usas"]["refused"]["MODE_WITHOUT_PRIME"] == 1


def test_x3_3_verbs_touch_through_the_same_mode_table_and_a_contact_frame():
    readings, lens = _lens(
        ("stroke", "VERB", "X3.3", "Manipulation"),
        ("touch", "VERB", "X3.3", "Spatial_contact"),
        ("tap", "VERB", "X3.3", "Impact"),
        ("tickle", "VERB", "X3.3-", "Manipulation"),
    )
    assert _written(readings, lens, "USAS_VERB_TOUCH_MODE") == {("stroke", "TOUCH"): POS, ("touch", "TOUCH"): POS}
    assert not _written(readings, lens, "USAS_VERB_PERCEPTION_MODE")


def test_a_verb_of_several_readings_gets_an_obligation_not_a_copy_onto_each():
    readings, lens = _lens(("depart", "VERB", "M1", "Departing", 3))
    assert not _written(readings, lens, "USAS_VERB_MOVING")
    (o,) = [o for o in lens.obligations if o.rule_id == "USAS_VERB_MOVING"]
    assert (o.bank, o.allowed, o.rows.tolist()) == ("MOVE", POS, [0, 1, 2])


def test_the_contracts_are_founder_approved_with_witnesses_and_their_competence_is_published():
    book = json.loads(laws.LAWS.read_text())
    new = [r for r in book["source_rules"] if r.get("origin") == "FOUNDER_APPROVED_SOURCE_CONTRACT_2026_11_27"]
    assert {r["rule_id"] for r in new} == {
        "USAS_VERB_MOVING",
        "USAS_VERB_FEELING",
        "USAS_VERB_HAPPY_SAD_POLE",
        "USAS_VERB_LIFE_POLE",
        "USAS_VERB_SPEECH",
        "USAS_VERB_PERCEPTION_MODE",
        "USAS_VERB_TOUCH_MODE",
    }
    for r in new:
        assert r["review_state"] == "FOUNDER_APPROVED" and r["positive"] and r["must_not"] and r["pos"] == ["VERB"]
        assert "Rohan approved 2026-11-27" in r["warrant"] and "usas_guide.pdf#page=" in " ".join(r["research"])
    published = competence()
    assert published["USAS_VERB_PERCEPTION_MODE"]["writes"] == {"HEAR": "+1", "SEE": "+1"}
    assert published["USAS_VERB_TOUCH_MODE"]["writes"] == {"TOUCH": "+1"}
    assert published["USAS_VERB_LIFE_POLE"]["writes"] == {"ALIVE": "+1|-1"}
    assert published["USAS_VERB_MOVING"]["writes"] == {"MOVE": "+1"}
    perception = next(r for r in book["native_residual_rules"] if r["rule_id"] == "VN_USAS_PERCEPTION_MODE")
    assert perception["category_modes"]["X3.3"] == "TOUCHING" and perception["mode_coordinates"]["TOUCHING"] == "TOUCH"
