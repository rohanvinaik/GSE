# Inventories for his ruling

Three lists the build needs and the thesis does not fix: where base words are enumerated from (§a), the inflectional
modifier set (§b) and the derivational affixes with the cells each writes (§c). Each is drafted here from the data
in the repository as a sourced table. A row is decided only where he has ruled it: the inflection tags and the
treatment of archaic forms and of WordNet links (F251.2), and -er as a modifier that writes SOMEONE as the head, which
is provisional (F245.1, F251.3). Every other row is for his ruling, and §c is ruled in batches, each drafted with its
sources in a later unit. A task that depends on a table waits for his ruling on it (design.md, W1).

Every count below is a count of records, spellings or word-and-part-of-speech keys that a source lists. It is not a
count of base words: the number of base words is a result of the collapse (F167, thesis 5.6).

## Sources and counting rules

| Id | Source | Where | Identity |
|---|---|---|---|
| S1 | Wiktionary, kaikki.org English dump | `data/external/wiktionary/kaikki-english.jsonl` | sha256 `8f6814f7909bdf64106e7fe746a004526930bf698d7230ad212da545975c76a9` (recorded in `data/wordlist_wiktionary.receipt.json`); 1,481,704 records, every `lang_code` `en`; 1,772,999 senses |
| S2 | WordNet 3.0 through nltk 3.10.4 | `~/nltk_data/corpora/wordnet.zip`, read with `nltk.corpus.wordnet` (`get_version()` is `3.0`) | not in the repository; `wordnet31.zip` and `wordnet2021.zip` are also present and were not used |
| S3 | The rebuild cohort | `data/lexicon_builder/rebuild/cohort.jsonl` | sha256 `67f91348627decc531d4fc6e668b70950e6b6333482df0f8c37a0a446ebf9424` (`docs/verification/2026-11-26-rebuild-cohort.json`); 401,596 readings |
| S4 | The membership word list | `data/wordlist_wiktionary.txt` | sha256 `4691d818f48921888934cbfb13cc94553056d0621f79f99c35283f3b8e9c0be9`; 944,452 words |

Counting rules.

- A key is (word, part of speech) as S1 gives it. S1's `pos` values are Wiktionary's (`noun`, `verb`, `adj`, `adv`,
  `name`, `phrase`, `prefix`, `suffix` and others). "Content" means noun, verb, adj, adv.
- A sense is a form-of sense when it has `form_of`, and an alt-of sense when it has `alt_of` (S1's structured fields,
  the ones `wiktionary_binding.STRUCTURED_FIELDS` reads). A key is form-only when none of its senses is a plain
  sense; a key can have records in both classes.
- "Lowercase single-word" means the spelling is all lowercase and has no space or hyphen.
- A WordNet lemma is a `Lemma.name()` of a synset; adjectives and adjective satellites (`a`, `s`) are merged.
- A WordNet derivation pair is two lemmas joined by `Lemma.derivationally_related_forms()`, counted once.
- A key "carries an affix template" (§a) when it has an `etymology_templates` entry named `suffix`, `suf`, `prefix`,
  `pre`, `af`, `affix`, `surf`, `confix` or `con`.
- The affix counts of §c are distinct (word, part of speech) keys whose template names that affix. For `suffix`,
  `suf`, `prefix` and `pre` the affix is the template's own argument; for `af`, `affix` and `surf` it is the one
  argument that begins or ends with a hyphen, and a template with several such arguments is not counted. `confix`
  and `con` templates are not read for an affix.
- `scripts/lexicon_inventories.py` reproduces every count here (`.venv/bin/python scripts/lexicon_inventories.py --out <file>`, about two minutes). It is read-only and its output does not depend on run order.

## §a Where base words are enumerated from

What is enumerated is the set of records the collapse (design R9) starts from. F247.1: "we encode each distinct word,
just the *base*, not every conjugated form of it". F251.1 defines the term: ""Base words" are non-conjugated unique
words ... Think half Ogden's Basic, half Newspeak, but preserving the proper scope of non-jargon diction, a proper
vocabulary." Jargon, "specific words, nouns/etc, that are better fit to Sparse-Wiki than definition as a
representation in the semantic banks", is outside the lexicon. His assumption, "Wordnet is filled with either Jargon",
is measured below under "Jargon and archaic labelling in each source".

### Measured

