# Design: the lexicon the core thesis describes

## Authority

1. Rohan's words, the founder record F001-F255 (`docs/program/LEXICON_FOUNDER_WORDS_2026-10-24.md`). The later
   F-number governs where two differ. Pasted "Heads up" notes are context, not his claims.
2. `GSE_CORE_THESIS.md` (`~/Projects/rohan-vinaik.github.io/papers/Core Documents/GSE/`), written from that record.
   Part IX lists what a rebuild must satisfy (R1-R30); this design has one section for each. Its `[synthesis]`
   passages are the writer's and not his words; a section that rests on one says so.
3. The code, for what exists, and the audit `docs/verification/2026-11-30-openspec-plan-audit.md` for the BUILT /
   CONTRADICTS / MISSING statements below. `docs/THEORY.md` is known-invalid and is not used.

This is a plan, not a build (F241: "we're working on theory, not build instructions"). F250 approved making it
concrete ("Sounds good to me. Let's do it"): each task names the code it touches, the scenarios it satisfies, its
check and its dependency. Nothing here launches a model at scale (F175, F177, F180). The rulings the plan still waits
for are in the section Rulings the plan waits for; no task decides one. Things he has ruled to leave for later are in
the section Recorded for later; no task builds them now.

FLAGGED FOR AUDIT (F254). After symbolic constraint propagation through grammar and syntax, if more than one legal
sense remains, the resolver may pick the most common legal sense by the SUBTLEX usage prior. His words: "Flag it REALLY
big in the thesis, so we never forget and I can audit and remove it if I don't like it...but we can occasionally allow
it to pick the most common sense. It is NOT the main decider, it comes AFTER we do the symbolic constraint propagation
through grammar/syntax...but after that, we can pick the most common legal/possible sense". It never applies before
propagation and never to an illegal sense. Each such pick is recorded with the warrant `usage_prior`, so it can be
listed and removed. Where it lives: R8, task 4.4 and task 4.6. The bound (F252.9): a metric may "JUST resolve that
specific ambiguity" and is never load-bearing logic.

Module paths are under `GSE/curation/lexicon_builder/` unless a path is given in full. Each section gives the
requirement and its sources, then the code: what exists and is consistent, what contradicts it and must change, and
what is missing. Part G states the record shapes the tasks build to.

## Part A. The representation

### R1. The basis (thesis 2.1, 2.6; F076, F098, F125, F126, F242.5, F242.8, F243.2, F243.6, F244)
72 names; 14 opposite-pole pairs folded to the sign of one bank, giving 58 signed coordinates; HIER_PLUS and HIER_MINUS
set aside as the hierarchy modifier, giving 56 banks; NUMBER is the 73rd name, an operation outside the 56; INTENSITY
is a real bank among the 56.
- F125: "INTENSITY marks degree-bearing content; NUMBER holds relative strength".
- F126: "Yes, intensity encodes that there is a measure of intensity that is relevant. "Number" encodes what the
  intensity *is*".
- F243.6: "the "number" IS intensity. Scalar multiplier on the banks of the word's encoding in each bank, so the scalar is
  only for the banks that are genuinely representative of the hierarchy of words in only the banks in which the words
  are rankable by hierarchy."
- F244, asked whether INTENSITY is a real bank or only the multiplier stored somewhere: "On your opern question--the
  former". The count is 56.
- F243.2, asked whether HIER_PLUS and HIER_MINUS leave the 56 banks because they are operator metadata ("Yup"): HIER is "a way to keep it in balanced ternary while also encoding the actual meaning, preserving scale and
  scope". Reverse-polish encoding of the lexicon is "not now".
- No relation between the INTENSITY bank and the scalar is stated beyond these quotations, and the plan adds none.
- Exists: `cells.py` `BANKS` (56) and its bipolar set (`START` at cells.py:29); `prime_profiles.json` with 72 profiles
  (HIER_PLUS and HIER_MINUS among them) and `bank_laws.json`. Both JSON files carry
  `basis_id: GSE_LEXICAL_72_SIGNED_58_V1`; no code or test reads it.
- Contradicts: a degree level is stored as an integer per bank. `store.Entry.hierarchy` and
  `definition_states.hierarchy` hold `{"INTENSITY": 2}`, `store.write_entries` requires the bank decided nonzero, and
  `GSE/api/encoder.py` `_encode_definition_primitives` turns a level into HIER_PLUS or HIER_MINUS markers.
  `GSE/lexicon/modifier_hierarchy.py` holds four 11-position scales (-5 to +5) and
  `data/external/intensity_ground_truth.json` holds levels -3 to +3. Thesis S9 names these numeric magnitudes as not
  part of GSE.
- Missing: NUMBER as a relative position in any record (Part G, G2).

### R2. Four values, two statuses (thesis 2.2, 2.3; F118, F140, F242.2, F242.7)
+1, -1, 0, Null; or unresolved, or conflict. Null, 0 and unresolved are never conflated. F242.2: "Silent is empty.
Null. Not 0." F140: a bank confirmed silent "is not uncertain or an unresolved degree of freedom".
- Exists: `cells.py` keeps ZERO and SILENT as separate bits and has the decided / residual / conflict statuses
  (cells.py:1-6, 16).
