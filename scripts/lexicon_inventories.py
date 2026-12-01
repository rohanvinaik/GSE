#!/usr/bin/env python3
"""Measure the three inventories of `openspec/changes/build-lexicon-from-core-thesis/inventories.md`.

Read-only. One streaming pass over the Wiktionary dump (`data/external/wiktionary/kaikki-english.jsonl`), WordNet 3.0
through nltk, the rebuild cohort (`data/lexicon_builder/rebuild/cohort.jsonl`), and a search of the USAS lexicon, the
VerbNet classes and the FrameNet files for affix statements. Nothing is decided here: the output is counts, and the
counting rules are the ones stated in `inventories.md` under "Sources and counting rules". The general-vocabulary
section (§a) also reads the SUBTLEX counts through `measure.subtlex_counts`.

    .venv/bin/python scripts/lexicon_inventories.py --out /tmp/lexicon_inventories.json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DUMP = ROOT / "data/external/wiktionary/kaikki-english.jsonl"
COHORT = ROOT / "data/lexicon_builder/rebuild/cohort.jsonl"
USAS = ROOT / "data/external/usas/semantic_lexicon_en.tsv"
CONCRETENESS = ROOT / "data/external/concreteness.csv"
NLTK = Path.home() / "nltk_data/corpora"

INFLECTION_TAGS = {
    "plural", "singular", "present", "past", "participle", "gerund", "third-person", "second-person",
    "first-person", "indicative", "subjunctive", "infinitive", "comparative", "superlative", "genitive", "possessive",
}  # fmt: skip
CONTENT = {"noun", "verb", "adj", "adv"}
AFFIX_TEMPLATES = {"suffix", "suf", "prefix", "pre", "af", "affix", "surf", "confix", "con"}
SUFFIX_T, PREFIX_T, AFFIX_T = {"suffix", "suf"}, {"prefix", "pre"}, {"af", "affix", "surf"}
WN_POS = {"a": "adj", "s": "adj", "n": "noun", "v": "verb", "r": "adv"}
LABELS = ("archaic", "obsolete", "rare", "dialectal")  # the usage tags §a counts, as S1 spells them in a sense's `tags`


def ranked(counter: Counter, n: int) -> list:
    """The `n` highest counts, ties broken by key so the output does not depend on set order."""
    return sorted(counter.items(), key=lambda kv: (-kv[1], str(kv[0])))[:n]


def affix_of(name: str, args: dict) -> tuple[str | None, str | None]:
    """The affix and base a `suffix`, `prefix` or `affix` template names; confix templates are not read."""
    if name in SUFFIX_T:
        return ("-" + args["3"] if args.get("3") else None), args.get("2")
    if name in PREFIX_T:
        return (args["2"] + "-" if args.get("2") else None), args.get("3")
    if name in AFFIX_T:
        hyphenated = [
            v
            for k, v in args.items()
            if k.isdigit() and int(k) >= 2 and isinstance(v, str) and (v.startswith("-") or v.endswith("-"))
        ]
        if len(hyphenated) != 1:
            return None, None
        rest = [v for k, v in sorted(args.items()) if k.isdigit() and int(k) >= 2 and v != hyphenated[0]]
        return hyphenated[0], " ".join(v for v in rest if isinstance(v, str)) or None
    return None, None


def wiktionary(path: Path) -> dict:
    plain, form_only, all_keys = set(), set(), set()
    pos_by_word: dict[str, set] = defaultdict(set)
    form_tags, atomic, no_infl, alt_tags = Counter(), Counter(), Counter(), Counter()
    form_class, infl_by_pos, head_forms = Counter(), Counter(), Counter()
    form_map: dict[tuple, set] = defaultdict(set)
    form_targets: set = set()
    templates = Counter()
    carries_affix: set = set()
    affix_keys: dict[str, set] = defaultdict(set)
    affix_rows: dict[str, list] = defaultdict(list)
    cats = Counter()
    sense_stats: dict[tuple, list] = defaultdict(lambda: [0, 0, *([0] * len(LABELS)), 0, 0])
    records = senses = no_base = read_templates = 0
    with path.open(encoding="utf-8") as src:
        for line in src:
            r = json.loads(line)
            records += 1
            key = (r["word"], r.get("pos"))
            all_keys.add(key)
            pos_by_word[r["word"]].add(key[1])
            has_plain = has_form = False
            for s in r.get("senses", []):
                senses += 1
                tags = tuple(sorted(set(s.get("tags", [])) - {"form-of", "alt-of"}))
                if s.get("form_of"):
                    has_form = True
                    form_tags[tags] += 1
                    for t in tags:
                        atomic[t] += 1
                    if set(tags) & INFLECTION_TAGS:
                        form_class["form_of_with_inflection_tag"] += 1
                        infl_by_pos[key[1]] += 1
                    else:
                        form_class["form_of_without_inflection_tag"] += 1
                        no_infl[tags] += 1
                    for x in s["form_of"]:
                        form_map[key].add(x.get("word"))
                        form_targets.add((x.get("word"), key[1]))
                elif s.get("alt_of"):
                    has_form = True
                    form_class["alt_of"] += 1
                    for t in tags:
                        alt_tags[t] += 1
                else:
                    has_plain = True
                    stat = sense_stats[key]
                    stat[0] += 1
                    stat[1] += bool(s.get("topics"))
                    raw = s.get("tags", [])
                    for i, label in enumerate(LABELS):
                        stat[2 + i] += label in raw
                    stat[2 + len(LABELS)] += any(label in raw for label in LABELS)
                    stat[-1] += "archaic" in raw or "obsolete" in raw
            if has_plain:
                plain.add(key)
            elif has_form:
                form_only.add(key)
            for f in r.get("forms") or []:
                head_forms[tuple(f.get("tags", []))] += 1
            for t in r.get("etymology_templates") or []:
                name = t.get("name")
                templates[name] += 1
                if name in AFFIX_TEMPLATES:
                    carries_affix.add(key)
                affix, base = affix_of(name, t.get("args", {}))
                if affix:
                    read_templates += 1
                    no_base += not base
                    if key not in affix_keys[affix]:
                        affix_keys[affix].add(key)
                        affix_rows[affix].append((key, base))
            names = {c.get("name") for c in r.get("categories") or []}
            for s in r.get("senses", []):
                names |= {c.get("name") for c in s.get("categories") or []}
            for n in names:
                if n and ("suffixed with" in n or "prefixed with" in n):
                    cats[n] += 1
    affixes = {}
    for a, keys in affix_keys.items():
        result, base_pos = Counter(k[1] for k in keys), Counter()
        for _, base in affix_rows[a]:
            for p in pos_by_word.get(base, ()):
                base_pos[p] += 1
        affixes[a] = {"keys": len(keys), "result_pos": ranked(result, 3), "base_pos": ranked(base_pos, 3)}
    top = sorted(affixes.items(), key=lambda kv: -kv[1]["keys"])
    return {
        "records": records,
        "senses": senses,
        "keys": len(all_keys),
        "words": len(pos_by_word),
        "plain_keys": len(plain),
        "plain_words": len({w for w, _ in plain}),
        "plain_by_pos": ranked(Counter(p for _, p in plain), 40),
        "form_only_content_keys": len({k for k in form_only - plain if k[1] in CONTENT}),
        "form_class": dict(form_class),
        "form_of_inflection_by_pos": dict(infl_by_pos),
        "form_tag_sets_distinct": len(form_tags),
        "form_tag_sets": [(list(k), v) for k, v in form_tags.most_common(20)],
        "form_atomic_tags": atomic.most_common(40),
        "form_without_inflection_tag_sets": [(list(k), v) for k, v in no_infl.most_common(15)],
        "alt_of_tags": alt_tags.most_common(30),
        "head_forms_tag_sets": [(list(k), v) for k, v in head_forms.most_common(12)],
        "form_targets": len(form_targets),
        "form_targets_with_entry": len({t for t in form_targets if t in all_keys}),
        "template_counts": templates.most_common(12),
        "keys_carrying_an_affix_template": len(carries_affix),
        "affix_templates_read": read_templates,
        "affix_templates_without_base": no_base,
        "affix_keys_read": len({k for ks in affix_keys.values() for k in ks}),
        "affixes_distinct": len(affixes),
        "suffix_top": [(a, d) for a, d in top if a.startswith("-")][:32],
        "prefix_top": [(a, d) for a, d in top if a.endswith("-")][:22],
        "categories": {c: cats[c] for c in sorted(cats) if re.search(r"-(er|or|ly|y|eth|est|ing|ed)\b", c)},
        "prefix_categories_top": [(c, n) for c, n in ranked(cats, len(cats)) if "prefixed with" in c][:22],
        "_plain": plain,
        "_form_only": form_only,
        "_form_map": form_map,
        "_carries": carries_affix,
        "_sense_stats": sense_stats,
    }


def wordnet() -> dict:
    from nltk.corpus import wordnet as wn
    from nltk.corpus.reader.wordnet import WordNetCorpusReader

    names, pairs_pos, lowered = defaultdict(set), set(), set()
    domains: dict[tuple, list] = defaultdict(lambda: [0, 0, 0, 0, 0])
    lexnames: dict[tuple, set] = defaultdict(set)
    for syn in wn.all_synsets():
        topic, usage, region = bool(syn.topic_domains()), bool(syn.usage_domains()), bool(syn.region_domains())
        for lem in syn.lemmas():
            names[syn.pos()].add(lem.name())
            pairs_pos.add((lem.name(), WN_POS[syn.pos()]))
            if lem.name().islower() and "_" not in lem.name() and "-" not in lem.name():
                pair = (lem.name(), WN_POS[syn.pos()])
                lowered.add(pair)
                stat = domains[pair]
                stat[0] += 1
                stat[1] += topic
                stat[2] += usage
                stat[3] += region
                stat[4] += topic or usage or region
                lexnames[pair].add(syn.lexname())
    every = set().union(*names.values())
    wn.ensure_loaded()
    exceptions = {p: len(m) for p, m in wn._exception_map.items() if p != "s"}
    related = set()
    for syn in wn.all_synsets():
        for lem in syn.lemmas():
            for other in lem.derivationally_related_forms():
                related.add(tuple(sorted([(lem.name(), syn.pos()), (other.name(), other.synset().pos())])))
    suffix: dict[str, Counter] = defaultdict(Counter)
    simple = 0
    for a, b in related:
        short, long_ = (a, b) if len(a[0]) <= len(b[0]) else (b, a)
        s, longer = short[0].lower(), long_[0].lower()
        if longer.startswith(s) and longer != s:
            simple += 1
            suffix["-" + longer[len(s) :]][f"{short[1]}>{long_[1]}"] += 1
    joined = Counter("+".join(sorted({a[1].replace("s", "a"), b[1].replace("s", "a")})) for a, b in related)
    return {
        "version": wn.get_version(),
        "lemma_names": len(every),
        "lemma_pos_pairs": len(pairs_pos),
        "multiword_or_hyphen": len([n for n in every if "_" in n or "-" in n]),
        "capitalised": len([n for n in every if n[0].isupper()]),
        "lowercase_single_pairs": len(lowered),
        "lowercase_single_by_pos": dict(Counter(p for _, p in lowered)),
        "morphy_rules": {k: v for k, v in WordNetCorpusReader.MORPHOLOGICAL_SUBSTITUTIONS.items() if k != "s"},
        "exception_forms": exceptions,
        "derivation_pairs": len(related),
        "derivation_pairs_simple_by_spelling": simple,
        "derivation_pairs_by_pos": dict(joined),
        "derivation_suffixes": sorted(
            ((k, sum(v.values()), dict(v)) for k, v in suffix.items()), key=lambda x: (-x[1], x[0])
        )[:60],
        "_lowercase_single": lowered,
        "_domains": domains,
        "_lexnames": lexnames,
        "_pairs": {(n.lower(), p) for n, p in pairs_pos},
    }


def morphy_coverage(form_map: dict) -> dict:
    from nltk.corpus import wordnet as wn

    wn.ensure_loaded()
    out = {}
    for p, table in wn._exception_map.items():
        if p == "s":
            continue
        same = other = none = 0
        for form, lemmas in table.items():
            targets = form_map.get((form, WN_POS[p]))
            if targets is None:
                none += 1
            elif set(lemmas) & targets:
                same += 1
            else:
                other += 1
        out[p] = {"forms": len(table), "same_lemma": same, "other_lemma": other, "none": none}
    return out


def cohort(plain: set, form_only: set, wn_pairs: set) -> dict:
    keys, names = set(), set()
    for line in COHORT.open(encoding="utf-8"):
        _, lemma, pos, _ = json.loads(line)
        keys.add((lemma, pos))
        if pos == "name":
            names.add((lemma, pos))
    content = {k for k in keys if k[1] in CONTENT}
    return {
        "readings": sum(1 for _ in COHORT.open(encoding="utf-8")),
        "lemmas": len({k[0] for k in keys}),
        "keys": len(keys),
        "content_keys": len(content),
        "name_keys": len(names),
        "content_in_plain": len(content & plain),
        "content_form_only": len({k for k in content if k in form_only and k not in plain}),
        "content_in_neither": len({k for k in content if k not in plain and k not in form_only}),
        "content_in_wordnet": len({k for k in content if (k[0].lower(), k[1]) in wn_pairs}),
    }


def attested(words, counts: dict[str, int]) -> int:
    """How many of `words` have a SUBTLEX count above zero; the spelling is `measure.spelling`'s."""
    return sum(1 for w in words if counts.get(" ".join(w.lower().replace("_", " ").split()), 0) > 0)


