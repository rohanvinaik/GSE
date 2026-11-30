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
A cell SHALL hold +1, -1, 0 or Null, or SHALL be unresolved (more than one legal value) or in conflict (none). Null, 0 and unresolved SHALL NOT be conflated. A bank with no opposite pole SHALL have no -1 (F040, F242.7).

#### Scenario: Null is decided, not unresolved
- **WHEN** a bank is decided to be neither relevant nor irrelevant to a word
- **THEN** it holds Null and is not an open degree of freedom (F140)

#### Scenario: A unipolar bank has three values
- **WHEN** a bank has no opposite pole, such as FEEL
- **THEN** its legal values are +1, 0 and Null, and -1 is not legal (F040)

### Requirement: Null is written by decision when asserting would overstate warrant
A bank SHALL be Null when it is neither relevant nor not relevant to the word and any confident assertion would be unhelpful, impossible to do properly or misleading. Absence of evidence SHALL leave the cell unresolved and SHALL NOT write Null (F242.7, F059, F140).

#### Scenario: GOOD for dog is Null
- **WHEN** the GOOD bank of "dog" is decided
- **THEN** it is Null and not 0, because a sentence can assign "good" to a dog ("who's a good dog?") but it is not part of the definition (F243.3)

### Requirement: A bank is 0 only when its sign carries no information
A bank SHALL be 0 only when definitional orthogonality is derived: flipping the sign changes no information and gives no wrong information about the word. A 0 SHALL carry its recorded warrant. No mass-zero law and no template zero SHALL be written (F243.5, F194, F234).

#### Scenario: No zero for every noun
- **WHEN** a rule would set GOOD to 0 on every noun that is not a feeling
- **THEN** the rule is refused and no cell changes (F234)

### Requirement: A signed value needs a positive warrant
A +1 or -1 SHALL be written only because a source assertion or a rule with satisfied guards states it of the word's own definition. Exclusion of every other value SHALL NOT write a sign, and a vector of only 0 and Null SHALL NOT count as defined (F184, F204, F242.1).

#### Scenario: Exclusion alone does not define
- **WHEN** every state of a bank but +1 has been removed and no positive source states it
- **THEN** the cell is reported as missing a positive warrant and is not written as +1 (F204)

### Requirement: The unit is the base word
The lexicon's unit SHALL be the base word, one unambiguous definition. A spelling SHALL NOT be a lexical entry. Synonyms, homonyms, inflected forms and derived forms SHALL be a base word plus modifiers, or a selection among base words at the sentence scale (F238, F239, F242.3).

#### Scenario: Ran and run are one word
- **WHEN** "ran" and "run" are looked up at the word scale
- **THEN** they are one base word, and tense is carried by a modifier active at the sentence scale (F238, F242.3)

### Requirement: A derivational modifier can write cells
A derivational modifier SHALL be applied to a base word as a modifier, and it MAY write cells of its own (F242, F245.1).

#### Scenario: Runner
- **WHEN** "runner" is built from the base word "run" and the agentive -er
- **THEN** -er writes SOMEONE as the head, beyond relating "runner" to "run" (F245.1)

### Requirement: Intensity is a relative position that changes no bank
NUMBER SHALL hold a relative scale position only on banks where words are rankable by hierarchy. It SHALL NOT change which banks are filled or any sign, and SHALL NOT be an absolute number with a unit. Synonyms differing by degree SHALL be one word with different NUMBER (F096, F098, F243.6).

#### Scenario: Tired and exhausted
- **WHEN** "tired" and "exhausted" are encoded
- **THEN** they share every bank and sign and differ only in NUMBER (F098)

#### Scenario: Very very good
- **WHEN** "very very good" and "extremely good" are encoded
- **THEN** both are approximately the same, GOOD with a higher scale position, and the amount is not a number in a cell (origin SA:13, F210)

### Requirement: Negation and opposition are different
The bank NOT SHALL be the concept of negation. Opposition SHALL be the sign -1 on a bank (F243.12).

#### Scenario: Love and hate
- **WHEN** "love" and "hate" are encoded
- **THEN** they are opposites on a sign yet share most banks, and NOT is not written to express the opposition (F243.12, origin SA:10)

### Requirement: Grammar constrains meaning before definitions are read
At the sentence scale the part of speech and head type SHALL decide which banks can apply to a word as content, before any source definition is consulted (F167, F057).

#### Scenario: The florbles
- **WHEN** "The florbles are bigger than the blobbles" is read with two unknown words
- **THEN** each arrives as a noun and an object, related by size, and the plural is separable from the base (F167)