| Option | What it lists | Measured count | What it implies |
|---|---|---|---|
| A. WordNet 3.0 lemmas (S2) | the lemmas of its synsets, with WordNet's own sense division | 156,584 (lemma, part of speech) pairs over 148,730 lemma names; of the names, 69,466 contain `_` or `-` and 34,477 begin with a capital; lowercase single-word pairs 70,883 (noun 41,547, verb 8,408, adj 17,290, adv 3,638) | no inflected forms except as listed lemmas; includes proper names and multiword entries; F219 treats WordNet as a jump-start and not gold; derived forms such as `runner` are lemmas of their own |
| B. Wiktionary entries with a plain sense (S1) | every (word, part of speech) key with at least one sense that is not form-of or alt-of | 790,380 keys over 746,579 words (noun 405,914, adj 155,044, name 139,813, verb 49,296, adv 24,432, phrase 3,275, intj 3,201, prefix 1,728, suffix 1,142, others fewer); lowercase single-word content keys 449,696 (noun 261,104, adj 133,806, verb 32,754, adv 22,032) | inflected forms are left out by their own form-of statement (611,352 content keys are form-only); `alt_of` variants are left out only when every sense is alt-of; includes `name` (proper names, F168.4) and affix entries; of the 449,696, 216,108 carry an affix etymology template, so how many are base words depends on §c; no frequency basis (any cut-off would be a threshold) |
| C. A and B together on content words | lowercase single-word content keys in both | 63,909 (noun 37,471, adj 15,220, verb 7,727, adv 3,491) | the smallest list; leaves out 6,974 WordNet lowercase single-word pairs that B lacks and 385,787 Wiktionary keys that A lacks |
| D. The current cohort (S3) | the old artifact's lexemes | 91,980 content (lemma, part of speech) keys over 67,174 lemmas (all parts of speech: 100,785 keys, 401,596 readings); 7,389 keys are `name` (23,876 readings); of the 91,980: 73,772 are plain Wiktionary keys, 15,390 are form-only Wiktionary keys, 2,818 are in neither, 68,952 are WordNet pairs | it takes the spelling selection of the old lexicon (F239 repudiates its unit) and lists 15,390 inflected forms as entries |
| E. A or B | the union on lowercase single-word content keys | 456,670 (449,696 plus 6,974) | the largest list that uses both sources |
| F. The membership list (S4) | spellings valid as English words | 944,452 words, `semantic_assignments: 0` | not an enumeration of base words; it records spelling only; listed because it is present |

Counts of A and B by key are not additive: S1 has records in both the plain and the form-only class for some keys, and
S2 and S1 name some parts of speech differently.

### Jargon and archaic labelling in each source

His assumption (F251.1): "My assumption (check) is that Wordnet is filled with either Jargon". What each source states,
for its lowercase single-word content keys, is counted here. The criterion for jargon is his (F168.4, F251.1, F255): jargon is what the jargon system handles (the validity
lists of `GSE/nlp/spellcheck.py`, `GSE/curation/personal_dictionary.py`, and the admit-by-exclusion path in
`GSE/symbolic/narrative.py`), and belongs to sparse-wiki. The sources' own labels counted here are not that system's
lists, so nothing is classified as jargon: a source's own labels are counted, and the counts are not a ruling.

Counting rules for this subsection.

- The base set of each source is the one of §a's table: Wiktionary, the 449,696 lowercase single-word content keys with a
  plain sense (option B); WordNet, the 70,883 lowercase single-word (lemma, part of speech) pairs (option A). A
  Wiktionary key is a plain-sense key as above, and its senses are counted over all its S1 records. A WordNet pair is
  a (lemma name, part of speech) with adjectives and satellites merged; its senses are the synsets that list the lemma
  in that part of speech.
- Wiktionary, "every sense has a topic": every plain sense of the key (a sense that is neither form-of nor alt-of)
  has a non-empty `topics` field. "Every sense has a usage label": every plain sense has at least one of the tags
  archaic, obsolete, rare, dialectal in its `tags` field. A key can be in both groups. `raw_tags` is not read. `topics` is S1's own field and holds subject areas and also
  places (the first sense of `free` carries country, location and region).
- WordNet, "every sense has a domain": every synset of the pair has a non-empty `topic_domains()`, `usage_domains()`
  or `region_domains()` (the any-domain row), and each kind is also counted alone. A domain is a pointer of the
  synset; no lemma-level pointer is read.
- The WordNet lexname table lists, for each lexname, the pairs all of whose synsets are in that lexname; a pair
  with senses in several lexnames (12,301 of the 70,883) is in no row. Every lexname is listed.
- "SUBTLEX attested" is the number of distinct spellings in the group with a SUBTLEX count above zero, read by
  `measure.subtlex_counts` from the SUBTLEX column of `data/external/concreteness.csv`. That file lists 39,954
  spellings and is the only SUBTLEX data in the repository, so a spelling absent from it is unattested here, not
  shown to be absent from SUBTLEX.
- "Remaining general vocabulary" is the base set minus the keys in any flagged group of that source (Wiktionary: the
  topic group or the usage-label group; WordNet: the any-domain group). It is arithmetic, not a judgment that what
  remains is general vocabulary.
- Ogden's Basic English 850: no Ogden or Basic English word list is in the repository (the script searches the file names
  under `data/` and `~/nltk_data/corpora` and finds none; a text search of the repository's md, txt, json and py files
  for "ogden" and "basic english" found only mentions of the name), and none was fetched. Coverage of the 850 by each source is therefore not measured.

Wiktionary (option B).

| Group | Keys | Words | SUBTLEX attested (words) |
|---|---|---|---|
| Base set | 449,696 | 420,528 | 27,628 |
| Every plain sense has a topic | 100,777 | 98,835 | 1,637 |
| Every plain sense has a usage label (archaic, obsolete, rare or dialectal) | 29,847 | 28,813 | 963 |
|   of these, every sense is archaic | 6,928 | 6,734 | 211 |
|   of these, every sense is obsolete | 12,114 | 11,720 | 490 |
|   of these, every sense is rare | 10,414 | 10,256 | 213 |
|   of these, every sense is dialectal | 1,879 | 1,719 | 80 |
| In both groups | 3,635 | 3,566 | 24 |
| In either group | 126,989 | 123,936 | 2,549 |
| Remaining | 322,707 | 301,801 | 26,696 |

The Wiktionary remainder by part of speech: noun 172,878, adj 104,444, verb 25,495, adv 19,890.