def jargon_wiktionary(plain_single: set, stats: dict, counts: dict) -> dict:
    """§a, Wiktionary: the keys of `plain_single` whose every plain sense carries a topic label, or one of LABELS."""
    topic, any_label, per_label = set(), set(), {label: set() for label in LABELS}
    for key in plain_single:
        stat = stats[key]
        if stat[1] == stat[0]:
            topic.add(key)
        if stat[2 + len(LABELS)] == stat[0]:
            any_label.add(key)
        for i, label in enumerate(LABELS):
            if stat[2 + i] == stat[0]:
                per_label[label].add(key)
    flagged = topic | any_label
    rest = plain_single - flagged

    def row(keys: set) -> dict:
        return {"keys": len(keys), "subtlex_attested": attested(sorted({k[0] for k in keys}), counts),
                "words": len({k[0] for k in keys})}  # fmt: skip

    return {
        "base_set": row(plain_single),
        "every_sense_has_topic": row(topic),
        "every_sense_has_a_usage_label": row(any_label),
        "every_sense_has_label": {label: row(keys) for label, keys in per_label.items()},
        "both_groups": row(topic & any_label),
        "either_group": row(flagged),
        "remaining": row(rest),
        "remaining_by_pos": dict(sorted(Counter(k[1] for k in rest).items())),
    }


