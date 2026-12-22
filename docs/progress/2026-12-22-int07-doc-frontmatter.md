---
type: progress
status: done
date: 2026-12-22
task: INT-07
scope: Adopt the doc frontmatter standard and enforce it in the document-authority check
topics: [docs, checks, frontmatter]
---

# INT-07 · Doc frontmatter standard

## What was done

- Added a Frontmatter section to [document-governance.md](../agents/document-governance.md#frontmatter): required keys, the type and status table, the quoted pointer line for partial changes, the progress record heading. Adapted from the init-project skill's standard: no `docs/decisions` row (this repo has no such folder) and a `draft` status for intent, product and architecture.
- Draft review in the same file now marks a decision document's draft with `status: draft` in its frontmatter; research, plans and experiment conclusions keep the `State: draft` line.
- [planning.md](../agents/planning.md): progress records start with that frontmatter and heading; right after claiming, the task branch regenerates the task index, so its own documents can name their task.
- [validation.md](../agents/validation.md): one line for the new check.
- `scripts/verify_ai_document_authority.py`: check 7 (frontmatter) and fenced code blocks ignored when looking for references, copied from the skill's script. The five existing progress records are listed in `FRONTMATTER_BASELINE`; none was edited.

## Decisions

- Arshi117, 2026-12-22, on the `State: draft` difference: "加入 status: draft（推荐）" (decision documents use `status: draft`; research and plans keep `State: draft`).
- Arshi117, 2026-12-22, on the task index only being regenerated at done: "认领后立即生成（推荐）" (regenerate the index in the task branch right after claiming).
- Arshi117, 2026-12-22, sign-off: "完成".

## Problems met

- Problem: check 7 requires the task to be in the task index, but this repo's index was only regenerated in the done step, so an in-progress task's own progress record would fail the check.
  - Status: solved
  - How it was solved: planning.md now regenerates the index right after claiming (decision above).

## Evidence / checks

- `python3 scripts/check.py`: passed (document-authority, task-id, skills-sync).

## Still open

- Whether to backfill frontmatter into the five baseline progress records (requester's call).
- INT-06's progress record (on its own branch) has no frontmatter; it will fail check 7 once that branch merges `origin/main` after this task lands.

## Next step

- Decide whether to backfill frontmatter into the baseline records; INT-06 adds frontmatter to its progress record before it merges.
