# Audit of the OpenSpec change rebuild-lexicon-symbolic-closure (2026-11-30)

Authorities: the founder record docs/program/LEXICON_FOUNDER_WORDS_2026-10-24.md (F001–F246) and GSE_CORE_THESIS.md (rohan-vinaik.github.io/papers/Core Documents/GSE/). Written by a read-only reviewer agent; reproduced verbatim.

AUDIT of openspec/changes/rebuild-lexicon-symbolic-closure/ against the founder words (F001-F246) and GSE_CORE_THESIS.md. Read-only. Facts only.

Paths:
- Plan dir: /Users/rohanvinaik/Projects/GSE/openspec/changes/rebuild-lexicon-symbolic-closure/ (proposal.md, design.md, tasks.md, specs/lexicon-construction/spec.md)
- Founder words: /Users/rohanvinaik/Projects/GSE/docs/program/LEXICON_FOUNDER_WORDS_2026-10-24.md
- Thesis: /Users/rohanvinaik/Projects/rohan-vinaik.github.io/papers/Core Documents/GSE/GSE_CORE_THESIS.md

Limits of this audit:
- I read the founder words only at F193-F204 and F219-F246, plus grep hits for F076, F088, F101, F108, F118, F140, F173, F175, F180. Other F-numbers are taken from the thesis's quotations of them.
- The plan also cites dated chat prompts (Oct 29, Nov 12, 18, 19, 23, 25 and 26 timestamps). I did not check each one against the founder file. Where a row rests only on such a timestamp, I say so.
- Code checks: I confirmed the existence of modules in GSE/curation/lexicon_builder/, and read the header comments of nsm.py and senses.py. I did not run anything.
- Modules present: cells, closure, relations, inventory, guards, laws, nsm, nsm_*, restrictions, admission, obligations, identities, extensions, wiktionary_binding, coherence, native_records, store, projection, lineage, measure, senses, orthogonality, inheritance.
- Modules absent, though the plan names them: ledger.py, primes.py, nsm_laws.py, censors.py, tail.py. A stale teaching.cpython-314.pyc remains in __pycache__, with no source.

Class codes: G = GROUNDED, B = BUILT-AND-CONSISTENT, C = CONTRADICTS, U = UNSUPPORTED.

## proposal.md

| Element | Class | Evidence |
|---|---|---|
| L3: "throw everything in the trash and start over, full new openspec plan" | G | F227 (2026-11-26 17:04): "throw everything in the trash and start over, full new openspec plan and everything". F246 then asks to retire and rewrite this plan. |
| L8-10 "Why" bullet 1: coherence was built as P>=0.85 / support>=40 thresholds | G | F225: "turned it into some FUCKING statistical threshold I SPECIFICALLY banned you from using". |
| L11-13 bullet 2: per-definition SQL, work stayed at 10^3-10^5 of 22.5M cells | G | F222: "you're still stuck on the scale of hundreds or thousands of encodings". |
| L13-15 bullet 3: 22 banks with no inter-bank relation | G | F088: "the true atomic is a *sub*-prime symbolic rule of relation between banks". |
| L16 bullet 4: sub-kind propagation never in the build path | G | F219: "Sub-categories of word meaning are the *easiest* tier". |
| L18 "decides about 2.3%", "1.35 nonzero values" | none | A measurement, not a claim about his words. Not checked. |
| L22-24 BREAKING: delete the old construction path, CLI, scripts, tests, old OpenSpec change | G (scope not stated by him) | F227 "throw everything in the trash". F246 names only the openspec plan for retirement. Tasks 0.1/0.2 are marked [x], and the dir now holds new modules. |
| L26-28 new builder as small modules | B | GSE/curation/lexicon_builder/ (cells.py, closure.py, relations.py, projection.py, senses.py, nsm.py and others). |
| L29-30 one constraint state, 401,596 readings x 56 banks, mask over {+1,-1,0,SILENT} | B for the mask (cells.py, START at cells.py:29). The working state is per source reading, which is evidence-level. | Thesis 2.3/Def 2.7. The lexicon unit is separate; see the sense rows. |
| L31-34 relations between banks as atoms | G | F088 (above), F067, F073 ("semantic sudoku... conjunctive"). |
| L34-37 "Agreement settles a value, a contradiction is recorded"; relation that holds every time is imputed, validated symbolically; no thresholds | G for "every time"/"validated symbolically" (F101, F108: "stable across the tens of thousands of words"). C for "Agreement settles a value". | Thesis Principle 1.5: a bank is filled "only because an admitted constraint leaves one state", not because sources voted. Thesis Principle 5.4 and TLT:92-96: "Agreement alone does not assign a value". design.md L277-279 quotes that same line and then states the opposite rule. |
| L37-38 "Confident zeros are censors, carved from near-misses"; positive values need a positive root | G for positive root (F204: "a positive defition can never be assembled through pure exclusion"). C/U for "confident zeros are censors carved from near-misses". | F059: a censor leaves a bank "empty ... not -/+1, not 0". F243.5 gives the rule for 0 (sign carries no information). Near-miss carving is Negative Specification, not his words in F. The plan merges two things the thesis keeps apart (Def 6.4, Principle 6.7). |
| L38-39 inheritance with TrialLedger defaults, defeaters, suspension | G | F220: "TrialLedger's constraint propogation ideas are how we allow sub-kind inheritcance without introducing spurious and incorrect additions". |
| L40-41 bits and census each round; stop at kappa->0 | G for measuring (F222, F148). U for kappa->0 as stop in his words. | F148 and F235.4 point to the Significance Weighting paper. The stop rule is that paper's, via the plan. |
| L42 "Senses form from equal encodings on load-bearing banks" | C (internal and external) | design.md L427-431 and spec L105 say "Equal encodings SHALL NOT be required". This line says the opposite. F168.1 and F235.4 support equality over load-bearing banks. |
| L42-43 sentence selection uses the same constraints; typed tail | G | F198: "Sentence-side selection. You arbitrarily split it into a different step"; F078, F148. |
| L45-49 Kept: parsers via `to_primitives`; the "live lexicon stays live" | B | AGENTS.md design constraint. |
| L54 capability "definition-indexed, four-state, 56-bank lexicon" | C ("definition-indexed") | F239 and F242.3: the lexicon's unit is the base word. Thesis Def 3.1: a spelling is not a lexical unit. |
| L57-59 runtime consumer contract unchanged | none | Not his words. Thesis Principle 4.1b (F243.8): composition is part of the thesis, and the runtime bundles. |