def jargon_wordnet(lowered: set, domains: dict, lexnames: dict, counts: dict) -> dict:
    """§a, WordNet: the pairs of `lowered` whose every sense (synset) has a topic, usage or region domain."""
    kinds = {"topic": 1, "usage": 2, "region": 3, "any_domain": 4}
    groups = {name: {p for p in lowered if domains[p][i] == domains[p][0]} for name, i in kinds.items()}
    rest = lowered - groups["any_domain"]

    def row(pairs: set) -> dict:
        return {"pairs": len(pairs), "subtlex_attested": attested(sorted({p[0] for p in pairs}), counts),
                "words": len({p[0] for p in pairs})}  # fmt: skip

    by_lexname = {}
    for name in sorted({n for p in lowered for n in lexnames[p]}):
        only = {p for p in lowered if lexnames[p] == {name}}
        by_lexname[name] = {
            "all_senses_in_this_lexname": row(only),
            "of_which_every_sense_has_a_domain": row(only & groups["any_domain"]),
        }
    return {
        "base_set": row(lowered),
        **{f"every_sense_has_{name}_domain": row(g) for name, g in groups.items() if name != "any_domain"},
        "every_sense_has_any_domain": row(groups["any_domain"]),
        "remaining": row(rest),
        "remaining_by_pos": dict(sorted(Counter(p[1] for p in rest).items())),
        "pairs_with_senses_in_several_lexnames": len([p for p in lowered if len(lexnames[p]) > 1]),
        "by_lexname": by_lexname,
    }


