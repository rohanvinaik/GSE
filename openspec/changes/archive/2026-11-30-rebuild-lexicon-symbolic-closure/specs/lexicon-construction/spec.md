## ADDED Requirements

### Requirement: One population state of four-state cells
The builder SHALL hold every reading's 56 banks as masks over +1, -1, 0 and SILENT in a single state, and SHALL
derive every published value, measurement and sense from that state. A singleton mask SHALL be a decided cell, a
mask of two or more states SHALL be a residual with a named reason, and an empty mask SHALL be a conflict. Zero and
silence SHALL remain distinct.

#### Scenario: Silence is not zero
- **WHEN** no warrant establishes explicit absence on a bank
- **THEN** the bank is not written as 0, and it is SILENT only under a warrant of definitional silence

#### Scenario: Nothing lives in a side layer
- **WHEN** inheritance, a relation or a source decides a cell
- **THEN** the decision is in the population state that the measurement and every rule read

### Requirement: Sources write only within their declared competence
Each source lens SHALL declare the banks it may write, the banks it must not write, and the binding it requires.
Ratings, associations and classifier outputs SHALL be recorded and SHALL NOT decide a cell. Two encodings of one
observation SHALL count as one witness.

#### Scenario: A rating does not write a bank
- **WHEN** an emotion lexicon associates a word with a feeling
- **THEN** the association is recorded and no bank of the word changes because of it

### Requirement: Relations between banks propagate over the whole population
Relations SHALL be guarded tables of permitted or forbidden tuples over banks, each with a warrant, applied to
their whole eligible population, and closure SHALL reach an order-independent fixed point in which every removed
state names its cause.

#### Scenario: Two premises together remove a state
- **WHEN** neither of two decided banks alone excludes a state of a third, but a relation over all three does
- **THEN** closure removes that state and records both premises

#### Scenario: Closure runs at the scale of the lexicon
- **WHEN** a full round runs over all 401,596 readings
- **THEN** it completes without any per-definition resolution step, and cold and incremental replays agree

### Requirement: Coherence is agreement among independent sources, never a threshold
The builder SHALL settle a cell where independent competent sources agree and SHALL record a conflict where they
disagree. A relation latent across the population SHALL be proposed only when its exact counterexample set among
independently stated readings is empty within its scope. No probability, rate, support count or similarity score
SHALL admit a relation or decide a cell.

#### Scenario: Unknown is not a counterexample
- **WHEN** a candidate relation's consequent is unstated for a reading
- **THEN** that reading neither confirms nor contradicts the candidate

#### Scenario: Disagreement is investigated, not voted
- **WHEN** two independent sources state opposite values on one bank of one reading
- **THEN** a conflict record names the reading, the bank and the source roots, and no side wins by count

### Requirement: Admission follows the significance-weighting gate
A candidate relation or censor SHALL be admitted only if a stated fact confirms it, it leaves lawful plurality, and
it adds reach against current closure. A candidate confirmed and contradicted SHALL be narrowed to an imputed type
that separates the cases, or SHALL be recorded as a finding when no type separates them.

#### Scenario: A rule cannot confirm itself
- **WHEN** the only support for a candidate comes from values the builder derived
- **THEN** the candidate is not admitted

#### Scenario: A redundant rule earns nothing
- **WHEN** a candidate's consequences are already reachable under current closure
- **THEN** its reach is zero and it is not admitted

### Requirement: Positive values need a positive root
A signed value SHALL be written only with a positive root: a source component, an authored prime, or content carried
through an admitted relation or inheritance. Elimination that leaves one sign without such a root SHALL be reported
as a missing content warrant.

#### Scenario: Exclusion alone does not define a thing
- **WHEN** censors remove every state of a bank but +1, and no positive root exists
- **THEN** the cell is reported as missing a content warrant and is not published as +1

### Requirement: A complete explication zeroes what it shows orthogonal
For a restricted or typed binding, an NSM explication SHALL write 0 on each expressible bank that it neither mentions
nor reaches through its molecules. It SHALL NOT write SILENT, and SHALL NOT write to an untyped row, a template, a
bank NSM cannot express, a head-law bank, or a molecule's content.

#### Scenario: An unmentioned expressible bank is 0
- **WHEN** a typed explication never mentions FEEL and every molecule it names is explicated
- **THEN** FEEL is 0 on that sense, and it is left open if a named molecule has no explication

### Requirement: Orthogonal zeros and root rows write only with a warrant
The root table SHALL enter through its existing parser with a warrant status on every row, and the other orthogonal
zeros SHALL come from a reviewed table of hub decisions, each with its reason. A row SHALL write only if it is
sourced or approved by Rohan.

#### Scenario: An unapproved row writes nothing
- **WHEN** a root-table row has no source and no approval
- **THEN** it is listed with its status and no bank changes