## design.md

| Element | Class | Evidence |
|---|---|---|
| Authority L3-7: "F001-F160" plus Nov 23-26 prompts | U (stale) | The plan itself cites F161-F235 below. Thesis 0.1: later F-numbers outrank earlier ones. F236-F246 are absent from the plan's authority. |
| Instruments table L9-18 (Data Geometry, harmonizing, TriageGeist, TrialLedger, SW, SSL, NS, sparse-wiki) | G | F226 ("I TOLD you to read into my other project"), F236 (TrialLedger as the constraint-propagation example), F240, F148 (SW), F195 (NS). |
| Thesis-from-chat L27-30: "makes 'common sense' a computable object" | none | Quoted from a chat prompt dated Nov 23 18:07. Not checked against the founder file. |
| L34-40 lexicon represents definitional content only; dog/cat near-identical | G | F057, F115, F168.4; AGENTS.md. |
| L41 "Keep at least one sense for every attested part of speech" | G | F167: "at least one for each part of speech the current set incudes". |
| L41-43 "Within a part of speech, evidenced definitions are one sense unless they destructively interfere on a warranted load-bearing bank" | C | F168.1: "same sense ... if they resolve to the same bank encodings across ... the load-bearing banks". F235.4 test: load-bearing "only when it's the same across a sense's evidenced members" - "Yes". F242.3: both stages (thesis C5). Interference alone replaces the equality test. The plan's definition of "load-bearing" (decided by a warrant, L426-428) is not the F235.4 test. |
| L43-44 "Record the interfering banks where a homonym splits; lone contradictory definition kept as typed exception" | G | F173.2: "out-of-variance exception". |
| L44-45 evidence-free definitions "can join an eligible unique core" | U | F230 points generally to "homynym/coherence multiple definition collapse". The "exactly one evidenced sense other than a prime's" eligibility rule is an invention. |
| L45-47 ordinary word frequency guides work; "supplies no frequency-defined main sense" | G in part (F197). C in part. | F197: no "arbitrary frequency-defined 'main sense'". F242.4 allows "a zipf-based usage filter for each *sense* ... ranking most probable matches to check first". F243.9: "usage prior can be allowed to stand in for now". The plan has no per-sense prior. |
| L52-56 hard rules first; signed value needs a positive root; "a zero records proven absence"; "silence records a proven lack of assertion"; open mask = surviving states | G for root and open mask. C for "zero = proven absence". B for silence as a separate bit (cells.py). | F242.7: 0 = "definitionally NOT relevant ... carries ~0 bits". Thesis C4: the "explicit absence" gloss of F118 is superseded. F242.2: "Silent is empty. Null. Not 0." The plan never uses the word Null. |
| L58-65 cross-bank relations; population agreement "makes a candidate visible"; unknown is neither support nor opposition; narrow by justified type or record finding | G | F073, F088, F101. TLT "silence never narrows". |
| L67-76 table of dated rulings (BIG=0 convention, WANT signed, BE, SOME TIME, BODY, I/YOU) | G by citation, unverified here | Dated chat prompts. I did not locate them in the founder file. The "BIG=0 exactly when no size-relevant encoding" and "I=0 and YOU=0 for generic self" rows should be checked against F242.7 and F243.3/F243.5 (0 versus Null). |
| L78-83 TrialLedger known/interpolated; defaults with defeaters; suspend on conflict; order-independent fixed point | G | F220, F236. Thesis 6.14-6.16. |
| L86-99 Zipf prioritizes work; significance weighting prioritizes reach; SSL contraction "an empirical claim to measure" | G | F066 (front-loaded Zipf), F148 (SW), F222. |
| L93-96 H as sum log2 |mask|; joint count where tractable | G | F058 (exponential DOF), F222. Thesis Prop 2.16. |
| L103-110 checkpoint first; he/He controls | G by citation (Nov 23-24 prompts), unverified here | F167 florbles example is in the founder file. |
| L111-118 model offers legal survivors only for bounded choices; hub teaching withdrawn; "model only runs the analysis and reports (F175)" | G | F175, F180, F235.2 "Dear God yes", F078, F148. The plan omits the F243.1 exception ("must pass the rules UNLESS there's a specific reason"). |
| L120-172 prompt trail (F056/F059, F067/F073/F088, F101/F108, F118/F140 ...) | G, as records | Pointers only. |
| L165-168: "Rohan, Nov 29, rulings on four corrections (F235)": NSM completeness writes 0 (F193-F195); senses by interference with standing (F167, F235) | U (misattributed) | F235's four items are: the root table, deleting model hub teaching, the zero-table form, and the load-bearing sense test. F193 is a pasted side-agent note, i.e. context. F235.4 does not withdraw equality. |
| L163-164: Nov 27 "senses need equal encodings" ruling "withdrawn on Nov 29 (F235)" | C | F235.4 states a sameness test ("same across a sense's evidenced members": "Yes"). F242.3: homonyms handled by base words. No F-number withdraws equality. |
| L176-179 "unit of the finished lexicon is the SENSE ... one encoded concept for each genuinely distinct meaning" | G in part, C in part | G: F167 "encoded vector of the concept of what the word represents". C: the unit is a sense per lemma and part of speech, i.e. a spelling-keyed grouping. F239 repudiates the spelling unit; F242.3 says synonyms and conjugations are folded into one base word with modifiers. |
| L181-185 cell states: decided (+1/-1/0), proved silent, typed residual | G in part (F118, F140). C in part. | Thesis 2.3/2.5: Null is a decided value (F140). It is written "silent" here. "0 explicit absence (F118)" is superseded by F242.7. |
| L187-190 every decided or silent cell carries a proof; fill quota is not required | G | F180 "has a rule behind it or a direct warrant ... or it gets tossed". |
| E1 L197-213 cell state and ledger | B for cells.py (unpaired banks start {+1,0,SILENT}, matching F040). Ledger not built (no ledger.py). | F180 grounds the warrant requirement. The source line "F118: 0 is explicit absence" is superseded wording. |
| E2 L215-232 source lenses; ratings never write (F115) | G; B (projection.py) | F056, F115 "NSM keeps pure correctness in representation, not vibes", F017, F018. |
| E3 L234-247 prime foundation, hand-written | G; primes.py absent, prime_profiles.json present | F088: "written by hand ... amino acids". F148: not a one-cell vector. "72 primes x 56 = 4,032" counts the 14 negative poles as separate readings. F076: they are the same word with a sign flip. Thesis 2.1 gives 58/56. |
| E4 L249-269 relations between banks; NSM laws | G for the principle. B for laws.py/guards.py/relations.py/closure.py. nsm_laws.py absent. | F088, F067, F073. |
| E5 L271-296 coherence, per reading and across population; "every time means the contradicting set is empty" | G for F101/F108. C in part. | The per-reading "Agreement settles a value" line contradicts Principle 5.4 (see proposal). "Contradicting set is empty" conflicts with F148: "A rule is valid even if its not perfect. Rules have exceptions" and with thesis Principle 6.16 (counterexample demotes a rule to a default and becomes its veto). The plan only narrows by type or records a finding. B for coherence.py. |
| E6 L298-322 admission gate: stated-fact confirmation, plurality, kappa>0; verdict names ADMITTED/NARROWED/FINDING/UNCONFIRMED/UNEXPOSED/NO_REACH; "two records of one dataset not a witness"; typed scopes = strict ancestors | G for the SW gate (F148, F235.4 point to the SW paper). U for the verdict names and the dataset-family rules. B for admission.py. | The thesis's own vocabulary is TrialLedger's six effect codes (withheld, no_consumer, narrowed, guarded, redundant, inactive; Def 5.6). The plan's six names are not it. The two-dataset condition is F243.11, which the thesis reads as a gate on which relations may narrow, never a value. |
| E7 censors L324-351: "A censor ... admitted by E6 with a sourced near-miss"; Zero is written when explicit absence is warranted; SILENT when shown silent | G for the censor idea (F059, F195, NS §9). C for "explicit absence" as the zero rule. | F243.5 states the zero rule, and the plan never uses it: if flipping the sign carries no information, the bank is 0. censors.py is absent. |
| E7 "NSM completeness zeros" L335-342: for an explicated sense, an expressible bank it neither mentions nor reaches is 0 | C (grounded in part) | Partial ground: F194 "Yes, do so, properly" answers a side-agent note (F193) proposing zeros "only from a word's own full explication". Contradiction: F243.3: "'Good' for 'dog' is none, not 0 ... not a core part of the definition ... but sentences *can* assign 'good'". Thesis Principle 2.6b/6.7: absence from an explication does not warrant 0. F243.5 warrants 0 only for orthogonality. F194: "Others should NOT be automatically filled in with zeros." B for nsm.py rule 8 (nsm.py:21-44, 578-710). |
| E7 "This replaces the Nov 27 ruling that wrote SILENT" | C | Writing Null for a bank outside the definition is F243.3's answer. The plan now writes 0 there. |
| E7 reviewed zero table, approved by Rohan before install | G | F236 ("Draft the full zero table ... Yes to both"), F237 ("yes, agree with your read"), F195 ("CORE part"), F180. Not built (task 7.3). |
| E7 valency censor "79,780 zeros as a predecessor" | U/C risk | No quote warrants a persons-only-predicate rule writing 0. Thesis 6.8: no blanket zero by part of speech or category. Tasks 5.1 progress also lists 1,253,536 zeros from POS head laws ("substantive banks of verb and adjective heads, SOMETHING of adjectives"). Grounded only for adjectives (F057: "Can an adjective ... carry a 'THING: +1' score? Of course not"). For verbs and for 0-versus-Null it is not. I did not read laws.py/bank_laws.json to the rule level. |
| E8 L353-396 inheritance; kind-of, synonymy, form-of, entailment, molecule edges as typed defaults | G | F219, F220, F041, F185 (root table "correct"). B for inheritance.py. "Hub silence never carries": consistent with the TrialLedger default model. |
| E8 root table returns as sourced table, Rohan-approved rows | G | F235.1 "Yes", F236, F237. Not built (task 6.3). |
| E8 Wiktionary bindings: form_of/alt_of, synonyms, editor-link alignment to WordNet by unique ancestor | G for form_of and F080 (no gloss text) and F238 (relate conjugated forms to the root). U for the editor-link unique-ancestor alignment. | The alignment is an agent invention modelled on sparse-wiki; no quote asks for it. form_of is handled as an interpolated inheritance edge between separate readings, not as base word plus modifier (F242.3). B for wiktionary_binding.py. |
| E8 unaligned definitions as obligations, resolved by exclusion; conflict = evidence of distinct sense | G in principle (F167 "lock") | The "obligation" mechanism is invented. |
| E9 L398-413 closure to fixed point, worklist, H split by cause | G for scale (F222). B for closure.py/measure.py. | Thesis Def 6.14. |
| E10 senses L415-453 (lemma+POS grouping; interference; "equality ... brittle") | C | See design L41-43. Plus F239/F242.3. senses.py:11-17: "'same bank encodings' read as equality was the brittle failure F235 names". F235 does not say that; it names "too messy" and "too brittle" in the context of the load-bearing test, and it answers "Yes" to "same across evidenced members". |
| E10 "A prime reading's sense absorbs nothing" | U | No quote. |
| E10 evidence-free definition joins unique core at interpolated standing | U (G for interpolated standing: TrialLedger) | Eligibility rule invented. |
| E10 "One definition alone against a core of two or more is an out-of-variance exception" | G for the term (F173.2) / U for the count rule | "two or more" is a count; F173.2 says "a single input completely destroys the coherence model". |
| E10 standing "confirmed" (two or more members, disjoint dataset sets) / "single" | B (senses.py) and consistent with thesis 5.5 remark | The thesis marks this a [synthesis]. F245.3: "IDK man, math answers it. 'significance weighting' and the trialledger example". |
| E10 L428-430: "lone decided bank each" brittleness | none | Not his claim. |
| E11 L455-469 sentence selection by the existing harness; published values include interpolated cells; "SILENT is written as an empty domain (F118) and is never a value" | G for F198/F167 ("Grammar is a constraint harness"). C for "SILENT ... never a value". | F140: "If we have confirmed something SHOULD be silent, then it is not uncertain or an unresolved degree of freedom". F242.7: Null is one of four values. Thesis Principle 2.5. The sentence-scale mechanism is not specified (see Missing). store.py exists (B). |
| E12 L471-482 tail: typed request, legal states with warrants, answer is a rule-candidate premise | G | F078, F119, F148, F047. Missing F243.1 exception clause. tail.py absent. |
| Scale L484-488 | G | F222. |
| "Settled" L492: feeling nouns carry valence | G | F173.1 option (c). |
| "Settled" L493-494: model never decides; hub teaching deleted | G | F175, F180, F235.2. |
| "Settled" L495: "There is no main sense (20:20)" | G in part (F197). C in part (F242.4 allows a per-sense prior). | See design L45-47. |
| "Settled" L496-497: pointer follows build | G | F203: "just set the pointed and stop this nonsense 'publish' cycle". |
| "Settled" L498: statistical lexicons never write (2026-11-26 17:01) | G by citation, unverified | Consistent with F225, F115. |
| "Settled" L499-500: at most three lexicon copies | G by citation (F219 / 2026-11-26 19:38), unverified | F219's visible text is a context line. |
| Open points L502-510 (load-bearing banks, zero/silence boundary per bank, 401,593 vs 401,596) | none | Questions. The zero/silence boundary is now answered by F242.7 and F243.3-5, which the plan lacks. |

