# Project profile

verified: 2026-12-16 (INT-04, against the repo)

Facts only, each with its source; what is not known yet goes under Unknowns. Rules live in AGENTS.md and the docs it routes to.

## Identity
- Project name: internow; what it is goes in the first intent doc (source: Arshi117, 2026-12-16)
- Task-ID prefix: `INT`, fixed (source: Arshi117's choice, 2026-12-16, INT-01)
- Team: four members, roles not assigned yet; decision rules in [team.md](team.md) (source: Arshi117, 2026-12-16, INT-02)

## Stack
- Not chosen; no app code yet. Accepted choices will be in `docs/architecture/` (source: INT-01)
- Repo tools are Python 3.8+ scripts; they use only the standard library (source: scripts/, 2026-12-16)

## Environment
- Members' operating systems are not known; commands here are written to work on Windows, macOS and Linux (source: Arshi117, 2026-12-16, INT-02)
- Agents: Claude Code and Codex are both in use (source: Arshi117, 2026-12-16, INT-04)
- Python command: `python3` on macOS and Linux; on Windows `python3` if it prints a 3.x version, else `python` or `py -3` (source: checked 2026-12-16)
- git 2.31 or later: `task_id.py` uses `git rev-parse --path-format` (source: scripts/task_id.py)
- GitHub CLI `gh` for pull requests; optional, the GitHub website does the same (source: planning.md)

## Commands
Shown with `python3`; substitute the Python command above.
- check (the one entry): `python3 scripts/check.py` (source: scripts/check.py)
- claim a task ID: `python3 scripts/task_id.py claim --title … --slug … [--branch-prefix …]` (source: scripts/task_id.py)
- copy the team skills for Codex: `python3 scripts/sync_skills.py` (source: scripts/sync_skills.py)
- list tasks: `python3 scripts/task_id.py list`; rewrite the task index: `python3 scripts/task_id.py index` (source: scripts/task_id.py)
- build and test: none until app code exists (source: repo tree 2026-12-16)

## Conventions
- language: owned by [document-governance.md](document-governance.md); commits, branches and pull requests: owned by [planning.md](planning.md); base branch `main`
- team skills: source `.claude/skills/team-*/` (Claude Code), exact copy `.agents/skills/team-*/` (Codex); copied from Arshi117's personal skills, last in INT-14 ([team.md](team.md), Tools)

## Delivery
- remote: `origin` = https://github.com/Arshi117/internow, public, `main` tracks `origin/main` (source: created with gh, 2026-12-16, INT-01)
- ruleset "main: pull requests only": `main` changes only by merging a pull request, no approvals required, no deletion or force push, no bypass for anyone (source: GitHub rulesets API, 2026-12-16, INT-03)
- ruleset "int-NN task tags: no delete or move": `int-*` tags can be created but not deleted or moved (source: GitHub rulesets API, 2026-12-16, INT-03)
- merge method: merge commits only; squash and rebase merges are turned off in the repo settings, since they would drop `Mark done` commits (source: GitHub repo settings, 2026-12-16, INT-03)
- license, CI, release, deploy: none yet (source: repo tree 2026-12-16)

## Skill applicability
- Main path, using the team skills: team-clarify-intent → team-product-design (product doc, then finished mocks when there is an interface) → team-system-architecture → team-build-core (team-prototype for what only an experiment can settle). Small changes skip them.

## Unknowns
- What exactly to build: no intent doc yet (source: INT-01)
- Members' roles and operating systems (source: INT-02)
