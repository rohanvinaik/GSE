## Why

Rohan, 2026-11-29 (F246): "Record it properly, and we probably need to completely retire and rewrite the openspec
plan. It probably has some good ideas, some work I was genuinely doing, but much of it is probably hallucinated
nonsense". F239: "you took the old lexicon's unit. The lexicon that I've repeatedly described as a worthless piece of
crap that your ENTIRE job is to replace." The thesis is `GSE_CORE_THESIS.md`
(`~/Projects/rohan-vinaik.github.io/papers/Core Documents/GSE/`), written from the founder record F001-F249. This
change is the plan to build the lexicon that thesis describes. It invents nothing. The retired plan's elements are
classed in `docs/verification/2026-11-30-openspec-plan-audit.md`; F241: "we're working on theory, not build
instructions", so this change is a plan only and implements nothing.

## What Changes

- The retired change is archived without applying its spec deltas (done 2026-11-30, `6f02958`).
- A new capability, `base-word-lexicon`, states what the lexicon is and how a value in it is warranted, as the
  thesis states it.
- The design gives one section per thesis requirement (Part IX R1-R30): the requirement, what exists in the code, what
  contradicts it, what is missing.
- The tasks order the work foundations first: base words and modifiers, the four values and intensity, propagation
  and standing, senses, then measurement. Each existing module is marked kept, changed or removed.
- Only GROUNDED items of the retired plan carry over, each with its F-number. Dropped items are listed in an appendix
  of the design.

## Capabilities

### New Capabilities
- `base-word-lexicon`: the closed-basis, four-valued, base-word-keyed definitional lexicon and the constraint
  propagation that establishes its values.

### Modified Capabilities
- None. This change touches no existing spec.

## Impact

- Documents only. No code, data, thesis, founder record, `docs/readings` or existing `docs/verification` receipt is
  changed by this change.
- The code under `GSE/curation/lexicon_builder/` is the subject of the tasks, not of this change's own edits.