## tasks.md

| Task | Class | Evidence |
|---|---|---|
| 0.1 move NSM chart data / identity helpers [x] | B | Housekeeping. |
| 0.2 delete old builder and CLI [x] | G by F227 | Housekeeping. |
| 1.1 source manifest, 401,596 readings, competence | G (F056); partial B | inventory.py. Competence and binding not done. |
| 1.2 bank registry; "NUMBER and hierarchy stay separate" | G | F098, F243.2, F243.6. B for cells.py BANKS. |
| 2.1 cells.py [x] | B | cells.py. |
| 2.2 ledger.py: derived cells cannot certify each other | G (F180); U for the module (not built) | SW/NS "self-confirming cannot certify". |
| 2.3 relations/closure; cold-vs-incremental | B (closure.py, 9 tests); cold replay "still to do" | F073, F088. |
| 3.1 projection.py [x] | B | F115, F056, F233 (USAS with FrameNet). |
| 4.1 primes.py | G (F088, F148); not built | |
| 5.1 nsm_laws.py; progress: 1,253,536 POS-law zeros | G in part (F067, F088); C risk for the verb/adjective head zeros | Thesis 6.8, F234. See E7. |
| 6.1 inheritance.py | G (F219, F220); B | |
| 6.2 Wiktionary bindings | see E8 | |
| 6.3 root table | G (F235.1, F236, F237); waits for Rohan's row rulings | |
| Execution/Findings 2026-11-27 L99-148: obligations, verb-inheritance audit, "Finding for Rohan: i/you SOMEONE +1 against the one-hot law (F088)", 0 admitted rules, tail measurement | none (status notes) | Statuses of work. "Zeros carry along kind-of and similar_to" (L120) carries zeros by inheritance, which the thesis does not address. |
| 2026-11-27 decisions: hub teaching withdrawn | G | F175, F180, F235.2. |
| 2026-11-27 decisions: USAS contracts with FrameNet | G | F233 "Yes, with FrameNet". |
| 2026-11-27 decisions: "No noun GOOD-0 law" | G | F234 "No law". Thesis F243.3 adds that GOOD for dog is Null, not 0. The plan does not say what it is. |
| 7.1 censors.py | G for the idea (F059, F195); not built | Uses the "explicit absence" zero warrant (see E7). |
| 7.2 NSM completeness zeros [x] | C (partly grounded in F194) | See E7. B for tests/test_lexicon_nsm_completeness.py (not opened). |
| 7.3 reviewed zero table | G | F236, F237, F194, F195. |
| 8.1 coherence.py | G (F101, F108); B | |
| 8.2 admission.py: SW gate | G (F148, F235.4 pointer); B | |
| 8.3 the loop until no admissible candidate adds reach | G (F148 SW, F222) | |
| 9.1 full round, zero model calls | G | F235.1, F180. |
| 10.0 senses.py "lock" collapses, "homonyms separate only on destructive interference" | C in part | F168.1/F235.4 (equality over load-bearing banks); F242.3; F239. G for the "lock" test (F167). |
| 10.0b senses by interference not equality [x] | C | senses.py:11-17 and tests. Cites F167/F235 for dropping equality. |
| 10.1 senses and store; "one sense per part of speech without a frequency winner" | G (F167, F197) in part; C in part (no prior) | |
| 11.1 tail.py | G (F078, F148) | Missing F243.1 exception. |
| 12.1 two-sign audit; pointer follows; at most three copies | G (F203, F219) | |
| Header "Implementation is delegated ... implementers with written briefs" | none | Process; consistent with CLAUDE.md lead/worker rules. |

