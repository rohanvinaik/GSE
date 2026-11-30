# Design: the lexicon the core thesis describes

## Authority

1. Rohan's words, the founder record F001-F249 (`docs/program/LEXICON_FOUNDER_WORDS_2026-10-24.md`). The later
   F-number governs where two differ. Pasted "Heads up" notes are context, not his claims.
2. `GSE_CORE_THESIS.md` (`~/Projects/rohan-vinaik.github.io/papers/Core Documents/GSE/`), written from that record.
   Part IX lists what a rebuild must satisfy (R1-R30); this design has one section for each. Its `[synthesis]`
   passages are the writer's and not his words; a section that rests on one says so.
3. The code, for what exists, and the audit `docs/verification/2026-11-30-openspec-plan-audit.md` for the BUILT /
   CONTRADICTS / MISSING statements below. `docs/THEORY.md` is known-invalid and is not used.

This is a plan, not a build (F241: "we're working on theory, not build instructions"). Nothing here launches a model
at scale (F175, F177, F180). No question is open.

Module paths are under `GSE/curation/lexicon_builder/`. Each section gives the requirement and its sources, then the
code: what exists and is consistent, what contradicts it and must change, and what is missing.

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
- Exists: `cells.py` `BANKS` (56) and its bipolar set (`START` at cells.py:29); `prime_profiles.json`.
- Must change: `prime_profiles.json` carries `basis_id: GSE_LEXICAL_72_SIGNED_58_V1` and decides 58 coordinates; F242.5
  gives 56 (thesis 2.1).
- Missing: the NUMBER scalar and the HIER modifier in any record.

### R2. Four values, two statuses (thesis 2.2, 2.3; F118, F140, F242.2, F242.7)
+1, -1, 0, Null; or unresolved, or conflict. Null, 0 and unresolved are never conflated. F242.2: "Silent is empty.
Null. Not 0." F140: a bank confirmed silent "is not uncertain or an unresolved degree of freedom".
- Exists: `cells.py` keeps ZERO and SILENT as separate bits and has the decided / residual / conflict statuses
  (cells.py:1-6, 16).