WordNet (option A).

| Group | Pairs | Words | SUBTLEX attested (words) |
|---|---|---|---|
| Base set | 70,883 | 63,878 | 25,473 |
| Every sense has a topic domain | 2,271 | 2,252 | 585 |
| Every sense has a usage domain | 604 | 603 | 271 |
| Every sense has a region domain | 472 | 471 | 83 |
| Every sense has any of the three | 3,281 | 3,258 | 930 |
| Remaining | 67,602 | 61,162 | 24,919 |

The WordNet remainder by part of speech: noun 39,764, adj 16,341, verb 7,967, adv 3,530.

WordNet by lexname: the pairs all of whose senses are in the lexname, and of those the pairs whose every sense has a
domain. SUBTLEX attested counts spellings.

| Lexname | Pairs in the lexname | SUBTLEX attested | Every sense has a domain | SUBTLEX attested |
|---|---|---|---|---|
| adj.all | 13,748 | 6,554 | 743 | 173 |
| adj.pert | 2,834 | 470 | 198 | 8 |
| adj.ppl | 58 | 14 | 1 | 0 |
| adv.all | 3,638 | 1,928 | 108 | 69 |
| noun.Tops | 14 | 10 | 0 | 0 |
| noun.act | 3,146 | 1,281 | 212 | 70 |
| noun.animal | 2,354 | 345 | 21 | 5 |
| noun.artifact | 5,366 | 1,963 | 294 | 85 |
| noun.attribute | 2,373 | 621 | 70 | 14 |
| noun.body | 907 | 197 | 39 | 5 |
| noun.cognition | 1,210 | 378 | 110 | 30 |
| noun.communication | 2,006 | 780 | 151 | 39 |
| noun.event | 403 | 187 | 25 | 7 |
| noun.feeling | 268 | 97 | 8 | 1 |
| noun.food | 844 | 292 | 72 | 15 |
| noun.group | 494 | 204 | 79 | 16 |
| noun.location | 286 | 131 | 20 | 4 |
| noun.motive | 28 | 9 | 4 | 0 |
| noun.object | 399 | 138 | 32 | 9 |
| noun.person | 5,176 | 2,224 | 371 | 99 |
| noun.phenomenon | 193 | 71 | 8 | 2 |
| noun.plant | 1,918 | 137 | 9 | 1 |
| noun.possession | 228 | 89 | 21 | 7 |
| noun.process | 451 | 77 | 34 | 7 |
| noun.quantity | 685 | 131 | 22 | 5 |
| noun.relation | 149 | 50 | 3 | 0 |
| noun.shape | 119 | 28 | 7 | 0 |
| noun.state | 2,072 | 369 | 67 | 14 |
| noun.substance | 1,849 | 315 | 35 | 6 |
| noun.time | 269 | 118 | 16 | 3 |
| verb.body | 283 | 141 | 13 | 7 |
| verb.change | 989 | 347 | 107 | 24 |
| verb.cognition | 239 | 124 | 20 | 8 |
| verb.communication | 764 | 395 | 25 | 20 |
| verb.competition | 142 | 78 | 15 | 12 |
| verb.consumption | 97 | 59 | 2 | 2 |
| verb.contact | 757 | 437 | 42 | 21 |
| verb.creation | 257 | 137 | 91 | 48 |
| verb.emotion | 154 | 98 | 1 | 0 |
| verb.motion | 422 | 275 | 51 | 32 |
| verb.perception | 166 | 82 | 12 | 6 |
| verb.possession | 276 | 149 | 38 | 24 |
| verb.social | 397 | 226 | 10 | 7 |
| verb.stative | 147 | 82 | 2 | 1 |
| verb.weather | 7 | 4 | 0 | 0 |

### Candidate enumeration (undecided)

One enumeration, computed so that its size is known; it is not a ruling and no option above is chosen by it. Rule:
the union of option A's and option B's lowercase single-word content keys (option E), minus, in this order, (1) the
keys Wiktionary has only as form-of or alt-of senses, (2) the keys whose every plain sense is tagged archaic or
obsolete, and (3) the words of the jargon system's lists. Multiword, hyphenated and capitalised entries and proper
names (`name`) are already outside both base sets. Each step counts the keys it removes from what the earlier steps
left.

| Step | Keys |
|---|---|
| Union (option E) | 456,670 |
| Minus form-of or alt-of only (Wiktionary) | 4,124 |
| Minus every plain sense archaic or obsolete (Wiktionary) | 19,201 |
| Minus the jargon system's lists | 16 |
| Remainder | 433,329 |

The remainder by part of speech: noun 252,102, adj 130,091, verb 29,870, adv 21,266; it is
405,870 distinct words, of which SUBTLEX attests 27,681 (the 39,954-spelling file
of the rules above). Twenty remainder keys, the first by sha256 of `word|pos`: ubiquitination (noun), didicoy (noun), sedulousness (noun), sepsid (noun), swiftie (noun), autonormalization (noun), foist (verb), oddballery (noun), intergradational (adj), inglobate (verb), hierarchally (adv), milacainide (noun), untumultuous (adj), ahold (noun), sashaying (noun), semiacoustic (adj), munitioned (adj), incredulous (adj), machairodont (noun), uncaked (adj).

How the jargon system marks jargon, and whether it can classify these words.

