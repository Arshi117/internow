---
type: progress
status: done
date: 2026-12-24
task: INT-14
scope: Replace the team skills with Arshi117's current personal versions and add team-build-core
topics: [skills, rules]
---

# INT-14 · Team skills from the personal originals

## What was done

- Replaced the content of the seven team skills in `.claude/skills/` with Arshi117's current personal versions; the team copies dated from 2026-12-16 and had not been updated since. The text is copied nearly word for word: only names, cross-references, descriptions and one provenance line changed, and another project's name was taken out of an example.
- Added team-build-core (writing or refactoring a module's code), which the build phase had no skill for. init-project and ego-browser stay out (one-time setup; a personal tool).
- Main changes for the team: a project list of hard gates and a gate record for every product decision; finished mocks of every screen and state before architecture; trust boundaries, guarantees and accepted costs in architecture decisions; product invariants kept apart from process rules; a confirmed R-item is never edited, a new R-item supersedes it.
- [AGENTS.md](../../AGENTS.md) and [team.md](../agents/team.md) (Tools): "owner" in a team skill means the decider; how to refresh the skills from the personal versions.
- [planning.md](../agents/planning.md): finished mocks in phase 3, team-build-core in phase 5.
- [document-governance.md](../agents/document-governance.md): confirmed intent docs and approved product docs change only by a new version; the quoted pointer line stays for architecture documents and experiment conclusions; Requirement IDs renamed ID letters, listing the letters in use and those not picked yet.
- [project-profile.md](../agents/project-profile.md): main path and origin of the skills.
- `.agents/skills/` synced for Codex.

## Decisions

- Arshi117, 2026-12-24, on replacing the team skills' text with the personal versions, kept in the repo under the `team-` prefix: "那就按你说的，用我的个人版替换 team 版".
- Arshi117, 2026-12-24, sign-off and merge: "完成，合并".

## Problems met

- Problem: the personal product-design skill never edits an approved product doc, while document-governance.md allowed a quoted pointer line on any accepted document.
  - Status: solved
  - How it was solved: the repo rule now follows the skills: new version for intent and product, pointer line for architecture and experiments. Chosen by the agent; Arshi117 reviews it in the pull request.
- Problem: two personal descriptions would pass the 1024-character limit with the team prefix.
  - Status: solved
  - How it was solved: shortened them; the longest is now 991 characters.

## Evidence / checks

- `python3 scripts/check.py`: passed (document-authority, task-id, skills-sync).
- Every relative link inside `.claude/skills/` points at an existing file (one-off script).
- Outgoing files searched for the other project's name, local paths, email addresses and keys: none found.
- Not run: loading the skills in Claude Code or Codex from this branch.

## Still open

- Letters for hard gates, screens, actions and flows: picked when the first is written.
- INT-13 (intent doc v1) started before this change; it gets the new skills once this is merged and it merges `origin/main`.

## Next step

- INT-13 merges `origin/main` and continues intent doc v1 with the new team-clarify-intent.