- Must change: the code names the fourth value SILENT and describes 0 as "explicit absence" (F118's gloss); the value
  is Null, and 0 is "definitionally NOT relevant" (F242.7).

### R3. Legal values of a bank (thesis 2.2; F040, F242.7)
A bank with an opposite pole has +1, -1, 0 and Null. A bank without one has +1 or 0 (F040: "Use only 0/+1 for unpaired
primes (recommended)") and Null, which F242.7 defines for every bank. -1 is "the exact OPPOSITE of this word" (F242.7)
and exists only where an opposite pole does; that F040 and F242.7 agree on this is the thesis's reading `[synthesis]`.
- Exists: `cells.py:29` starts unpaired banks at {+1, 0, SILENT}.

## Part B. The unit and its modifiers

### R4. The base word is the unit (thesis 3.1, 3.2; F238, F239, F247.1)
Each distinct word is its own base word, "just the *base*, not every conjugated form of it" (F247.1). A spelling is not
an entry. Homonym collapse is only for one spelling's several definitions (R9). Synonyms are different base words, and
their relation is similarity between their vectors: "We literally, in some of the "vision"/"proof" packets, compute the
similarity of words mathematically. Synonyms are DIFFERENT words, not something to be collapsed." (F247.1). The
measure is not specified; the AGENTS.md rule that no cosine is the resolver holds. Inflected and derived forms are a
base word plus modifiers (F238, R5, R6).
- Exists: the reading (one source record) and, above it, a sense keyed by lemma and part of speech (`senses.py`,
  `store.py`).
- Must change: the lemma-and-part-of-speech key is the spelling-keyed unit F239 repudiates. `form_of` of an inflected
  form is an interpolated edge between readings and becomes a fold into its base word.
- Missing: the base-word record and its relation to spellings.

### R5. Inflection is a modifier on a base word (thesis 3.3, 3.4; F238, F242.3, F247.1)
F242.3: "Conjugation doesn't exist, it's just the base word plus a few modifiers." Tense is a modifier of the base
word. How the sentence scale carries it (sentence_architecture.md:52, 58) and the pre-instantiated informational-zero
dimensions (Definition 3.4, sentence_architecture.md:66) are idea-dump origin (F210) and are not a
requirement.
- Exists: the runtime composes the word and sentence scales by bundling (`GSE/api/encoder.py:565-578`, thesis 4.1b).
- Missing: an inflection-as-modifier mechanism. The "sim 1.0" reading of `ran`/`run` as a cosine is not used.

### R6. Modifiers (thesis 3.5-3.7; F243.2, F245.1, F098; sentence_architecture.md:35-45)
An inflected form is a base word plus modifiers (F242.3, F247.1). The hierarchy is a modifier (F243.2). A derivational
modifier writes cells (F245.1: `runner`, -er writes SOMEONE as the head). Intensity is a relative position that changes
no bank's presence or sign (F098); numeric magnitudes (1.5, 10, 11-position scales) are not used (thesis S9). Left-to-right
chain resolution and `not very good` against `very not good` are idea-dump material, not binding; F247.2: "Both can
be true. It's just an idea dump, but the core idea should be relatively coherent across all the information I've
shared with you."
- Exists: nothing.
- Missing: the modifier system.

## Part C. Selection and collapse

### R7. Grammar constrains meaning first (thesis 4.2-4.4; F014, F015, F018, F057, F167)
Part of speech and head type decide which banks apply; an unknown word arrives with a typed constraint set (the
florbles, F167).
- Exists: the sentence-scale harness, outside `lexicon_builder/`.
- Missing: a mechanism that types an unknown word from the shape of the sentence and lets part of speech type the
  banks.

### R8. Sentence-side selection, with a Zipf prior that only orders (thesis 4.5, 4.6; F197, F198, F242.4, F243.9, F245.2)
Selection among base words is part of propagation, not a later stage (F198). F242.4: a "zipf-based usage filter for
each *sense* of each word" is "a recommendation engine-type way of ranking most probable matches to check first, NOT
a gloss to just let those fly in without being checked for correctness". F197 bans only a singular, monotonic,
frequency-defined main sense. F243.9: "usage prior can be allowed to stand in for now. We can work on the better
version when we have a working lexicon." F245.2: a zero-attested reading is allowed and audited; the SSL section 9.2
frequency block is not applied as a gate.
- Exists: nothing for the prior.
- Missing: the prior, the check order (thesis Definition 4.7, `[synthesis]`), the selection itself.

### R9. Records collapse into base words by coherence (thesis 5.1-5.7; F167, F168.1, F173.2, F235.4, F242.3, F248.2)
Interference produces each candidate definition's vector; equality across the load-bearing banks decides which
candidates are one base word (F168.1, F235.4, F242.3). At least one base word per part of speech present (F167). No
count, threshold or vote. A definition that contradicts the core on a load-bearing bank is an out-of-variance
exception (F173.2); F248.2, asked whether it becomes its own sense, stays attached as a flagged exception, or is set
aside, answered "Set aside as noise". It is not a sense and does not shape the core.
- Exists: `senses.py` forms senses by interference (a bank decided by a warrant leaves two masks sharing no state),
  keyed by lemma and part of speech.
- Must change: interference alone decides; equality over the load-bearing banks is not applied, and the module
  docstring calls equality brittle (senses.py:11-17).
- Missing: the two stages together, and the set-aside of an out-of-variance definition.

### R10. The output is a concept vector (thesis 5.9, 5.10; F167)
F167: "an encoded vector of the concept of what the word represents". That an incomplete vector keeps its unresolved
domains and fabricates no value is the thesis's own Definition 5.10 `[synthesis]`, from `cells.py:1-6`.
- Exists: `cells.py` masks keep unresolved domains. `store.py` writes the runtime artifact.
- Must change: the artifact is keyed by the sense, not the base word (R4).
- Missing: the NUMBER scale position in the artifact. The thesis fixes only that composition of the scales is part of
  it (F243.8).

## Part D. Warrant

### R11. Every value carries its warrant (thesis 1.3; F176, F180)
- Exists: `lineage.py` records where each inherited value came from; `closure.py` names the cause of every removal.
- Missing: an append-only ledger of observations and derivations; `ledger.py` does not exist.

### R12. A model's answer is never the warrant (thesis 1.6, 7.23; F078, F119, F148, F175-F180, F243.1)
F180: "If some addition doesn't have a rule behind it or a direct warrant from the underlying NLP data sources we have,
then it gets tossed." A tail model takes typed input on the residual only; its answer is a candidate that must pass
the rules unless a specific reason warrants an exception (F243.1).
- Exists: no model call in the build; hub teaching is deleted (F235.2). A stale `teaching.cpython-314.pyc` remains in
  `__pycache__`.
- Missing: the tail with the F243.1 exception; `tail.py` does not exist.

### R13. Signed values need a positive warrant; zeros are derived; no mass or template zeros (thesis 2.12, 6.5, 6.7, 6.8; F184, F194, F195, F204, F234, F236, F237, F243.3, F243.5)
A sign is written only on a positive warrant (F204). A 0 is written only by F243.5's rule. The one table of zeros is
the reviewed zero table he approved (F236, F237: "yes, agree with your read"). F194: "Others should NOT be
automatically filled in with zeros."
- Exists: `orthogonality.py` and `nsm.py` rule 8 write zeros.
- Must change: NSM completeness zeros (`nsm.py` rule 8, `tests/test_lexicon_nsm_completeness.py`) set a bank an
  explication does not mention to 0; F243.3 (""Good" for "dog" is none, not 0", asked 0 or Null, read as Null) and F243.5 give the zero rule. Zeros carried
  along kind-of and similar_to have no source in the thesis.
- Class C risk / unsupported, not read to rule level (audit E7, tasks 5.1): zeros from POS head laws (1,253,536 cells:
  substantive banks of verb and adjective heads, SOMETHING of adjectives) and the valency censor's 79,780 zeros.
  Grounded only for adjectives (F057: "Can an adjective or adverb carry a "THING: +1" score? Of course not."). They
  are re-audited in task 2.2.
- Missing: the F243.5 rule; the reviewed zero table, grounded and not built.

### R14. Null is written by decision (thesis 6.13, 2.2; F059, F140, F242.7, F243.3, F243.10)
F242.7: Null is "neither relevant or not relevant, any confident assertion of meaning would be unhelpful, impossible to
do properly, or actively misleading, as ternary encoding does not encode intensity of information-theoretic
significance of information, so encoding anything would assign it more information-theoretic warrant than could
possibly be applicable". Absence of evidence alone leaves a cell unresolved; that is the thesis's reading (6.13)
`[synthesis]`. Asked whether GOOD for dog is 0 or Null, he answered: ""Good" for "dog" is none, not 0. Dog is not "good" as an inherent element of its encoding, but sentences *can* assign "good" to "dog" (see: "who's a good dog?")" (F243.3). The thesis reads "none" as Null `[synthesis]`. Members that differ on a bank that is not load-bearing give Null (F243.10).
- Exists: the bit that holds it (`cells.py`, as SILENT).
- Must change: the code and docstrings describe the value as proven silence and never a value (R2).
- Missing: the criterion as a rule, the F243.3 and F243.10 cases, the admissible-censor route (F059).

## Part E. Propagation and standing

### R15. Domains start full; silence never narrows; closure is order-independent (thesis 6.14 `[synthesis]`; TrialLedger `coherence.py`, `THEORY_OF_THE_CASE.md`; F236)
F236 names TrialLedger as the working example of constraint propagation; the properties are the thesis's statement
of its code.
- Exists: `relations.py`, `closure.py`, `restrictions.py`.
- Missing: a cold-against-incremental replay check.

### R16. Rule kinds and result standings (thesis 6.15 `[synthesis]`; TrialLedger `coherence.py`, `THEORY_OF_THE_CASE.md`)
- Exists: known and interpolated standings in `inheritance.py` and `lineage.py`.
- Missing: "proposed", "weakest premise governs", and "a consumer declares the standings it accepts".

### R17. A counterexample demotes a rule to a default and becomes its veto (thesis 6.16, 7.16, 7.17; F148, F183, F235.4)
F148: "A rule is valid even if its not perfect. Rules have exceptions." A rule with a counterexample is a default and
the counterexample is its veto. F183, in full: "Ah, yes, *constraint* propogation. When done right, it results in an
overly BROAD set of admission rules. It's like, you know, how "bad" means "good"? When I speak of constraint
propogation, it's only natural to see wide admission of spurious matches. That's how you know you're doing
"constraint" right". It is sarcasm: constraint propagation must not produce wide, spurious admission, so it agrees
with the no-threshold rule (thesis 1.5). That reading is the lead's `[synthesis]`; no rule is taken from F183.
- Exists: `admission.py` implements the Significance Weighting gate (stated-fact confirmation, plurality, reach).
- Must change: a candidate relation is proposed only when its exact counterexample set is empty, and a counterexample
  only narrows or is recorded as a finding.
- Missing: the default-with-veto outcome.

### R18. Independence by lineage (thesis 6.2; F116, F171, F243.11, TLT:92-96)
F243.11 is "Not sure what this condition is, but I think you should be able to figure it out, no?". Reading the
two-dataset condition as a gate on which relations may narrow, never a value, is the thesis's `[synthesis]` (6.24).
- Exists: `coherence.py` counts two encodings of one observation once.
- Must change: the dataset-family witness rules in `coherence.py` have no source (audit E6).

### R19. Inheritance carries what a hub's own definition states (thesis 6.19, 6.20; F041, F185, F219-F221, F235-F237)
A hub's definitional content reaches its members as a default through a reviewed rule, vetoed by a member's own
evidence; the external hierarchy is a jump-start (F219).
- Exists: `inheritance.py`, `lineage.py`, `extensions.py`, `wiktionary_binding.py`.
- Must change: the Wiktionary editor-link unique-ancestor alignment and the obligation mechanism (`identities.py`,
  `obligations.py`) have no source (audit E8).
- Missing: the root table as a source with a status on each row (F235.1, F236, F237).

### R20. Cross-dataset stable relations are candidates (thesis 6.23; F101, F106, F108, F109, F112, F225)
Admitted only after symbolic or common-sense validation. TrialLedger `THEORY_OF_THE_CASE.md`:92-96: "Agreement alone
does not assign a value; supported constraints eliminate alternatives."
- Exists: `coherence.py` (candidate relations with witness, counterexample and unknown sets).
- Must change: agreement of independent sources settles a value in `coherence.py`.

### R21. A censor must be spine-sourced and plural-preserving (thesis 6.22, 7.21; F059, NS section 9)
- Exists: the principle in `admission.py`.
- Missing: `censors.py` does not exist.

### R22. Disagreements are localised (thesis 6.24; F112, F148)
- Exists: conflict records in `coherence.py`, including the `i` and `you` record: SOMEONE +1 against the one-hot law (F088).

### R23. Definitional content only (thesis 1.2; F057, F115, F168.4; AGENTS.md)
- Exists: ratings write nothing (`projection.py`). Dog and cat may be near-identical.

### R24. One self-consistent baseline (thesis 1.7; F144)
- Missing: any check.

## Part F. Measurement and discipline

### R25. Load-bearing: the sameness test, measured by marginal retraction (thesis 5.2, 5.5, 5.6, 6.17; F168.1, F168.2, F235.4, F243.10, F245.3)
F235.4, asked whether a bank counts as load-bearing "only when it's the same across a sense's evidenced members":
"Yes, but you should read the "significance weighting" paper before you decide on this". He names two failures: too
messy (a bank folded in despite overruling context) and too brittle (banks left empty although strong information
resolves them). The test is sameness across a sense's evidenced members, with exceptions recorded against the rule
(R17) and not all-or-nothing (that clause is the thesis's reading `[synthesis]`). Failing it gives Null (F243.10).
TrialLedger's marginal retraction, with the closed vocabulary withheld, no_consumer, narrowed, guarded, redundant,
inactive, measures a premise's effect (thesis 5.6, 6.17). "Confirmed" / "single" is the thesis's `[synthesis]` (5.5);
F245.3 is "IDK man, math answers it. "significance weighting" and the trialledger example", with no number of
members.
- Exists: `senses.py` standing "confirmed" / "single".
- Missing: the sameness test and the retraction measure.

### R26. Identified, abstained, wrong (thesis 6.18; TLT:166-167)
- Missing: the three outcomes reported separately.

### R27. Symbolic repair only (thesis 6.12; F124)
- Missing: any stated rule. A review check.

### R28. Measurements carry their domain (thesis 0.4, 7.5; SW section 13)
- Exists: `measure.py` (H, census, reach, by cohort).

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
| Root table with a status on each row; writes only if sourced or approved | F235.1, F236, F237, F180 |
| Reviewed zero table, approved before install | F236, F237, F194, F195 |
| USAS contracts with FrameNet corroboration | F233 |
| No noun GOOD-0 law | F234 |
| Feeling nouns carry their feeling's valence | F173.1 |
| Sentence-side selection is the same constraint logic | F198 |
| At least one sense for each part of speech present | F167 |
| An out-of-variance definition is not a sense | F173.2, F248.2 |
| Disagreement is investigated, not voted | F112 |
| Each round measured: H, census, reach | F222, F058 |
| Whole-population rounds, not per-definition | F222 |
| No model decides a hub value; hub teaching deleted | F175, F180, F235.2 |
| The pointer follows the build, no publish cycle; at most three copies | F203; F219 (cited, unverified in the audit) |
| The Wiktionary `form_of` as a relation of a conjugated form to its root | F238 |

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
| Wiktionary editor-link unique-ancestor alignment | No quote asks for it |
| "Obligation" mechanism for unaligned definitions | No quote asks for it |
| "Evidence-free definition joins the unique core", its eligibility rule, "prime reading absorbs nothing", "one against a core of two or more" | No source; "two or more" is a count and F173.2 says a single input |
| The six verdict names; dataset-family witness rules; the "node budget" guard | Not the thesis's vocabulary; no source |
| The "went"/"go" acceptance mechanics | Agent-chosen |
| "F235 four corrections" attribution (NSM completeness zeros, senses by interference) | F235's four items are the root table, deleting model hub teaching, the zero-table form, and the sense test |
| Authority line "F001-F160" | Stale |
| "2.3% decided", "1.35 nonzero values", bit counts | Measurements of the old units |
