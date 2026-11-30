Plan only. Nothing here is implemented by this change, and no task launches a model at scale (F175, F177, F180); a
tail follows F243.1. Modules are under `GSE/curation/lexicon_builder/`. Disposition: kept, changed or removed. Each
task traces to a section of `design.md` (R-numbers are the thesis's Part IX).

## 0. Decisions that gate the foundations

- [ ] 0.1 Check that the rulings file holds F247 and F248 in his words. No point is open: synonyms are not folded
  (F247.1); chain order and `not very good` / `very not good` are origin material, not binding (F247.2); an
  out-of-variance exception is set aside as noise (F248.2); F183 is not a question (design R17, the lead's reading,
  `[synthesis]`); the better tie-break is deferred by him until a working lexicon exists (F243.9). Traces to: design,
  "Left open".

## 1. The unit and the basis

- [ ] 1.1 Basis reconciliation. Set the 56 banks, the 14 folds, HIER set aside and NUMBER outside the banks as the
  single registry. Change `prime_profiles.json` (`basis_id` and the 58 decided coordinates) to match. Disposition:
  `cells.py` kept (BANKS, unipolar starting masks); `prime_profiles.json` changed. Traces to: R1, R3.
- [ ] 1.2 The base word as the unit: a record of one definition over the 56 banks plus a NUMBER scale position, with
  spellings related to base words and not keyed as entries. Disposition: `senses.py` and `store.py` changed; the
  lemma-and-part-of-speech sense key removed from them. Traces to: R4, R10.
- [ ] 1.3 Modifiers: inflection as a modifier active at the sentence scale, and derivation as a modifier that can
  write cells (`runner`: -er writes SOMEONE as the head). Modifier chain resolution is origin material and is
  not planned as a requirement (F247.2). Disposition: new module; `wiktionary_binding.py` `form_of` of an inflected form changed from an interpolated edge to a
  fold into its base word; synonyms stay distinct base words (F247.1). Traces to: R4, R5, R6.

## 2. The four values, the informational zero, intensity

- [ ] 2.1 Null. Rename SILENT to Null throughout and state its criterion (asserting would overstate warrant). Remove
  the statement that it is never a value. Implement F243.3 (GOOD for dog) and F243.10 as scenarios. Disposition:
  `cells.py` changed (bit name and comments; "0 is explicit absence" wording removed). Traces to: R2, R14.
- [ ] 2.2 The informational-zero rule of F243.5 (sign carries no information, flipping it gives none or a wrong one),
  written as the only zero warrant, each zero carrying its recorded warrant. Remove NSM completeness zeros
  (`nsm.py` rule 8, `tests/test_lexicon_nsm_completeness.py`) and re-audit `orthogonality.py`, the POS head-law
  zeros in `laws.py` and `bank_laws.json`, the valency censor's zeros, and zeros carried along kind-of and
  similar_to, each against F234 and F243.5. Disposition: `nsm.py` rule 8 removed; `orthogonality.py`, `laws.py`,
  `bank_laws.json` changed. Traces to: R13.
- [ ] 2.3 Intensity: NUMBER as a relative position on banks where words are rankable, changing no bank's presence or
  sign; HIER as the hierarchy modifier outside the banks. Disposition: new. Traces to: R1, R6.
- [ ] 2.4 Positive-warrant check: a signed value with no positive source is reported as missing a positive warrant
  (F204); both halves of F242.1 stated in the check's comments. Disposition: new, in `measure.py`. Traces to: R30, R13.

## 3. Propagation and standing

- [ ] 3.1 Closure kept; add the cold-against-incremental replay that the retired plan left "still to do".
  Disposition: `relations.py`, `closure.py`, `restrictions.py` kept. Traces to: R15.
- [ ] 3.2 Standings: add "proposed", weakest-premise-governs and a consumer-declared set of accepted standings.
  Disposition: `inheritance.py`, `lineage.py` changed. Traces to: R16.
- [ ] 3.3 Default with a veto: a rule with a counterexample is demoted and the counterexample becomes a forbidding
  guard; exceptions are retractable records confirmed from the input. Change the gate to stop requiring an empty
  counterexample set and to stop letting agreement settle a value. Disposition: `admission.py`, `coherence.py`
  changed. Traces to: R17, R20.
- [ ] 3.4 Independence by lineage; the two-dataset condition as a gate on which relations may narrow, never a value
  (the thesis's `[synthesis]`; F243.11 is "I think you should be able to figure it out").
  Disposition: `coherence.py` changed. Traces to: R18, R20.
- [ ] 3.5 Inheritance: carry what a hub's own definition states, as a default, vetoed by a member's own evidence.
  Remove the editor-link unique-ancestor alignment and the obligation mechanism unless Rohan grounds them.
  Disposition: `inheritance.py` kept; `identities.py`, `obligations.py` removed or re-grounded;
  `wiktionary_binding.py` and `extensions.py` changed. Traces to: R19.
- [ ] 3.6 The root table and the reviewed zero table as sources, each row with a status; writes only if sourced or
  approved (F235.1, F236, F237). Waits for his row rulings. Disposition: new, read through
  `external_sources/wordnet_hierarchy.py`. Traces to: R19, R13.
- [ ] 3.7 Source lenses with declared competence; USAS with FrameNet corroboration (F233). Disposition:
  `projection.py`, `guards.py` kept. Traces to: R23.
- [ ] 3.8 Censors admissible only if spine-sourced and plural-preserving; a model-authored or a priori constraint
  does not gate. Disposition: new (`censors.py` was never built). Traces to: R21.
- [ ] 3.9 A ledger of observations and derivations with premise lineage, so every value carries its warrant and a
  value with none is removed. Disposition: new (`ledger.py` was never built); `lineage.py` kept. Traces to: R11.

## 4. Senses and selection

- [ ] 4.1 The load-bearing sameness test he accepted (F235.4, "Yes": the same across a sense's evidenced members,
  with exceptions recorded, neither messy nor brittle), measured by marginal retraction in the TrialLedger vocabulary
  (withheld, no_consumer, narrowed, guarded, redundant, inactive), replacing "decided by a warrant" and the plan's own
  verdict names. Confirmed / single is the thesis's `[synthesis]`, no number of members. Disposition: new;
  `admission.py` changed. Traces to: R25.
- [ ] 4.2 The two-stage collapse: interference builds each candidate vector; equality over load-bearing banks (task 4.1's sameness
  test) merges records into a base word; at least one base word per part of speech; a bank that differs across
  members and is not load-bearing is Null (F243.10). No count, threshold or vote. A lone definition that contradicts the core on a load-bearing bank is set aside as
  noise, not made a sense and not allowed to shape the core (F248.2). Disposition: `senses.py` changed; the interference-only rule
  and its "equality is brittle" docstring removed. Traces to: R9, R14.
- [ ] 4.3 Grammar types the banks: part of speech and head type decide which banks apply; an unknown word arrives
  with a typed constraint set (the florbles). Disposition: new, composed with the existing sentence-scale harness.
  Traces to: R7.
- [ ] 4.4 Sentence-side selection among base words as part of propagation, with a per-sense usage prior that orders
  the check and never admits, standing in for a tie for now, and zero-attested readings allowed and audited.
  Disposition: new. Traces to: R8.
- [ ] 4.5 The runtime artifact in base-word form, with the NUMBER position; composition of the scales is part of
  the thesis and the runtime bundles. Disposition: `store.py`, `native_records.py` changed; the runtime consumer
  contract is checked against it. Traces to: R10, R5.

## 5. Measurement and discipline

- [ ] 5.1 Each round measured: H, the census, reach by rule; every number reported with its domain, and no SemCor
  constant cited as a lexicon constant. Disposition: `measure.py`, `inventory.py` kept. Traces to: R28.
- [ ] 5.2 Unresolved decisions reported with a named reason as identified, abstained or wrong. Disposition:
  `measure.py` changed. Traces to: R26.
- [ ] 5.3 Disagreements recorded per word, per bank and per source or rule (the `i` and `you` finding is one).
  Disposition: `coherence.py` kept. Traces to: R22.
- [ ] 5.4 Hubs ordered by reach over the IS-A genealogy and the relations between banks. Disposition: new in
  `measure.py`. Traces to: R29.
- [ ] 5.5 Repairs only as symbolic rules or a post-assignment cleanup; a word-specific fit is refused. Disposition:
  review check, no module. Traces to: R27.
- [ ] 5.6 The tail, typed in and typed out on the residual only; its answer is a candidate that passes the rules
  unless a specific reason warrants an exception (F243.1); no mass model call. Disposition: new (`tail.py` was never
  built), planned only after the bulk is measured. Traces to: R12.
- [ ] 5.7 The consistency baseline: one baseline throughout, no claim of accuracy. Disposition: review check.
  Traces to: R24.
- [ ] 5.8 The pointer follows the build with no publish cycle; at most three copies (F203, F219). Remove the stale
  `teaching.cpython-314.pyc`. Traces to: R12 and the carried-over table.

## 6. Housekeeping on the record

- [ ] 6.1 Docstrings in `GSE/curation/lexicon_builder/` and `docs/program/BUILD_SPEC.md` that point to the retired
  change are repointed to this one. Traces to: Authority.