def candidate_enumeration(
    plain_single: set, lowered: set, form_only: set, plain: set, stats: dict, counts: dict
) -> dict:
    """§a, one candidate enumeration, decided by nobody: the union of the two sources' lowercase single-word content
    keys, minus (in this order) the keys Wiktionary has only as form-of or alt-of, the keys whose every plain sense is
    archaic or obsolete, and the words of the jargon system's own lists. Multiword, hyphenated and capitalised entries
    and proper names (`name`) are already outside both base sets."""
    import hashlib

    union = plain_single | lowered
    steps = [("union", len(union))]
    inflected = {k for k in union if k in form_only and k not in plain}
    rest = union - inflected
    steps.append(("minus form-of or alt-of only (Wiktionary)", len(inflected)))
    dead = {k for k in rest if k in stats and stats[k][0] and stats[k][-1] == stats[k][0]}
    rest -= dead
    steps.append(("minus every plain sense archaic or obsolete (Wiktionary)", len(dead)))
    allow_path = ROOT / "GSE/nlp/data/project_allowlist.txt"
    allowlist = {
        w.strip().lower()
        for w in allow_path.read_text(encoding="utf-8").splitlines()
        if w.strip() and not w.startswith("#")
    }
    sys.path.insert(0, str(ROOT))
    from GSE.curation import personal_dictionary

    try:
        personal = {x.casefold() for e in personal_dictionary.entries() for x in (e.surface, *e.aliases)}
        personal_state = personal_dictionary.identity()["state"]
    except Exception as exc:  # a malformed store is reported, not hidden
        personal, personal_state = set(), f"unreadable: {exc}"
    jargon = {k for k in rest if k[0] in allowlist or k[0].casefold() in personal}
    rest -= jargon
    steps.append(("minus the jargon system's lists (allowlist, personal dictionary)", len(jargon)))
    validity = {w.strip() for w in (ROOT / "data/wordlist_wiktionary.txt").read_text(encoding="utf-8").splitlines()}
    in_validity = len({k for k in union if k[0] in validity})
    ordered = sorted(rest, key=lambda k: (hashlib.sha256("|".join(k).encode()).hexdigest(), k))
    return {
        "steps": steps,
        "remainder": len(rest),
        "remainder_by_pos": dict(sorted(Counter(k[1] for k in rest).items())),
        "remainder_words": len({k[0] for k in rest}),
        "remainder_subtlex_attested": attested(sorted({k[0] for k in rest}), counts),
        "sample_rule": "the first 20 remainder keys ordered by sha256 of 'word|pos'",
        "sample": [list(k) for k in ordered[:20]],
        "jargon_system": {
            "allowlist_entries": len(allowlist),
            "allowlist_words_in_the_union": len({k for k in union if k[0] in allowlist}),
            "personal_dictionary_state": personal_state,
            "personal_dictionary_surfaces": len(personal),
            "validity_list_words": len(validity),
            "union_keys_whose_word_is_in_the_validity_list": in_validity,
        },
    }


