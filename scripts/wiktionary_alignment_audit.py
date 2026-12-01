#!/usr/bin/env python3
"""Audit the Wiktionary-to-WordNet alignments made by `wiktionary_binding._align` (design.md, W12).

Read-only: it changes no code and decides nothing. It runs the existing `load_senses`, `wordnet_taxonomy` and `bind`
over the pinned cohort, takes the alignments the binding makes (a Wiktionary reading bound to one WordNet reading, and
so to a synset), and reports for each whether an independent structured field of the Wiktionary sense corroborates it.
No gloss text is read to decide anything.

Fields checked, per aligned pair (a Wiktionary sense, a WordNet synset):

- synonym: a word of the sense's `synonyms` (other than its own lemma) is a lemma of the synset.
- hypernym_field: a word of the sense's `hypernyms` is a lemma of a direct hypernym of the synset
  (`hypernyms()` or `instance_hypernyms()`).
- link_direct_hypernym: a word of the sense's `links` is a lemma of such a direct hypernym. `_align` itself reads
  `links` (a link whose synsets meet the synset's ancestors), so this one is NOT independent of the alignment.
- topic: a topic label of the sense (`topics`, and the category names of a topical, place or lifeform kind) equals,
  after lower-casing and turning `-` and `_` into spaces, a lemma of the synset's `topic_domains()` or
  `region_domains()` or the part of its lexname after the dot.
- pos: the sense's part of speech maps to the synset's. `_align` only considers WordNet readings of the sense's own
  part of speech, so this one is true by construction.

Classes, exclusive and in this order: synonym, hypernym_or_link, topic, pos_only, none. `none` can be non-empty only
if a pair fails the part-of-speech test. The uncorroborated sample is drawn from `pos_only` (no synonym, hypernym,
link or topic field corroborates; only the by-construction part of speech does) and from `none`.

    .venv/bin/python scripts/wiktionary_alignment_audit.py --out docs/verification/2026-12-01-wiktionary-alignment-audit.json
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COHORT = ROOT / "data/lexicon_builder/rebuild/cohort.jsonl"
SAMPLE = 30
WN_UPOS = {"n": {"NOUN"}, "v": {"VERB"}, "a": {"ADJ"}, "s": {"ADJ"}, "r": {"ADV"}}


def words(items) -> set[str]:
    return {w.strip().lower().replace("_", " ") for w in items}


def label(text: str) -> str:
    return " ".join(text.lower().replace("-", " ").replace("_", " ").split())


def main(argv=None) -> dict:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--cohort", type=Path, default=COHORT)
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args(argv)
    sys.path.insert(0, str(ROOT))
    from nltk.corpus import wordnet as wn

    from GSE.curation.lexicon_builder import inventory
    from GSE.curation.lexicon_builder import wiktionary_binding as wb

    readings = inventory.load(args.cohort)
    senses = {s.row: s for s in wb.load_senses(readings)}
    binding = wb.bind(readings, list(senses.values()), wb.wordnet_taxonomy())

    flags: Counter = Counter()
    classes: Counter = Counter()
    hypernym_split: Counter = Counter()
    rows = []
    for wik_row, wn_row in sorted(binding.aligned.items()):
        sense, name = senses[wik_row], wb._key(readings[wn_row])
        syn = wn.synset(name)
        own = words(syn.lemma_names())
        parents = syn.hypernyms() + syn.instance_hypernyms()
        parent_lemmas = words(n for p in parents for n in p.lemma_names())
        topics = words(n for d in syn.topic_domains() + syn.region_domains() for n in d.lemma_names())
        topics |= {syn.lexname().split(".", 1)[-1]}
        found = {
            "synonym": bool((words(sense.synonyms) - {sense.lemma.lower()}) & own),
            "hypernym_field": bool(words(sense.hypernyms) & parent_lemmas),
            "link_direct_hypernym": bool(words(sense.links) & parent_lemmas),
            "topic": bool({label(t) for t in sense.topics} & {label(t) for t in topics}),
            "pos": bool(wb._upos(readings[wik_row].pos) & WN_UPOS[syn.pos()]),
        }
        flags.update(k for k, v in found.items() if v)
        hyper = found["hypernym_field"] or found["link_direct_hypernym"]
        cls = (
            "synonym" if found["synonym"] else "hypernym_or_link" if hyper else "topic" if found["topic"]
            else "pos_only" if found["pos"] else "none"
        )  # fmt: skip
        classes[cls] += 1
        if cls == "hypernym_or_link":
            hypernym_split["hypernym_field" if found["hypernym_field"] else "link_direct_hypernym_only"] += 1
        if cls in {"pos_only", "none"}:
            rows.append((readings[wik_row].reading_id, sense.lemma, name))
    rows.sort(key=lambda r: (hashlib.sha256("|".join(r).encode()).hexdigest(), r))
    result = {
        "format": "GSE.wiktionary-alignment-audit/1",
        "cohort": {"readings": len(readings), "sha256": inventory.digest(readings)},
        "aligned_pairs": len(binding.aligned),
        "fields_present_non_exclusive": dict(sorted(flags.items())),
        "classes_exclusive": {
            k: classes.get(k, 0) for k in ("synonym", "hypernym_or_link", "topic", "pos_only", "none")
        },
        "hypernym_or_link_split": dict(sorted(hypernym_split.items())),
        "uncorroborated_pairs": len(rows),
        "sample_rule": f"the first {SAMPLE} uncorroborated pairs ordered by sha256 of 'wiktionary_id|word|synset'",
        "sample": [{"wiktionary_id": i, "word": w, "wordnet_synset": s} for i, w, s in rows[:SAMPLE]],
    }
    text = json.dumps(result, indent=1, ensure_ascii=False, sort_keys=True)
    if args.out:
        args.out.write_text(text + "\n", encoding="utf-8")
    else:
        print(text)
    return result


if __name__ == "__main__":
    main()
