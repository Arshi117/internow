# Validation

Which checks exist, how to run them, what each one proves, and how evidence is chosen and reported. AGENTS.md links here for selecting, running, adding or repairing checks and for accepting a claim that something works.

## The one entry

`python3 scripts/check.py` runs every check below, in order, and stops at the first failure. "Checked" means this command passed.

- It holds only checks that pass today: a check that is red from day one teaches everyone to ignore red.
- A check that cannot pass yet goes under Not yet, with why and when it will be added.
- It runs on each member's computer (Windows, macOS or Linux; Python command in the [project profile](project-profile.md)). CI only when the team asks for it, and CI then runs this same command.
- When the stack is chosen, its format, type and test commands join `scripts/check.py` and get an entry here.

## Checks

Each check is listed as: name, command, what it proves, when to run it.

### document-authority

- Command: `python3 scripts/verify_ai_document_authority.py` (exit 0 = pass)
- Proves:
  - every relative link and backticked repo path in AGENTS.md, `docs/agents/*.md`, and DESIGN.md and `docs/design/*.md` once they exist, points at a file that exists;
  - `CLAUDE.md` only imports AGENTS.md;
  - every `docs/agents/*.md` and `docs/design/*.md` file is reachable from AGENTS.md by following links through those files (it need not be linked from AGENTS.md directly);
  - AGENTS.md stays within its size cap (4500 bytes), so detailed rules move down instead of piling up in the root;
  - `docs/progress/current-status.md` stays a short snapshot (sections in order, line and item limits, links exist; rules in [planning.md](planning.md), Current status);
  - the project profile stays a fact sheet: at most 60 lines, with a `verified:` line;
  - every decision document and progress record carries valid frontmatter (keys, type per folder, status per type, date, task in the task index, supersede links, progress heading; rules in [document-governance.md](document-governance.md#frontmatter)), except the files listed in `FRONTMATTER_BASELINE`, a list that may only shrink.
- Static discovery evidence only: it does not prove that a host loads these files.
- Run: after creating, moving, renaming or deleting a doc, after editing AGENTS.md or `docs/agents/`, and after updating `docs/progress/current-status.md`.

### task-id

- Command: `python3 scripts/test_task_id.py` (exit 0 = pass)
- Proves: on a throwaway local remote in a temporary folder, `scripts/task_id.py` numbers claims in order, takes the next number when another member pushes the same one first, and `list` and `index` report each task with `Mark done` commits counted as done.
- Does not prove: behaviour against GitHub itself, such as tag protection rules.
- Run: after changing `scripts/task_id.py`.

### skills-sync

- Command: `python3 scripts/sync_skills.py --check` (exit 0 = pass)
- Proves: `.agents/skills/` (read by Codex) holds exactly the files of `.claude/skills/` (read by Claude Code), with the same content apart from line endings.
- Does not prove: that Codex or Claude Code loads the skills; that is the tools' behaviour, per their docs.
- Fix a failure: run `python3 scripts/sync_skills.py` and commit both folders. Never edit `.agents/skills/` by hand.
- Run: after changing anything in `.claude/skills/`.

## Not yet

- Build, format, type and test checks: there is no app code (source: repo tree, 2026-12-16). Added when the stack is accepted in `docs/architecture/`.

## Repairing checks

A check your change breaks is repaired in the same branch. Separate repair work is only for failures that already occur on `main`.

## Evidence

- Select evidence for the actual claim. Report checks that were not run and physical limits.
- Do not turn simulated input, mocks or sample data into evidence of real-world behavior.

## Working on failures

- Persist toward the outcome, not a failing method. Retry only with changed evidence, state or hypothesis.
- Never reset data or devices, clear caches or reinstall as a generic recovery.
- Monitoring uses explicit waits; stop at the condition, the deadline or the blocker.
- Use native paths and tools; prefer `rg` for search.