## specs/lexicon-construction/spec.md

| Requirement / scenario | Class | Evidence |
|---|---|---|
| R1 One population state of four-state cells; singleton decided, 2+ residual, empty conflict; "Zero and silence SHALL remain distinct" | G, B | F118, F140, F242.2, F242.7. cells.py:1-6. Thesis Def 2.7. |
| R1 scenario "Silence is not zero": not 0 unless a warrant of explicit absence; SILENT only under warrant of definitional silence | C in part | F243.5 (0 warrant is sign-irrelevance), F242.7. "Explicit absence" is superseded wording. SILENT written as a decided value, but never called Null. |
| R1 scenario "Nothing lives in a side layer" | none | Design principle, no source. |
| R2 Sources write only within competence; ratings never write; two encodings of one observation count once | G | F115, F116, F017, F056. |
| R2 scenario "A rating does not write a bank" | G | F115. |
| R3 Relations propagate; order-independent fixed point | G | F073, F088. Thesis Def 6.14. |
| R3 scenario "Two premises together remove a state" | G | F073 "conjunctive". |
| R3 scenario "scale of the lexicon; no per-definition resolution; cold and incremental agree" | G | F222. Cold replay not yet done (tasks.md L43-44). |
| R4 Coherence = agreement among independent sources; relation proposed only with an empty counterexample set; no probability, rate, support count | G for the no-threshold part (F225). C for "settle a cell where independent competent sources agree" and for "only when exact counterexample set is empty". | Principle 5.4/1.5; F148 ("Rules have exceptions"); thesis Principle 6.16. |
| R4 scenario "Unknown is not a counterexample" | G (TLT; thesis 6.18) | |
| R4 scenario "Disagreement is investigated, not voted" | G | F112: "we investigate informational disagreemenf from the core rule!". |
| R5 Admission by SW gate; narrow or record a finding | G in principle (F148, F235.4) | Spec has no "default with veto" outcome. |
| R5 scenarios "A rule cannot confirm itself", "A redundant rule earns nothing" | G (SW pointer) | |
| R6 Positive values need a positive root | G | F204, F184. |
| R6 scenario "Exclusion alone does not define a thing" | G | F184, F204, F242.1. |
| R7 "A complete explication zeroes what it shows orthogonal"; SHALL NOT write SILENT | C | F243.3, F243.5, F242.7, F194 (see E7). Thesis Principle 2.6b. |
| R7 scenario "An unmentioned expressible bank is 0": typed explication never mentions FEEL, so FEEL = 0 | C | The F243.3 pattern: a bank a sentence can assign but the definition does not state is Null, not 0. |
| R8 root table sourced and reviewed zero table, writes only if sourced or approved by Rohan | G | F235.1, F236, F237, F180. |
| R8 scenario "An unapproved row writes nothing" | G | |
| R9 Inheritance as defeasible defaults; hub silence not inherited | G | F220, F219, F041. |
| R9 scenario "Conflicting defaults are suspended" | G (TrialLedger; F236) | |
| R10 Senses form by homonym/coherence collapse; "Equal encodings SHALL NOT be required" | C | F168.1; F235.4; F242.3; F239. |
| R10 scenarios: "go" members stay one sense; "went" confident zeros split; "lock"; unlinked definition joins core; destructive interference separates | G for the "lock" and out-of-variance ideas (F167). C for the equality drop. U for the "went"/"go" mechanics and "joins its word's core". | Acceptance cases are agent-chosen. |
| R11 Out-of-variance definitions kept apart; evidence-free join the core | G (F173.2) for the term; U for the rule as stated | |
| R12 Every POS keeps a sense; "no sense SHALL be ranked as a main sense"; encoding = intersection over members that decide it | G for POS (F167). C in part for "no ranking". U for the intersection rule. | F242.4/F243.9 allow a per-sense usage prior as a ranking. F197 bans only a singular frequency-defined winner. |
| R12 scenario "A POS with only evidence-free definitions still has one sense" | G (F167) | |
| R13 Every sense cell carries a standing (confirmed/single); prime reading absorbs nothing | B (senses.py); consistent with thesis 5.5 [synthesis]. G for neither in his words. | F245.3 "math answers it". |
| R13 scenarios "Two independent families confirm a bank", "evidence-free receives encoding as assumed" | B | |
| R14 Every round measured: H, census, warrant, conflicts, reach, wall time | G | F222, F058. B (measure.py). |
| R14 scenario "Progress is a measurement" | G | F222. |
| R15 Model only a bounded typed tail; no model teaches a hub; answer becomes rule candidate | G | F175, F180, F235.2, F078, F148. F243.1 allows the answer to enter if it passes the rules, unless a specific reason warrants an exception; the spec has no exception. |
| R15 scenario "A stale answer cannot write" | G in spirit | |
| R16 Pointer follows the build; at most three copies | G | F203; F219 (unverified). |
| R16 scenario "pointer set without publish cycle" | G | F201-F203. |

