FLAGGED FOR AUDIT (F254). After symbolic constraint propagation through grammar and syntax, if more than one legal
sense remains, the resolver may pick the most common legal sense by the SUBTLEX usage prior. His words: "Flag it REALLY
big in the thesis, so we never forget and I can audit and remove it if I don't like it...but we can occasionally allow
it to pick the most common sense. It is NOT the main decider, it comes AFTER we do the symbolic constraint propagation
through grammar/syntax...but after that, we can pick the most common legal/possible sense". It never applies before
propagation and never to an illegal sense. Each such pick is recorded with the warrant `usage_prior`, so it can be
listed and removed. Where it lives: R8, task 4.4 and task 4.6. The bound (F252.9): a metric may "JUST resolve that
specific ambiguity" and is never load-bearing logic.

Plan only. Nothing here is implemented by this change, and no task launches a model at scale (F175, F177, F180); a
tail follows F243.1. Modules are under `GSE/curation/lexicon_builder/` unless a path is given in full. Disposition:
kept, changed, new or removed. R-numbers are the thesis's Part IX; G-numbers and W-numbers are in `design.md` (Part G,
Rulings the plan waits for). Scenario names are those of `specs/base-word-lexicon/spec.md`, verbatim.

**Each task states** its files and functions (Touches), what already exists (Exists), what it does (Does), the
scenarios it satisfies (Satisfies), the test files to write or change (Tests), its check (Check) and its dependency
(Depends).

**The check command** for every task is `.venv/bin/python -m pytest -q -p no:randomly <the task's test files>`, run
without a pipe and followed by `echo $?`. Exit 0 passes; a pipe hides the exit code of pytest in zsh.

**Checkpoints.** Each group ends in a measured checkpoint: what to run and which numbers move in which direction.
These are checks, not thresholds. A checkpoint reads a round run with the method below.

- Method. `mkdir -p data/lexicon_builder/rebuild/<cp>` (git-ignored), then
  `.venv/bin/python scripts/rebuild_lexicon.py --cohort data/lexicon_builder/rebuild/cohort.jsonl --state data/lexicon_builder/rebuild/<cp>/round-final.npz --senses data/lexicon_builder/rebuild/<cp>/senses.npz --sense-records data/lexicon_builder/rebuild/<cp>/senses.jsonl --receipt docs/verification/<date>-<cp>-round.json --senses-receipt docs/verification/<date>-<cp>-senses.json`.
  All five output flags are given: the defaults overwrite `docs/verification/2026-11-27-rebuild-round.json`, its
  senses receipt and `data/lexicon_builder/rebuild/*`. The 2026-11-27 run took 625 s and 10 GB peak memory on the
  cohort of 401,596 readings.
- What to read. Round receipt: `rounds[-1].known.census` and `.interpolated.census` (the four values, `residual`,
  `conflict`, `cells`, `bits`), `.known.decided_by_warrant`, `inputs.*`, `rounds[-1].discovery.admitted`. Senses
  receipt: `census` (`words`, `senses`, `exceptions`, `words_with_several_senses`, `evidence_free_senses`,
  `residual_definitions`, `readings_in_a_sense`) and `measure`.
- Domain and unit (R28). Every number is read with the cohort digest in the receipt and its unit. After task 1.2 the
  unit is the base word and a count of base words is not compared with the M0 count of (lemma, part of speech) senses.
- The last receipts on file (2026-11-27; they are not the baseline, because the root rows have changed since) show, on the cohort of
  401,596 readings and 22,489,376 cells: known +1 15,771, -1 278, 0 1,254,089, SILENT 5,515; of the known decided
  cells 1,253,450 come from laws; 100,866 senses over 100,785 words (unit: lemma and part of speech); 4 exceptions;
  81 words with several senses. The M0 run below replaces them as the baseline.

## 0. The record and the baseline

- [ ] 0.1 The rulings the tasks rest on are in the record in his words: F243.1, F243.9, F245.1, F245.2, F247, F248,
  F250, F251, F252, F253, F254, F255.
  - Touches: none (read-only).
  - Satisfies: none; a record check.
  - Check: `grep -n "^## F24[3-9]\|^## F25[0-5]" docs/program/LEXICON_FOUNDER_WORDS_2026-10-24.md` lists the headings
    F243 to F255.
  - Depends: none.
- [ ] 0.2 Checkpoint M0: one round at the current HEAD, with the method above, as the baseline every later checkpoint
  is read against.
  - Touches: `scripts/rebuild_lexicon.py` (run only); writes `docs/verification/<date>-m0-round.json` and
    `<date>-m0-senses.json`.
  - Satisfies: "A measured number", "A count names its unit".
  - Check: the two receipts exist and `inputs.readings` equals 401,596 (the cohort digest in
    `docs/verification/2026-11-26-rebuild-cohort.json`).
  - Depends: 0.1.

## 1. The unit and the basis

- [ ] 1.1 Basis reconciliation.
  - Touches: `prime_profiles.json` and `bank_laws.json` (`basis_id`, now `GSE_LEXICAL_72_SIGNED_58_V1` in both);
    `cells.py` (`BANKS`, `NEGATIVE_POLES`, `BIPOLAR`, `START`: kept); `GSE/curation/schema.py` (`ALL_PRIMITIVES`,
    `BIPOLAR_PAIRS`: read only).
  - Exists: `BANKS` is already the 56; no code or test reads `basis_id`; `scripts/lexicon_rebuild_discovery.py`
    `prime_profiles` binds the 72 profiles (HIER_PLUS and HIER_MINUS among them) and counts what it skips.
  - Does: give both files one `basis_id` that names 56 banks and NUMBER (the string is the implementer's choice,
    constrained by both files and a test agreeing); add a check that every bank a profile claim, authored law,
    boundary cell or root row names is in `BANKS`, a negative pole folded with its sign, or a named skip.
  - Satisfies: "An antonym is a sign flip", "Antonym folding".
  - Tests: new `tests/test_lexicon_basis.py`; changed `tests/test_lexicon_authored_laws.py`; unchanged
    `tests/test_GSE_curation_schema.py` still passes.
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexicon_basis.py tests/test_lexicon_authored_laws.py tests/test_GSE_curation_schema.py`.
  - Depends: 0.1.
- [ ] 1.2 The base word as the unit (G2), and where the cohort is enumerated from.
  - Touches: new `base_words.py` (the G2 record and its constructors); `senses.py` (`Sense`, `Word`, `collapse`, whose
    `by_word` is keyed `(lemma, pos)`, and `persist`); `store.py` (`sense_rows`, `write_senses`, `from_round`);
    `inventory.py` (`read_cohort`, `Reading`, `SOURCES`, `manifest`).
  - Exists: the cohort is read from the old artifact's lexeme table (`inventory.read_cohort(lexicon)` joins
    `definition_states` to `lexemes`) and pinned at `data/lexicon_builder/rebuild/cohort.jsonl`: 401,596 readings,
    67,174 lemmas, 23,876 `name` readings.
  - Does: waits for his ruling on `inventories.md` §a, which rests on F251.1's definition of a base word and on §a's
    measures of jargon and archaic labelling. Then (1) the readings are enumerated from the source §a rules, a reading
    of a proper name is not a base word (F168.4) and jargon is not a base word (F251.1); multiword and hyphenated
    entries are not handled here (design.md, L1); (2) a `BaseWord` is built for each class that the
    collapse (task 4.2) finds; until 4.2 lands, each `Sense` of `senses.collapse` is written as a base word with its
    `members` and `set_aside` (the `exceptions` of `Sense.kind`), keyed by G2's `base_word_id` and not by
    `(lemma, pos)`; (3) `store.write_senses` writes one `word_senses` row per base word.
  - Satisfies: "Synonyms are different words", "A base word's cells", "A count names its unit".
  - Tests: new `tests/test_lexicon_base_words.py` (the G2 invariants); changed `tests/test_lexicon_sense_collapse.py`,
    `tests/test_lexicon_store.py`.
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexicon_base_words.py tests/test_lexicon_sense_collapse.py tests/test_lexicon_store.py`.
  - Depends: 1.1; his ruling W1 on §a.
