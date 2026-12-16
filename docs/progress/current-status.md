# Current status

Updated: 2026-12-16 (INT-04: Codex support for team skills)

This records only the present, not history: it changes in a task's done step, rewriting the affected lines instead of appending. Finished tasks are in the [task index](../plans/task-index.md) and their progress records.

## Where we are

- Team project home (INT-01 to INT-04 done): agent rules for four members, task IDs claimed by `int-NN` tags, pull request flow, team skills in `.claude/skills/team-*` (Claude Code) with a synced copy in `.agents/skills/` (Codex). Public GitHub repo https://github.com/Arshi117/internow; `main` and `int-*` tags protected, merge commits only. No intent doc, no stack, no app code.

## Waiting on

- eunice5214, luwenxi0619: accept the GitHub invitation (pending on 2026-12-16).
- Arshi117: invite the fourth member.
- A Codex user: confirm `/skills` lists the seven team skills.
- Arshi117: confirm draft review as draft pull requests, or choose local drafts.

## Next steps

1. Clarify what to build and write intent doc v1 in `docs/intent/` (team-clarify-intent).
2. Decide what v1 promises and leaves out, in `docs/product/` (team-product-design).
3. Choose the simplest stack that keeps those promises, in `docs/architecture/` (team-system-architecture); then scaffold it and add its checks to `scripts/check.py`.

## Recent progress records

At most 5, newest first; the full list is in the task index.

- [INT-04 Codex support for team skills](2026-12-16-int04-codex-skills.md)
- [INT-03 Record GitHub protections](2026-12-16-int03-github-protections.md)
- [INT-02 Team workflow and team skills](2026-12-16-int02-team-workflow.md)
- [INT-01 Project init](2026-12-16-int01-project-init.md)