def ogden_lists() -> list[str]:
    """Files under `data/` or the nltk corpora whose name says Ogden or Basic English; the repository holds none."""
    found = []
    for base in (ROOT / "data", NLTK):
        for path in sorted(base.rglob("*")):
            name = path.name.lower()
            if "ogden" in name or "basic_english" in name or "basic-english" in name or "basicenglish" in name:
                found.append(str(path))
    return found


def other_sources() -> dict:
    hyphenated = []
    for line in USAS.open(encoding="utf-8"):
        lemma, _, tags = line.rstrip("\n").split("\t")[:3]
        if lemma.startswith("-") or lemma.endswith("-"):
            hyphenated.append((lemma, tags))
    verbnet = Counter()
    for f in (NLTK / "verbnet").glob("*.xml"):
        text = f.read_text(encoding="utf-8", errors="replace")
        verbnet["files"] += 1
        verbnet["mention_suffix_affix_nominalization"] += bool(re.search(r"suffix|affix|nominaliz", text, re.I))
    framenet = Counter()
    for sub in ("frame", "lu"):
        for f in (NLTK / "framenet_v17" / sub).glob("*.xml"):
            text = f.read_text(encoding="utf-8", errors="replace")
            framenet[f"{sub}_files"] += 1
            framenet[f"{sub}_mention_suffix_affix"] += bool(re.search(r"\b(suffix|affix)", text, re.I))
    lexemes = re.findall(
        r"<Lexeme ID=.*?</Lexeme>",
        (NLTK / "framenet_v17/miscXML/lexeme_to_wordformR1.7.xml").read_text(encoding="utf-8"),
        re.S,
    )
    return {
        "usas_entries_with_hyphen_edge": hyphenated,
        "usas_lines": sum(1 for _ in USAS.open(encoding="utf-8")),
        "verbnet": dict(verbnet),
        "framenet": dict(framenet),
        "framenet_lexemes": len(lexemes),
        "framenet_lexemes_with_several_wordforms": len([x for x in lexemes if x.count("<WordForm") > 1]),
    }  # fmt: skip


