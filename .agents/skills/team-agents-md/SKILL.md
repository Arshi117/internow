---
name: team-agents-md
description: "Team version of agents-md for this repo; here use it instead of agents-md. Use when writing, auditing or slimming an agent rule file (this repo's AGENTS.md or CLAUDE.md, or a folder's AGENTS.md), or when deciding where a new rule or a repeated correction should live (写 AGENTS.md, 加一条规则, 这条规则放哪, 规则文件太长, 精简规则, 同样的问题又出现了). Keeps rule files small: only lasting rules and pointers that say where to read, when, and what goes wrong otherwise; moves status, todos and logs out; deletes any rule whose removal would not change what a capable agent does; turns a correction the decider gave twice into the smallest lasting rule in the right place. Not for a member's personal global rule file, or for project facts such as commands and versions (those go in the project profile)."
---

# AGENTS.md

Team version for this repo, adapted from a member's personal skill (INT-02). **Decider** means the member who decides the item at hand as `docs/agents/team.md` says (today: the task's author); **requester** means the member working with you in this session. A decision counts only when recorded as team.md says.

Rule files are read on every turn, so every line costs attention every time. Keep them to what changes an agent's behaviour, put each rule in the smallest place that reaches the work it governs, and point to details instead of copying them.

## Inputs and outputs

- **Inputs**: the rule or correction in question, or the file to audit; every rule file in scope (project root, folder level) and the docs they route to; the repo's governance rules (who owns what, size caps, the doc check).
- **Outputs**: the edited rule file or owner doc, with each new rule citing its source (owner decision and date, or task); a short report of what moved where and why; the repo's doc check run.

## Precedence

The requester's current request, within what `docs/agents/team.md` lets them decide > the repo's governance rules > this skill. A member's personal global rule file (such as `~/.claude/CLAUDE.md`) is theirs alone: never edit it from a team task; a rule the whole team needs goes in this repo.

## Flow

1. **Map what exists.** Project root `AGENTS.md` (and `CLAUDE.md`, which should only point to it), folder-level `AGENTS.md` files, and the owner docs they route to. Note size caps and the doc check.
2. **Place the rule** on the lowest rung that reaches it: [references/placement.md](references/placement.md).
3. **Write it small.**
   - A rule names its trigger and its action: "Before changing any UI, read DESIGN.md."
   - A route row has three parts: when, read what, and what goes wrong if skipped.
   - One rule, one owner: elsewhere, link to it instead of repeating it.
   - Cite the source: owner decision with date, or the task that produced it.
4. **Audit** every line with the no-op test: delete it in your head; would a capable agent decide differently? If not, it is noise ("write high-quality code"). Keep lines like "this repo uses pnpm, not npm". Also remove: status, todos, logs and session notes (they go in progress records); copies of rules a tool or a check already enforces; long lists of starting points.
5. **Repeated corrections.** The same correction from the decider twice becomes the smallest lasting rule in the doc that owns that area. Once is a reason to watch. A rule the team relies on goes in this repo, never only in one member's personal files.
6. **Check and report.** Run the repo's doc check. If the edit was made in a task worktree, tell the requester other members and sessions see it only after its pull request is merged.

## Rules

- Never put secrets, personal data or real locations in a rule file.
- Never weaken a safety rule, approval rule or permission setting on your own; propose it.
- Folder-level files only when that folder really has its own rules; do not create them for symmetry.

## Done when

Each new rule sits on the lowest rung that reaches it, with a source; every audited line passes the no-op test; no status, todo or log remains in a rule file; size caps hold and the doc check passes; the requester knows what moved and, for worktree edits, when other sessions will see it.
