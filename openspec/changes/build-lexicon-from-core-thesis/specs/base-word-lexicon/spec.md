## ADDED Requirements

### Requirement: The basis is 56 banks and an intensity scalar
The lexicon SHALL be a closed basis of 56 banks, the 72 primitive names with each of the 14 negative poles folded onto its positive pole as a sign and HIER_PLUS and HIER_MINUS set aside as the hierarchy modifier. NUMBER, the intensity scalar, SHALL be an operation outside the 56. INTENSITY SHALL be one of the 56 (F242.5, F243.2, F243.6, F244).

#### Scenario: An antonym is a sign flip
- **WHEN** the pair GOOD and BAD is encoded
- **THEN** it is one bank, with +1 for GOOD and -1 for BAD, not two banks (F076)

#### Scenario: Huge is a multiplier in size
- **WHEN** "huge" is encoded
- **THEN** it is BIG with a larger scale position, not a change in count or in any other bank (F243.6)

### Requirement: A cell has four values and two statuses
A cell SHALL hold +1, -1, 0 or Null, or SHALL be unresolved (more than one legal value) or in conflict (none). Null, 0 and unresolved SHALL NOT be conflated (F242.2, F242.7, F140). A bank with no opposite pole SHALL hold +1 or 0 (F040: "Use only 0/+1 for unpaired primes") and Null (F242.7, any bank), and SHALL have no -1 (that F040 and F242.7 agree on this is the thesis's reading [synthesis]).

#### Scenario: Null is decided, not unresolved
- **WHEN** a bank is decided to be neither relevant nor irrelevant to a word
- **THEN** it holds Null and is not an open degree of freedom (F140)

#### Scenario: A unipolar bank has three values
- **WHEN** a bank has no opposite pole, such as FEEL
- **THEN** its legal values are +1 or 0 (F040) and Null (F242.7), and -1 is not legal

#### Scenario: The artifact names the fourth value Null
- **WHEN** a decided Null cell is written to the runtime artifact
- **THEN** the artifact names it Null, keeps it apart from an unresolved cell in the same row, and no consumer reads it as one (F242.2, F242.7)

### Requirement: Null is written by decision when asserting would overstate warrant
A bank SHALL be Null when it is "neither relevant or not relevant" and any confident assertion would be "unhelpful, impossible to do properly, or actively misleading" (F242.7, F059, F140). Absence of evidence alone SHALL NOT write Null and SHALL leave the cell unresolved [synthesis: the thesis's reading, 6.13, not F242.7]. GOOD is an evaluative bank: on a noun whose own definition states no evaluation it SHALL be Null (F251.5).

#### Scenario: GOOD for dog is Null
- **WHEN** the GOOD bank of "dog" is decided
- **THEN** it is Null and not 0 (F243.3, F251.5: "a dog is a dog ... "dog" in isolation isn't good"), because "good" is not part of the definition of a dog

#### Scenario: The sentence scale may assign GOOD
- **WHEN** a sentence says "you're a good dog"
- **THEN** the sentence-scale grammatical constraint may assign GOOD to the dog, and the lexicon's Null for "dog" is not rewritten (F251.5)

### Requirement: A bank is 0 only when its sign carries no information
A bank SHALL be 0 only when definitional orthogonality is derived: flipping the sign changes no information and gives no wrong information about the word. A 0 SHALL carry its recorded warrant. The one table of zeros allowed is the reviewed zero table he approved (F236, F237). No other mass-zero law and no template zero SHALL be written (F243.5, F194, F234).

#### Scenario: No zero for every noun
- **WHEN** a rule would set GOOD to 0 on every noun that is not a feeling
- **THEN** the rule is refused and no cell changes (F234)

#### Scenario: The reviewed zero table
- **WHEN** a row of the reviewed zero table is approved with its reason
- **THEN** it may write its zero, with that reason as its warrant (F236, F237)

### Requirement: A signed value needs a positive warrant
A +1 or -1 SHALL be written only because a source assertion, a rule with satisfied guards or a forced obligation states it of the word's own definition (F204, F184, F251.11). F242.1 has two halves: "Exclusion ALONE does not encode meaning. But exclusion can and does encode a very significant amount of meaning."

#### Scenario: Exclusion alone does not define
- **WHEN** every state of a bank but +1 has been removed and no positive source states it
- **THEN** the cell is reported as missing a positive warrant and is not written as +1 (F204)

#### Scenario: A forced obligation is a positive warrant
- **WHEN** a group of obligations leaves one reading and forces a signed value on it
- **THEN** the value is written with the obligation as its warrant and is not reported as missing one (F251.11, F073)

#### Scenario: An inherited positive root is a positive warrant
- **WHEN** a default carries a positive root to a member and no veto holds
- **THEN** the value is written at interpolated standing with the root as its warrant (F219, F220) [reading, not his words]

#### Scenario: Exclusion encodes a significant amount
- **WHEN** a bank is decided 0 by the rule of F243.5
- **THEN** the alternatives it removes narrow the remaining cells (F242.1, F195)

### Requirement: The unit is the base word
The lexicon's unit SHALL be the base word, one unambiguous definition. A spelling SHALL NOT be a lexical entry. Each distinct word SHALL be its own base word; synonyms SHALL NOT be folded (F247.1). An inflected form SHALL be a base word plus a modifier, a derived form a base word plus a derivational modifier where one is ruled for it, and a homonym a selection among base words (F238, F239, F242, F242.3, F245.1).

#### Scenario: Synonyms are different words
- **WHEN** two synonyms are encoded
- **THEN** each is its own base word, and their relation is similarity between their vectors, not a fold (F247.1)

#### Scenario: Lemmas of one synset are different words with one encoding
- **WHEN** the lemmas of one WordNet synset are encoded
- **THEN** each is its own base word, and their encodings are identical, which is identity of encoding and not a fold (F252.c)

#### Scenario: Ran and run are one word
- **WHEN** "ran" and "run" are looked up
- **THEN** they are one base word with a tense modifier (F238, F242.3; F247.1: "just the *base*, not every conjugated form")

### Requirement: A derivational modifier can write cells
A derivational modifier SHALL be applied to a base word as a modifier, and it MAY write cells of its own (F242, F245.1).

#### Scenario: Runner
- **WHEN** "runner" is built from the base word "run" and the agentive -er
- **THEN** -er writes SOMEONE as the head, beyond relating "runner" to "run" (F245.1)

#### Scenario: Agent nouns write SOMEONE and an instrument does not
- **WHEN** an -er word is an agent noun, an occupation or an inhabitant, or an -or agent noun, and when it is an instrument such as "grinder"
- **THEN** the first writes SOMEONE as the head and the instrument does not, the rule being provisional (F251.3)

### Requirement: Intensity is a relative position that changes no bank
NUMBER SHALL hold a relative scale position only on banks where words are rankable by hierarchy. It SHALL NOT change which banks are filled or any sign, and SHALL NOT be an absolute number with a unit. NUMBER is a relative measure between otherwise-identical words (F098, F243.6). Positions SHALL come from the local scales and ordered data, as order only, on the bank the words share, and no source SHALL assign a bank value (F255, F251.8).

#### Scenario: A scale sits on the bank its words share
- **WHEN** two size words are ordered on a scale
- **THEN** their positions are on BIG, read from their own cells, and the ordering source assigns no bank value (F255)

#### Scenario: Tired and exhausted
- **WHEN** "tired" and "exhausted" are encoded
- **THEN** they are two entries with identical bank encodings, the same banks and signs, differing only by NUMBER (F098, F247.1, F248.1: "Yes")

#### Scenario: Very very good (idea-dump example, not a requirement)
- **WHEN** "very very good" and "extremely good" are considered
- **THEN** they are approximately the same, GOOD with a higher scale position; the example is sentence_architecture.md:13 (F210) and is not binding (F247.2)

#### Scenario: A level is an order, not a count
- **WHEN** NUMBER is stored for a base word
- **THEN** it is a position in an order among words ranked on one bank, and it is not a count of HIER marks or a magnitude (F096, F098; thesis S9)

### Requirement: Negation and opposition are different
The bank NOT SHALL be the concept of negation. Opposition SHALL be the sign -1 on a bank (F243.12).

#### Scenario: Love and hate
- **WHEN** "love" and "hate" are encoded
- **THEN** they are opposites on a sign yet share most banks, and NOT is not written to express the opposition (F243.12, origin SA:10)

### Requirement: Grammar constrains meaning before definitions are read
At the sentence scale the part of speech and head type SHALL decide which banks can apply to a word as content, before any source definition is consulted (F167, F057).

#### Scenario: The florbles
- **WHEN** "The florbles are bigger than the blobbles" is read with two unknown words
- **THEN** grammar and constraint propagation type each as a noun and an object, related by size, with no definition read, and the plural is separable from the base (F167, F251.6)

#### Scenario: An unknown word arrives typed
- **WHEN** a word with no definition is read in a sentence
- **THEN** the part of speech and head type the sentence gives it remove the banks that cannot apply to it, and no bank is filled (F167, F057)

### Requirement: Sentence-scale selection among base words is part of propagation
The base word for a spelling SHALL be selected by the sentence's grammatical constraint as part of constraint propagation, not as a later stage. A usage prior, SUBTLEX counts (F251.7), MAY order the candidates to check and SHALL NOT admit one unchecked. After propagation, FLAGGED FOR AUDIT (F254), it MAY pick the most common legal sense, recorded as `usage_prior`. The prior can be allowed to stand in for now (F243.9: "usage prior can be allowed to stand in for now") (F198, F242.4).

#### Scenario: A prior only orders
- **WHEN** the usual sense of a word is most frequent
- **THEN** it is checked first and is accepted only if no sentence constraint removes it (F242.4)

#### Scenario: A prior picks only after propagation
- **WHEN** grammar and syntax have removed the illegal senses and more than one legal sense remains
- **THEN** the more common legal one may be picked and is recorded with the warrant `usage_prior`; the prior is never applied before propagation or to a removed sense (F254, F252.9)

#### Scenario: He went to the bank
- **WHEN** "He went to the bank" leaves both the riverside and the institution legal after propagation
- **THEN** the more common one is picked and the pick is recorded as `usage_prior`, flagged for audit (F254)

#### Scenario: A zero-attested reading is allowed and audited
- **WHEN** a reading has no corpus attestation
- **THEN** it is not blocked by a frequency gate, and it is audited afterwards (F245.2)

### Requirement: Records collapse into base words by coherence over load-bearing banks
A spelling's records SHALL be collapsed by coherence: two definitions are the same sense if they resolve to the same encodings across the load-bearing banks. The collapse SHALL keep at least one base word for each part of speech present. It SHALL use no count, threshold or vote (F167, F168.1, F235.4, F225).

#### Scenario: Lock
- **WHEN** the 44 records of "lock" are collapsed
- **THEN** a few base words remain, and the number is a result, not an input (F167)

### Requirement: Senses are decided in two stages
Interference SHALL produce each candidate definition's vector. Equality across the load-bearing banks SHALL then decide which candidates are one base word (F242.3). A single input that breaks coherence on a bank SHALL be set aside as noise (F173.2, F248.2). Definitions that contradict on a load-bearing bank with no single input SHALL be homonyms (F252.d).

#### Scenario: Both stages
- **WHEN** two records have the same encodings on every load-bearing bank
- **THEN** they are one base word, and a lone record that breaks the coherence is an out-of-variance exception (F173.2)

#### Scenario: A single input is noise
- **WHEN** one definition's removal leaves a bank the same across the rest
- **THEN** it is set aside as noise, is not a sense, and does not change the core (F248.2, F252.f)

#### Scenario: The single input is not a count
- **WHEN** two or more definitions disagree with the rest on one bank
- **THEN** none is set aside as noise for it, and they are homonyms (F252.d, F252.f)

#### Scenario: Two contradicting definitions are two homonyms
- **WHEN** two definitions contradict on a load-bearing bank
- **THEN** each is its own base word (F252.d)

#### Scenario: An evidence-free definition joins the core
- **WHEN** a definition has no evidence of its own and its part of speech has one core
- **THEN** it joins that core (F252.e)

#### Scenario: A part of speech with no evidence still gets a base word
- **WHEN** no definition of a part of speech has evidence
- **THEN** that part of speech still has one base word (F252.e, F167)

### Requirement: A bank is load-bearing only when it is the same across a sense's evidenced members
A bank SHALL count as load-bearing for a sense only when it is decided by warrant and the same across the sense's evidenced members, once a single input is set aside (F235.4, F252.f), with exceptions recorded against the rule. A bank that differs across members and is not load-bearing SHALL be Null (F243.10). A premise's effect SHALL be measured by marginal retraction, labelled withheld, no_consumer, narrowed, guarded, redundant or inactive (TrialLedger).

#### Scenario: Members differ on a bank that is not load-bearing
- **WHEN** a sense's evidenced members differ on a bank that is not load-bearing
- **THEN** the bank is Null (F243.10)

#### Scenario: Confirmed or single [synthesis]
- **WHEN** retracting any single member leaves a bank decided by another independent source
- **THEN** the bank is confirmed, and single if one member carries it alone, with no number of members required (thesis 5.5, [synthesis]; F245.3 says only "math answers it")

#### Scenario: Retraction measures the effect
- **WHEN** one premise is retracted and the closure is recomputed
- **THEN** its effect is reported as withheld, no_consumer, narrowed, guarded, redundant or inactive and by no other name (TrialLedger)

### Requirement: Every value carries its warrant, and a model is never the warrant
Every value SHALL carry the rule or source that warrants it, and an addition with neither SHALL be removed. A model's answer SHALL NOT be a value's warrant. A tail model SHALL take typed input on the residual only, and its answer SHALL be a candidate that passes the rules unless a specific reason warrants an exception (F176, F180, F243.1).

#### Scenario: A model answer without a rule is tossed
- **WHEN** an addition has no rule and no direct source warrant
- **THEN** it is removed from the build (F180)

#### Scenario: No model at scale
- **WHEN** the lexicon is built
- **THEN** no model is launched over the population (F175, F177)

### Requirement: No threshold, vote or similarity decides a value
A bank SHALL be filled only because an admitted constraint leaves one state. No threshold, no vote of sources, no agreement alone and no cosine SHALL fill it or admit a rule (F225, F182, Principle 1.5).

#### Scenario: Agreement alone writes nothing
- **WHEN** two sources agree on a bank and no constraint leaves one state
- **THEN** the cell stays unresolved (F225)

### Requirement: Domains start full and narrow only on typed statements
A cell's domain SHALL start as every legal value and SHALL narrow only where a typed statement states it. Silence SHALL NOT narrow. Closure SHALL be order-independent, and an empty domain SHALL be a named conflict with its causes (TrialLedger `coherence.py`; thesis 6.14 [synthesis]).

#### Scenario: A conflict names its causes
- **WHEN** two admitted constraints leave a cell no legal value
- **THEN** it is a conflict that names both causes, and nothing is chosen by vote

#### Scenario: Order does not matter
- **WHEN** the same relations are applied in two orders, or one set after another, from the opening state
- **THEN** the closed state is equal and every removal names its relation (TrialLedger `coherence.close`)

### Requirement: Rules have kinds and results have standings
A rule SHALL be strict, default or proposal, and a result SHALL be known, interpolated or proposed. The weakest premise SHALL govern, a proposal SHALL NOT be built on, and a program SHALL NOT promote a standing (TrialLedger `coherence.py`; thesis 6.15 [synthesis]).

#### Scenario: A default stays interpolated
- **WHEN** a value is carried by a default relation
- **THEN** its standing is interpolated and never known

#### Scenario: A proposal is not built on
- **WHEN** a result rests on a proposal
- **THEN** it is shown apart as proposed, and no known or interpolated result takes it as a premise

#### Scenario: The weakest premise governs
- **WHEN** a conclusion rests on a known premise and an interpolated one
- **THEN** its standing is interpolated

### Requirement: A counterexample demotes a rule to a default with a veto
A rule with a known counterexample SHALL be kept as a default, with the counterexample as a forbidding guard. It SHALL NOT be discarded. Exceptions SHALL be retractable records confirmed from the input, never from the builder's own output (F148, F235.4).

#### Scenario: Usually good, sometimes violated
- **WHEN** a rule holds for most words and one word violates it
- **THEN** the rule works outside that word, and the word is its veto (F148)

### Requirement: Rules come in three tiers
A rule SHALL be definitional (perfect, complete in scope), reduction (accurate where it fires, conditional) or in a tail of local violations handled as exceptions (F076, F148).

#### Scenario: Antonym folding
- **WHEN** BAD is folded onto GOOD
- **THEN** that is a definitional rule, and a multi-hop rule with a violation is a default (F148)

### Requirement: Independence is by lineage
Duplicate representations of the same evidence SHALL be counted as redundant and not as corroboration (F116, F171).

#### Scenario: Same evidence twice
- **WHEN** two records trace to the same underlying source assertion
- **THEN** they count once

### Requirement: Inheritance carries what a hub's own definition states
A hub's definitional content SHALL be carried to its members as a default through a reviewed rule, vetoed by a member's own evidence. The external hierarchy SHALL be a jump-start and not gold (F041, F219, F220, F185).

#### Scenario: A rule struck for putting a prime on every person
- **WHEN** a hub rule would put SOMETHING on every person
- **THEN** the rule is struck (F237)

#### Scenario: A member's own evidence vetoes the carry
- **WHEN** a member's own evidence contradicts a carried default
- **THEN** the default is suspended for that member, and nothing is chosen by vote (F219, F220)

### Requirement: A relation between banks found across datasets is a candidate
A relation stable across words that appear in more than one dataset SHALL be a candidate rule, admitted only after symbolic or common-sense validation. Coherence SHALL NOT be a statistic (F101, F108, F112, F225).

#### Scenario: Candidate, not rule
- **WHEN** one bank's value always goes with another's across many words
- **THEN** the relation is proposed and is admitted only once its relationship is explained

### Requirement: A censor must be spine-sourced and plural-preserving
A censor SHALL be admissible only if sourced from observed input and it leaves the space plural. A constraint authored by a model or a priori SHALL NOT gate (F059, Definition 6.22).

#### Scenario: An authored censor
- **WHEN** a censor is authored a priori
- **THEN** it is unverified and does not gate

### Requirement: Disagreements are localised and are the teaching signal
A disagreement between sources, rules and hand definitions SHALL be recorded per word, per bank and per source or rule, as information (F112, F148).

#### Scenario: A named disagreement
- **WHEN** a source and a rule disagree on one bank of one word
- **THEN** the record names the word, the bank and both causes

### Requirement: The lexicon holds definitions only
The lexicon SHALL hold the definitional contribution only. World facts, referents, proper names, jargon and world-affect SHALL NOT be written in it (F057, F115, F168.4).

#### Scenario: Jargon is not a base word
- **WHEN** a word is jargon, a specific term handled by the jargon system and better fit to sparse-wiki than to the semantic banks
- **THEN** it is not written in the lexicon (F168.4, F251.1, F255)

#### Scenario: Dog and cat
- **WHEN** "dog" and "cat" are encoded
- **THEN** they may be near-identical, correctly

#### Scenario: Hatred
- **WHEN** "hatred", a noun for a feeling, is encoded
- **THEN** it carries the negative valence of the feeling (F173.1: "Be *very judicious about this, but yes, choose (c)"), and the rule is applied only to a noun that denotes a feeling

### Requirement: Consistency over accuracy, and measurements carry their domain
The build SHALL be against one self-consistent baseline, claiming precision and not accuracy. Any measurement SHALL be reported with its domain, a replay SHALL show consistency and not correctness, and SemCor constants SHALL NOT be cited as constants of this lexicon (F144, thesis 0.4).

#### Scenario: A measured number
- **WHEN** a number is reported
- **THEN** it names the data it was measured on

#### Scenario: A count names its unit
- **WHEN** a round reports a number of base words
- **THEN** it names the unit, and a count of base words is not compared with a count of (lemma, part of speech) senses (F144, thesis 0.4)

### Requirement: Repairs are symbolic and unresolved decisions are named
A wrong assignment SHALL be repaired by a symbolic rule or a post-assignment cleanup, never by a word-specific fit. Unresolved decisions SHALL be reported with a named reason, as identified, abstained or wrong (F124, thesis 6.18).

#### Scenario: A word-specific fit
- **WHEN** a fix names one word
- **THEN** it is refused and a rule is sought instead

#### Scenario: Three outcomes reported apart
- **WHEN** a round reports its unresolved decisions
- **THEN** identified, abstained and wrong are separate counts, each with its reasons (thesis 6.18)

### Requirement: Hubs are determined in kappa order over both graphs
Highest-reach hubs SHALL be determined first, with kappa computed over both the IS-A genealogy and the relations between banks. A hub's value SHALL NOT come from a model (F243.13, F235.2).

#### Scenario: Order, not author
- **WHEN** hubs are ordered
- **THEN** order is by reach over both graphs, and values come from rules and sources

### Requirement: A base word is one record with a cell for each of the 56 banks
A base word SHALL be one record holding its part of speech, a cell for each of the 56 banks, its NUMBER position on the banks where words are rankable, the standing of each cell, the readings collapsed into it and the readings set aside as noise (F167, F242.3, F248.2).

#### Scenario: A base word's cells
- **WHEN** a base word is written
- **THEN** it has 56 cells, each holding a legal value of its bank or a status, and each decided cell carries its ledger entries (F242.7, F140)

### Requirement: A spelling is related to base words and modifiers by a source statement
A spelling SHALL be related to the base words it can name and to the modifiers that make it a form of one. Each relation SHALL cite a source statement. A spelling SHALL NOT be mapped by stripping an affix without one. A WordNet link SHALL be written only behind a second source and an audit receipt (F238, F242.3, F180, F251.2).

#### Scenario: A spelling with several base words
- **WHEN** "lock" is looked up
- **THEN** every base word it can name is returned with its part of speech, and the sentence scale selects among them (F167, F198)

#### Scenario: An inflected spelling maps by a source statement
- **WHEN** "ran" is mapped
- **THEN** the mapping cites a source statement of its inflection and its base, and not a suffix rule written for the case (F238, F180)

#### Scenario: An alternative spelling is the same word
- **WHEN** a spelling is an alternative spelling of another
- **THEN** it relates to the base words of the other with no modifier, and is not a base word of its own (F251.4)

#### Scenario: An abbreviation points back to its base word
- **WHEN** a spelling is an abbreviation or initialism of a word
- **THEN** it relates to that base word with no modifier, a misspelling goes to SymbolicSpellCheck's correction and a contraction stays closed-class grammar (F255)

#### Scenario: A WordNet-only link is not a warrant
- **WHEN** only a WordNet exception entry, morphy rule or `GSE/nlp/morphology.py` relates a spelling to a base
- **THEN** no relation is written, and it is listed for audit (F251.2)

#### Scenario: An archaic form is outside the live lexicon
- **WHEN** a form-of record is tagged archaic
- **THEN** it is mapped to no base word of the live lexicon and is not an inflection of it (F251.2)

### Requirement: A modifier writes only the cells its record declares
An inflectional modifier SHALL write no cell at the word scale. A derivational modifier SHALL write only the cells its record declares, each with a source warrant or his ruling, and an affix with neither writes nothing (F242.3, F245.1, F180).

#### Scenario: An inflection writes no cell
- **WHEN** "ran" is read as "run" with a past-tense modifier
- **THEN** the word-scale cells are those of "run" (thesis 3.3)

#### Scenario: A derivation without a warrant writes nothing
- **WHEN** an affix has no source warrant for any cell and no ruling
- **THEN** it relates its form to its base, writes no cell, and is listed as waiting for a ruling (F180)

### Requirement: Every cell value traces through the ledger to observations
Each decided cell SHALL cite ledger entries, an observation of a native source record or a derivation by a rule with its premises, and the chain SHALL end in observations. A model's tail answer SHALL enter as a proposal and SHALL NOT be a premise (F176, F180, F243.1).

#### Scenario: A value traces to observations
- **WHEN** a cell holds +1 by a rule
- **THEN** its derivation names the rule and its premises, and each premise resolves to an observation or a reviewed row (F180)

#### Scenario: A tail answer is a proposal
- **WHEN** the tail model answers for a residual cell
- **THEN** the answer is recorded as a proposal and writes the cell only if it passes the rules (F243.1)

### Requirement: The runtime reads the base word and Null
The runtime artifact SHALL give each base word one row that consumers read by spelling and part of speech, and SHALL store Null apart from an unresolved cell. A consumer SHALL NOT read an unresolved or Null cell as a sign (F167, F242.2).

#### Scenario: Null is not unresolved to the runtime
- **WHEN** a consumer reads a cell that is Null and a cell that is unresolved
- **THEN** it can tell them apart and treats neither as +1, -1 or 0 (F140, F242.7)