## Missing from the plan (required by thesis or founder words, with no counterpart)

1. **Base word as the lexical unit (F238, F239, F242.3, thesis Def 3.1/Principle 3.2).** Nothing folds synonyms, inflected forms or derived forms into one base word plus modifiers. The plan groups per lemma and part of speech, which is the spelling-keyed unit F239 repudiates. The `form_of`/`alt_of` edge is an interpolated default, not a fold.
2. **Modifiers and derivation (F242 "Derivation--yes", F245.1, thesis Principle 3.11).** No derivational operator, no cells written by a modifier (-er writes SOMEONE), no inflection-as-modifier mechanism, no left-to-right modifier resolution (the last is idea-dump origin only, F210).
3. **Four values with Null (F242.2, F242.7).** The plan calls the fourth value SILENT, treats it as "proven absence / proven silence", and never states the Null criterion. Missing items:
   - when asserting would overstate warrant;
   - the F243.3 case (GOOD for dog is Null);
   - F243.10 (members differ on a non-load-bearing bank gives Null).
   Spec and E11 say SILENT is "never a value", which conflicts with F140 and thesis 2.5.
4. **The informational zero rule (F243.5, thesis 2.6c/2.10c).** The plan's only zero warrants are "explicit absence" (F118 wording, superseded) and NSM completeness. The sign-flip test is absent.
5. **Intensity (F096-F098, F125-F126, F243.2, F243.6, F244).** No NUMBER scalar on sense records, no rule for the banks where words are rankable by hierarchy, no relative scale position, no INTENSITY-bank treatment or HIER± set-aside rationale. Task 1.2 says only "NUMBER and hierarchy stay separate".
6. **Sentence-scale homonym resolution (F167 florbles, F198, F242.4).** E11 delegates to "the existing grammatical harness". There is no mechanism that types unknown words from sentence shape, selects among base words, or composes scales (F243.8). The florbles sentence is only an acceptance test.
7. **The Zipf prior, allowed and audited (F242.4, F243.9, F245.2).** There is a per-sense usage prior that orders candidates to check, and may stand in for ties. A zero-attested reading is allowed and audited, not blocked by the SSL 9.2 frequency gate. The plan has none of this, and forbids ranking.
8. **Load-bearing by retraction (F168.2, F235.4, F245.3, thesis Def 5.6/Principle 6.17).** There is no marginal-retraction measure and no closed effect vocabulary (withheld, no_consumer, narrowed, guarded, redundant, inactive). The plan substitutes "decided by a warrant" and its own six verdict names. The F235.4 sameness test across evidenced members is not implemented.
9. **Counterexample becomes a default with a veto (F148, thesis Principle 6.16).** A rule with a known counterexample stays alive, demoted to a default, with the counterexample as a `forbids` guard. The plan narrows or refuses.
10. **Tiers of rule (F076, F148, thesis Principle 6.11).** Definitional, reduction and long-tail rules are not distinguished.
11. **Rule standings (thesis 6.15).** There is no "proposed" standing, no weakest-premise governs, and no "consumer declares standings it accepts" (the plan has known and interpolated only).
12. **kappa over both graphs (F243.13 "Both").** The plan uses kappa as a stop and as hub coverage, but does not state hub ordering over the IS-A genealogy plus bank relations.
13. **Tail candidate must pass the rules unless a specific reason warrants an exception (F243.1).** The plan has no exception path.
14. **NOT bank versus sign (F243.12).** Negation versus opposition is not mentioned.
15. **Symbolic repair only (F124, thesis Principle 6.27/R27).** There is no stated rule that a fix is a symbolic rule or a post-assignment cleanup, never a word-specific fit.
16. **Resolve/abstain/wrong reported separately (thesis 6.18, R26).** Task 12.1's audit counts four error kinds, not these three outcomes.
17. **The "both stages" reading of sense identity (F242.3, thesis C5).** Interference produces each candidate vector; equality over load-bearing banks merges records into a base word. The plan keeps only interference.
18. **The plan's authority list stops at F160 and its design cites no F236-F246 ruling** (F236, F237, F242, F243, F244, F245, F246).

