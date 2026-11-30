# Design: the lexicon the core thesis describes

## Authority

1. Rohan's words, the founder record F001-F246 (`docs/program/LEXICON_FOUNDER_WORDS_2026-10-24.md`). Later outranks
   earlier. Pasted "Heads up" notes are context, not his claims.
2. `GSE_CORE_THESIS.md` (`~/Projects/rohan-vinaik.github.io/papers/Core Documents/GSE/`), written from that record.
   Part IX lists what a rebuild must satisfy (R1-R30); this design has one section for each. Its `[synthesis]`
   passages are the writer's and not his words; where a section rests on one, it says so.
3. The code, for what exists. The audit of the retired plan,
   `docs/verification/2026-11-30-openspec-plan-audit.md`, is the source for the BUILT / CONTRADICTS / MISSING
   statements below. `docs/THEORY.md` is known-invalid and is not used.

This is a plan, not a build (F241: "we're working on theory, not build instructions"). Nothing here launches a model
at scale (F175, F177, F180). Where the thesis leaves a point open, the design says so and does not resolve it. None is open now.

Module paths are under `GSE/curation/lexicon_builder/`. "Built" means the audit found it built and consistent with
the thesis.

## Part A. The representation

### R1. The basis (thesis 2.1, 2.6; F076, F098, F125-F126, F242.5, F242.8, F243.2, F243.6, F244)
72 names, 14 opposite-pole pairs folded to the sign of one bank, 58 signed coordinates, 56 banks; HIER_PLUS and
HIER_MINUS set aside as the hierarchy modifier; NUMBER is the 73rd name, an operation outside the 56; INTENSITY is a
real bank among the 56. His words on intensity:
- F125: "INTENSITY marks degree-bearing content; NUMBER holds relative strength".
- F126: "Yes, intensity encodes that there is a measure of intensity that is relevant. "Number" encodes what the
  intensity *is*".
- F243.6: "the "number" IS intensity. Scalar multiplier on the banks of the word's encoding in each bank, so the scalar is
  only for the banks that are genuinely representative of the hierarchy of words in only the banks in which the words
  are rankable by hierarchy."
- F244, asked whether INTENSITY is a real bank or only the multiplier stored somewhere: "On your opern question--the
  former" (a real bank; the count stays 56).
- F243.2: HIER is "a way to keep it in balanced ternary while also encoding the actual meaning, preserving scale and
  scope". Reverse-polish encoding of the lexicon is "not now" (F243.2); that is settled, not open.
- Exists: `cells.py` `BANKS` (56) and its bipolar set (`START` at cells.py:29); `prime_profiles.json`.
- Contradicts: `prime_profiles.json` still carries `basis_id: GSE_LEXICAL_72_SIGNED_58_V1` and decides 58
  coordinates (thesis 2.1, conflict C1: F242.5 governs, 56). The retired plan's "72 primes x 56 = 4,032" counted the
  14 negative poles as separate readings (audit, E3); F076 says they are one word with a sign flip.
