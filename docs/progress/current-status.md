# Current status

Updated: 2026-12-30 (INT-16: spike S6 done)

This records only the present, not history: it changes in a task's done step, rewriting the affected lines instead of appending. Finished tasks are in the [task index](../plans/task-index.md) and their progress records.

## Where we are

- Team project home (INT-01 to INT-07 done): agent rules for four members, task IDs claimed by `int-NN` tags, pull request flow, eight team skills, copied from Arshi117's personal ones in INT-14, in `.claude/skills/team-*` (Claude Code) with a synced copy in `.agents/skills/` (Codex). Public GitHub repo https://github.com/Arshi117/internow; `main` and `int-*` tags protected, merge commits only. No product doc, no stack, no app code.
- Decision documents and progress records start with frontmatter ([document-governance.md](../agents/document-governance.md#frontmatter)); `scripts/check.py` enforces it, except for the five older progress records in its baseline.
- Market research is approved: [Malaysia CS internship market](../research/2026-12-17-malaysia-cs-internship-market.md). No student has been interviewed, so demand is an assumption.
- [Intent v1](../intent/2026-12-25-intent-v1.md) is confirmed (R-01 to R-23): a website with an application record, an evidence table for up to 3 target jobs, a proof library and interview practice whose AI verdict appears only after the AI has passed a test. Members try it first, then about 10 invited students. Q-14 to Q-19 are open there; no AI service is chosen.
- Spike S6 is done: lawful sources hold almost no interview experiences for Malaysian computing internships (1 found), so the advice is to open with members' and students' own ([conclusion](../architecture/prototype/2026-12-29-interview-experience-sources.md)). It serves Q-22 of intent v2, a draft in INT-15.

## Waiting on

- Arshi117: decide Q-22 and Q-25 in the draft intent v2 (INT-15), using the S6 conclusion.
- Arshi117: invite the fourth member.
- A Codex user: confirm `/skills` lists the eight team skills.
- Arshi117: confirm draft review as draft pull requests, or choose local drafts.
- Arshi117: decide whether to backfill frontmatter in the five baseline records.
- Arshi117: say whether the spikes are done; their results are used in the research, their pull requests are still drafts ([INT-08](https://github.com/Arshi117/internow/pull/7), [INT-09](https://github.com/Arshi117/internow/pull/8), [INT-10](https://github.com/Arshi117/internow/pull/9), [INT-11](https://github.com/Arshi117/internow/pull/10), [INT-12](https://github.com/Arshi117/internow/pull/11)).

## Next steps

Phases and their order: [planning.md](../agents/planning.md), Project phases.

1. Decide what v1 promises, its screens and their states, in `docs/product/` (team-product-design); this takes up Q-17.
2. After its approval, choose the stack, sign-in and AI service in `docs/architecture/` (team-system-architecture); this takes up Q-14 and Q-18.

## Recent progress records

At most 5, newest first; the full list is in the task index.

- [INT-16 Spike S6: lawful sources of interview experiences](2026-12-30-int16-spike-s6-interview-sources.md)
- [INT-13 Intent doc v1](2026-12-25-int13-intent-v1.md)
- [INT-14 Team skills from the personal originals](2026-12-24-int14-skills-refresh.md)
- [INT-06 Product research](2026-12-24-int06-market-research.md)
- [INT-07 Doc frontmatter standard](2026-12-22-int07-doc-frontmatter.md)