- `GSE/nlp/spellcheck.py` `validity_vocab` is `data/wordlist_wiktionary.txt`, 944,452 spellings, a
  membership list of valid words ("validity, not meaning"). It carries no jargon marking: 451,124 of the
  union's 456,670 keys have their word in it, so it cannot separate jargon from general vocabulary.
- `GSE/nlp/data/project_allowlist.txt` lists 149 project and tech terms the validity list lacks;
  17 of them are words of the union, and step (3) removes them.
- `GSE/curation/personal_dictionary.py` reads `GSE/nlp/data/personal_dictionary.json`; its state is
  absent and it holds 0 surfaces, so it removes nothing.
- `GSE/symbolic/narrative.py` (around line 591) admits an out-of-vocabulary noun that has no primitives and fills a
  resolved event role. It decides at run time by absence from the lexicon, so it is not a list and cannot classify
  the union beforehand.

So the jargon system, as it stands, can classify only 17 of these words; the remainder still holds specialist terms
(the sample shows ubiquitination, milacainide, machairodont beside incredulous and foist). Whether the jargon criterion needs a list
or a test the system does not yet have is for him.

### What a ruling on §a has to settle

1. Which source or sources enumerate: A, B, C, E or another. Jargon is outside the lexicon by the criterion above;
   no source states it as a field, and the measures below are what the sources give.
2. Multiword and hyphenated entries (69,466 WordNet names; Wiktionary `phrase`, `prep_phrase`, `proverb`) are not
   enumerated now; he has ruled them a later item, "a sort of nested object where two combined atomic words fit one
   hole" (F251.1; design.md, L1).
3. Whether a derived form that §c rules a base word plus modifier (`runner`) is enumerated as a base word first or
   not at all. The 216,108 above is the number of B's lowercase single-word content keys with an affix template.
4. Proper names are outside the lexicon (F168.4); how each source marks them is a fact of the source (Wiktionary
   `name`; WordNet capitalised lemmas and instance hypernyms) and is not decided here.

## §b The inflectional modifier set

Thesis 3.3: tense, number and other inflectional variation are a modifier of the base word and write no cell at the
word scale. This section lists what the sources say is a form of another word.

### WordNet: morphy rules and exception lists (S2)

| Part of speech | Suffix rules (ending, replacement) | Exception forms |
|---|---|---|
| noun | s to nothing, ses to s, ves to f, xes to x, zes to z, ches to ch, shes to sh, men to man, ies to y (9 rules) | 2,050 forms; 1,730 are also a Wiktionary form-of of the same lemma, 41 of another lemma, 279 have no Wiktionary form-of |
| verb | s to nothing, ies to y, es to e, es to nothing, ed to e, ed to nothing, ing to e, ing to nothing (8 rules) | 2,401 forms; 2,169 same lemma, 39 other lemma, 193 none |
| adjective (and satellite) | er to nothing, est to nothing, er to e, est to e (4 rules) | 1,489 forms; 1,274 same lemma, 40 other lemma, 175 none |
| adverb | none | 7 forms; 2 same lemma, 5 none |

morphy does not name the modifier (plural, past, comparative); a rule's ending and the part of speech imply it.

### Wiktionary: form-of senses (S1)

S1 has 534,623 form-of senses and 168,774 alt-of senses. A form-of sense states a target word (`form_of`) and tags.
415,458 distinct (target word, part of speech) keys are named, and 413,880 of them have an entry of that part of
speech in S1.

Form-of senses with at least one of the tags plural, singular, present, past, participle, gerund, third-person,
second-person, first-person, indicative, subjunctive, infinitive, comparative, superlative, genitive or possessive:
533,252, by part of speech noun 329,054, verb 160,314, name 36,968, adj 6,389, adv 235, suffix 182, pron 48, num 36,
det 15, phrase 8, intj 3. The tag sets (892 distinct in all), most frequent first:

| Tag set | Form-of senses |
|---|---|
| plural | 364,510 |
| participle, past | 50,597 |
| gerund, participle, present | 50,100 |
| indicative, present, singular, third-person | 47,798 |
| past | 3,468 |
| superlative | 3,226 |
| comparative | 2,997 |
| archaic, indicative, present, singular, third-person | 2,566 |
| archaic, indicative, present, second-person, singular | 2,037 |
| participle, present | 1,047 |
| archaic, indicative, past, second-person, singular | 609 |
| obsolete, participle, past | 519 |
| archaic, participle, past | 341 |
| plural, rare | 289 |
| singular | 203 |

Form-of senses with none of those tags: 1,371. Their tag sets, most frequent first: rare 248; agent 149; in-compounds
with morpheme 119; uncommon 78; attributive 62; diminutive 61; feminine 56; rare with uncountable 47; euphemistic 46.
Whether the `agent`, `diminutive` and `feminine` forms are inflection or derivation is for the rulings on §b and §c.

### Wiktionary: the head entry's own `forms` list (S1)

The entry lists its inflected forms with tags. The most frequent tag sets: plural 406,720; alternative 129,998;
superlative 83,056; comparative 83,004; participle with past 59,783; past 59,289; present, singular, third-person
59,278; participle with present 58,984; canonical 6,685; alternative with obsolete 6,436.

### Alt-of senses (S1), which are not inflection