### Requirement: Sentence-scale selection among base words is part of propagation
The base word for a spelling SHALL be selected by the sentence's grammatical constraint as part of constraint propagation, not as a later stage. A usage prior MAY order the candidates to check and SHALL NOT admit one unchecked. The prior MAY stand in for a tie for now (F198, F242.4, F243.9).

#### Scenario: A prior only orders
- **WHEN** the usual sense of a word is most frequent
- **THEN** it is checked first and is accepted only if no sentence constraint removes it (F242.4)

#### Scenario: A zero-attested reading is allowed and audited
- **WHEN** a reading has no corpus attestation
- **THEN** it is not blocked by a frequency gate, and it is audited afterwards (F245.2)

### Requirement: Records collapse into base words by coherence over load-bearing banks
A spelling's records SHALL be collapsed by coherence: two definitions are the same sense if they resolve to the same encodings across the load-bearing banks. The collapse SHALL keep at least one base word for each part of speech present. It SHALL use no count, threshold or vote (F167, F168.1, F235.4, F225).

#### Scenario: Lock
- **WHEN** the 44 records of "lock" are collapsed
- **THEN** a few base words remain, and the number is a result, not an input (F167)

### Requirement: Senses are decided in two stages
Interference SHALL produce each candidate definition's vector. Equality across the load-bearing banks SHALL then decide which candidates are one base word. A single input that destroys coherence SHALL be handled as an out-of-variance exception (F242.3, F173.2).

#### Scenario: Both stages
- **WHEN** two records have the same encodings on every load-bearing bank
- **THEN** they are one base word, and a lone record that breaks the coherence is kept as an exception (F173.2)

### Requirement: Load-bearing is measured by marginal retraction
A premise SHALL be load-bearing when retracting it alone, with all constraints recomputed, changes the result. Each input SHALL be labelled withheld, no_consumer, narrowed, guarded, redundant or inactive. A bank differing across a sense's members and not load-bearing SHALL be Null (F168.2, F235.4, F243.10).

#### Scenario: Two independent members
- **WHEN** retracting any single member leaves a bank decided by another independent source
- **THEN** the bank is confirmed, and if one member carries it alone it is single, with no number of members required (F245.3)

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
A cell's domain SHALL start as every legal value and SHALL narrow only where a typed statement states it. Silence SHALL NOT narrow. Closure SHALL be order-independent, and an empty domain SHALL be a named conflict with its causes (F236, Definition 6.14).

#### Scenario: A conflict names its causes
- **WHEN** two admitted constraints leave a cell no legal value
- **THEN** it is a conflict that names both causes, and nothing is chosen by vote

### Requirement: Rules have kinds and results have standings
A rule SHALL be strict, default or proposal, and a result SHALL be known, interpolated or proposed. The weakest premise SHALL govern, a proposal SHALL NOT be built on, and a program SHALL NOT promote a standing (F236, Definition 6.15).

#### Scenario: A default stays interpolated
- **WHEN** a value is carried by a default relation
- **THEN** its standing is interpolated and never known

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

#### Scenario: Dog and cat
- **WHEN** "dog" and "cat" are encoded
- **THEN** they may be near-identical, correctly

#### Scenario: Hatred
- **WHEN** "hatred", a noun for a feeling, is encoded
- **THEN** it carries the negative valence of the feeling, as the base "hate" does (F173)

### Requirement: Consistency over accuracy, and measurements carry their domain
The build SHALL be against one self-consistent baseline, claiming precision and not accuracy. Any measurement SHALL be reported with its domain, a replay SHALL show consistency and not correctness, and SemCor constants SHALL NOT be cited as constants of this lexicon (F144, thesis 0.4).

#### Scenario: A measured number
- **WHEN** a number is reported
- **THEN** it names the data it was measured on

### Requirement: Repairs are symbolic and unresolved decisions are named
A wrong assignment SHALL be repaired by a symbolic rule or a post-assignment cleanup, never by a word-specific fit. Unresolved decisions SHALL be reported with a named reason, as identified, abstained or wrong (F124, thesis 6.18).

#### Scenario: A word-specific fit
- **WHEN** a fix names one word
- **THEN** it is refused and a rule is sought instead

### Requirement: Hubs are determined in kappa order over both graphs
Highest-reach hubs SHALL be determined first, with kappa computed over both the IS-A genealogy and the relations between banks. A hub's value SHALL NOT come from a model (F243.13, F235.2).

#### Scenario: Order, not author
- **WHEN** hubs are ordered
- **THEN** order is by reach over both graphs, and values come from rules and sources
