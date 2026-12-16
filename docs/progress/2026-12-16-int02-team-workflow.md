# INT-02 · Team workflow and team skills

- Date: 2026-12-16
- Status: done

## What was done

- Turned the single-owner rules into team rules for four members: [AGENTS.md](../../AGENTS.md), the new [team.md](../agents/team.md) (who decides, how a decision is recorded), [planning.md](../agents/planning.md) (tag claims, pull request lifecycle), [document governance](../agents/document-governance.md) (public repo, English everywhere, draft review as draft pull requests, ID collisions between branches), the [project profile](../agents/project-profile.md) and [validation](../agents/validation.md).
- Task IDs: `scripts/task_id.py` now claims by pushing an `int-NN` tag to `origin`; a rejected push means someone else took that number, and it takes the next one. Numbers stay strictly in order. New `list` and `index` commands; `docs/plans/task-index.md` is generated from the tags.
- New check `scripts/test_task_id.py` (claims, a simulated race, list, index on a throwaway local remote), added to `scripts/check.py`.
- Current status section "Waiting on you" renamed "Waiting on" (and in the doc check).
- Seven team skills in `.claude/skills/`: team-clarify-intent, team-product-design, team-system-architecture, team-prototype, team-git-workflow, team-agents-md, team-fix-prompts. Copied from Arshi117's personal skills without their MAINTAINING.md; "owner" became the decider from team.md, the requester's request sets precedence, personal global files are out of scope, cross-references point at the team names. init-project and ego-browser were left out (one-time setup; a personal tool).

## Decisions

- Arshi117, 2026-12-16: project skills renamed with a team- prefix ("这样吧"), because Claude Code prefers a personal skill over a project skill of the same name (checked in the Claude Code skills docs, 2026-12-16).
- Arshi117, 2026-12-16: four members, no roles yet; "自己可以PR自己的branch，不用其它人同意"; approvals recorded on GitHub ("可以"); `main` only through pull requests ("可以"); current status updated at merge; commands written for every OS ("可以").
- Arshi117, 2026-12-16: task numbers must stay in order ("编号不连续肯定不行"); chose tag claims ("用标签占号").
- Arshi117, 2026-12-16: all repo text in English (chosen on the question card).
- Arshi117, 2026-12-16: pushing the tags and branch and opening the draft pull request ("推送并开 PR").
- Arshi117, 2026-12-16, sign-off: "INT-02 完成".
- Draft review as draft pull requests: proposed by the agent; Arshi117 asked what it meant and did not choose. Applied as the default; open below.

## Problems met

- Problem: personal skills shadow project skills of the same name.
  - Status: solved
  - How it was solved: team- prefix, plus an AGENTS.md red line to use the team skills here.
- Problem: GitHub issue numbers as task IDs skip numbers, because pull requests share the sequence.
  - Status: solved
  - How it was solved: claims are `int-NN` tags pushed to `origin`; the remote accepts only the first push of a name.
- Problem: the first claim script version treated a tag just fetched from the remote as a local leftover and stopped.
  - Status: solved
  - How it was solved: a local tag that the remote also has now means "claimed meanwhile", and the claim moves on to the next number.

## Evidence / checks

- `python3 scripts/check.py`: document-authority and task-id both pass.
- Tags `int-01` and `int-02` pushed to `origin`; `python3 scripts/task_id.py list` read them back from GitHub (INT-01 done, INT-02 in progress).
- Not run: a full claim against GitHub; the first one will be INT-03.

## Still open

- GitHub settings, not set: protect `main` (pull requests only, no required approvals), protect `int-*` tags from deletion and updates, allow merge commits only.
- Add the other three members as collaborators on GitHub (Arshi117).
- Confirm draft review as draft pull requests, or choose local drafts.

## Next step

Set up the GitHub protections and add the members (Arshi117's approval), then clarify what to build with team-clarify-intent.