- Missing: no NUMBER scalar and no treatment of HIER anywhere in a record (retired plan: only "NUMBER and hierarchy
  stay separate", task 1.2). The thesis states no further relation between the INTENSITY bank and the scalar than the
  quotations above (thesis 2.14); none is added here.

### R2. Four values, two statuses (thesis 2.2, 2.3; F118, F140, F242.2, F242.7)
+1, -1, 0, Null; or unresolved, or conflict. Null, 0 and unresolved are never conflated.
- Exists: `cells.py` keeps ZERO and SILENT as separate bits and has the decided / residual / conflict statuses
  (cells.py:1-6, 16). Built-and-consistent.
- Contradicts: the fourth value is called SILENT in the code and the retired plan, and the plan states "SILENT is
  never a value" (E11, spec R1), against F140 and F242.2 ("Silent is empty. Null. Not 0.").
- Missing: the name Null, and its criterion (R14).

### R3. No -1 on a unipolar bank (thesis 2.2; F040)
F040: "Use only 0/+1 for unpaired primes (recommended)". F242.7 defines -1 as "the exact OPPOSITE of this word". That
the two agree, because -1 is definable only where an opposite pole exists, is the thesis's reading `[synthesis]`; F243.4
("Not sure what O10.4 is talking about, where would that conflict?") says nothing about -1 itself.
- Exists: `cells.py:29` starts unpaired banks at {+1, 0, SILENT}. Built-and-consistent.
- Contradicts: nothing found. Missing: nothing.

## Part B. The unit and its modifiers

### R4. The base word is the unit (thesis 3.1, 3.2; F238, F239, F242.3, F247.1)
- Exists: nothing. The unit in the code is the reading (one source record) and, above it, a sense keyed by lemma
  and part of speech (`senses.py`, `store.py`).
- Contradicts: the lemma-and-part-of-speech sense is the spelling-keyed unit F239 repudiates. The retired plan's
  capability name "definition-indexed" and its "unit of the finished lexicon is the SENSE" contradict F239 and
  F242.3. `form_of`/`alt_of` is carried as an interpolated edge between readings, not as a fold into a base word.
- Missing: the fold of inflected and derived forms into a base word plus modifiers.
- F247.1, in full: "Synonyms SHOULDN'T fold into one base word. Homynym collapse is because the words are literally
  the same word with the same spelling, and we need to tease out what each seperate possible legitimate unique
  definition represents. A synonym is just the same concept in a different word, and we encode each distinct word,
  just the *base*, not every conjugated form of it. We literally, in some of the "vision"/"proof" packets, compute the
  similarity of words mathematically. Synonyms are DIFFERENT words, not something to be collapsed. How else would you
  be able to parse and understand written text, without a hand-built set of pointers that would degenerate into some
  insane and messy bundle of nonsense." So: each distinct word is its own base word; synonymy is similarity between
  distinct base words' vectors; homonym collapse is only for one spelling's several definitions (R9).
- F242.3's "Synonyms don't exsit, because they've all been folded into a single "base" word with modifiers" was a
  doublespeak analogy and is superseded by F247.1 (later outranks). That reading is `[synthesis]`. The thesis's
  Principle 3.2 and Principle 2.15 (synonyms differing by degree are one word) are superseded to that extent.
- Not specified: the similarity measure. F247.1 says only that similarity is computed mathematically, and the AGENTS.md
  rule that no cosine is the resolver still holds; this plan names no measure.

### R5. Inflection is a modifier on a base word (thesis 3.3, 3.4; F238, F242.3; sentence_architecture.md:52, 58 for the mechanism)
Reaffirmed (F238, F242.3): "Conjugation doesn't exist, it's just the base word plus a few modifiers." Origin
(sentence_architecture.md:52, 58, idea dump F210): at the word scale the meaning of `ran` and `run` is identical and
tense matters only at the sentence scale. The words "sentence scale" for tense are from that origin text, not from
F238 or F242.3. Not reaffirmed: the pre-instantiated informational-zero dimensions (Definition 3.4, sentence_architecture.md:66).
- Exists: the runtime composes the word and sentence scales by bundling (`GSE/api/encoder.py:565-578`, thesis 4.1b).
- Missing: an inflection-as-modifier mechanism. Not carried over: the "sim 1.0" reading of `ran`/`run` as a cosine
  (thesis S1, C10).

### R6. Modifiers (thesis 3.5-3.7; F242.3, F243.2, F245.1 reaffirm modifiers; F096-F098; F210 for chain order)
Reaffirmed: an inflected form is a base word plus modifiers (F242.3, F247.1: "just the *base*, not every conjugated
form"); the hierarchy is a modifier (F243.2); a derivational
modifier writes cells (F245.1, `runner`). Origin material, not binding (F210, sentence_architecture.md:35-45): left-to-right chain
resolution and the `not very good` / `very not good` distinction. F247.2: "Both can be true. It's just an idea dump,
but the core idea should be relatively coherent across all the information I've shared with you."  Intensity is a relative position that changes no
bank's presence or sign (F098). Numeric magnitudes (1.5, 10, 11-position scales) are superseded (thesis S9, C12).
- Exists: nothing. Contradicts: nothing.
- Missing: the modifier system. Chain order and the not-very distinction are origin material and are not requirements.

### R7. Grammar constrains meaning first (thesis 4.2-4.4; F015, F057, F167)
- Exists: the sentence-scale harness is outside `lexicon_builder/`; the retired plan only delegated to it (E11).
- Missing: a mechanism that types an unknown word from the shape of the sentence (the florbles, F167) and lets part of
  speech type which banks apply (F057, F014, F018). The florbles sentence was only an acceptance test.

## Part C. Selection and collapse

### R8. Sentence-side selection, with a Zipf prior that only orders (thesis 4.5, 4.6; F198, F242.4, F243.9, F245.2)
- Exists: nothing for the prior.
- Contradicts: the retired plan forbids any ranking ("no sense SHALL be ranked as a main sense", spec R12; "There is no
  main sense", design "Settled"). F197 bans only a singular, monotonic, frequency-defined main sense; F242.4 allows a
  per-sense prior to order what is checked; F243.9 lets it stand in for a tie for now; F245.2 allows a
  zero-attested reading and audits it.
- Missing: the prior, the check order (Definition 4.7, a `[synthesis]`), the selection itself. Open: the "better
  version" of the tie-break waits for a working lexicon (F243.9). The SSL section 9.2 frequency block is not applied
  as a gate (F245.2).

### R9. Records collapse into base words by coherence (thesis 5.1-5.7; F167, F168.1, F173.2, F225, F242.3)
Same sense if the records resolve to the same encodings across the load-bearing banks; at least one base word per part
of speech present; no count, threshold or vote; an out-of-variance input is set aside as noise (F248.2).
- Exists: `senses.py` forms senses by interference (a bank decided by a warrant leaves two masks sharing no state),
  keyed by lemma and part of speech.
- Contradicts: interference alone, and "Equal encodings SHALL NOT be required" (spec R10; design L41-43; the claim at
  design L163-164 that F235 withdrew equality, which no F-number does). F168.1 states equality over load-bearing
  banks; F235.4 answers "Yes" to the same-across-evidenced-members test; F242.3 says both stages (thesis C5). The
  proposal line "Senses form from equal encodings" contradicted the plan's own design.
- Missing: the two-stage reading (interference builds each vector; equality over load-bearing banks merges records).
- F173.2 says an out-of-variance exception "should be handled thus" without saying how. F248.2 answers: "Set aside as
  noise" (asked whether it becomes its own sense, stays attached as a flagged exception, or is set aside). It is not
  a sense and does not shape the core.


### R10. The output is a concept vector (thesis 5.9, 5.10; F167)
F167: "an encoded vector of the concept of what the word represents". The thesis's Definition 5.10, that an incomplete
vector keeps its unresolved domains and fabricates no value, is its own `[synthesis]` (from `cells.py:1-6`), not F167.
- Exists: `cells.py` masks keep unresolved domains. `store.py` writes the runtime artifact.
- Contradicts: the artifact is keyed by the sense, not the base word (R4). Missing: the NUMBER scale position in the
  artifact. The runtime consumer contract is not settled by the thesis beyond composition being part of it (F243.8).

## Part D. Warrant

### R11. Every value carries its warrant (thesis 1.3; F176, F180)
- Exists: `lineage.py` records where each inherited value came from; `closure.py` names the cause of every removal.
- Missing: the append-only ledger of observations and derivations named by the retired plan (task 2.2) was never
  built; `ledger.py` does not exist. Grounded by F180, so it carries over as a need, not as a module.

### R12. A model's answer is never the warrant (thesis 1.6, 7.23; F175-F180, F243.1, F078, F119, F148)
- Exists: no model call in the build; the hub teaching code is deleted (F235.2). A stale `teaching.cpython-314.pyc`
  remains in `__pycache__` with no source.
- Missing: the F243.1 exception. The retired plan's tail (E12) has no path for "a candidate may enter, but must pass
  the rules unless a specific reason warrants an exception". `tail.py` does not exist. No task here launches a model;
  the tail follows F243.1 when it is planned.

### R13. Signed values need a positive warrant; zeros are derived; no mass or template zeros (thesis 2.12, 6.5, 6.7, 6.8; F184, F194, F195, F204, F234)
- Exists: positive-root rule in the retired plan (carries over: F204). `orthogonality.py` and `nsm.py` rule 8
  (completeness zeros) write zeros.
- Contradicts:
  - NSM completeness zeros (E7, task 7.2, spec R7): a bank an explication does not mention is set to 0. F243.3 says
    GOOD for dog is none, not 0; F243.5 gives the only zero rule; F194: "Others should NOT be automatically filled in
    with zeros". (F194 did answer "Yes, do so, properly" to a note from a side agent proposing zeros from a full
    explication; F243.3 and F243.5 are later.)
  - The zero warrant "explicit absence" (F118 wording, superseded by F242.7; thesis C4).
  - "Zeros carry along kind-of and similar_to" (tasks, 2026-11-27 findings): the thesis does not address it.
  - "Confident zeros are censors carved from near-misses": F059 makes a censor leave a bank empty; F243.5 gives the
    zero rule; the thesis keeps them apart (Definition 6.4, Principle 6.7).
- Class C risk / unsupported, not read to rule level (audit, E7 and tasks 5.1): zeros written by POS head laws
  (1,253,536 cells: substantive banks of verb and adjective heads, SOMETHING of adjectives) and the valency censor's
  79,780 zeros. Grounded only for adjectives (F057: "Can an adjective or adverb carry a "THING: +1" score? Of
  course not."). To be re-audited in task 2.2; not declared contradicting here.
- Missing: the informational-zero rule of F243.5 (task 2.2). The one allowed table of zeros is the reviewed zero
  table he approved (F236, F237: "yes, agree with your read"); it is grounded and not built. No other mass or
  template zero.

### R14. Null is written by decision (thesis 6.13, 2.2; F059, F140, F242.7, F243.3, F243.10)
F242.7 gives the criterion: Null is "neither relevant or not relevant, any confident assertion of meaning would be
unhelpful, impossible to do properly, or actively misleading, as ternary encoding does not encode intensity of
information-theoretic significance of information, so encoding anything would assign it more information-theoretic
warrant than could possibly be applicable". That the absence of evidence alone does not write Null is the thesis's
reading (thesis 6.13, `[synthesis]`), not F242.7.
- Exists: the bit that holds it (`cells.py`, as SILENT).
- Contradicts: "silence records a proven lack of assertion", written as a state "never a value" (above).
- Missing: the name Null; the dog/GOOD case as a scenario (F243.3); F243.10 (members differ on a bank that is not
  load-bearing give Null), which needs the sameness test of R25; the admissible-censor route (F059).

## Part E. Propagation and standing

### R15. Domains start full; silence never narrows; closure is order-independent (thesis 6.14, `[synthesis]` from TrialLedger `coherence.py` docstring and `THEORY_OF_THE_CASE.md`; F236 names TrialLedger as the working example only)
- Exists: `relations.py`, `closure.py`, `restrictions.py`; 9 tests in the retired plan; cold-versus-incremental replay
  was "still to do". Built-and-consistent.

### R16. Rule kinds and result standings (thesis 6.15, `[synthesis]` from TrialLedger `coherence.py` and `THEORY_OF_THE_CASE.md`; F236 does not state them)
- Exists: known and interpolated standings in `inheritance.py` and `lineage.py`.
- Missing: the "proposed" standing, "weakest premise governs", and "a consumer declares the standings it accepts".

### R17. A counterexample demotes a rule to a default and becomes its veto (thesis 6.16, 7.16, 7.17; F148, F235.4)
- Exists: `admission.py` implements the Significance Weighting gate (stated-fact confirmation, plurality, reach).
- Contradicts: "a relation is proposed only when its exact counterexample set is empty" (spec R4) with no
  default-and-veto outcome (spec R5 only narrows or records a finding). F148: "A rule is valid even if its not
  perfect. Rules have exceptions."
- Missing: the default-with-veto outcome.
- F183, in full: "Ah, yes, *constraint* propogation. When done right, it results in an overly BROAD set of admission
  rules. It's like, you know, how "bad" means "good"? When I speak of constraint propogation, it's only natural to see
  wide admission of spurious matches. That's how you know you're doing "constraint" right". The lead's reading: it is
  sarcasm. Constraint propagation must not produce wide, spurious admission, and so it does not conflict with the
  no-threshold rule (Principle 1.5). `[synthesis]`, the lead's reading and not his statement. The thesis (1.4)
  leaves the two side by side; this plan takes the lead's reading and adds no rule from F183.

### R18. Independence by lineage (thesis 6.2; F116, F171, TLT:92-96)
- Exists: `coherence.py` counts two encodings of one observation once. The dataset-family witness rules are
  unsupported (audit E6). The two-dataset condition: F243.11 is "Not sure what this condition is, but I think you
  should be able to figure it out, no?". Reading it as a gate on which relations may narrow, never a value, is the
  thesis's `[synthesis]` (thesis 6.24 remark).

### R19. Inheritance carries what a hub's own definition states (thesis 6.19, 6.20; F041, F185, F219-F221, F235-F237)
- Exists: `inheritance.py`, `lineage.py`, `extensions.py`, `wiktionary_binding.py` (form_of and alt_of as edges).
- Contradicts: the Wiktionary editor-link unique-ancestor alignment and the "obligation" mechanism
  (`identities.py`, `obligations.py`) are unsupported (audit E8). The root table is grounded (F235.1, F236, F237) and
  not built (the plan's task 6.3 waits for his row rulings).

### R20. Cross-dataset stable relations are candidates (thesis 6.23; F101, F106, F108, F109, F112, F225)
- Exists: `coherence.py` (candidate relations with witness, counterexample and unknown sets).
- Contradicts: "Agreement settles a value" (proposal, E5, spec R4) against F225 and the thesis's Principle 5.4:
  "Agreement alone does not assign a value; supported constraints eliminate alternatives". The retired design quotes
  that sentence and then states the opposite.

### R21. A censor must be spine-sourced and plural-preserving (thesis 6.22, 7.21; F059, NS section 9)
- Exists: the principle in `admission.py`. Missing: `censors.py` was never built.

### R22. Disagreements are localised (thesis 6.24; F112, F148)
- Exists: conflict records in `coherence.py`. The "Finding for Rohan" about `i` and `you` stating SOMEONE +1 against
  the one-hot law (F088) is a recorded disagreement of this kind and carries over as a record.

### R23. Definitional content only (thesis 1.2; F057, F115, F168.4; AGENTS.md)
- Exists: ratings write nothing (`projection.py`); consistent. Carries over: dog and cat may be near-identical.

### R24. One self-consistent baseline (thesis 1.7; F144)
Exists in intent only; no check is built.

## Part F. Measurement and standing of the build

### R25. Load-bearing: the sameness test, measured by marginal retraction (thesis 5.2, 5.5, 5.6, 6.17; F168.1, F168.2, F235.4, F243.10, F245.3)
F235.4: asked whether a bank counts as load-bearing "only when it's the same across a sense's evidenced members", he
answered "Yes, but you should read the "significance weighting" paper before you decide on this", and named the two
failures: too messy (a bank folded in despite overruling context) and too brittle (banks left empty although strong
information resolves them). So the test is sameness across a sense's evidenced members, applied with exceptions
recorded against the rule (R17), not all-or-nothing (that last clause is the thesis's reading, `[synthesis]`).
F243.10 gives the result when it fails: members differ on a bank that is not load-bearing, so Null. TrialLedger's
marginal retraction, with its closed vocabulary, is the mechanism that measures a premise's effect (thesis 5.6, 6.17).
- Exists: nothing. The retired plan defined load-bearing as "decided by a warrant" and used its own six verdict names
  (ADMITTED, NARROWED, FINDING, UNCONFIRMED, UNEXPOSED, NO_REACH), which are not the TrialLedger effect codes
  (withheld, no_consumer, narrowed, guarded, redundant, inactive) the thesis uses. The F235.4 sameness test was not
  implemented.
- `senses.py` standing "confirmed" / "single" is consistent with thesis 5.5 but is a `[synthesis]`; F245.3 says only
  "IDK man, math answers it. "significance weighting" and the trialledger example". No number of members.

### R26. Identified, abstained, wrong (thesis 6.18; TLT:166-167)
- Missing: the retired audit counted four error kinds (task 12.1), not these three outcomes.

### R27. Symbolic repair only (thesis 6.12; F124)
- Missing: no stated rule in the retired plan. Carries over as a requirement.

### R28. Measurements carry their domain (thesis 0.4, 7.5; SW section 13)
- Exists: `measure.py` (H, census, reach, by cohort). Consistent. The 32,707,151 and 37,978,301-bit figures in the
  retired plan are measurements of the old units; they are not carried.

### R29. Hubs in kappa order; model hub-teaching deleted (thesis 7.12, 7.12b; F235.2, F243.13)
- Exists: hub teaching is deleted (F235.2).
- Missing: the order over both the IS-A genealogy and the relations between banks (F243.13: "Both").

### R30. Positive warrant, and both halves of F242.1 (thesis 2.12; F184, F204, F242.1)
F242.1, both halves: "Exclusion ALONE does not encode meaning. But exclusion can and does encode a very significant
amount of meaning." The first half is the positive-warrant rule of R13 (F204, F184). The second half is why confident
zeros matter (F195). The thesis's Requirement R30 and Proposition 7.7, that a vector of only 0 and Null is not a
definition, is its `[synthesis]`; F184 and F204 do not say it, and it is not carried as a requirement.
- Missing: the check that a signed value has a positive warrant (task 2.4).

## Left open

Nothing. The last open point, the out-of-variance exception (F173.2), is answered by F248.2.

Recorded as facts, not questions: no relation between the INTENSITY bank and NUMBER is stated beyond F125, F126,
F243.6 and F244 (R1); the composition operation is part of the thesis (F243.8), the runtime bundles, and which is
correct is not his ruling.

## Deferred by him, not open now

- The better tie-break than the usage prior: F243.9, "We'll see, but I'm thinking that usage prior can be allowed to
  stand in for now. We can work on the better version when we have a working lexicon" (R8).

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
| Out-of-variance definition is not a sense | F173.2, F248.2 (set aside as noise) |
| Disagreement is investigated, not voted | F112 |
| Each round measured: H, census, reach | F222, F058 |
| Scale: whole-population rounds, not per-definition | F222 |
| No model decides a hub value; model hub-teaching deleted | F175, F180, F235.2 |
| The pointer follows the build, no publish cycle; at most three copies | F203; F219 (cited, unverified in the audit) |
| The Wiktionary `form_of` as a relation of a conjugated form to its root | F238 |

## Appendix: dropped from the retired plan

Each is UNSUPPORTED or CONTRADICTS per the audit, and is not carried.

| Dropped item | Reason |
|---|---|
| Folding synonyms into one base word; "tired" and "exhausted" as one word | F247.1 (supersedes F242.3's doublespeak analogy and thesis 2.15) |
| "Definition-indexed" lexicon; the SENSE as the unit | Spelling-keyed unit; F239, F242.3 |
| "Agreement settles a value" | Thesis 1.5, 5.4; F225 |
| Senses by interference only; "Equal encodings SHALL NOT be required"; "equality withdrawn by F235" | F168.1, F235.4, F242.3; no F-number withdraws equality |
| "A zero records proven absence"; "explicit absence" as the zero warrant | F242.7, F243.5; supersedes F118's wording |
| NSM completeness zeros (task 7.2, spec R7) and "replaces the Nov 27 ruling that wrote SILENT" | F243.3, F243.5, F194 |
| "SILENT is never a value" | F140, F242.2, F242.7 |
| "No sense ranked as a main sense" with no prior | F242.4, F243.9 |
| Counterexample set must be empty, with no default-and-veto | F148, thesis 6.16 |
| Confident zeros are censors carved from near-misses | F059 vs F243.5; Definition 6.4 |
| Valency-censor and POS head-law zero blocks (verbs), zeros carried along kind-of / similar_to | Thesis 6.8; ungrounded beyond adjectives (F057) |
| Wiktionary editor-link unique-ancestor alignment | No quote asks for it; invented |
| "Obligation" mechanism for unaligned definitions | Invented |
| "Evidence-free definition joins the unique core", its eligibility rule, "prime reading absorbs nothing", "one against a core of two or more" | Invented; "two or more" is a count; F173.2 says a single input |
| The six verdict names; dataset-family witness rules; the "node budget" guard | Not the thesis's vocabulary; no source |
| The "went"/"go" acceptance mechanics | Agent-chosen |
| "F235 four corrections" misattribution (NSM completeness zeros, senses by interference) | F235's four items are the root table, deleting model hub teaching, the zero-table form, and the sense test |
| Authority line "F001-F160" | Stale; later F-numbers outrank |
| "2.3% decided", "1.35 nonzero values", bit counts | Measurements of the old units |