def main(argv=None) -> dict:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args(argv)
    wik, net = wiktionary(DUMP), wordnet()
    plain, form_only = wik.pop("_plain"), wik.pop("_form_only")
    form_map, carries = wik.pop("_form_map"), wik.pop("_carries")
    lowered, pairs = net.pop("_lowercase_single"), net.pop("_pairs")
    domains, lexnames, stats = net.pop("_domains"), net.pop("_lexnames"), wik.pop("_sense_stats")
    plain_single = {k for k in plain if k[1] in CONTENT and k[0].islower() and " " not in k[0] and "-" not in k[0]}
    sys.path.insert(0, str(ROOT))
    from GSE.curation.lexicon_builder.measure import subtlex_counts

    counts = subtlex_counts(CONCRETENESS)
    result = {
        "wiktionary": wik,
        "wordnet": net,
        "overlap": {
            "plain_lowercase_single_content": len(plain_single),
            "wordnet_lowercase_single": len(lowered),
            "both": len(plain_single & lowered),
            "wordnet_only": len(lowered - plain_single),
            "wiktionary_only": len(plain_single - lowered),
            "union": len(plain_single | lowered),
            "plain_lowercase_single_content_with_affix_template": len(plain_single & carries),
        },
        "morphy_exception_coverage": morphy_coverage(form_map),
        "cohort": cohort(plain, form_only, pairs),
        "other_sources": other_sources(),
        "general_vocabulary": {
            "subtlex_spellings_in_the_repository": len(counts),
            "ogden_basic_english_lists_in_the_repository": ogden_lists(),
            "wiktionary": jargon_wiktionary(plain_single, stats, counts),
            "wordnet": jargon_wordnet(lowered, domains, lexnames, counts),
            "candidate_enumeration": candidate_enumeration(plain_single, lowered, form_only, plain, stats, counts),
        },
    }
    text = json.dumps(result, indent=1, ensure_ascii=False, default=list, sort_keys=True)
    if args.out:
        args.out.write_text(text + "\n", encoding="utf-8")
    else:
        print(text)
    return result


if __name__ == "__main__":
    main()
