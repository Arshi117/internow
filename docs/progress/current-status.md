# Current status

Updated: 2026-12-22 (INT-07: doc frontmatter standard)

This records only the present, not history: it changes in a task's done step, rewriting the affected lines instead of appending. Finished tasks are in the [task index](../plans/task-index.md) and their progress records.

## Where we are

- Team project home (INT-01 to INT-05 and INT-07 done; INT-06 market research in progress): agent rules for four members, task IDs claimed by `int-NN` tags, pull request flow, team skills in `.claude/skills/team-*` (Claude Code) with a synced copy in `.agents/skills/` (Codex). Public GitHub repo https://github.com/Arshi117/internow; `main` and `int-*` tags protected, merge commits only. No intent doc, no stack, no app code.
- Decision documents and progress records start with frontmatter ([document-governance.md](../agents/document-governance.md#frontmatter)); `scripts/check.py` enforces it, except for the five older progress records in its baseline.

## Waiting on

- eunice5214, luwenxi0619: accept the GitHub invitation (pending on 2026-12-16).
- Arshi117: invite the fourth member.
- A Codex user: confirm `/skills` lists the seven team skills.
- Arshi117: confirm draft review as draft pull requests, or choose local drafts.
- Arshi117: add frontmatter to the INT-06 progress record before merging; decide whether to backfill the five baseline records.

## Next steps

Phases and their order: [planning.md](../agents/planning.md), Project phases.

1. Product research: market, competitors, target users, in `docs/research/`.
2. Clarify what to build and write intent doc v1 in `docs/intent/` (team-clarify-intent).
3. Decide what v1 promises and leaves out, in `docs/product/` (team-product-design).

## Recent progress records

At most 5, newest first; the full list is in the task index.

- [INT-07 Doc frontmatter standard](2026-12-22-int07-doc-frontmatter.md)
- [INT-05 Project phases, research first](2026-12-16-int05-project-phases.md)
- [INT-04 Codex support for team skills](2026-12-16-int04-codex-skills.md)
- [INT-03 Record GitHub protections](2026-12-16-int03-github-protections.md)
- [INT-02 Team workflow and team skills](2026-12-16-int02-team-workflow.md)
