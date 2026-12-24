# Product doc layout

Read at flow step 10 of SKILL.md. The repo's location, naming, ID and language rules win; these are defaults.

## Location

- Product decisions: `docs/product/YYYY-MM-DD-product-vN.md`. A new version is a new file with the whole content: it supersedes the old one, keeps its IDs and marks the old file superseded, its only edit, without deleting it. No supplement beside an approved doc.
- Where the repo keeps them apart: design decisions in `docs/product/design-decisions/` and experience specs (screens, actions, flows, states) in `docs/product/exp-spec/`, so a button change does not touch the promise.
- Finished mocks: where the repo keeps them, linked from the experience spec by screen ID; not inside the product doc.
- Owner-facing docs are written in the owner's language.

## Sections

1. **Frontmatter and header.** Frontmatter by the repo's rule (in a repo made by init-project: `docs/agents/document-governance.md`, Frontmatter). Without one: `type: product` (`product-spec` for an experience spec or design decision); `status`: proposed, approved or superseded; `date`; `task`; `scope` (one line); `topics` (a list); `supersedes` / `superseded_by` (paths). Then one or two lines: builds on (intent version and R-IDs), and which IDs are approved.
2. **Promise**: one line.
3. **Non-goals**: ID, what is left out, why, when to revisit.
4. **Decisions**: one block per decision, under the letter the repo records for product decisions (none yet: ask as in SKILL.md, Precedence; P- is the usual first offer), e.g. P-01…:
   - Decision, in one or two lines.
   - Why: the reason, citing R-IDs and evidence.
   - Rejected: the other options and the gate each failed or why it scored lower.
   - Revisit when: the observable condition that reopens it.
5. **Screens and states**: one state table per screen (references/states.md), with the states that affect architecture marked.
6. **Hard gates**: the project's list of gates with IDs (or a link to it), and one record per decision, scored or not, naming the gates it touches. **Scores**: the score table for each choice where two or more options passed. Both forms: references/gates-and-scoring.md.
7. **Open questions**: ID, question, what it waits for, the recommended answer.

No change log or approval record in the doc: what changed and the owner's words go in the task's progress record.