- Must change: the code names the fourth value SILENT and describes 0 as "explicit absence" (F118's gloss); the value
  is Null, and 0 is "definitionally NOT relevant" (F242.7). The name is in `cells.py`, `coherence.py`,
  `inheritance.py`, `laws.py`, `measure.py`, `nsm.py`, `nsm_audit.py`, `orthogonality.py`, `projection.py`,
  `relations.py`, `restrictions.py`, `senses.py`, `store.py`, `scripts/lexicon_rebuild_discovery.py` and
  `scripts/lexicon_word_coherence.py`; `"empty"` (the authored word for it) is in `bank_laws.json` and
  `prime_profiles.json`; 14 test files outside `tests/_archive` name it. The artifact writes it into `builder_metadata` (`states`,
  `masks_encoding`), and the runtime accepts an artifact only when `builder_metadata.format` equals
  `GSE.lexicon.definitions.VERSION` (`GSE.lexicon-builder/1`). Renaming the label is therefore a format change that
  the writer and the readers make together.

### R3. Legal values of a bank (thesis 2.2; F040, F242.7)
A bank with an opposite pole has +1, -1, 0 and Null. A bank without one has +1 or 0 (F040: "Use only 0/+1 for unpaired
primes (recommended)") and Null, which F242.7 defines for every bank. -1 is "the exact OPPOSITE of this word" (F242.7)
and exists only where an opposite pole does; that F040 and F242.7 agree on this is the thesis's reading `[synthesis]`.
- Exists: `cells.py:29` starts unpaired banks at {+1, 0, SILENT}.

## Part B. The unit and its modifiers

### R4. The base word is the unit (thesis 3.1, 3.2; F238, F239, F247.1, F251.1, F251.4)
Each distinct word is its own base word, "just the *base*, not every conjugated form of it" (F247.1). A spelling is not
an entry. F251.1 defines the term: ""Base words" are non-conjugated unique words ... Think half Ogden's Basic, half
Newspeak, but preserving the proper scope of non-jargon diction, a proper vocabulary." Jargon is outside the lexicon, and the criterion is his: jargon is what the jargon system handles, not the semantic banks: F168.4, "This is about resolving words as containing relational and grammatical meaning. Not specific jargon, which is handled with the jargon system. That's more handled on the sparse-wiki side of things, not here"; F251.1, "specific words, nouns/etc, that are better fit to Sparse-Wiki than definition as a representation in the semantic banks"; AGENTS.md, "World facts and world-affect belong to sparse-wiki". The jargon system exists in code: the validity lists of `GSE/nlp/spellcheck.py` (`validity_vocab`), `GSE/curation/personal_dictionary.py`, and the admit-by-exclusion path for an out-of-vocabulary jargon noun in `GSE/symbolic/narrative.py` (around line 591)
(R23). His assumption, "Wordnet is filled with either Jargon", is measured in `inventories.md` §a from the sources'
own labels, which are not the jargon system's lists and decide nothing. Multiword and hyphenated entries are recorded for later (Recorded for later, L1). Homonym collapse is only for one spelling's several definitions (R9). Synonyms are different base words, and
their relation is similarity between their vectors: "We literally, in some of the "vision"/"proof" packets, compute the
similarity of words mathematically. Synonyms are DIFFERENT words, not something to be collapsed." (F247.1). The
measure is not specified; the AGENTS.md rule that no cosine is the resolver holds. Inflected and derived forms are a
base word plus modifiers (F238, R5, R6).
- Exists: the reading (one source record, `inventory.Reading`) and, above it, a sense keyed by lemma and part of speech
  (`senses.collapse` groups `by_word[(lemma, pos)]`; `store.write_senses` writes `word_senses(lemma, pos, sense)`).
  `wiktionary_binding._target` binds a `form_of` or `alt_of` sense to its target lemma's readings in its own part of
  speech: one reading gives a stated identity edge (a known class, `_Classes`), several give an `IdentityObligation`
  that `identities.resolve` settles between rounds. `inheritance.SYNONYMY` gives the readings of one WordNet synset
  one meaning, and `inheritance._equalize` intersects their known masks.
- Must change: the lemma-and-part-of-speech key is the spelling-keyed unit F239 repudiates. A `form_of` sense of an
  inflected form is a reading of its own today; it becomes a spelling-to-base-word relation with a modifier (G5), so
  no reading of its own is needed for inflection: the base word is selected at the sentence scale (R8).
  `identities.py` stays only as this spelling-to-base-word link, for form-of and alternative spellings (F252), and it keeps every candidate row: the sentence scale selects among them (F198, F254) and the artifact never picks. An `alt_of` sense that is an alternative spelling is the same base word with another spelling
  (F251.4), and an abbreviation or initialism is "pointed back to the base" (F255): each becomes a
  spelling-to-base-word relation with no modifier (G5) and no reading of its own. An acronym, a clipping, an ellipsis and a
  pronunciation-spelling point back to the base word in the same way [reading, not his words]. A misspelling is corrected by
  SymbolicSpellCheck and is not mapped in the lexicon. A contraction is closed-class grammar and stays as it is. The
  other `alt_of` tags (the rest of `inventories.md` §b's list), `synonyms` and `hypernyms` are not inflection and keep
  their present handling.
- Each lemma of one WordNet synset is its own base word, with an encoding identical to the others' (F252.c).
  `inheritance.SYNONYMY` and `_equalize`, which give the lemmas of one synset one meaning in the known layer, stand as
  identity of encoding between distinct base words and never as a fold (F247.1: synonyms are different words).
- Missing: the base-word record and its relation to spellings (G2, G5).
- Not decided here: which source or sources enumerate base words, and whether a derived form such as `runner` is
  enumerated as a base word before a derivational modifier is ruled for it. That is `inventories.md` §a (W1).

### R5. Inflection is a modifier on a base word (thesis 3.3, 3.4; F238, F242.3, F247.1, F251.2)
F242.3: "Conjugation doesn't exist, it's just the base word plus a few modifiers." Tense is a modifier of the base
word. F251.2 rules the inflection tags: plural, past, participle, gerund, third person, comparative and superlative
("those tags seem good"). Archaic verbiage is "a special type of "jargon" dictionary--it's not part of a live English
dictionary and grammar/conjugation": an archaic form is not a modifier of a base word and is kept out of the lexicon
and out of `spellings` (L2). An obsolete form goes with the archaic ones to the archaic dictionary [reading, not his words].
Agent, diminutive and feminine forms go to the derivation batches of `inventories.md` §c [reading, not his words].
A rare or nonstandard form stays in the live lexicon, labelled [reading, not his words]. A form tagged morpheme goes to the §c batches [reading, not his words].
Not ruled, and so not written: the form-of rows that carry none of the ruled tags (`inventories.md` §b, W1). How the sentence scale carries it (sentence_architecture.md:52, 58) and the pre-instantiated informational-zero
dimensions (Definition 3.4, sentence_architecture.md:66) are idea-dump origin (F210) and are not a
requirement.
- Exists: the runtime composes the word and sentence scales by bundling (`GSE/api/encoder.py:565-578`, thesis 4.1b).
  The sentence scale carries tense, aspect and mood as syntactic primitives (`GSE/scales/syntactic_structure.py`:
  `SyntacticPrimitive`, bank C), and `GSE/symbolic/expression.py` lifts a trace into atoms, operators and negations.
  `GSE/lexicon/similarity.py` `semantic_similarity` treats `ran` and `run` as cosine 1.0, which thesis S1 says is not
  used as a resolver.
  The tense and aspect carriers that exist are `encoder.MORPH_TO_TAM` (`Tense=Past`, `Tense=Pres`, `Aspect=Perf`,
  `Aspect=Prog`) and `syntactic_structure.MORPH_MAPPING` (`Tense=Past`, `Aspect=Perf`, `Mood=Inter`,
  `VerbForm=Part`). `GSE/nlp/morphology.py` resolves a comparative or superlative surface to a base and a
  `Degree=Cmp` or `Degree=Sup` feature by inverse orthographic processes gated by a WordNet grounding
  (`resolve_degree`), and a negating prefix by `resolve_negation`; its degree feature is recorded and no consumer
  rides it.
- Missing: the inflectional modifier record (G3) and the spelling-to-base-word relation (G5); sentence-scale
  carriers for plural and singular number, the gerund (`VerbForm=Ger`), and the comparative and superlative degree
  (none is in `MORPH_TO_TAM` or `MORPH_MAPPING`). F251.2 lets WordNet morphology, and `GSE/nlp/morphology.py` with
  it, link a spelling to its base only behind the guard of G5 (a second, independent statement) ("we have to REALLY be careful about this, make sure
  we're not letting wordnet slop launder into the lexicon"); `resolve_degree` and `resolve_negation` are not behind it
  today.

### R6. Modifiers (thesis 3.5-3.7; F243.2, F245.1, F098; sentence_architecture.md:35-45)
An inflected form is a base word plus modifiers (F242.3, F247.1). The hierarchy is a modifier (F243.2). A derivational
modifier writes cells (F245.1: `runner`, -er writes SOMEONE as the head). F251.3 provisionally accepts -er as such a
modifier, with these sources: the Wiktionary category "(agent noun)"; occupation and inhabitant nouns (from the categories "(occupation)" and "(inhabitant)" [reading, not his words]) and -or agent
nouns write SOMEONE as well; an instrument -er (`grinder`) is excluded. Other derivations are ruled in batches, each
drafted with its sources in a later unit (`inventories.md` §c, W1). Intensity is a relative position that changes
no bank's presence or sign (F098); numeric magnitudes (1.5, 10, 11-position scales) are not used (thesis S9). Left-to-right
chain resolution and `not very good` against `very not good` are idea-dump material, not binding; F247.2: "Both can
be true. It's just an idea dump, but the core idea should be relatively coherent across all the information I've
shared with you."
- Exists: sentence-scale handling of degree and negation in `GSE/symbolic/expression.py` (`sign_uptake`,
  `bind_degree_modifiers`, `_bound_intensifier`, `Negation`) and `GSE/lexicon/modifier_hierarchy.py`
  (`get_modifier_encoding`, the numeric scales named under R1). These are the idea-dump line the thesis does not make
  binding (F247.2); the plan changes none of them except where R1's contradiction reaches the artifact.
- Missing: the derivational modifier record (G3); no code writes a cell from an affix; the batches of §c.

## Part C. Selection and collapse

### R7. Grammar constrains meaning first (thesis 4.2-4.4; F014, F015, F018, F057, F167)
Part of speech and head type decide which banks apply; an unknown word arrives with a typed constraint set (the
florbles, F167). F251.6 gives the florbles as "an example of how words that *don't* exist can have a role assigned by
the grammar of the sentence architecture and constraint propagation": it is sentence-scale typing of a token with no
definition, and no rule about the head of a lexicon noun is planned from it.
- Exists: the sentence-scale harness, outside `lexicon_builder/`: `GSE/symbolic/clause_selection.py` `solve` (a
  sentence's sense selection as one constraint problem pruned to a fixpoint, over `word_senses`),
  `GSE/symbolic/frame_selection.py` (`clause_pattern`, `frame_hosts`, `slot_type`, `surviving`),
  `GSE/lexicon/senses.py` `read_senses(allowed=)` and `GSE/api/encoder.py` `lexical_lookup(allowed=)`. The head laws
  that part of speech selects are `bank_laws.json` (`MODIFIER_HEADS_NO_SUBSTANTIVE`, `VERB_HEADS_NO_SUBSTANTIVE`,
  `SUBSTANTIVE_HEAD_IS_ONE_HOT` for primes) through `guards.scopes`, at the builder only.
- Exists, and stays: `tests/test_lexicon_store.py:166-167` asserts that `florbles` is `unknown` with no primitives,
  which is right for the lexicon: the word has no entry. No code gives the token a type at the sentence scale.
- Missing: a mechanism that types an unknown token from the shape of the sentence, by its part of speech and its role
  in the frame, and lets part of speech type the banks of a verb or an adjective at the runtime (task 4.3).

### R8. Sentence-side selection, with a Zipf prior that only orders (thesis 4.5, 4.6; F197, F198, F242.4, F243.9, F245.2, F251.7)
Selection among base words is part of propagation, not a later stage (F198). F242.4: a "zipf-based usage filter for
each *sense* of each word" is "a recommendation engine-type way of ranking most probable matches to check first, NOT
a gloss to just let those fly in without being checked for correctness". F197 bans only a singular, monotonic,
frequency-defined main sense. F243.9: "usage prior can be allowed to stand in for now. We can work on the better
version when we have a working lexicon." F245.2: a zero-attested reading is allowed and audited; the SSL section 9.2
frequency block is not applied as a gate.

FLAGGED FOR AUDIT (F254). After symbolic constraint propagation through grammar and syntax, if more than one legal
sense remains, the resolver may pick the most common legal sense by the SUBTLEX usage prior. His words: "Flag it REALLY
big in the thesis, so we never forget and I can audit and remove it if I don't like it...but we can occasionally allow
it to pick the most common sense. It is NOT the main decider, it comes AFTER we do the symbolic constraint propagation
through grammar/syntax...but after that, we can pick the most common legal/possible sense". It never applies before
propagation and never to an illegal sense. Each such pick is recorded with the warrant `usage_prior`, so it can be
listed and removed. Where it lives: R8, task 4.4 and task 4.6. The bound (F252.9): a metric may "JUST resolve that
specific ambiguity" and is never load-bearing logic.
- Exists: `clause_selection.solve` removes values with no support and ranks none ("Elimination only: no definition
  is ranked"); it reads a sense's `_type` from SOMEONE. `GSE/symbolic/grounding.py` `_select_by_coherence` keeps the
  frequency-primary type thread unless a candidate beats it by `_COHERENCE_MARGIN`, and `_hdc_overrides` has a
  "Zipfian attestation" guard (`_synset_attested`, grounding.py:237, applied at grounding.py:438) that stops a
  zero-attested synset overriding an attested primary: that is the SSL section 9.2 block F245.2 says is not applied as
  a gate. `lexical_grounding.py:804` abstains (`INSUFFICIENT_CONTEXTUAL_SUPPORT`) when no sense beats the next by
  `_COHERENCE_MARGIN`.
- F253 and F254 rule the resolver (task 4.6). Its choice comes from symbolic evidence, the type-thread overlap.
  `_COHERENCE_MARGIN` stays as a bounded rule: it never assigns meaning, and where two senses have nearly the same
  evidence the usage prior may pick the most common legal one, as flagged above (F254). `_synset_attested` stops being
  a veto and becomes an audit flag, so a never-tagged reading is allowed and audited (F245.2).
- The source of the usage prior is SUBTLEX (F251.7: "Yup"), read by `measure.subtlex_counts` from the SUBTLEX column
  of `data/external/concreteness.csv`: one count per spelling, for 39,954 spellings, the only SUBTLEX data in the
  repository. Part of speech is decided by grammar first [reading, not his words], so the prior orders only the base words of
  one spelling and one part of speech; a count per spelling gives those the same figure, so it orders spellings and
  does not by itself order them: ties are recorded as tied (W4). F254's pick of "the most common legal sense" needs
  an order among the senses of one spelling, so it waits on W4 for its source.
- Missing: the prior, the check order (thesis Definition 4.7, `[synthesis]`), the selection of a base word as part of
  `solve`.

### R9. Records collapse into base words by coherence (thesis 5.1-5.7; F167, F168.1, F173.2, F230, F235.4, F242.3, F248.2, F252.d, F252.e, F252.f)
Interference produces each candidate definition's vector; equality across the load-bearing banks decides which
candidates are one base word (F168.1, F235.4, F242.3). No count, threshold or vote. F252 rules the cases:
- A bank is load-bearing when it is decided by warrant and the same across the word's evidenced definitions, once a
  single input that breaks coherence is set aside (F252.f; F235.4, F173.2, F248.2). The single input of a bank is the
  one evidenced definition whose removal leaves the bank the same across the rest. It is not a count. If no one
  definition is such, because two or more disagree with the rest on the bank, those definitions are two homonyms, not
  noise (F252.d).
- Two definitions that contradict on a load-bearing bank are two homonyms, each its own base word (F252.d).
- An evidence-free definition joins the word's core. A part of speech with no evidenced definition still gets one base
  word (F252.e; F230, F167). Where its part of speech has several homonyms the ruling does not say which core it joins, and it stays a named residual.
- Members of a base word that differ on a bank that is not load-bearing give Null there (F243.10).
- Exists: `senses.collapse` calls `collapse_word` for each (lemma, pos); `_homonyms` and `_minimum_partition` find the
  fewest groups with no two members interfering (a load-bearing bank where their known states share no state), under
  `SEARCH_BUDGET = 200_000` nodes; `evidence_masks` gives each reading's evidence and load-bearing banks;
  `Sense.standing` is "confirmed" or "single". `GSE/lexicon/senses.py` `reading` reads a sense of fewer than two
  members as an exception (`len(s.get("members", ())) >= 2`).
- Must change: interference alone decides; equality over the load-bearing banks is not applied, and the module
  docstring calls equality brittle (senses.py:11-17). `collapse_word` sets an evidenced group of one aside as an
  exception only when `len(cores) == 1` and a core has `>= 2` evidenced members; the rule is the single input of a
  bank, with no count. The `SEARCH_BUDGET` guard is a node budget with no source. The runtime `reading` repeats the
  member count.
- Missing: the two stages together, the set-aside of a single input as noise (F248.2), and the join of an
  evidence-free definition to the core.

### R10. The output is a concept vector (thesis 5.9, 5.10; F167)
F167: "an encoded vector of the concept of what the word represents". That an incomplete vector keeps its unresolved
domains and fabricates no value is the thesis's own Definition 5.10 `[synthesis]`, from `cells.py:1-6`.
- Exists: `cells.py` masks keep unresolved domains. `store.write_artifact` writes the runtime artifact; its tables
  are `lexemes` (one row per reading), `definition_states` (masks, `known_masks`, `hierarchy`), `primitive_values`,
  `cell_warrants`, `source_observations`, `sense_residuals` and `word_senses`. The runtime reads them in
  `GSE/lexicon/senses.py`, `GSE/lexicon/definitions.py`, `GSE/lexical_evidence.py`, `GSE/symbolic/clause_selection.py`
  (`_senses`) and `GSE/api/encoder.py`.
- Must change: the artifact is keyed by the sense, not the base word (R4). Its `word_senses.assignments` and `open`
  hold only the signs -1, 0 and +1 and leave out a bank whose mask allows SILENT, so a runtime reader cannot tell a
  Null cell from an unresolved one: `GSE/lexicon/senses.py` `_possible` reads a bank no sense speaks to as every
  sign, and `clause_selection._type` reads SOMEONE 0 as "something" with Null absent from its domain.
- Missing: the NUMBER scale position in the artifact (G2) and a stored Null (G5). The thesis fixes only that
  composition of the scales is part of it (F243.8).

## Part D. Warrant

### R11. Every value carries its warrant (thesis 1.3; F176, F180)
- Exists: `coherence.Observation` (reading, bank, states, family, root, generalizes) and `coherence.Derivation`
  (reading, bank, states, rule, premises); `closure.Derivations` (the row, bank, removed states and relation of every
  removal); `lineage.Lineage` (where each inherited value came from); `coherence.Conflict`; the artifact's
  `cell_warrants` and `source_observations`.
- Missing: one persisted record that joins them per decided cell, with premise lineage down to observations (G4);
  `ledger.py` does not exist.

### R12. A model's answer is never the warrant (thesis 1.6, 7.23; F078, F119, F148, F175-F180, F243.1)
F180: "If some addition doesn't have a rule behind it or a direct warrant from the underlying NLP data sources we have,
then it gets tossed." A tail model takes typed input on the residual only; its answer is a candidate that must pass
the rules unless a specific reason warrants an exception (F243.1).
- Exists: no model call in the build; hub teaching is deleted (F235.2). `teaching.cpython-314.pyc`, an untracked,
  git-ignored file, is in `__pycache__`.
- Missing: the tail with the F243.1 exception; `tail.py` does not exist.

### R13. Signed values need a positive warrant; zeros are derived; no mass or template zeros (thesis 2.12, 6.5, 6.7, 6.8; F184, F194, F195, F204, F234, F236, F237, F243.3, F243.5, F251.11)
A sign is written only on a positive warrant (F204). A 0 is written only by F243.5's rule. The one table of zeros is
the reviewed zero table he approved (F236, F237: "yes, agree with your read"). F194: "Others should NOT be
automatically filled in with zeros." A cell forced by an obligation has a positive warrant (F251.11: "Yes, that's a
core part of this"), so a signed value forced by one is not reported as missing a positive warrant (task 2.4).
- Exists: `orthogonality.py` (`orthogonal`, `write`, `apply`, `apply_settlement`, `silence_warrants`) and `nsm.py`
  rule 8 (`completeness_zeros`, `expressible_banks`, nsm.py:578-710) write zeros. The root table and the reviewed zero
  table exist: `GSE/curation/external_sources/wordnet_hierarchy.py` `ROOT_ROWS` holds 109 rows,
  of which `writing_rows()` returns 95 (13 SOURCED_CHART, 16 SOURCED_EXPONENT, 28 APPROVED_GLOSS, 38 APPROVED_ZERO);
  12 are WITHDRAWN and 2 are STRUCK and write nothing. `scripts/rebuild_lexicon.py` `wordnet_root_observations`
  reads them as stated observations confined to their own readings, and they reach a kind through inheritance as an
  interpolated default.
- Must change: NSM completeness zeros (`nsm.py` rule 8, `tests/test_lexicon_nsm_completeness.py`) set a bank an
  explication does not mention to 0; F243.3 (""Good" for "dog" is none, not 0", asked 0 or Null: Null) and F243.5 give the zero rule. Zeros carried
  along kind-of and similar_to have no source in the thesis.
- Class C risk / unsupported, not read to rule level (audit E7, tasks 5.1): zeros from POS head laws (1,253,536 cells:
  substantive banks of verb and adjective heads, SOMETHING of adjectives; 1,253,450 known cells of class `law` in the
  2026-11-27 receipt) and the valency censor's 79,780 zeros (not in the live code: `valency_absence` is named only in
  the docstring of `GSE/lexicon/valency.py`).
  Grounded only for adjectives (F057: "Can an adjective or adverb carry a "THING: +1" score? Of course not."). They
  are re-audited in task 2.2.
- Missing: the F243.5 rule as a check on every zero; a Null value in the root and zero tables (`RootRow.value` is
  -1, 0 or +1). Approved hub zeros carry to every kind under the hub, as defaults (F252.b), with the
  member's own evidence as veto (R19). A consequence of defaults is a positive warrant at interpolated standing, since a default carries an inherited
  positive root (F219, F220) [reading, not his words].

### R14. Null is written by decision (thesis 6.13, 2.2; F059, F140, F242.7, F243.3, F243.10, F251.5)
F242.7: Null is "neither relevant or not relevant, any confident assertion of meaning would be unhelpful, impossible to
do properly, or actively misleading, as ternary encoding does not encode intensity of information-theoretic
significance of information, so encoding anything would assign it more information-theoretic warrant than could
possibly be applicable". Absence of evidence alone leaves a cell unresolved; that is the thesis's reading (6.13)
`[synthesis]`. Asked whether GOOD for dog is 0 or Null, he answered: ""Good" for "dog" is none, not 0. Dog is not "good" as an inherent element of its encoding, but sentences *can* assign "good" to "dog" (see: "who's a good dog?")" (F243.3). That is, Null. Members that differ on a bank that is not load-bearing give Null (F243.10). F251.5 states the evaluative case as a rule:
"Good" is a bank that speaks to evaluative meaning, a dog is a dog. A dog CAN be good, if the sentence grammatical constraint architecture assigns that meaning (e.g. "you're a good dog"), but "dog" in isolation isn't good." GOOD is an evaluative bank: a noun is evaluative when its own definition states evaluation (F057: "'Satan' and 'Dog' do not have definitional value judgements. They might be *correlated* with 'bad' or 'good', but that is not an inherent part of their literal definition"; F173.1, option (c): feeling nouns carry their valence, "Be *very judicious about this"). GOOD on a noun needs a positive warrant from its own definition, and otherwise it is Null by this rule of his, not by absence of evidence; the sentence scale may assign it. This is not the GOOD-0 law refused in F234, which wrote 0.
- Exists: the bit that holds it (`cells.py`, as SILENT); authored silences in `bank_laws.json` (`"empty"`) under
  `laws._boundaries`; 5,515 known SILENT cells in the 2026-11-27 round receipt.
- Must change: the code and docstrings describe the value as proven silence and never a value (R2).
- Missing: the criterion as a rule, the F243.3 and F243.10 cases, the F251.5 rule (task 2.6), the admissible-censor route (F059).

## Part E. Propagation and standing

### R15. Domains start full; silence never narrows; closure is order-independent (thesis 6.14 `[synthesis]`; TrialLedger `coherence.py`, `THEORY_OF_THE_CASE.md`; F236)
F236 names TrialLedger as the working example of constraint propagation; the properties are the thesis's statement
of its code.
- Exists: `relations.py`, `closure.py`, `restrictions.py`.
- Missing: a cold-against-incremental replay check.

### R16. Rule kinds and result standings (thesis 6.15 `[synthesis]`; TrialLedger `coherence.py`, `THEORY_OF_THE_CASE.md`)
- Exists: known and interpolated standings in `inheritance.py` (`STATED`, `PROPOSED` on links, `Settlement`) and
  `lineage.py`; the rule kinds are not named in code.
- Missing: "proposed", "weakest premise governs", and "a consumer declares the standings it accepts".

### R17. A counterexample demotes a rule to a default and becomes its veto (thesis 6.16, 7.16, 7.17; F148, F183, F235.4)
F148: "A rule is valid even if its not perfect. Rules have exceptions." A rule with a counterexample is a default and
the counterexample is its veto. F183, in full: "Ah, yes, *constraint* propogation. When done right, it results in an
overly BROAD set of admission rules. It's like, you know, how "bad" means "good"? When I speak of constraint
propogation, it's only natural to see wide admission of spurious matches. That's how you know you're doing
"constraint" right". It is sarcasm: constraint propagation must not produce wide, spurious admission, so it agrees
with the no-threshold rule (thesis 1.5). That reading is the lead's `[synthesis]`; no rule is taken from F183.
- Exists: `admission.py` implements the Significance Weighting gate (`Reach`, `Verdict`, `stage`, `judge`,
  `admission_round`, `discover`): stated-fact confirmation, plurality, reach. `coherence.Candidate` and
  `coherence.censor` carry the counterexample sets.
- Must change: a candidate relation is proposed only when its exact counterexample set is empty ("Every time" means
  the counterexample set is empty, coherence.py docstring), and a counterexample only narrows or is recorded as a
  finding.
- Missing: the default-with-veto outcome.

### R18. Independence by lineage (thesis 6.2; F116, F171, F243.11, TLT:92-96)
F243.11 is "Not sure what this condition is, but I think you should be able to figure it out, no?". Reading the
two-dataset condition as a gate on which relations may narrow, never a value, is the thesis's `[synthesis]` (6.24).
- Exists: `coherence.py` counts two encodings of one observation once (`Observation.root`, the module function `coherence.settle`).
- Must change: the dataset-family witness rules in `coherence.py` (`datasets`, `disjoint_masks`, `_independent`,
  `_confirming_witnesses`) have no source (audit E6).

### R19. Inheritance carries what a hub's own definition states (thesis 6.19, 6.20; F041, F185, F219-F221, F235-F237)
A hub's definitional content reaches its members as a default through a reviewed rule, vetoed by a member's own
evidence; the external hierarchy is a jump-start (F219).
- Exists: `inheritance.py` (`FAMILIES`, `Graph`, `carry`, `settle`), `lineage.py`, `extensions.py`,
  `wiktionary_binding.py`; the root table as a source with a status on each row (R13).
- Open: the Wiktionary editor-link unique-ancestor alignment (`wiktionary_binding._align`, the `aligned` family,
  46,559 edges in the 2026-11-26 binding receipt) has no quote asking for it (audit E8); whether it stays is W12.
  He answered "Check first, but I think that might be okau" (F252.10), so W12 waits on the audit
  `docs/verification/2026-12-01-wiktionary-alignment-audit.json` (task 3.5).
  The word-level obligation mechanism (`obligations.py`) cites F073's "semantic sudoku" passage, which is thesis
  Principle 6.9, and F251.11 rules that a forced obligation is a positive warrant: it stays (W2 closed). `identities.py`
  stays only as the spelling-to-base-word link for form-of and alternative spellings (F252).

### R20. Cross-dataset stable relations are candidates (thesis 6.23; F101, F106, F108, F109, F112, F225)
Admitted only after symbolic or common-sense validation. TrialLedger `THEORY_OF_THE_CASE.md`:92-96: "Agreement alone
does not assign a value; supported constraints eliminate alternatives."
- Exists: `coherence.py` (candidate relations with witness, counterexample and unknown sets).
- Must change: agreement of independent sources settles a value in `coherence.py`.

### R21. A censor must be spine-sourced and plural-preserving (thesis 6.22, 7.21; F059, NS section 9)
- Exists: the principle in `admission.py`; `coherence.censor` builds a negative constraint.
- Missing: `censors.py` does not exist.

### R22. Disagreements are localised (thesis 6.24; F112, F148)
- Exists: conflict records in `coherence.py`, including the `i` and `you` record: SOMEONE +1 against the one-hot law (F088).

### R23. Definitional content only (thesis 1.2; F057, F115, F168.4, F251.1, F251.2; AGENTS.md)
Jargon and archaic forms are outside the live lexicon. JJargon is what the jargon system handles, not the semantic banks: F168.4, "This is about resolving words as containing relational and grammatical meaning. Not specific jargon, which is handled with the jargon system. That's more handled on the sparse-wiki side of things, not here"; F251.1, "specific words, nouns/etc, that are better fit to Sparse-Wiki than definition as a representation in the semantic banks"; AGENTS.md, "World facts and world-affect belong to sparse-wiki". The jargon system exists in code: the validity lists of `GSE/nlp/spellcheck.py` (`validity_vocab`), `GSE/curation/personal_dictionary.py`, and the admit-by-exclusion path for an out-of-vocabulary jargon noun in `GSE/symbolic/narrative.py` (around line 591). Archaic forms (F251.2) have their own dictionary (L2).
- Exists: ratings write nothing (`projection.py`). Dog and cat may be near-identical.

### R24. One self-consistent baseline (thesis 1.7; F144)
- Missing: any check.

## Part F. Measurement and discipline

### R25. Load-bearing: the sameness test, measured by marginal retraction (thesis 5.2, 5.5, 5.6, 6.17; F168.1, F168.2, F235.4, F243.10, F245.3)
F235.4, asked whether a bank counts as load-bearing "only when it's the same across a sense's evidenced members":
"Yes, but you should read the "significance weighting" paper before you decide on this". He names two failures: too
messy (a bank folded in despite overruling context) and too brittle (banks left empty although strong information
resolves them). The test is sameness across a sense's evidenced members, with exceptions recorded against the rule
(R17) and not all-or-nothing (that clause is the thesis's reading `[synthesis]`). F252.f settles the order of the test
and closes its circularity: a bank is load-bearing when it is decided by warrant and the same across the word's
evidenced definitions once a single input that breaks coherence is set aside, the single input being the one
definition whose removal leaves the bank the same across the rest (R9). Failing it gives Null (F243.10).
TrialLedger's marginal retraction, with the closed vocabulary withheld, no_consumer, narrowed, guarded, redundant,
inactive, measures a premise's effect (thesis 5.6, 6.17). "Confirmed" / "single" is the thesis's `[synthesis]` (5.5);
F245.3 is "IDK man, math answers it. "significance weighting" and the trialledger example", with no number of
members.
- Exists: `senses.py` standing "confirmed" / "single" (`_confirmed`, `root_family`); `measure.rule_reach` measures
  each rule's leave-one-out reach on its own scope.
- Missing: the sameness test and the marginal-retraction effect codes (withheld, no_consumer, narrowed, guarded,
  redundant, inactive).

### R26. Identified, abstained, wrong (thesis 6.18; TLT:166-167)
- Missing: the three outcomes reported separately.

### R27. Symbolic repair only (thesis 6.12; F124)
- Missing: any stated rule. A review check.

### R28. Measurements carry their domain (thesis 0.4, 7.5; SW section 13)
- Exists: `measure.py` (`joint`, `census`, `frequency_buckets`, `rule_reach`, `receipt`), run by
  `scripts/rebuild_lexicon.py`; its receipts name their cohort. After task 1.2 the counted unit changes from
  (lemma, pos) senses to base words.

### R29. Hubs in kappa order; model hub-teaching deleted (thesis 7.12, 7.12b; F235.2, F243.13)
F243.13: kappa is computed over "Both": the IS-A genealogy and the relations between banks.
- Exists: hub teaching is deleted (F235.2).
- Missing: the order over both graphs.

### R30. Positive warrant, and both halves of F242.1 (thesis 2.12; F184, F204, F242.1)
F242.1: "Exclusion ALONE does not encode meaning. But exclusion can and does encode a very significant amount of
meaning." The first half is the positive-warrant rule of R13 (F204, F184); the second is why confident zeros matter
(F195). The thesis's Proposition 7.7, that a vector of only 0 and Null is not a definition, is its `[synthesis]`; F184
and F204 do not say it, and it is not a requirement here.
- Missing: the check that a signed value has a positive warrant (task 2.4).

## Part G. Data contracts

The record shapes the tasks build to. Each is derived from the thesis. Where the thesis does not fix a detail it is
marked **implementer's choice, constrained by** the stated constraint. Field types are Python's; "mask" is the four-bit
cell mask of `cells.py` (+1 = 1, -1 = 2, 0 = 4, Null = 8).

### G1. Cell (thesis 2.2, 2.3, 2.6d, 5.6b, 6.15; `cells.py`, TrialLedger `coherence.py`)

| Field | Type | Meaning and invariant |
|---|---|---|
| `bank` | one of the 56 names in `cells.BANKS` | never one of the 14 negative poles, HIER_PLUS, HIER_MINUS or NUMBER |
| `mask` | 4-bit int | the values still legal; starts at `cells.START[bank]` (a bipolar bank: all four; a unipolar bank: +1, 0, Null) and only loses bits |
| `status` | decided, unresolved, conflict | derived from `mask`: one bit, several, none. Never stored apart from it |
| `standing` | known, interpolated, proposed | the weakest premise governs; a proposal is never a premise; a program never raises it |
| `confirmation` | confirmed, single, none | only for a bank that is load-bearing for the base word; no number of members is required (5.6b) |
| `entries` | tuple of ledger entry ids (G4) | non-empty for every cell whose mask is narrower than its start |

Invariants. A decided +1 or -1 has at least one ledger entry that is an observation of a positive statement or a
derivation by a rule with satisfied guards (F204). A decided 0 names the rule or approved row that derived the
orthogonality (F243.5, F236, F237). A decided Null names the decision (a censor, a rule or a ruling; F242.7). A
conflict names every cause. No other writer sets a bit.

### G2. Base word (thesis 3.1, 5.9, 5.10, 2.13-2.15)

| Field | Type | Meaning and invariant |
|---|---|---|
| `base_word_id` | str | **implementer's choice, constrained by**: deterministic from the evidence (`senses.py` numbers a word's senses by their least member reading id and the rule is kept); not a (lemma, part of speech) key; unique |
| `spelling` | str | the base spelling it is cited by; a label, never its identity |
| `pos` | str | one part of speech, as the source states it; a spelling's records of several parts of speech give several base words (F167) |
| `cells` | 56 cells (G1) | one per bank, in `cells.BANKS` order |
| `number` | map bank to position | only for banks where words are rankable by hierarchy; absent on a bank whose cell is 0 or Null (as `store.write_entries` already refuses a hierarchy on an undecided or zero base); changes no cell (F098, F243.6) |
| `load_bearing` | tuple of banks | the banks decided by warrant and the same across the evidenced members (F235.4) |
| `members` | tuple of reading ids | the readings (native source records) collapsed into it, with each marked evidenced or absorbed |
| `set_aside` | tuple of reading ids | out-of-variance readings, kept as records with the interfering banks named, never in `cells` (F248.2) |
| `usage_prior` | optional ordering key | orders the check and admits nothing (F242.4); its source is the SUBTLEX count of the base spelling (F251.7), which is per spelling (W4) |

A position in `number` is **implementer's choice, constrained by**: it is a place in an order among words ranked on
one bank (ties allowed), with no unit and no magnitude (F096, F098, thesis S9); it is not a count of HIER marks; it
is stored beside the cells and never as a cell. Its sources are the local research (F255): F096 ("many vs most vs
all") and F098 (the tired scale); the hierarchy of `sentence_architecture.md`; the scales of
`GSE/lexicon/modifier_hierarchy.py` (INTENSITY, QUANTITY, CERTAINTY and FREQUENCY, with their positions); NUMBER as
relative position on a bound scale (`docs/program/LEXICON_BASIS_CONTRACT.md:39-47`); and the human-ordered scales of
`data/external/scalar-adj/globalorder/data` (crowd, demelo, socal), with the learned scores of that dataset allowed
(F251.8: ""no statistics" is for the core thesis ... It doesn't mean that no information that used a form of
statistics at some point"). A source's numbers are read as order only, never as a magnitude. A scale sits on the bank
its words share (BIG for size words, GOOD for evaluative ones, and so on), which is read from the words' own cells;
no source assigns a bank value. Two degree-ranked words have
equal `cells` and different `number` (F248.1).

### G3. Modifier (thesis 3.3, 3.11; F238, F242, F242.3, F245.1)

| Field | Type | Meaning and invariant |
|---|---|---|
| `modifier_id` | str | **implementer's choice, constrained by**: stable and readable, e.g. `infl:past`, `deriv:-er:agentive` |
| `kind` | inflectional, derivational | the hierarchy modifier of F243.2 (HIER_PLUS and HIER_MINUS, R6) is a modifier of the base word that writes no cell; a degree-ranked word is a base word with its own `number` (G2). How the hierarchy modifier is recorded beside `number` is not stated by F243.2 or F098; task 2.3 records it as the position of G2 |
| `tags` | frozenset of str | the source's own tags that establish it (Wiktionary form-of tags, or the WordNet rule or exception it comes from) |
| `base_pos`, `result_pos` | sets of str | the parts of speech it attaches to and yields |
| `writes` | tuple of (bank, value, warrant) | derivational only. Each write names the source statement or the F-number that warrants it. An inflectional modifier has `writes == ()` (thesis 3.3) |
| `sentence_scale` | tuple of str | the sentence-scale features it carries, such as tense. Origin material (F210, F247.2); **implementer's choice, constrained by** the carriers that exist (R5); none exists for plural and singular number, the gerund, the comparative and the superlative |
| `ruling` | F-number or none | `deriv:-er:agentive` has F245.1 and F251.3 (provisional): it writes (SOMEONE, +1) as the head, for the Wiktionary "(agent noun)", "(occupation)" and "(inhabitant)" -er words and the "-or (agent noun)" words; an instrument -er is excluded |

Applying a modifier. F245.1 rules only that -er in `runner` writes SOMEONE as the head. That the applied form keeps
the base word's cells that rest on observations, and takes the laws of its own role, is the thesis's remark after
3.11 `[synthesis]`, not his statement. **Implementer's choice, constrained by** that remark (the valence of the base
is kept and the modifier writes the substantive head, "a different bank profile from a predicate head") and by
Principle 1.5: a write that meets a decided cell of another value is a named conflict, never
a choice. The verb-head-law zeros of the base (`VERB_HEADS_NO_SUBSTANTIVE`) rest on its role, so they do not carry to
a noun it becomes.

### G4. Ledger entry (thesis 1.3, 6.2, 6.15-6.17; `coherence.Observation`, `coherence.Derivation`, `closure.Derivations`)

| Field | Type | Meaning and invariant |
|---|---|---|
| `entry_id` | str | deterministic from the other fields; the ledger is append-only |
| `kind` | observation, derivation, exception | an exception is a counterexample recorded against a rule (F148) |
| `subject` | reading id or base word id | an observation is of a reading; a derivation may be of either |
| `bank`, `states` | bank name, mask | the states the entry leaves legal; an entry only narrows |
| observation: `family`, `root`, `generalizes` | str, str, bool | the dataset, the native record, and whether the source confines it to its own reading (as `coherence.Observation`) |
| derivation: `rule`, `rule_kind`, `premises` | str, strict, default or proposal, tuple of entry ids | `premises` are earlier entries, so the graph is acyclic and every chain ends in observations or reviewed rows |
| exception: `rule`, `confirmed_from`, `retracted` | str, tuple of observation ids, bool | confirmed from observations only, never from derivations (F235.4); retractable |
| `standing` | known, interpolated, proposed | the weakest premise governs |

The effect of an entry (withheld, no_consumer, narrowed, guarded, redundant or inactive) is computed by marginal
retraction at measurement and is not stored. The hand-defined rows (prime profiles, closed-class entries, the root
and zero tables) are observations with their own `family` and `root`, as `wordnet_root_observations` already writes
them. A tail answer is a derivation of `rule_kind` proposal with the typed input as its premises (F243.1).

### G5. Runtime artifact and the spelling relation (thesis 3.1, 3.2, 4.1b; `store.py`)

**Implementer's choice, constrained by**: the runtime accepts an artifact only when `builder_metadata.format` equals
`GSE.lexicon.definitions.VERSION`; the hex mask encoding (one digit per bank, Null as bit 8) is lossless and is kept;
every consumer named under R10 still reads one row per base word by spelling and part of speech; a Null cell is
stored apart from an unresolved one. The shapes:

| Table | Fields | Meaning |
|---|---|---|
| `base_words` | `base_word_id`, `spelling`, `pos`, `masks`, `known_masks`, `number` (JSON map), `standing` (JSON map), `load_bearing`, `members`, `set_aside` | one row per base word (G2) |
| `spellings` | `spelling`, `base_word_id`, `modifiers` (ordered JSON list of `modifier_id`), `via` | a surface string related to a base word and the modifiers that make it a form of it |
| `modifiers` | the fields of G3 | the modifier inventory the ruling on inventories.md §b and §c fixes |
| `ledger` | the fields of G4 | the append-only ledger |
| `word_senses` | as now, one row per base word (lemma is the base spelling, `sense` its ordinal), and a `null` list of the banks decided Null | what the runtime already reads, so consumers move one at a time |

Rules for `spellings`. A base spelling maps to its base words with an empty `modifiers`. An inflected spelling maps to
the base words of its source-stated base (its lemma and part of speech) with the inflectional modifier its source
statement gives; `via` names that statement: a Wiktionary form-of record whose tags include one of the ruled tags (R5)
and no archaic tag. An alternative spelling maps to the base words of its target with an empty `modifiers`, `via` its
alt-of record (F251.4); an abbreviation or initialism is mapped the same way (F255), and so are an acronym, a clipping, an ellipsis and a pronunciation-spelling [reading, not his words]; SymbolicSpellCheck is a candidate mechanism for relating alternative spellings ("made
for this, to some extent") and is not chosen. A form-of record tagged archaic or obsolete is not mapped (L2).

The guard on WordNet. A WordNet exception entry, a WordNet morphy rule or `GSE/nlp/morphology.py` may relate a spelling
to a base only when (1) an independent statement corroborates the relation, a Wiktionary form-of record for instance (the
base's existing as a WordNet lemma is not one: morphy already requires it) [reading, not his words], and (2) an audit
receipt records that relation with both of its sources. An exception form with no Wiktionary form-of has no second
source and is listed, not written. It is never a sole warrant
(F251.2). No spelling is mapped by a suffix rule written for the case (F180). A spelling that can name several base
words keeps every row; the sentence scale selects among them (R8) and the artifact never picks.

## Rulings the plan waits for

No task decides one of these. A task that depends on one says so.

| Id | The question | Tasks that wait |
|---|---|---|
| W1 | His rulings on `inventories.md`: §a which source or sources enumerate base words, given F251.1's definition, the jargon criterion and the measures of §a (he has not ruled); §b the rest of the inflectional set (the form-of rows that carry none of the ruled tags); §c the derivational affixes in batches, including the agent, diminutive, feminine and morpheme forms (-er is provisionally ruled, R6) | 1.2 (§a), 1.3 (the rest of §b), 1.4 (§c), and every task whose Depends line names it |
| W4 | How the base words of one spelling and one part of speech are ordered when the prior (SUBTLEX, F251.7) is a count per spelling; F254's pick of the most common legal sense needs this order, and until it is ruled ties are recorded as tied | 4.4, 4.6 |
| W10 | Which zero sources stand after the F243.5 re-audit: the table task 2.2 produces for the authored role laws and for zeros carried along kind-of and similar_to | 2.2 |
| W12 | Whether the Wiktionary editor-link unique-ancestor alignment (`wiktionary_binding._align`, `Taxonomy`, the `aligned` family; 46,559 edges in the 2026-11-26 binding receipt) is kept or removed; he said "Check first, but I think that might be okau" (F252.10), and the audit file `docs/verification/2026-12-01-wiktionary-alignment-audit.json` is for him to read first | 3.5 |

## Recorded for later

He has ruled these to be figured out and wired into the logic later. No task builds them now.

| Id | Item | His words |
|---|---|---|
| L1 | Multiword and hyphenated entries, to be handled in the word and sentence-scale logic | "a sort of nested object where two combined atomic words fit one hole. Genuine edge case worth handling, record it as something to figure out and wire into the logic, but that's for later" (F251.1) |
| L2 | The archaic dictionary: archaic and obsolete forms, kept apart from the live lexicon (its shape and keying are not stated) | "a special type of "jargon" dictionary--it's not part of a live English dictionary and grammar/conjugation" (F251.2) |

## Stated by the thesis, not a question

- The composition operation is part of the thesis (F243.8); the runtime bundles; which operation is correct is not
  his ruling.
- The better tie-break than the usage prior is for after a working lexicon exists (F243.9, R8).

## Carried over from the retired plan

Only items the audit classed GROUNDED or BUILT-AND-CONSISTENT, each with the F-number that grounds it.

| Item | Grounding |
|---|---|
| Sources are lenses with declared competence; ratings write nothing | F056, F115, F017, F018 |
| Relations between banks are the atoms; conjunctive propagation | F088, F067, F073 |
| Positive values need a positive root | F204, F184, F242.1 |
| Inheritance as TrialLedger defaults with defeaters; hub silence not carried | F219, F220, F041 |
| Root table with a status on each row; writes only if sourced or approved (in `wordnet_hierarchy.py`) | F235.1, F236, F237, F180 |
| Reviewed zero table, approved before install (the APPROVED_ZERO rows of `ROOT_ROWS`) | F236, F237, F194, F195 |
| USAS contracts with FrameNet corroboration | F233 |
| No noun GOOD-0 law | F234 |
| Feeling nouns carry their feeling's valence | F173.1 |
| Sentence-side selection is the same constraint logic | F198 |
| At least one sense for each part of speech present | F167 |
| A single input that breaks coherence is not a sense; it is set aside as noise | F173.2, F248.2 |
| Disagreement is investigated, not voted | F112 |
| Each round measured: H, census, reach | F222, F058 |
| Whole-population rounds, not per-definition | F222 |
| No model decides a hub value; hub teaching deleted | F175, F180, F235.2 |
| The pointer follows the build, no publish cycle; at most three copies | F203; F219 (cited, unverified in the audit) |
| The Wiktionary `form_of` as a relation of a conjugated form to its root | F238 |

## Ruled after the audit

Rulings made after the retired plan's audit, each with its place in this design.

| Ruling | F-number | Place |
|---|---|---|
| A base word is a non-conjugated unique word; jargon is outside the lexicon | F251.1 | R4, R23 |
| The inflection tags; archaic forms outside the lexicon; the WordNet guard | F251.2 | R5, G5 |
| -er is provisionally a derivational modifier writing SOMEONE | F251.3 | R6, G3 |
| An alternative spelling is the same base word | F251.4 | R4, G5 |
| GOOD is Null on a noun whose definition is not evaluative | F243.3; F251.5 | R14, task 2.6 |
| The florbles are sentence-scale typing of words that do not exist | F251.6 | R7, task 4.3 |
| SUBTLEX is the usage prior's source, ordering only | F242.4; F251.7 | R8, G2 |
| `scalar-adj` orderings, learned scores included, order NUMBER and never assign a bank value | F251.8 | G2, task 2.3 |
| A forced obligation is a positive warrant; `obligations.py` stays | F073; F251.11 | R13, R19 |
| Approved hub zeros carry to every kind under the hub, as defaults | F252.b | R13, task 3.6 |
| Each lemma of one WordNet synset is its own base word, with an identical encoding | F252.c | R4, task 3.5 |
| Two definitions that contradict on a load-bearing bank are two homonyms | F252.d | R9, task 4.2 |
| Evidence-free definitions join the word's core; a part of speech with no evidence still gets one base word | F252.e; F230, F167 | R9, task 4.2 |
| A bank is load-bearing when decided by warrant and the same across the evidenced definitions once a single input is set aside | F252.f | R9, R25, tasks 4.1, 4.2 |
| `identities.py` stays only as the spelling-to-base-word link | F252 | R4, task 3.5 |
| Jargon is what the jargon system handles (spellcheck validity lists, `personal_dictionary.py`, the admit-by-exclusion path in `narrative.py`), outside the semantic banks | F168.4, F251.1, F255 | R4, R23, `inventories.md` §a |
| A noun is evaluative when its own definition states evaluation; GOOD on a noun needs that positive warrant, else Null | F057, F173.1, F251.5, F255 | R14, task 2.6 |
| Abbreviations and initialisms point back to the base word; misspellings go to SymbolicSpellCheck's correction; contractions are closed-class grammar | F255 | R4, task 1.3 |
| The intensity hierarchy comes from the local research, and a scale sits on the bank its words share | F096, F098, F255 | G2, task 2.3 |
| An obsolete form goes with the archaic ones; agent, diminutive and feminine forms go to the derivation batches; a consequence of defaults is a positive warrant at interpolated standing; the guard's second source is an independent statement; the occupation and inhabitant categories are sources for -er; part of speech is decided by grammar before the prior | readings, not his words | R5, R13, G5, R6, R8 |
| The resolver's margin only abstains or defers to the prior; the zero-attestation guard is an audit flag; metrics are bounded | F252.9, F253, F254 | R8, task 4.6 |
| The usage prior may pick the most common legal sense after propagation, flagged for audit | F254 | R8, tasks 4.4, 4.6 |

## Appendix: dropped from the retired plan

Each is UNSUPPORTED or CONTRADICTS per the audit, and is not carried.

| Dropped item | Reason |
|---|---|
| Folding synonyms into one base word; "tired" and "exhausted" as one word | F247.1, F248.1 |
| "Definition-indexed" lexicon; the SENSE as the unit | Spelling-keyed unit; F239, F242.3 |
| "Agreement settles a value" | Thesis 1.5, 5.4; F225 |
| Senses by interference only; "Equal encodings SHALL NOT be required"; "equality withdrawn by F235" | F168.1, F235.4, F242.3; no F-number withdraws equality |
| "A zero records proven absence"; "explicit absence" as the zero warrant | F242.7, F243.5 |
| NSM completeness zeros (task 7.2, spec R7) and "replaces the Nov 27 ruling that wrote SILENT" | F243.3, F243.5, F194 |
| "SILENT is never a value" | F140, F242.2, F242.7 |
| "No sense ranked as a main sense" with no prior | F242.4, F243.9 |
| Counterexample set must be empty, with no default-and-veto | F148, thesis 6.16 |
| Confident zeros are censors carved from near-misses | F059 against F243.5; thesis Definition 6.4 |
| Valency-censor and POS head-law zero blocks (verbs), zeros carried along kind-of / similar_to | Thesis 6.8; ungrounded beyond adjectives (F057) |
| Wiktionary editor-link unique-ancestor alignment | No quote asks for it; the code stays until W12 |
| The eligibility rule for an evidence-free definition, "prime reading absorbs nothing", "one against a core of two or more" | No source; "two or more" is a count and F173.2 says a single input (that an evidence-free definition joins the core is ruled, F252.e) |
| The seven verdict names (`admission.VERDICTS`, admission.py:65-72); dataset-family witness rules; the "node budget" guard | Not the thesis's vocabulary; no source |
| The "went"/"go" acceptance mechanics | Agent-chosen |
| "F235 four corrections" attribution (NSM completeness zeros, senses by interference) | F235's four items are the root table, deleting model hub teaching, the zero-table form, and the sense test |
| Authority line "F001-F160" | Stale |
| "2.3% decided", "1.35 nonzero values", bit counts | Measurements of the old units |