Their tags, most frequent first: alternative 93,592; abbreviation 44,058; uncountable 31,274; initialism 26,271;
countable 13,586; not-comparable 12,829; obsolete 11,556; misspelling 6,770; archaic 4,167; ellipsis 2,917; US 2,773;
UK 2,770; pronunciation-spelling 2,736; acronym 2,322; clipping 1,840; contraction 945; morpheme 781. An alternative spelling,
an abbreviation and an initialism are the same base word (F251.4, F255), and so are an acronym, a clipping, an ellipsis
and a pronunciation-spelling [reading, not his words]; a misspelling is corrected by
SymbolicSpellCheck; a contraction is closed-class grammar and stays as it is; the other tags keep their present handling.

### Ruled (F251.2)

1. The inflection tags are plural, past, participle, gerund, third person, comparative and superlative ("those tags
   seem good"). A form-of sense whose tag set includes one of them and no archaic tag is an inflectional modifier of
   the base word it names.
2. An archaic form (`goeth`) is not a modifier of a live base word: "a special type of "jargon" dictionary--it's not
   part of a live English dictionary and grammar/conjugation". Its tag, archaic, is on 5,838 of the sets above. An
   obsolete form (930) goes with it [reading, not his words].
3. A WordNet exception entry or morphy rule, and `GSE/nlp/morphology.py`, may link a spelling to its base only behind
   a guard: an independent statement corroborates it (a Wiktionary form-of; the base's being a WordNet lemma is not
   one, since a morphy rule already requires it) [reading, not his words] and an audit receipt lists it with both
   sources. "We have to REALLY be careful about this, make sure we're not letting wordnet
   slop launder into the lexicon." The forms in question are the 279, 193 and 175 exception forms above that have no
   Wiktionary form-of; with no second source they are listed and not written.

### What remains for §b

1. The form-of rows that carry none of the seven ruled tags (singular alone 203, genitive, possessive, infinitive,
   subjunctive, first-person and second-person without a ruled tag).

A form-of row tagged rare (1,097) or nonstandard (642) stays a live inflection, labelled; the forms S1 tags `agent`,
`diminutive`, `feminine` and `morpheme` go to the §c batches as derivations. Both are readings, not his words.

## §c Derivational affixes

Thesis 3.11: a derivational modifier can write cells; F245.1 rules one case. Each row below is a candidate affix and
what the data says about it. The last column is what the data warrants for a cell write. No row other than -er has a
cell ruled, and that is provisional (F251.3). The other affixes are ruled in batches (F251.3: "rule on them in
batches, you should be able to do much of that cleanly, but let's do it properly"); drafting each batch with its
sources is a later unit.

### What the sources give, and what they do not

- Wiktionary (S1) states, for a derived word, an etymology template: the base spelling, the affix, and sometimes a
  `pos` or `id` argument for the affix. It also lists the word in a category, such as "English terms suffixed with
  -er (agent noun)", which is a structured field. Neither says which bank the affix writes.
- WordNet (S2) states that two lemmas are derivationally related. It does not name the affix or which side is the
  base. The affix column below is read off the spelling, taking the shorter spelling as the base; that is this
  document's rule and not WordNet's statement. Of 22,179 pairs, 13,225 do not differ by a suffix on that rule (two differ by a prefix).
  By the parts of speech joined: a verb and a noun 10,737; a noun and an adjective or satellite 9,485; two nouns
  1,017; a verb and an adjective or satellite 939; a satellite and an adverb 1.
- Searched for affix statements, in the repository's data:
  - USAS (`data/external/usas/semantic_lexicon_en.tsv`, 54,798 lines): 20 entries begin or end with a hyphen. They
    are tagged as words, with semantic-field tags: anti- (A6.1- E2-), non- (Z6), re- (N6+), intra- (M6), ex- (T1.1.1),
    self- (S5-), socio- (S1.1.1), e- (Y2 and F3), long- (T1.3+ N3.7+ N3.3+ N3.2+), medium- (N3.2 N3.1), three- (N1),
    one-million- (N1), him- (Z8m), French- (Z2), and -based (M6 A2.2), -listed (I2.1), -synth (K3), -type (A4.1),
    -Reuter (Z3c Z1mf). A tag names a semantic field. It does not name a bank, and no suffix of the §c table is among
    them.
  - VerbNet (237 class files in `~/nltk_data/corpora/verbnet`): none mentions a suffix, affix or nominalization.
  - FrameNet 1.7 (`~/nltk_data/corpora/framenet_v17`): 4 of 1,221 frame files and 11 of 13,572 lexical-unit files
    mention "suffix" or "affix"; among them the frame Negation, whose definition mentions negational affixes, and the
    lexical units affix.v and affixed.a, which are the word itself. No frame relation or lexical unit states a
    derivational affix. `miscXML/lexeme_to_wordformR1.7.xml` lists the word forms of 46,811 lexemes, 24,588 of them
    with more than one (for example "1,000", "1000", "thousand"); it was not examined for inflection beyond a sample.
  - Wiktionary and WordNet are the tables below. `data/external/wiktionary/wiktionary-en.sqlite` is empty (0 bytes),
    and `wiktionary_primitives.db` holds tables of keyword and genus patterns, primitive values from them
    (`word_primitives`, 8,061,042 rows), genus hierarchy and word relations (synonym, antonym, hyponym, meronym,
    holonym), none of them an affix statement.
  - In the sources searched, no semantic role or cell is stated for an affix.
- The "base part of speech" column counts the entries of that part of speech that the base's spelling has anywhere in
  S1. It is not the part of speech of the base word the template meant. Of the 237,068 affix templates read (232,426
  keys), 11,567 name no base argument; a base that is a word of another language is counted by its spelling only.

### Suffix candidates (the 32 most frequent in S1)

Columns: the affix; S1 keys with an affix template naming it; result part of speech (first three); base spelling's
parts of speech (first three); WordNet pairs by spelling (parts of speech joined, n noun, v verb, a adjective, s
satellite); S1 categories "English terms suffixed with ..." and their entry counts; two example words; the cells it
would write.

| Affix | S1 keys | Result POS | Base POS | WordNet pairs | S1 categories | Examples | Cells and warrant |
|---|---|---|---|---|---|---|---|
| -ly | 10,781 | adv 10,189, adj 565, noun 18 | adj 9,230, noun 3,498, verb 2,904 | 92 (n>s 72, n>a 20) | 9,987 -ly; 5,037 -ly (adverbial); 333 -ly (adjectival) | abject+-ly=abjectly; absolute+-ly=absolutely | no source warrant, needs his ruling |
| -ness | 8,298 | noun 8,284, adj 5, verb 3 | adj 7,801, noun 2,359, verb 1,766 | 1,945 (s>n 1,262, a>n 683) | 11,216 -ness | able+-ness=ableness; abortive+-ness=abortiveness | no source warrant, needs his ruling |
| -er | 6,427 | noun 6,199, adj 92, verb 83 | verb 4,846, noun 4,073, adj 782 | 930 (v>n 892, n>n 38) | 4,201 -er (agent noun); 3,574 -er; 975 -er (occupation) | abate+-er=abater; abstain+-er=abstainer | see the -er rows below |
| -ic | 4,410 | adj 4,066, noun 223, name 101 | noun 3,753, name 373, adj 272 | 209 (n>a 156, n>s 53) | 5,986 -ic | metre+-ic=metric | no source warrant, needs his ruling |
| -ite | 4,019 | noun 3,910, adj 97, name 8 | name 1,086, noun 362, verb 85 | none | 4,332 -ite | Jefferson+-ite=jeffersonite | no source warrant, needs his ruling |
| -ian | 3,535 | adj 2,481, noun 920, name 132 | name 2,541, noun 660, adj 179 | 96 (n>a 85, n>n 6, n>s 5) | 3,751 -ian | Accadian | no source warrant, needs his ruling |
| -ism | 3,521 | noun 3,351, name 165, suffix 3 | noun 2,357, adj 1,495, name 633 | 16 (a>n 9, s>n 4, n>n 3) | 4,812 -ism | absolute+-ism=absolutism | no source warrant, needs his ruling |
| -less | 3,263 | adj 3,246, noun 8, adv 7 | noun 3,220, verb 2,302, adj 506 | none | 3,717 -less | hand+-less=handless | no source warrant, needs his ruling |
| -y | 3,225 | adj 2,452, noun 580, name 115 | noun 2,785, verb 1,981, adj 597 | 400 (n>s 308, n>a 78, v>n 12, n>n 1) | 3,195 -y; 1,205 -y (adjectival); 246 -y (diminutive) | babe+-y=baby | no source warrant, needs his ruling |
| -ist | 3,159 | noun 2,791, adj 365, verb 1 | noun 2,424, adj 909, verb 544 | 113 (n>n 89, v>n 24) | 4,161 -ist | abolition+-ist=abolitionist | no source warrant, needs his ruling |
| -like | 3,154 | adj 3,132, adv 16, noun 6 | noun 3,112, verb 1,857, adj 524 | none | 3,551 -like | lady+-like=ladylike | no source warrant, needs his ruling |
| -able | 3,031 | adj 2,928, noun 101, adv 2 | verb 2,936, noun 1,916, adj 427 | 97 (v>s 69, v>a 28) | 3,985 -able | abolish+-able=abolishable | no source warrant, needs his ruling |
| -an | 2,704 | adj 1,430, noun 1,121, name 151 | name 1,638, noun 399, adj 72 | 41 (n>a 40, n>s 1) | 2,850 -an | abecedary+-an=abecedarian | no source warrant, needs his ruling |
| -al | 2,522 | adj 2,265, noun 244, verb 5 | noun 2,001, verb 365, adj 279 | 239 (n>a 143, n>s 85, v>n 11) | 3,612 -al | alphabēticus+-al=alphabetical | no source warrant, needs his ruling |
| -ed | 2,476 | adj 1,976, verb 482, noun 13 | noun 2,097, verb 1,092, adj 291 | none | 3,291 -ed | abandon+-ed=abandoned | no source warrant, needs his ruling; the affix also appears in §b's form-of data |
| -ing | 2,145 | noun 1,163, verb 696, adj 260 | verb 1,716, noun 1,695, adj 333 | 753 (v>n 753) | 1,920 -ing; 364 -ing (gerund noun) | abide+-ing=abiding | no source warrant, needs his ruling; the affix also appears in §b's form-of data |
| -ally | 1,978 | adv 1,975, adj 3 | adj 1,965, noun 265, name 12 | none | 2,693 -ally | academic+-ally=academically | no source warrant, needs his ruling |
| -ize | 1,876 | verb 1,870, adj 4, noun 2 | noun 1,477, adj 951, verb 384 | 130 (n>v 106, a>v 13, s>v 11) | 2,570 -ize | civil+-ize=civilize | no source warrant, needs his ruling |
| -ity | 1,864 | noun 1,842, intj 13, adj 6 | adj 1,773, noun 690, verb 122 | 333 (s>n 173, a>n 160) | 2,593 -ity | able+-ity=ability | no source warrant, needs his ruling |
| -ate | 1,784 | verb 669, noun 668, adj 444 | noun 704, adj 103, verb 103 | 26 (n>v 21, n>s 2, v>n 2, n>a 1) | 1,085 -ate (verb); 724 -ate (adjective); 641 -ate (chemical) | abbreviate | no source warrant, needs his ruling |
| -ish | 1,777 | adj 1,670, name 42, noun 35 | noun 1,529, verb 899, adj 626 | none | 2,036 -ish | Pole+-ish=Polish | no source warrant, needs his ruling |
| -eth | 1,766 | verb 1,749, adj 10, noun 7 | verb 1,750, noun 1,191, adj 312 | none | 456 -eth | twenty+-eth=twentieth | no source warrant, needs his ruling; 1,749 of its 1,766 result keys are verbs, and §b lists archaic third-person forms |
| -est | 1,676 | verb 1,595, adj 71, adv 4 | verb 1,649, noun 1,133, adj 294 | none | 274 -est | fore+-est=first | no source warrant, needs his ruling; the affix also appears in §b's form-of data |
| -ous | 1,661 | adj 1,640, suffix 16, adv 3 | noun 651, verb 194, adj 76 | 105 (n>s 61, n>a 44) | 2,107 -ous | Fabaceae+-ous=fabaceous | no source warrant, needs his ruling |
| -ful | 1,359 | adj 719, noun 632, adv 8 | noun 1,311, verb 1,115, adj 243 | none | 773 -ful (adjectives); 647 -ful (nouns) | skill+-ful=skillful | no source warrant, needs his ruling |
| -ation | 1,040 | noun 1,030, name 4, verb 3 | verb 829, noun 338, adj 82 | 120 (v>n 120) | 1,554 -ation | connote+-ation=connotation | no source warrant, needs his ruling |
| -ship | 971 | noun 968, verb 2, adj 1 | noun 962, verb 282, adj 160 | 129 (n>n 129) | 1,156 -ship | friend+-ship=friendship | no source warrant, needs his ruling |
| -ization | 853 | noun 851, name 2 | noun 666, adj 485, verb 162 | none | 1,141 -ization | civil+-ization=civilization | no source warrant, needs his ruling |
| -oid | 815 | adj 453, noun 359, verb 1 | noun 524, verb 127, adj 122 | none | 1,068 -oid | acarus+-oid=acaroid | no source warrant, needs his ruling |
| -in | 757 | noun 744, adj 5, name 5 | noun 240, verb 88, adj 62 | none | 1,335 -in | absinthin | no source warrant, needs his ruling |
| -ability | 722 | noun 722 | verb 681, noun 490, adj 121 | none | 964 -ability | accept+-ability=acceptability | no source warrant, needs his ruling |
| -ment | 715 | noun 713, verb 2 | verb 697, noun 337, adj 71 | 309 (v>n 309) | 1,014 -ment | abandon+-ment=abandonment | no source warrant, needs his ruling |

WordNet spelling differences that are not in the table: -ion 176 (v>n), -ize 130 (above) with -ise 51 (n>v 50), -or
86 (v>n), -ive 85, -ant 49, -ee 34 (v>n), -age 61 (v>n), -ary 55, -ical 47, -ial 41, -nce 39, -ance 34. The raw
differences -r (645; v>n 613), -per (41) and -ter (40) are shown unmerged; -r, -per and -ter may be -er after a
silent e or a doubled consonant (advertize+r, wrap+per, trot+ter), which is a spelling rule and not a WordNet
statement.

### Prefix candidates (the 22 most frequent in S1)

WordNet's derivation pointers give no prefix rows (two spelling differences, neither a prefix). Columns: the affix; S1
keys; result part of speech; base spelling's parts of speech; S1 category "English terms prefixed with ..." entry
count; example; the cells it would write.

| Affix | S1 keys | Result POS | Base POS | S1 category | Example | Cells and warrant |
|---|---|---|---|---|---|---|
| un- | 11,677 | adj 9,526, verb 1,378, noun 655 | adj 7,529, verb 6,891, noun 3,483 | 12,563 | utterable+un-=unutterable | no source warrant, needs his ruling |
| non- | 9,767 | adj 7,450, noun 2,174, adv 137 | adj 6,213, noun 5,326, verb 3,349 | 10,492 | descript+non-=nondescript | no source warrant, needs his ruling |
| anti- | 3,428 | adj 2,436, noun 964, adv 13 | noun 2,736, adj 1,498, verb 922 | 3,928 | macassar+anti-=antimacassar | no source warrant, needs his ruling |
| re- | 2,845 | verb 1,906, noun 853, adj 86 | verb 2,066, noun 2,061, adj 409 | 3,739 | member+re-=remember | no source warrant, needs his ruling |
| pre- | 2,816 | adj 1,669, noun 718, verb 395 | noun 1,985, verb 1,202, adj 1,199 | 3,146 | mature+pre-=premature | no source warrant, needs his ruling |
| over- | 2,475 | verb 913, adj 785, noun 745 | noun 1,718, verb 1,607, adj 1,004 | 2,602 | cast+over-=overcast | no source warrant, needs his ruling |
| sub- | 2,453 | adj 1,175, noun 1,129, verb 98 | noun 1,714, adj 1,269, verb 766 | 2,783 | (Latin base) | no source warrant, needs his ruling |
| micro- | 1,791 | noun 1,345, adj 367, verb 68 | noun 1,471, verb 621, adj 487 | 2,237 | nation+micro-=micronation | no source warrant, needs his ruling |
| multi- | 1,685 | adj 1,338, noun 316, verb 22 | noun 1,280, verb 790, adj 693 | 1,972 | color+multi-=multicolor | no source warrant, needs his ruling |
| inter- | 1,609 | adj 1,239, noun 228, verb 122 | noun 1,139, adj 755, verb 534 | 1,862 | rogation+inter-=interrogation | no source warrant, needs his ruling |
| super- | 1,594 | noun 894, adj 637, verb 55 | noun 1,242, adj 786, verb 602 | 1,928 | natural+super-=supernatural | no source warrant, needs his ruling |
| hyper- | 1,477 | noun 760, adj 618, verb 83 | noun 1,019, adj 658, verb 394 | 1,860 | link+hyper-=hyperlink | no source warrant, needs his ruling |
| post- | 1,406 | adj 1,150, noun 198, adv 36 | noun 1,063, adj 661, verb 338 | 1,619 | script+post-=postscript | no source warrant, needs his ruling |
| mis- | 1,384 | verb 777, noun 496, adj 111 | verb 1,134, noun 1,071, adj 268 | 1,442 | hear+mis-=mishear | no source warrant, needs his ruling |
| de- | 1,375 | verb 767, noun 500, adj 107 | noun 953, verb 837, adj 233 | 2,119 | compose+de-=decompose | no source warrant, needs his ruling |
| under- | 1,230 | noun 583, verb 327, adj 309 | noun 902, verb 886, adj 374 | 1,434 | lie+under-=underlie | no source warrant, needs his ruling |
| semi- | 1,220 | adj 829, noun 361, adv 17 | adj 884, noun 784, verb 415 | 1,359 | final+semi-=semifinal | no source warrant, needs his ruling |
| in- | 1,186 | adj 633, noun 318, verb 211 | adj 692, noun 636, verb 424 | 1,472 | put+in-=input | no source warrant, needs his ruling |
| pseudo- | 1,169 | noun 726, adj 424, verb 12 | noun 923, adj 509, verb 252 | 1,345 | science+pseudo-=pseudoscience | no source warrant, needs his ruling |
| co- | 1,106 | noun 644, adj 230, verb 221 | noun 841, verb 455, adj 313 | 1,328 | (Latin base) | no source warrant, needs his ruling |
| bio- | 1,095 | noun 744, adj 275, verb 61 | noun 856, adj 355, verb 319 | 1,449 | tech+bio-=biotech | no source warrant, needs his ruling |
| intra- | 890 | adj 817, adv 50, noun 20 | adj 559, noun 474, verb 155 | 1,014 | luminal+intra-=intraluminal | no source warrant, needs his ruling |

S1 lists 4,422 distinct affix strings in all; the tables show 32 suffixes and 22 prefixes. The long tail is not
tabulated. Other template families (confix 10,051 templates, compound 26,857, blend 9,102, clipping 2,335) are
not affix rows and are not tabulated.

### The -er rows

F245.1 rules that -er in `runner` (base `run` plus the agentive -er) writes SOMEONE as the head. F251.3 provisionally
accepts the sources below. The data splits -er:

| Row | Source and count | Cells and warrant |
|---|---|---|
| -er, agentive (the `runner` case) | S1 category "English terms suffixed with -er (agent noun)": 4,201 entries; the template `suffix` or `af` naming -er (6,427 keys) and the WordNet verb-and-noun pairs ending -er (892) do not say agentive and are not the source | SOMEONE +1 as the head (F245.1; source ruled provisionally, F251.3) |
| -er, occupation | S1 category "(occupation)": 975 | SOMEONE +1 as the head (F251.3, provisional) |
| -er, inhabitant | S1 category "(inhabitant)": 412 | SOMEONE +1 as the head (F251.3, provisional) |
| -or (agent noun) | S1 category "-or (agent noun)": 117 of 695 "-or" entries | SOMEONE +1 as the head (F251.3, provisional) |
| -er, instrument | WordNet pairs such as `grind` and `grinder`, `fend` and `fender`, `suspend` and `suspender` (these name things, not persons); S1 has no instrument subcategory | excluded (F251.3); writes no SOMEONE |
| -er, other categories | relational 156, ideology 155, measurement 113, frequentative 49, entertainment 33, and the unsubcategorised "-er" 3,574 | no source warrant, needs his ruling |
| -er, comparative | S1 category "(comparative)": 89; WordNet morphy adjective rule | not a derivation: the comparative is an inflection (§b, ruled) |

### What a ruling on §c has to settle

1. Which affixes are derivational modifiers at all, from the candidates above and the 4,422 in S1, in batches.
2. For each, the cells it writes, each with its warrant, or "writes nothing" (it then relates the form to its base
   only). In the sources searched, no cell write is warranted for any affix other than -er.
3. The occupation and inhabitant -er words are identified by their own categories, as the -er rows above say
   (provisional, F251.3) [reading, not his words].
4. Where an affix is also an inflection (-ed, -ing, -est, -eth), which side it falls on (§b). The comparative and
   superlative are ruled inflection.