### Requirement: Inheritance carries declared properties as defeasible defaults
Inheritance edges SHALL be typed and directed and SHALL carry only the properties their family declares, as
defaults with applicability and defeaters. Conflicting defaults SHALL be suspended and reported, and a hub's silence
SHALL NOT be inherited.

#### Scenario: Conflicting defaults are suspended
- **WHEN** two inherited defaults disagree on a bank of one reading
- **THEN** both are suspended and reported, and neither is chosen by order

### Requirement: Senses form by the homonym and coherence collapse
For each lemma and part of speech, the builder SHALL form one sense from its evidenced definitions unless they
destructively interfere, a load-bearing bank where their masks share no state, and SHALL separate such definitions
into the fewest homonyms without interference inside. Equal encodings SHALL NOT be required.

#### Scenario: Members that decide different banks stay one sense
- **WHEN** definitions of "go" decide MOVE, CAUSE and DO respectively and none states a 0 on another's bank
- **THEN** they form one sense, and each of those banks has standing "single"

#### Scenario: Confident zeros on each other's banks split the senses
- **WHEN** each definition of "went" states a 0 on the banks the others decide
- **THEN** they form separate senses, and the interfering banks are recorded

#### Scenario: A word with many definitions keeps its real senses
- **WHEN** the builder forms the senses of "lock"
- **THEN** its definitions collapse into its genuine homonyms, one or more for each part of speech, and no
  frequency-defined winner appears

#### Scenario: An unlinked definition joins its word's core
- **WHEN** a Wiktionary definition has no evidence of its own and no incompatible bank with its word's core
- **THEN** it joins that core sense, and the sense's encoding is unchanged by it

#### Scenario: Destructive interference separates a homonym
- **WHEN** two groups of a word's definitions are incompatible on a load-bearing bank
- **THEN** they form two senses, and the interfering bank is recorded

### Requirement: Out-of-variance definitions and evidence-free definitions are placed by coherence
A single definition incompatible with its word's core SHALL be kept apart as an out-of-variance exception, and a
definition with no evidence of its own SHALL join its word's core.

#### Scenario: An out-of-variance definition is kept apart
- **WHEN** one definition of a word is incompatible with the rest on a load-bearing bank
- **THEN** it is kept as an exception with its interfering bank named, and the core is not averaged with it

### Requirement: Every part of speech keeps a sense and no sense is ranked main
Every part of speech present SHALL keep at least one sense; no sense SHALL be ranked as a main sense; and a sense's
encoding on each bank SHALL be the intersection over the members that decide it, with disagreements recorded.

#### Scenario: A part of speech with only evidence-free definitions
- **WHEN** a word's verb definitions carry no evidence of their own
- **THEN** the word still has one verb sense, holding only what the rules establish

### Requirement: Every sense cell carries a standing
A decided bank of a sense SHALL be "confirmed" when two or more members decide it from roots in source families
sharing no dataset, and "single" when one family supports it. No count, ratio or score SHALL decide it. A prime
reading's sense SHALL absorb no other definition.

#### Scenario: Two independent families confirm a bank
- **WHEN** one member's MOVE comes from USAS and another's from VerbNet
- **THEN** the sense's MOVE is "confirmed"; two VerbNet lenses alone leave it "single"

#### Scenario: An evidence-free definition receives the encoding as assumed
- **WHEN** a definition with no evidence of its own joins the word's single core
- **THEN** it holds the sense's encoding at interpolated standing

### Requirement: Every round is measured
Each round SHALL record the specification bits H, the census of every cell by state, bank, part of speech and
source, the decided cells by warrant, the conflicts, each admitted rule's reach, and the wall time and memory.

#### Scenario: Progress is a measurement
- **WHEN** a round finishes
- **THEN** its receipt reports how far H fell, split into direct premises, structural consequences and admitted
  population laws

### Requirement: The model is only a bounded, typed tail
The ordinary build SHALL make no model calls, and a model SHALL NOT teach or decide a hub's value. A tail SHALL run
only when explicitly enabled after the bulk is measured, SHALL offer only legal states with their warrants, SHALL
accept one of them or an abstention, and its answer SHALL become a rule candidate rather than a lexical value.

#### Scenario: A stale answer cannot write
- **WHEN** a tail answer no longer matches the current closure of its cell
- **THEN** it is refused and the cell is unchanged

### Requirement: The active pointer follows the build
The active pointer MAY be set directly to the build, with no separate publish cycle. No more than three lexicon
copies SHALL remain: the live one, the most complete one and the one in progress.

#### Scenario: The pointer is set without a publish cycle
- **WHEN** a build is ready to test
- **THEN** the pointer is set to it directly and the superseded copy beyond the three is deleted
