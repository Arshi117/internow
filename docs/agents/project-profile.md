# Project profile

verified: 2026-12-16 (INT-01, before the first commit)

Facts only, each with its source; what is not known yet goes under Unknowns. Rules live in AGENTS.md and the docs it routes to.

## Identity
- Project name: internow; what it is goes in the first intent doc (source: owner, 2026-12-16)
- Task-ID prefix: `INT`, fixed (source: owner's choice, 2026-12-16, INT-01)

## Stack
- Not chosen; no app code yet. Accepted choices will be in `docs/architecture/` (source: INT-01)
- Repo tools are Python 3 scripts run with `python3` (source: checked 2026-12-16)

## Commands
- check (the one entry): `python3 scripts/check.py` (source: scripts/check.py)
- claim a task ID: `python3 scripts/task_id.py claim --title … --slug … [--branch-prefix …]` (source: scripts/task_id.py)
- build and test: none until app code exists (source: repo tree 2026-12-16)

## Conventions
- language: owned by [document-governance.md](document-governance.md); commits and branches: owned by [planning.md](planning.md); base branch `main`

## Delivery
- remote: `origin` = https://github.com/Arshi117/internow, public, `main` tracks `origin/main` (source: owner's request, created with gh, 2026-12-16, INT-01)
- license, CI, release, deploy: none yet (source: repo tree 2026-12-16)

## Skill applicability
- Main path, where these user-level skills are installed: clarify-intent → product-design → system-architecture (prototype for what only an experiment can settle). Small changes skip them.

## Unknowns
- What exactly to build: no intent doc yet (source: INT-01)
