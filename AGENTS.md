# internow — Project Rules

A team project. At session start read `docs/agents/project-profile.md` (facts, commands) and [team.md](docs/agents/team.md) (who decides what, how decisions are recorded).

This file holds only red lines and routes. Every detailed rule has one owner below; read only the route your task triggers. Precedence: the requester's current request, within what [team.md](docs/agents/team.md) lets them decide > this file > project profile > skill defaults.

## Red lines

- Answer, review and research requests authorize inspection, not implementation. Authorized work continues through local edits, checks, commits, claiming its task ID, pushing its own task branch and opening or updating its pull request, without asking again.
- Ask the requester each time before: committing or pushing to `main` other than by merging a done task's pull request, force push, deleting a remote branch or tag, adding or changing a remote, changing GitHub settings, deploying or publishing, deleting files, rewriting history (rebase, reset --hard), global installs, CI setup, and signing up for or calling paid APIs.
- A task is done only when its author says so; that also approves merging its pull request ([planning](docs/agents/planning.md), Task lifecycle). Approving a draft or R-items is not done.
- The requester speaks only for themselves. Another member's decision counts only from their own GitHub account, never relayed in chat ([team.md](docs/agents/team.md)).
- The repo is public. Before committing anything that may be private (real people, real locations, account details, messages), ask the requester ([public or private](docs/agents/document-governance.md)). Never commit secrets (`.env`, API keys) or large generated files.
- Never push to, rebase or reset another member's branch. Read a file you did not create in this task before overwriting it. Never create a git repo inside this one.
- The stack and services are the accepted records in `docs/architecture/`. Do not add or change a language, framework, platform or external service yourself; propose it.
- An R item is confirmed only when its decider says "confirm R-xx to R-yy" / "确认 R-xx 到 R-yy" or names the IDs; build nothing on a draft item.
- Member-facing docs (intent, product, plans, research) are reviewed as draft pull requests ([draft review](docs/agents/document-governance.md)).
- Use the team skills (`team-*`), not personal skills with the same base name; "owner" in them means the decider. Edit them only in `.claude/skills/`, then run `python3 scripts/sync_skills.py` for the Codex copy ([team.md](docs/agents/team.md), Tools).
- Chat history from other sessions is not a handoff source.

## Routes

| When | Read | Skip it and |
|---|---|---|
| Any task: ID, branch, commit, pull request, progress record, status | [planning.md](docs/agents/planning.md) | IDs collide, work lands on the wrong branch, the next session cannot pick it up |
| Someone confirms, approves or says done | [team.md](docs/agents/team.md) | a decision counts that nobody else can see or that was not theirs to make |
| Running, adding or repairing checks; claiming something works | [validation.md](docs/agents/validation.md) | "checked" means something different each time; claims rest on no evidence |
| Creating, moving or superseding a document; two documents disagree | [document-governance.md](docs/agents/document-governance.md) | decisions end up in chat or the wrong folder; two docs give two answers |
| Continuing work or finding history | [current status](docs/progress/current-status.md), then `python3 scripts/task_id.py list` | work restarts from guesses or old chat |
| New idea, intent, product, architecture, building or refactoring code, experiment, prompt, git undo or rule file work | the matching team skill: `.claude/skills/team-*/` (Claude Code), `.agents/skills/team-*/` (Codex); other agents read its `SKILL.md` as a doc | the team's process is skipped |
| Product, design or code work | the phase order in [planning.md](docs/agents/planning.md), then `docs/research/`, `docs/intent/`, `docs/product/` (none yet) | an unconfirmed guess or a broken promise gets built |
| Choosing a language, framework, platform or service | `docs/architecture/` (none yet) | an accepted decision is silently reversed |

Before saying anything is checked, run `python3 scripts/check.py`.