## Tally

Counting each row above as one element (the grouped scenario rows count once):
- GROUNDED (G, including G-with-caveat): about 63.
- BUILT-AND-CONSISTENT (B), counted only where B is the sole class: about 4 (cells.py, projection.py, closure/measure, senses standing). Many other rows carry B as a secondary tag.
- CONTRADICTS (C, whole or in part): 14 rows:
  1. proposal "equal encodings" (inconsistent with its own design);
  2. proposal "definition-indexed" and design "unit is the SENSE" (F239/F242.3);
  3. design/E10/spec R10 "interference only, equality not required" (F168.1, F235.4, F242.3);
  4. design L163-164 "equality withdrawn by F235";
  5. "Agreement settles a value" (proposal, E5, spec R4);
  6. "exact counterexample set is empty" with no default-and-veto (F148);
  7. zero = "proven/explicit absence" (design L52-56, E7, spec R1);
  8. E7 NSM completeness zeros and the "replaces SILENT" claim (F243.3/F243.5);
  9. spec R7 and its scenario;
  10. "SILENT is never a value" (E11, spec);
  11. "no sense ranked as a main sense" / no prior (F242.4, F243.9);
  12. the E7 valency and POS head-law zero blocks (thesis 6.8; part grounded in F057 for adjectives);
  13. "confident zeros are censors from near-misses" (F059, F243.5);
  14. the unit (spelling-keyed senses) overlaps 2.
- UNSUPPORTED (U): about 12 rows:
  - the Wiktionary editor-link unique-ancestor alignment;
  - the "evidence-free joins unique core" eligibility rule;
  - "prime reading absorbs nothing";
  - "one against a core of two or more";
  - the six verdict names;
  - dataset-family witness rules;
  - the "F235 four corrections" attributions;
  - the stale "F001-F160" authority line;
  - the "went/go" acceptance mechanics;
  - the valency censor count basis;
  - zeros carried along kind-of/similar_to;
  - the "node budget" guard.
- Not built though named in the plan: ledger.py, primes.py, nsm_laws.py, censors.py, tail.py; tasks 1.1/1.2 (partial), 2.2, 4.1, 5.1, 6.1-6.3, 7.1, 7.3, 8.x, 9.1, 10.1, 11.1, 12.1 are open.
- Missing from the plan entirely: 18 items above.