- [ ] 1.3 The spelling relation and the inflectional modifiers (G3, G5).
  - Touches: new `modifiers.py` (the G3 record and the inflectional inventory) and `spellings.py` (the G5 relation,
    `relate`); `wiktionary_binding.py` (`STRUCTURED_FIELDS`, `IDENTITY_FIELDS`, `CLASS_FAMILIES`, `_target`, `bind`,
    `Binding.known_classes`); `extensions.py` (`from_binding`, `declared_families`); `identities.py`
    (`IdentityObligation` for `form_of`); `inheritance.py` (`FAMILIES` entry `form_of`);
    `GSE/curation/external_sources/wiktionary.py` (`WiktionaryParser.get_definition_references`,
    `_native_reference_links`); WordNet's exception map (`wn._exception_map`) and morphy rules through nltk.
  - Exists: `_target` binds a `form_of` or `alt_of` sense to its target lemma's readings of the same part of speech:
    one reading gives a stated identity edge, several give an `IdentityObligation` resolved between rounds
    (`identities.resolve`). A `form_of` sense is a reading of its own in the cohort. No code writes a spelling
    relation.
  - Does: (1) for each Wiktionary `form_of` sense whose tags include one of the ruled inflection tags (plural, past,
    participle, gerund, third person, comparative, superlative; F251.2) and no archaic tag, write a `spellings` row
    (the spelling, the base words of its target lemma and part of speech, the inflectional modifier, `via` the form-of
    record and its tags) and drop the sense from the readings; (2) a `form_of` sense tagged archaic is written to no
    `spellings` row and no reading, and is counted in the receipt (the archaic dictionary is design.md L2); a `form_of` sense tagged obsolete is routed
    the same way; a sense tagged agent, diminutive or feminine is left to the §c batches; a sense tagged rare or nonstandard stays a live inflection with its label [reading, not his words]; a sense tagged morpheme is left to the §c
    batches [reading, not his words]; a sense carrying none of the ruled tags is left as it is and listed until he rules the rest of §b; (3) for each `alt_of` sense that is an alternative spelling, an abbreviation, an initialism, an acronym, a clipping, an ellipsis
    or a pronunciation-spelling [reading, not his words], a `spellings`
    row with an empty `modifiers`, `via` the alt-of record (F251.4, F255); a misspelling is written to no row (the
    correction is SymbolicSpellCheck's); a contraction is untouched; (4) a
    WordNet exception entry, a morphy rule or `GSE/nlp/morphology.py` writes a `spellings` row only behind the guard of
    G5: an independent statement corroborates it (a Wiktionary form-of; the base being a WordNet lemma is not one) and an
    audit receipt lists it with both sources; a relation with one source is listed in the receipt and written nowhere.
    the `form_of` and `alt_of` identity edges and `IdentityObligation`s are this spelling-to-base-word link and stay in
    `identities.py`, which has no other use (F252) and keeps every candidate row for the sentence scale to select (F198, F254), never picking one; the other `alt_of` tags, `synonyms` and `hypernyms` keep their
    handling.
  - Satisfies: "Ran and run are one word", "An inflected spelling maps by a source statement", "An inflection
    writes no cell", "A spelling with several base words", "An alternative spelling is the same word", "An abbreviation points back to its base word", "A WordNet-only
    link is not a warrant", "An archaic form is outside the live lexicon".
  - Tests: new `tests/test_lexicon_modifiers.py`, `tests/test_lexicon_spellings.py`; changed
    `tests/test_lexicon_wiktionary_binding.py`, `tests/test_lexicon_identities.py`, `tests/test_lexicon_rebuild_round.py`
    (the binding tests at lines 230-280).
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexicon_modifiers.py tests/test_lexicon_spellings.py tests/test_lexicon_wiktionary_binding.py tests/test_lexicon_identities.py tests/test_lexicon_rebuild_round.py`.
  - Depends: 1.2; his ruling W1 on the rest of §b for the rows with none of the ruled tags (parts (1), (3) and (4) do not wait).
- [ ] 1.4 Derivational modifiers that write cells (G3).
  - Touches: `modifiers.py` (derivational records, `apply`); `base_words.py`; the affix evidence the sources give
    (Wiktionary `etymology_templates` and `categories` in `kaikki-english.jsonl`, WordNet
    `Lemma.derivationally_related_forms()`).
  - Exists: nothing writes a cell from an affix.
  - Does: -er is provisionally ruled (F245.1, F251.3): it writes (SOMEONE, +1) as the head for a word in the
    Wiktionary categories "-er (agent noun)", "-er (occupation)" and "-er (inhabitant)" and for a word in "-or (agent
    noun)"; an instrument -er (`grinder`) is excluded and writes no SOMEONE. The other affixes wait for his rulings on
    §c, which come in batches, each drafted with its sources in a later unit; an affix with no ruling relates its form
    to its base and writes nothing. `apply` follows G3: the base's observed cells, the
    declared writes, a closure under the applied form's own role, a named conflict where a write meets a decided cell.
  - Satisfies: "Runner", "Agent nouns write SOMEONE and an instrument does not", "A derivation without a warrant
    writes nothing".
  - Tests: changed `tests/test_lexicon_modifiers.py` (the derivational cases, including that the base verb's head-law
    zeros do not reach the noun).
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexicon_modifiers.py`.
  - Depends: 1.3; his ruling W1 on §c for every affix but -er (-er does not wait).
- [ ] 1.5 Checkpoint M1, after 1.1 to 1.4 (read against M0).
  - Run: the method with `<cp>` = `m1`.
  - Check: every reading is in exactly one base word's `members` or `set_aside` (`readings_in_a_sense` equals the
    receipt's `inputs.readings`); `inputs.readings` falls by the number of inflection senses folded into `spellings`
    rows (report the number); the count of base words is read as a result and is not compared with M0's 100,866
    senses; `conflict` stays at 0 or each conflict is named with its causes.
  - Depends: 1.1 to 1.4; his ruling W1 (§a, §b, §c).

## 2. The four values, the informational zero, intensity

- [ ] 2.1 Null. Rename SILENT to Null and state its criterion (asserting would overstate warrant).
  - Touches: `cells.py` (`SILENT`, `STATE_BITS`, `BIT_NAMES`, `START`; docstring), `coherence.py`, `inheritance.py`,
    `laws.py`, `measure.py`, `nsm.py`, `nsm_audit.py`, `orthogonality.py`, `projection.py`, `relations.py`
    (`states`), `restrictions.py`, `senses.py`, `store.py` (`_STATE_NAMES`, `create`'s `states` and
    `masks_encoding`); `scripts/lexicon_rebuild_discovery.py`, `scripts/lexicon_word_coherence.py`;
    `GSE/lexicon/definitions.py` (`VERSION`) and the readers named under R10; `bank_laws.json` and
    `prime_profiles.json` (the authored word `"empty"`: read as Null, left as authored).
  - Exists: the bit is 8 and the hex mask digit encodes it; `"SILENT"` is the state token in `relations.states` and
    the artifact metadata; 5,515 known SILENT cells in the 2026-11-27 receipt.
  - Does: rename in code, comments, receipts' census keys and artifact metadata; keep bit 8 so stored masks still
    decode; remove the "0 is explicit absence" wording (`cells.py`, `orthogonality.py`, `store.py`) and state the
    F242.7 criterion in `cells.py`. Bump `VERSION` only if a reader depends on the state names: `grep -rn "SILENT\|states" GSE/lexicon GSE/lexical_evidence.py GSE/api`
    decides, and the result is recorded in the commit.
  - Satisfies: "Null is decided, not unresolved", "A unipolar bank has three values", "The artifact names the fourth
    value Null".
  - Tests: changed, the 14 test files outside `tests/_archive` that name SILENT: `test_lexicon_authored_laws.py`,
    `test_lexicon_identities.py`, `test_lexicon_inheritance.py`, `test_lexicon_measure.py`,
    `test_lexicon_nsm_completeness.py`, `test_lexicon_obligations.py`, `test_lexicon_orthogonality.py`,
    `test_lexicon_population_admission.py`, `test_lexicon_population_closure.py`,
    `test_lexicon_population_coherence.py`, `test_lexicon_rebuild_round.py`, `test_lexicon_sense_collapse.py`,
    `test_lexicon_source_lenses.py`, `test_lexicon_store.py`.
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexicon_*.py`.
  - Depends: 1.1.
- [ ] 2.2 The informational-zero rule of F243.5 as the only zero warrant.
  - Touches: `nsm.py` (rule 8: `completeness_zeros`, `expressible_banks`, nsm.py:578-710, the `completeness_zeros`
    and `completeness_withheld` fields, the module docstring); `tests/test_lexicon_nsm_completeness.py`;
    `orthogonality.py` (`orthogonal`, `write`, `apply`, `apply_settlement`); `laws.py` and `bank_laws.json` (the
    zero-writing laws by role: `MODIFIER_HEADS_NO_SUBSTANTIVE`, `VERB_HEADS_NO_SUBSTANTIVE`,
    `OPERATOR_HEADS_NO_SUBSTANTIVE`, `TIME_PLACE_HEADS_NO_SUBSTANTIVE`, `MODIFIER_LACKS_INDEPENDENT_OBJECTNESS`);
    `inheritance.py` (`KIND_OF = POS | NEG | ZERO`, the families that carry zeros: `hypernym`, `instance_hypernym`,
    `similar_to`); `scripts/rebuild_lexicon.py` (`warrant_classes`, the `law` class).
  - Exists: at M0 the `law` class decides 1,253,450 known zeros; `orthogonality.write` writes 0 where the content
    states are eliminated and 0 and Null remain; the approved root and zero rows are a separate source (3.6). The
    valency censor's 79,780 zeros (audit E7) are not in the live code: `valency_absence` is named only in the
    docstring of `GSE/lexicon/valency.py`.
  - Does: (1) remove NSM rule 8; (2) produce the re-audit table of every other zero source: each row gives the
    cells the source writes at M0, the derivation it records, and the warrant it cites, so that he can rule W10; the
    task writes no disposition for a row; (3) a check that every written 0 carries a recorded warrant (G1).
  - Satisfies: "No zero for every noun", "The reviewed zero table".
  - Tests: removed `tests/test_lexicon_nsm_completeness.py`; changed `tests/test_lexicon_orthogonality.py`,
    `tests/test_lexicon_authored_laws.py`, `tests/test_lexicon_inheritance.py`; new `tests/test_lexicon_zero_warrant.py`.
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexicon_orthogonality.py tests/test_lexicon_authored_laws.py tests/test_lexicon_inheritance.py tests/test_lexicon_zero_warrant.py`.
  - Depends: 2.1; his ruling W10 for the laws and the carried zeros (item 1 and item 3 do not wait).
- [ ] 2.3 Intensity: NUMBER as a relative position (G2).
  - Touches: new `number.py` (the position record and the check that a position sits only on a bank where words
    are rankable and whose cell is nonzero and decided); `store.py` (`Entry.hierarchy`, the check at store.py:210,
    the `definition_states.hierarchy` column); `GSE/api/encoder.py` (`_encode_definition_primitives`, the HIER_PLUS and
    HIER_MINUS markers); `GSE/lexicon/modifier_hierarchy.py` (the 11-position scales); `scripts/load_intensity_ground_truth.py`
    and `data/external/intensity_ground_truth.json` (levels -3 to +3).
  - Exists: an integer level per bank, compiled to HIER markers by the encoder; numeric scales; levels in the ground
    truth file. Thesis S9 names these magnitudes as not part of GSE.
  - Does: NUMBER is stored as G2's order position and never as a cell. The positions come from the sources G2 lists
    (F255): `modifier_hierarchy.py`'s scales (INTENSITY, QUANTITY, CERTAINTY, FREQUENCY), `sentence_architecture.md`'s
    hierarchy, F096 and F098, `LEXICON_BASIS_CONTRACT.md:39-47`, and the human-ordered scales of `scalar-adj`
    (crowd, demelo, socal), read as order only. `scripts/load_intensity_ground_truth.py` is the reader of the same
    local sources (scalar-adj DeMelo, Crowd and Wilkinson, and SO-CAL) and not a source of its own [reading, not his words]. A scale sits on the bank its words share, read from their own cells
    (BIG for size words, GOOD for evaluative ones); no source assigns a bank value. The encoder reads a position;
    two degree-ranked words have equal cells and different positions. The levels (-3 to +3) that loader writes to
    `intensity_ground_truth.json` are read as order only, never as a magnitude.
  - Satisfies: "Tired and exhausted", "A level is an order, not a count", "Huge is a multiplier in size".
  - Tests: new `tests/test_lexicon_number.py`; changed `tests/test_lexicon_store.py`,
    `tests/test_GSE_lexicon_modifier_hierarchy.py`, `tests/test_GSE_api_encoder.py`.
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexicon_number.py tests/test_lexicon_store.py tests/test_GSE_lexicon_modifier_hierarchy.py tests/test_GSE_api_encoder.py`.
  - Depends: 1.2; his ruling W1 on §a (through 1.2).
- [ ] 2.4 Positive-warrant check: a signed value with no positive source is reported as missing a positive warrant
  (F204); both halves of F242.1 in the check's comments.
  - Touches: `measure.py` (new `missing_positive_warrant`, a field of `receipt`); `scripts/rebuild_lexicon.py`
    (`warrant_classes`).
  - Exists: `warrant_classes` already names, per decided cell, its class (stated, profile derivation, law, lens, NSM,
    stated identity, root row, obligation, admitted rule, inherited default, consequence of defaults).
  - Does: report, per warrant class, the decided +1 and -1 cells. A cell forced by an obligation has a positive
    warrant (F251.11) and is counted as present. A consequence of defaults has one at interpolated standing (an inherited positive root, F219, F220)
    [reading, not his words], and is counted as present under that standing; task 3.9 re-bases the check on ledger
    chains.
  - Satisfies: "Exclusion alone does not define", "Exclusion encodes a significant amount".
  - Tests: changed `tests/test_lexicon_measure.py`.
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexicon_measure.py`.
  - Depends: 2.1.
- [ ] 2.5 Negation and opposition apart (F243.12).
  - Touches: `nsm.py` (the chart mapping `_EXACT`, `_ADAPTED`, `_METADATA`; the reading of "n't", "can't" and "don't
    want"), `nsm_text.py`, `laws.py`; `cells.py` (`NEGATIVE_POLES`).
  - Exists: the chart gives a negative pole as a sign on the positive bank (bad gives GOOD -1); NOT is written from
    the chart's NOT, DON'T and CAN'T exponents.
  - Does: a check that each of the 14 negative poles is written only as -1 on its positive bank, and that NOT is
    written only from a negation exponent and never as the opposite of a word.
  - Satisfies: "Love and hate".
  - Tests: new cases in `tests/test_lexicon_nsm_content.py`.
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexicon_nsm_content.py`.
  - Depends: 2.1.
- [ ] 2.6 GOOD is Null on a noun whose own definition states no evaluation (F251.5, F255).
  - Touches: `laws.py` and `bank_laws.json` (a default relation by role, with its guard and its veto); `cells.py`
    (the Null value, task 2.1); `orthogonality.py` (kept: the rule is not a zero); `scripts/rebuild_lexicon.py`
    (`warrant_classes`, the decision entry).
  - Exists: no rule writes GOOD Null on a noun. F234 refused the noun GOOD-0 law, which wrote 0; `bank_laws.json`
    holds laws that exclude evaluation from size descriptors (`EVALUATOR_EXCLUDES_SIZE`,
    `SIZE_DESCRIPTOR_EXCLUDES_EVALUATION`) and none that writes GOOD Null on a noun; feeling nouns carry their feeling's valence by their own definition (F173.1).
  - Does: a default relation (rule kind default, result standing interpolated) whose guard is a noun base word whose own definition has no positive
    warrant for GOOD (+1 or -1) in its evidenced members (F057, F173.1, F255), closing GOOD to Null with the rule as its decision entry (G1). A noun whose
    definition states GOOD (`hatred`, F173.1) is a veto of the rule and keeps its own value. The rule names the one
    bank GOOD; it does not state any other bank as evaluative. The sentence scale is not touched: it may assign GOOD to a noun in a
    sentence ("you're a good dog"), and that assignment is a sentence-scale result, never written to the lexicon.
  - Satisfies: "GOOD for dog is Null", "The sentence scale may assign GOOD".
  - Tests: new `tests/test_lexicon_evaluative_null.py` (the rule, its veto and the guard); changed
    `tests/test_lexicon_authored_laws.py`.
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexicon_evaluative_null.py tests/test_lexicon_authored_laws.py`.
  - Depends: 2.1.
- [ ] 2.7 Checkpoint M2, after 2.1 to 2.6.
  - Run: the method with `<cp>` = `m2a` after 2.1 alone, then `m2` after 2.4.
  - Check, m2a: every count of the round census equals M0's under the new name (a pure rename moves nothing).
  - Check, m2: the receipt reports known `0`, `bits` and `residual` against M0 by zero source; the cells of NSM
    rule 8 are reported on their own, and the other sources' direction is not asserted until W10 is ruled;
    `conflict` does not rise; the cell census is unchanged by NUMBER (task 2.3); the receipt lists the signed cells by
    warrant class as task 2.4 reports them; the number of nouns whose GOOD the rule of task 2.6 closes to Null, and of
    its vetoes, are reported on their own.
  - Depends: 2.1 to 2.6; his ruling W1 on §a (through 2.3).

## 3. Propagation and standing

- [ ] 3.1 Closure kept; add the cold-against-incremental replay check.
  - Touches: `closure.py` (`close`; new `replay`), `relations.py`, `restrictions.py` (kept).
  - Exists: `close` is order-independent by construction and `tests/test_lexicon_inheritance.py` has
    `test_the_result_does_not_depend_on_the_order_of_links_or_relations`; no check compares a cold closure with an
    incremental one.
  - Does: `replay(state, relations, scopes)` closes the full relation set from the opening state, and closes the same
    set in two orders and in two halves, and returns whether the masks are equal; the round receipt records it.
  - Satisfies: "Order does not matter", "A conflict names its causes".
  - Tests: changed `tests/test_lexicon_population_closure.py`.
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexicon_population_closure.py`.
  - Depends: 2.1.
- [ ] 3.2 Standings: add "proposed", weakest-premise-governs and a consumer-declared set of accepted standings.
  - Touches: `inheritance.py` (`STATED`, `PROPOSED`, `Settlement`, `settle`), `lineage.py` (`Lineage`, `trace`),
    `store.py` (`values`, `masks`, `from_round`).
  - Exists: links carry `stated` or `proposed`; cells are known or interpolated; `store.values(conn, entry_id,
    layer)` reads a layer.
  - Does: a result's standing is the weakest of its premises' (known over interpolated over proposed); a proposal is
    never a premise; the readers take the standings they accept and never accept a proposal.
  - Satisfies: "A default stays interpolated", "A proposal is not built on", "The weakest premise governs".
  - Tests: changed `tests/test_lexicon_inheritance.py`, `tests/test_lexicon_lineage.py`, `tests/test_lexicon_store.py`.
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexicon_inheritance.py tests/test_lexicon_lineage.py tests/test_lexicon_store.py`.
  - Depends: 2.1.
- [ ] 3.3 Default with a veto.
  - Touches: `admission.py` (`Verdict`, `stage`, `judge`, `_children`, `admission_round`, `discover`), `coherence.py`
    (`Candidate`, `Evidence`, `evidence_on`, `near_miss_conjunctions`).
  - Exists: a candidate relation with counterexamples is narrowed by `_children` (specialised to the types that
    separate confirmations from contradictions, SW 16.6) or logged as a finding; a relation's confirmation needs
    witnesses from two families sharing no dataset; the runner admits without a validation step, and at M0 none was
    admitted.
  - Does: a relation with a known counterexample is admitted as a default whose scope excludes exactly the
    counterexample readings, each recorded as an exception entry (G4) confirmed from observations only; an admitted
    relation enters as a proposal and is not built on until a validation record (symbolic or common-sense) exists.
  - Satisfies: "Usually good, sometimes violated", "Candidate, not rule", "Agreement alone writes nothing".
  - Tests: changed `tests/test_lexicon_population_admission.py`, `tests/test_lexicon_population_coherence.py`.
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexicon_population_admission.py tests/test_lexicon_population_coherence.py`.
  - Depends: 3.2, 3.9; his ruling W1 on §a (through 3.9).
- [ ] 3.4 Independence by lineage; the two-dataset condition as a gate on which relations may narrow, never a value
  (the thesis's `[synthesis]`; F243.11 is "I think you should be able to figure it out").
  - Touches: `coherence.py` (`datasets`, `disjoint_masks`, `identity_family`, `_independent`,
    `_confirming_witnesses`, `Settlement.confirming_roots`).
  - Exists: independence is decided by a table of which source families share a dataset (`usas+framenet`,
    `verbnet+usas`), which has no source (audit E6).
  - Does: two observations are independent when their ledger lineages (G4) share no root; the table is removed.
  - Satisfies: "Same evidence twice", "Candidate, not rule".
  - Tests: changed `tests/test_lexicon_population_coherence.py`.
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexicon_population_coherence.py`.
  - Depends: 3.9; his ruling W1 on §a (through 3.9).
- [ ] 3.5 Inheritance: carry what a hub's own definition states, as a default, vetoed by a member's own evidence.
  - Touches: `inheritance.py` (kept: `FAMILIES`, `Graph`, `carry`, `settle`, `SYNONYMY`, `_equalize`);
    `wiktionary_binding.py` (`_align`, `Taxonomy`, the `aligned` family: kept or removed per W12); `identities.py`
    (kept as the spelling-to-base-word link only); `obligations.py` (kept, F251.11); `extensions.py` (`from_binding`,
    `resolve_identities`, `join_classes`); `scripts/wiktionary_alignment_audit.py` (new, written by the audit unit).
  - Exists: hub carry as a default with a veto is built and tested (`tests/test_lexicon_inheritance.py`); the
    editor-link unique-ancestor alignment writes 46,559 `aligned` edges (the 2026-11-26 binding receipt) and no quote
    asks for it; the obligation mechanism cites F073's "semantic sudoku" passage, thesis Principle 6.9, and F251.11
    rules a forced obligation a positive warrant; `inheritance.SYNONYMY` gives the lemmas of one WordNet synset one
    meaning in the known layer.
  - Does: (1) keep or remove `_align`, `Taxonomy` and the `aligned` family as he rules W12, after he reads the audit
    `docs/verification/2026-12-01-wiktionary-alignment-audit.json`, which changes no code; (2) keep `obligations.py`
    (F251.11); (3) restrict `identities.py` and `extensions.resolve_identities` to the form-of and
    alternative-spelling link of task 1.3 (F252); (4) state in `inheritance.py` that `SYNONYMY` stands as identity of
    encoding between distinct base words, each lemma of a synset its own base word, and is never a fold (F252.c). No
    module is removed before its ruling.
  - Satisfies: "A rule struck for putting a prime on every person", "A member's own evidence vetoes the carry",
    "Lemmas of one synset are different words with one encoding".
  - Tests: changed `tests/test_lexicon_inheritance.py`, `tests/test_lexicon_wiktionary_binding.py`,
    `tests/test_lexicon_obligations.py` (kept) and `tests/test_lexicon_identities.py` (changed to the link only).
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexicon_inheritance.py tests/test_lexicon_wiktionary_binding.py tests/test_lexicon_obligations.py tests/test_lexicon_identities.py`.
  - Depends: 1.3; his rulings W1 on the rest of §b and W12.
- [ ] 3.6 The root table and the reviewed zero table as sources: what remains.
  - Touches: `GSE/curation/external_sources/wordnet_hierarchy.py` (`ROOT_ROWS`: 109 rows, 95 writing, 12 WITHDRAWN,
    2 STRUCK; `writing_rows`, `RootRow`, `chart_prime_links`); `scripts/rebuild_lexicon.py`
    (`wordnet_root_observations`, `ROOT_ROW_RULE`).
  - Exists: every row has a status and warrant; only the sourced or approved rows write; each is a stated observation
    confined to the root synset's own readings and reaches a kind as an interpolated default;
    `tests/test_GSE_curation_external_sources_wordnet_hierarchy.py::TestRootRows` and
    `tests/test_lexicon_rebuild_round.py::test_only_the_writing_root_rows_become_stated_observations_on_their_own_readings`
    pin it.
  - Does: (1) key each row's observation to the base words that collapse the root synset's readings, as a ledger
    observation (family `wordnet`, root `wordnet_root:<synset>:<bank>`); (2) the 38 APPROVED_ZERO rows carry to every kind
    under their hub, as defaults with a member's own evidence as veto (F252.b); (3) no row is added, struck or changed.
  - Satisfies: "The reviewed zero table", "A rule struck for putting a prime on every person".
  - Tests: changed `tests/test_GSE_curation_external_sources_wordnet_hierarchy.py`, `tests/test_lexicon_rebuild_round.py`.
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_GSE_curation_external_sources_wordnet_hierarchy.py tests/test_lexicon_rebuild_round.py`.
  - Depends: 3.9; his ruling W1 on §a (through 3.9) for item 1.
- [ ] 3.7 Source lenses with declared competence; USAS with FrameNet corroboration (F233).
  - Touches: `projection.py` (`load_sources`, `project`, `LensOutput`), `guards.py` (kept).
  - Exists: the lenses write restrictions keyed by reading id; ratings write nothing; the USAS contracts with
    FrameNet corroboration are tested in `tests/test_lexicon_usas_verb_contracts.py`.
  - Does: nothing but follow 1.2: a lens observation is a ledger observation of a reading, and the base word takes it
    through its `members`.
  - Satisfies: "Dog and cat", "Hatred" (the authored laws `OWN_AFFECTIVE_FEELING`, `FEELING_NOUN_HEAD` and
    `SIGNED_FELT_VALENCE_DOMAIN` of `bank_laws.json` carry a feeling noun's valence, F173.1).
  - Tests: changed `tests/test_lexicon_source_lenses.py`, `tests/test_lexicon_authored_laws.py`.
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexicon_source_lenses.py tests/test_lexicon_usas_verb_contracts.py tests/test_lexicon_authored_laws.py`.
  - Depends: 1.2, 3.9; his ruling W1 on §a (through 1.2).
- [ ] 3.8 Censors admissible only if spine-sourced and plural-preserving; a model-authored or a priori constraint
  does not gate.
  - Touches: new `censors.py` (`admissible`); `coherence.py` (`censor`, `_near_misses`); `admission.py`
    (`_plurality`); `laws.py` (`_boundaries`: the authored silences).
  - Exists: `coherence.censor` builds a negative constraint; the principle is a comment in `admission.py`.
  - Does: `admissible(censor, ledger)` holds only when the censor is derived from an observed near-miss in the
    ledger and leaves the space plural; any other censor is recorded as unverified and gates nothing.
  - Satisfies: "An authored censor".
  - Tests: new `tests/test_lexicon_censors.py`.
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexicon_censors.py`.
  - Depends: 3.9; his ruling W1 on §a (through 3.9).
- [ ] 3.9 The ledger (G4): observations and derivations with premise lineage, so every value carries its warrant.
  - Touches: new `ledger.py`; `coherence.py` (`Observation`, `Derivation`, `Conflict`); `closure.py`
    (`Derivations`); `lineage.py` (`Lineage`); `senses.py` (`Sense.roots`, `Sense.standing`); `store.py`
    (the `ledger` table, `cell_warrants`).
  - Exists: the observation and derivation records, the removal record of every closure, the lineage of inherited
    values and the artifact's per-cell warrant. Nothing joins them into one record per decided cell.
  - Does: build the G4 ledger from them, append-only, with `premises` pointing at earlier entries; report any
    narrowed cell with no entry and remove it from the build (F180).
  - Satisfies: "A value traces to observations", "A tail answer is a proposal", "A named disagreement",
    "A model answer without a rule is tossed".
  - Tests: new `tests/test_lexicon_ledger.py`; changed `tests/test_lexicon_store.py`.
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexicon_ledger.py tests/test_lexicon_store.py`.
  - Depends: 1.2; his ruling W1 on §a (through 1.2).
- [ ] 3.10 Checkpoint M3, after 3.1 to 3.9.
  - Run: the method with `<cp>` = `m3`.
  - Check: the replay of task 3.1 is true; every decided cell has a ledger chain ending in observations (the count
    of cells with none is 0, and the cells removed for having none are listed); `decided_by_warrant` is reported by
    class as before; `rounds[-1].discovery.admitted` may rise (a counterexample no longer blocks a default) and each
    admitted relation is a proposal with its vetoes listed; `inputs.obligations` is reported
    (the mechanism stays, F251.11); `conflict` is 0 or named.
  - Depends: 3.1 to 3.9; his ruling W1 on §a (through 3.9).

## 4. Senses and selection

- [ ] 4.1 The load-bearing sameness test and marginal retraction.
  - Touches: `senses.py` (`evidence_masks`, `STATED_WARRANTS`, `LOAD_BEARING_WARRANTS`, `SOURCE_CLASSES`,
    `_confirmed`, `root_family`); new `retraction.py` (`effect`); `measure.py` (`rule_reach`).
  - Exists: a bank is load-bearing for a reading when its known cell is narrowed by a stated warrant, a law beyond
    the part-of-speech laws or an admitted rule; `Sense.standing` is "confirmed" or "single"; `rule_reach` measures
    a rule's leave-one-out reach.
  - Does, in order (F252.f). (1) A bank is decided by warrant in a definition when its known cell is narrowed by a
    stated warrant (the existing `evidence_masks` test). (2) For each bank decided by warrant in at least two of a
    word's evidenced definitions, if they are not all the same on it, find the single input: the one evidenced
    definition whose removal leaves the bank the same across the rest. The test is a removal and a comparison and
    uses no count or threshold. (3) If exactly one definition is such, it is the single input of the bank and is
    handed to task 4.2 to be set aside; if none is, because two or more definitions disagree with the rest on the
    bank, no definition is set aside for it and the disagreeing definitions are homonyms (task 4.2). (4) A bank is
    load-bearing for a base word when it is decided by warrant and the same across its evidenced members, once the
    single inputs are set aside; taking the single input first and the load-bearing banks after it is what closes
    the circle of defining the one by the other. `effect(premise, ledger)` retracts one premise, recomputes the
    closure of the base word's members and returns one of withheld, no_consumer, narrowed, guarded, redundant,
    inactive (the TrialLedger vocabulary and no other); confirmed or single follows thesis 5.6b, with no number of
    members.
  - Satisfies: "Members differ on a bank that is not load-bearing", "Confirmed or single [synthesis]", "Retraction
    measures the effect", "The single input is not a count".
  - Tests: new `tests/test_lexicon_load_bearing.py` (a definition that alone breaks a bank is the single input; two
    that disagree with the rest give none; two definitions only give none); changed
    `tests/test_lexicon_sense_collapse.py`.
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexicon_load_bearing.py tests/test_lexicon_sense_collapse.py`.
  - Depends: 3.9, 1.2; his ruling W1 on §a (through 1.2).
- [ ] 4.2 The two-stage collapse, procedure.
  - Touches: `senses.py` (`collapse`, `collapse_word`, `_homonyms`, `_minimum_partition`, `SEARCH_BUDGET`, the module
    docstring at senses.py:11-17); `GSE/lexicon/senses.py` (`reading`, `_agreement`, `_possible`);
    `GSE/symbolic/clause_selection.py` (`_senses`, `_type`).
  - Exists: `collapse_word` groups by (lemma, pos); `_homonyms` finds the fewest groups with no two members
    interfering, under a budget of 200,000 nodes; a group of one evidenced member is an exception only when exactly
    one other group has two or more evidenced members; the runtime `reading` treats a sense of fewer than two members
    as an exception; at M0: 4 exceptions, 81 words with several senses, 96,099 evidence-free senses.
  - Does, in order. (1) Stage one, interference: each candidate definition's vector is its reading's known masks
    (`evidence_masks`). (2) The single input of task 4.1, for each bank that has one, is an out-of-variance exception
    (F173.2): it is set aside as noise (F248.2), kept as a record with the interfering banks named, not a base word,
    not shaping the core. (3) Two evidenced definitions of one (lemma, part of speech) that contradict on a
    load-bearing bank are two homonyms, each its own base word (F252.d); this includes two definitions alone. The
    grouping is by key, so the node budget and `_minimum_partition` are removed. (4) Stage two, equality: the evidenced
    definitions that do not contradict are one base word. (5) An evidence-free definition joins the core of its (lemma,
    part of speech) when that has one base word (F252.e); where it has several, the ruling does not say which core
    it joins, so it stays a named residual. (6) A part of speech with no evidenced definition still gets one base word
    (F252.e; F230, F167). (7) A bank on which the evidenced members of a base word differ and which is not
    load-bearing is Null by the rule of F243.10, with that rule as its decision entry. (8) The runtime reads
    `set_aside` from the artifact in place of the member count, and reads Null from the `null` list (task 4.5).
  - Satisfies: "Lock", "Both stages", "A single input is noise", "Two contradicting definitions are two homonyms",
    "An evidence-free definition joins the core", "A part of speech with no evidence still gets a base word", "Members
    differ on a bank that is not load-bearing".
  - Tests: changed `tests/test_lexicon_sense_collapse.py`, `tests/test_lexicon_senses_reader.py`,
    `tests/test_lexicon_word_sense_acceptance.py`.
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexicon_sense_collapse.py tests/test_lexicon_senses_reader.py tests/test_lexicon_word_sense_acceptance.py`.
  - Depends: 4.1, 1.2, 3.9; his ruling W1 on §a (through 1.2).
- [ ] 4.3 Grammar types the token, and the banks of a verb or an adjective, procedure.
  - Touches: new `GSE/lexicon/typed_constraints.py` (`typed_constraints(pos, role)`); composes with
    `GSE/symbolic/clause_selection.py` (`solve`, `_type`, `_np_head`), `GSE/symbolic/frame_selection.py`
    (`slot_type`, `clause_pattern`), `GSE/api/encoder.py` (`encode`, `_extract_dynamic_primitives`,
    `lexical_lookup`), and, from the builder, `laws.compile_laws`, `guards.scopes` and `closure.close`.
  - Exists: head laws by role (`bank_laws.json`) through `guards._role`, at the builder only; the lexicon reads an
    unknown word as `unknown` with no primitives (`tests/test_lexicon_store.py:166-167`), which stays: the word has no
    entry. Nothing gives the token a type at the sentence scale.
  - Does, in order. (1) For each token of the parsed `doc` that `solve` receives, read its UD `pos_` and its role
    from the encoder's syntactic map. (2) Open a one-row `cells.State` at `START`. (3) Map the part of speech to the
    guard facts `guards.scopes` already knows (VERB to `own_role=lexical_predicate`, ADJ to
    `own_role=modifier_property_only`); a noun is typed by its part of speech and by its role in the frame, the
    argument slot `frame_selection.slot_type` gives it, and no bank law is applied to it (F251.6: the florbles show
    that grammar and constraint propagation assign a role to a word that does not exist). (4) Select the relations of
    `laws.compile_laws()` whose guard holds and close the row with `closure.close`; each bank keeps the mask the
    closure leaves, and no bank is filled by this step. (5) Record the rule that narrowed each bank. (6) Hand the row
    to `solve` as the single virtual definition of the unknown word, so the frame and bearer constraints prune against
    it. (7) Number and inflection are read from the sentence and attach nothing to the base: `florbles` and `florble`
    are one base spelling.
  - Satisfies: "An unknown word arrives typed"; "The florbles": each unknown token is typed by grammar as a noun and
    an object and the two are related by size, with no definition read.
  - Tests: new `tests/test_lexicon_typed_unknown.py` (the florbles sentence, and verb and adjective cases) and
    changed `tests/test_clause_selection.py`. The assertion at `tests/test_lexicon_store.py:166-167` stays as it is.
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexicon_store.py tests/test_lexicon_typed_unknown.py tests/test_clause_selection.py`.
  - Depends: 2.1.
- [ ] 4.4 Sentence-side selection among base words, procedure.
  - Touches: `GSE/symbolic/clause_selection.py` (`solve`, `_senses`, `_frames`, `_arguments`); `GSE/symbolic/frame_selection.py`
    (`frame_hosts`, `surviving`); `GSE/lexicon/senses.py` (`read_senses(allowed=)`); `GSE/api/encoder.py`
    (`lexical_lookup(allowed=)`); `base_words.py` (`usage_prior`).
  - Exists: `solve` makes each content word a variable over its senses, removes values with no frame or bearer
    support to a fixpoint, ranks none, and never empties a domain; `tests/test_clause_selection.py` pins it.
    `GSE/symbolic/grounding.py:438` blocks a zero-attested synset in the HDC re-rank of type threads (task 4.6).
  - Does, in order. (1) For each content token, the candidates are the base words of its (lemma, pos); for an
    inflected spelling, the `spellings` rows give the base spelling first (task 1.3). (2) Order the candidates by the
    usage prior, the SUBTLEX count of their spelling (F251.7); the order decides only which candidate is checked
    first, and candidates that share a spelling share a count, so they have no order from it (W4). (3) Apply the
    frame, bearer and typed constraints (task 4.3) and remove values with no support, to a fixpoint (the existing
    loop). (4) One candidate left: selected. Several left: FLAGGED FOR AUDIT (F254). After the
    propagation of step (3), where the prior orders the legal candidates the most common is picked, and the result
    records the pick with the warrant `usage_prior`; the pick never applies before propagation and never to a candidate
    that step (3) removed. Where the prior gives them no order (W4), which is every case of one spelling and one part of speech until W4 is
    ruled, all stay and the result records them as tied. Part of speech is decided by grammar first, so the prior
    orders only base words within one part of speech. None left: the word stays unrestricted and is
    reported as abstained. (5) A candidate with no corpus attestation is not removed (F245.2); the receipt lists every
    selection that rests on a zero-attested base word for audit.
  - Satisfies: "A prior only orders", "A zero-attested reading is allowed and audited", "A prior picks only after
    propagation".
  - Tests: changed `tests/test_clause_selection.py`; new `tests/test_lexicon_selection_prior.py` (a pick carries the
    warrant `usage_prior` and can be listed; none is made before propagation or to a removed candidate).
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_clause_selection.py tests/test_lexicon_selection_prior.py`.
  - Depends: 1.3, 4.2, 4.3; his rulings W1 (§a, the rest of §b) and W4.
- [ ] 4.5 The runtime artifact in base-word form (G5).
  - Touches: `store.py` (`TABLES`, `create`, `write_entries`, `write_senses`, `sense_rows`, `from_round`,
    `write_artifact`, `acceptance`, `WITNESSES`); `native_records.py` (`records`, `validate`);
    `GSE/lexicon/definitions.py` (`VERSION`, `read_entries`, `runtime_lookup`); `GSE/lexicon/senses.py`
    (`read_senses`, `reading`, `_possible`); `GSE/lexical_evidence.py` (`_definition_evidence`, `lookup_lexeme`);
    `GSE/symbolic/clause_selection.py` (`_senses`, `_type`); `GSE/api/encoder.py` (`lexical_lookup`,
    `_lookup_lexeme`, `_encode_definition_primitives`).
  - Exists: tables `lexemes`, `definition_states`, `primitive_values`, `cell_warrants`, `source_observations`,
    `sense_residuals`, `word_senses`; `assignments` and `open` carry signs only, so Null and unresolved are not
    apart for a runtime reader; the artifact is written once, to a new file, and the active pointer is never touched.
  - Does: add the tables and fields of G5 (`base_words`, `spellings`, `modifiers`, `ledger`, `word_senses.null`);
    a consumer reads a Null bank as neither a sign nor an open constraint, and `clause_selection._type` and
    `GSE/lexicon/senses._possible` read the `null` list; the artifact writer and the readers move together and the
    format check follows task 2.1's decision; `native_records.validate` runs the runtime's own checks over the new
    rows.
  - Satisfies: "A spelling with several base words", "Null is not unresolved to the runtime", "The artifact names the
    fourth value Null", "A base word's cells", "A level is an order, not a count".
  - Tests: changed `tests/test_lexicon_store.py`, `tests/test_lexicon_senses_reader.py`,
    `tests/test_GSE_api_encoder.py`, `tests/test_clause_selection.py`, `tests/test_lexicon_word_sense_acceptance.py`.
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexicon_store.py tests/test_lexicon_senses_reader.py tests/test_GSE_api_encoder.py tests/test_clause_selection.py tests/test_lexicon_word_sense_acceptance.py`.
  - Depends: 1.2, 1.3, 2.1, 2.3, 3.9, 4.2; his rulings W1 (§a, the rest of §b).
- [ ] 4.6 The type-thread resolver: symbolic evidence decides, the margin is bounded, the attestation guard is an audit
  flag (F252.9, F253, F254).
  - FLAGGED FOR AUDIT (F254): the usage-prior pick below.
  - Touches: `GSE/symbolic/lexical_grounding.py` (the margin test at line 804 and the `INSUFFICIENT_CONTEXTUAL_SUPPORT`
    return); `GSE/symbolic/grounding.py` (`_COHERENCE_MARGIN` at line 179, `_synset_attested` at line 237,
    `_select_by_coherence`, `_hdc_overrides` and its guard at line 438).
  - Exists: the choice comes from type-thread overlap (`_jaccard`); a sense must beat the next by `_COHERENCE_MARGIN`
    (0.15) or `lexical_grounding` abstains and `_select_by_coherence` keeps the frequency-primary thread;
    `_hdc_overrides` skips a candidate whose synset has no SemCor count while the primary has one.
  - Does, in order. (1) The choice among senses stays the symbolic evidence, the type-thread overlap; nothing else
    assigns meaning. (2) `_COHERENCE_MARGIN` stays as a bounded rule that only separates a clear winner from a near-tie;
    it never assigns meaning, and it is not read for any load-bearing decision (F252.9). (3) In a near-tie, after
    propagation through grammar and syntax (task 4.4), the most common legal sense by the usage prior is picked and
    recorded with the warrant `usage_prior` (F254, flagged above); where the prior gives no order (W4) the result
    abstains as it does now. (4) `_synset_attested` stops vetoing: a candidate with no SemCor count is kept and the
    result carries an audit flag `zero_attested` (F245.2, F253); the flagged results are listed in the receipt.
    (5) Every `usage_prior` pick and every `zero_attested` flag is listed in the receipt, so he can audit and remove them.
  - Satisfies: "A prior picks only after propagation", "He went to the bank", "A zero-attested reading is allowed and
    audited".
  - Tests: changed or new tests of `lexical_grounding` and `grounding` (the existing
    `tests/test_lexical_grounding_constructions.py` and the grounding tests it sits with) and
    `tests/test_lexicon_selection_prior.py`: a zero-attested reading is kept and flagged; a near-tie is picked with
    `usage_prior` and not before propagation; a clear winner is not touched.
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexical_grounding_constructions.py tests/test_lexicon_selection_prior.py`.
  - Depends: 4.4; his ruling W4 for the pick (the flag and the margin do not wait).
- [ ] 4.7 Checkpoint M4, after 4.1 to 4.6.
  - Run: the method with `<cp>` = `m4`, then `store.acceptance` over the written artifact (the six WITNESSES through
    `GSEEncoder`, never the active pointer).
  - Check: base words per (lemma, part of speech) are reported for `lock`, `go` and `went`, and the number of base
    words is a result with no constant in the code that fixes it (`grep -n "SEARCH_BUDGET" GSE/curation/lexicon_builder/senses.py`
    finds nothing); `exceptions` is the count of set-aside single inputs and each names its interfering banks; two contradicting
    definitions are reported as two base words;
    `readings_in_a_sense` still equals `inputs.readings`; in the witnesses, `lock` still has several candidates; the
    `florbles` witness is still without a definition and its tokens carry the type grammar gives them (task 4.3).
  - Also: the list of `usage_prior` picks and of `zero_attested` flags (task 4.6) is in the receipt.
  - Depends: 4.1 to 4.6; his rulings W1 and W4.

## 5. Measurement and discipline

- [ ] 5.1 Each round measured: H, the census, reach by rule; every number reported with its domain and unit.
  - Touches: `measure.py` (`receipt`, `census`, `joint`, `rule_reach`), `inventory.py` (`manifest`, `digest`).
  - Exists: the receipt names its cohort by digest; after task 1.2 its unit changes.
  - Does: the receipt carries `unit` and `domain` (the cohort digest, the unit, the layer); no SemCor-measured
    constant (0.528, 43%, about 3%, about 28 times, 73.3%) is cited as a constant of this lexicon.
  - Satisfies: "A measured number", "A count names its unit".
  - Tests: changed `tests/test_lexicon_measure.py`.
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexicon_measure.py`.
  - Depends: 1.2; his ruling W1 on §a (through 1.2).
- [ ] 5.2 Unresolved decisions reported with a named reason as identified, abstained or wrong, apart.
  - Touches: `measure.py` (`receipt`); `senses.py` (`Word.residuals`: `FITS_SEVERAL_HOMONYMS`,
    `NO_EVIDENCE_SEVERAL_SENSES`); `coherence.py` (`Conflict`); `clause_selection.solve` (a domain left unrestricted).
  - Exists: the residual reasons and the conflicts exist; nothing counts them as the three outcomes.
  - Does: the receipt reports identified, abstained (each residual and each unrestricted domain, with its reason)
    and wrong (each conflict with its causes) as three separate counts.
  - Satisfies: "Three outcomes reported apart".
  - Tests: changed `tests/test_lexicon_measure.py`, `tests/test_lexicon_rebuild_round.py`.
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexicon_measure.py tests/test_lexicon_rebuild_round.py`.
  - Depends: 4.4; his rulings W1 and W4 (through 4.4).
- [ ] 5.3 Disagreements recorded per word, per bank and per source or rule (the `i` and `you` finding is one).
  - Touches: `coherence.py` (`Conflict`, `closure_conflicts`).
  - Exists: a conflict names its reading, bank, roots, rules and restrictions.
  - Does: the subject of a conflict is the base word where the cell is a base word's; nothing else changes.
  - Satisfies: "A named disagreement".
  - Tests: changed `tests/test_lexicon_population_coherence.py`.
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexicon_population_coherence.py`.
  - Depends: 3.9; his ruling W1 on §a (through 3.9).
- [ ] 5.4 Hubs ordered by reach over the IS-A genealogy and the relations between banks.
  - Touches: `measure.py` (new `hub_order`; uses `_components`, `rule_reach`), `inheritance.py` (`Graph`).
  - Exists: `docs/verification/2026-11-27-rebuild-hub-reach.json` records a hub reach; no committed script writes it.
    Model hub teaching is deleted.
  - Does: `hub_order(graph, relations)` orders hubs by kappa, as F243.13 does, over the IS-A genealogy and the
    relations between banks (his "Both"); how the two graphs combine into one order is not stated in his words or the
    thesis, so the receipt reports the kappa of each graph and the combination used; a hub's value is never set by it.
  - Satisfies: "Order, not author".
  - Tests: changed `tests/test_lexicon_measure.py`.
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexicon_measure.py`.
  - Depends: 3.1.
- [ ] 5.5 Repairs only as symbolic rules or a post-assignment cleanup; a word-specific fit is refused.
  - Touches: none; a review of each task's diff.
  - Satisfies: "A word-specific fit".
  - Check: the `reviewer`, given F124 and the diff, reports no change that names one word.
  - Depends: each task's diff.
- [ ] 5.6 The tail, typed in and typed out, on the residual only; its answer is a candidate that passes the rules
  unless a specific reason warrants an exception (F243.1); no mass model call. Planned only after the bulk is measured.
  - Touches: new `tail.py`; `ledger.py` (the proposal entry).
  - Exists: `tail.py` does not exist; no model call is in the build.
  - Does: `tail.ask(residual)` takes a typed record of one residual cell and its remaining domain and returns a typed
    answer, recorded as a derivation of kind proposal; the runner does not import it.
  - Satisfies: "A tail answer is a proposal", "No model at scale", "A model answer without a rule is tossed".
  - Tests: new `tests/test_lexicon_tail.py` (with a fake model: the number of calls equals the number of residual
    cells asked, and the round runner does not import `tail`).
  - Check: `.venv/bin/python -m pytest -q -p no:randomly tests/test_lexicon_tail.py`.
  - Depends: 3.9, 5.2, checkpoint M4; his ruling W1 and those M4 waits on.
- [ ] 5.7 The consistency baseline: one baseline throughout, no claim of accuracy.
  - Touches: `scripts/rebuild_lexicon.py` (`provenance_of_code`); `inventory.py` (`digest`).
  - Does: every checkpoint receipt names the sha256 of the file `data/lexicon_builder/rebuild/cohort.jsonl` in
    `code.sha256`; a change of cohort is a new baseline, so M0 is run again and says so.
  - Satisfies: "A measured number".
  - Check: `python3 -c "import glob,json; print(len({json.load(open(f))['code']['sha256']['data/lexicon_builder/rebuild/cohort.jsonl'] for f in glob.glob('docs/verification/*-m*-round.json')}))"`
    prints 1. It fails when two checkpoints of one baseline name different cohort files.
  - Depends: 0.2.
- [ ] 5.8 The pointer follows the build with no publish cycle (F203: "just set the pointed and stop this nonsense
  'publish' cycle").
  - Touches: `data/lexicon_active.json` (now `lexicon_builder/2026-11-12/sparse-release-022-senses6.db`);
    `GSE/curation/lexicon_builder/__pycache__/teaching.cpython-314.pyc`.
  - Does: when the artifact of task 4.5 is written, `data/lexicon_active.json` is set to it, and no publish step
    stands between the two. The copy limit ("at most three copies") is cited to F219 in the record the retired plan
    carried and the audit could not verify it (design.md, carried-over table), so no check is made on it. The stale
    `teaching.cpython-314.pyc` is deleted by hand.
  - Check: `test ! -e GSE/curation/lexicon_builder/__pycache__/teaching.cpython-314.pyc; echo $?` prints 0, and
    `cat data/lexicon_active.json` names the artifact of task 4.5.
  - Depends: 4.5.
- [ ] 5.9 Checkpoint M5, after 5.1 to 5.8.
  - Run: the method with `<cp>` = `m5`.
  - Check: the receipt names its unit and cohort digest; identified, abstained and wrong are three separate counts;
    `hub_order` is present; the checkpoint numbers M0 to M5 are read side by side with each unit named.
  - Depends: 5.1 to 5.8; his rulings those tasks wait on.

## 6. Housekeeping on the record

- [ ] 6.1 Docstrings and strings that point to the retired change are repointed to this one.
  - Touches: `GSE/curation/lexicon_builder/__init__.py`, `GSE/curation/lexicon_builder/bank_laws.json`,
    `docs/program/BUILD_SPEC.md`, and the tests `test_lexicon_obligations.py`, `test_lexicon_source_lenses.py`,
    `test_lexicon_population_admission.py`, `test_lexicon_population_closure.py`, `test_lexicon_wiktionary_binding.py`,
    `test_lexicon_population_coherence.py`, `test_lexicon_store.py`, `test_lexicon_inheritance.py`.
  - Satisfies: none; a record check.
  - Check: `grep -rIl "rebuild-lexicon-symbolic-closure" . --exclude-dir=.git --exclude-dir=.venv --exclude-dir=archive`
    lists exactly `AGENTS.md`, `docs/verification/2026-11-30-openspec-plan-audit.md` and
    `openspec/changes/build-lexicon-from-core-thesis/tasks.md` (this check names it). Each of the other files it
    listed before the task, including `bank_laws.json`, is repointed.
  - Depends: none.
