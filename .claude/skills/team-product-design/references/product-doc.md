# Product doc layout

Read at flow step 10 of SKILL.md. The repo's location, naming, ID and language rules win; these are defaults.

## Location

- Product decisions: `docs/product/YYYY-MM-DD-product-vN.md`. A new version supersedes the old one, keeps its IDs and marks the old file superseded without deleting it.
- Where the repo keeps them apart: design decisions in `docs/product/design-decisions/` and experience specs (screens, actions, flows, states) in `docs/product/exp-spec/`, so a button change does not touch the promise.
- Decider-facing docs are written in the decider's language.

## Sections

1. **Header**: date, task ID, builds on (intent version and R-IDs), state (`proposed`, or `approved` with which IDs), what it supersedes.
2. **Promise**: one line.
3. **Non-goals**: ID, what is left out, why, when to revisit.
4. **Decisions**: one block per decision, ID P-01…:
   - Decision, in one or two lines.
   - Why: the reason, citing R-IDs and evidence.
   - Rejected: the other options and the gate each failed or why it scored lower.
   - Revisit when: the observable condition that reopens it.
5. **Screens and states**: one state table per screen (references/states.md), with the states that affect architecture marked.
6. **Gates and scores**: the record table for any choice that was scored (references/gates-and-scoring.md).
7. **Open questions**: ID, question, what it waits for, the recommended answer.

No change log or approval record in the doc: what changed and the decider's words go in the task's progress record.
