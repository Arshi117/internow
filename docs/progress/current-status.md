# Current status

Updated: 2026-12-24 (INT-06: market research done)

This records only the present, not history: it changes in a task's done step, rewriting the affected lines instead of appending. Finished tasks are in the [task index](../plans/task-index.md) and their progress records.

## Where we are

- Team project home (INT-01 to INT-07 done): agent rules for four members, task IDs claimed by `int-NN` tags, pull request flow, team skills in `.claude/skills/team-*` (Claude Code) with a synced copy in `.agents/skills/` (Codex). Public GitHub repo https://github.com/Arshi117/internow; `main` and `int-*` tags protected, merge commits only. No intent doc, no stack, no app code.
- Decision documents and progress records start with frontmatter ([document-governance.md](../agents/document-governance.md#frontmatter)); `scripts/check.py` enforces it, except for the five older progress records in its baseline.
- Market research is approved: [Malaysia CS internship market](../research/2026-12-17-malaysia-cs-internship-market.md). Proposed first version: application record (by hand and from LinkedIn's file), job evidence table, proof library, interview practice with AI that the team pays for. None of it is a confirmed requirement yet; no AI provider is chosen.

## Waiting on

- eunice5214, luwenxi0619: accept the GitHub invitation (pending on 2026-12-16).
- Arshi117: invite the fourth member.
- A Codex user: confirm `/skills` lists the seven team skills.
- Arshi117: confirm draft review as draft pull requests, or choose local drafts.
- Arshi117: decide whether to backfill frontmatter in the five baseline records.
- Arshi117: say whether the spikes are done; their results are used in the research, their pull requests are still drafts ([INT-08](https://github.com/Arshi117/internow/pull/7), [INT-09](https://github.com/Arshi117/internow/pull/8), [INT-10](https://github.com/Arshi117/internow/pull/9), [INT-11](https://github.com/Arshi117/internow/pull/10), [INT-12](https://github.com/Arshi117/internow/pull/11)).

## Next steps

Phases and their order: [planning.md](../agents/planning.md), Project phases.

1. Clarify what to build and write intent doc v1 in `docs/intent/` (team-clarify-intent).
2. Decide what v1 promises and leaves out, in `docs/product/` (team-product-design).

## Recent progress records

At most 5, newest first; the full list is in the task index.

- [INT-06 Product research](2026-12-24-int06-market-research.md)
- [INT-07 Doc frontmatter standard](2026-12-22-int07-doc-frontmatter.md)
- [INT-05 Project phases, research first](2026-12-16-int05-project-phases.md)
- [INT-04 Codex support for team skills](2026-12-16-int04-codex-skills.md)
- [INT-03 Record GitHub protections](2026-12-16-int03-github-protections.md)
