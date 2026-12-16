# INT-04 · Codex support for team skills

- Date: 2026-12-16
- Status: done

## What was done

- Found how Codex reads a repo (docs checked 2026-12-16, [Build skills](https://learn.chatgpt.com/docs/build-skills.md), [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md.md)): it reads `AGENTS.md` automatically, does not read `CLAUDE.md`, and loads repo skills only from `.agents/skills/`. Claude Code loads them only from `.claude/skills/`.
- Added `.agents/skills/`, an exact copy of the seven team skills, and `scripts/sync_skills.py`, which makes the copy match `.claude/skills/` (adds, updates, removes files).
- New check skills-sync (`scripts/sync_skills.py --check`) in `scripts/check.py`; fails while the copy differs.
- Rules updated: [AGENTS.md](../../AGENTS.md) (edit skills only in `.claude/skills/`, then sync; route row names both folders), [team.md](../agents/team.md) Tools, [document governance](../agents/document-governance.md), [validation](../agents/validation.md), [project profile](../agents/project-profile.md).

## Decisions

- Arshi117, 2026-12-16: a teammate uses Codex; go ahead with a copy, a sync script and a check ("开 INT-04").
- Arshi117, 2026-12-16, sign-off: "INT-04 完成".
- Agent's choice, explained to Arshi117 before the go-ahead: a copied folder, not a symlink. Codex follows symlinks, but git on Windows checks symlinks out as plain text files by default.

## Problems met

None.

## Evidence / checks

- `python3 scripts/check.py`: document-authority, task-id and skills-sync pass.
- `scripts/sync_skills.py` tried by hand: an empty copy was reported (20 files missing), then synced; a changed file and a stray file were both reported, then repaired.
- Skill frontmatter fits the Agent Skills limits: names 14–24 characters and equal to their folder names, descriptions 714–887 characters (limit 1024).
- Not run: Codex itself loading the skills; no Codex install on this machine.

## Still open

- A Codex user confirms that `/skills` lists the seven team skills.
- Confirm draft review as draft pull requests, or choose local drafts.

## Next step

Clarify what to build with team-clarify-intent.
