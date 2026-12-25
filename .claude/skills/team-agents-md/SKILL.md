---
name: team-agents-md
description: "Team version of agents-md; use it here instead. Use when writing, auditing or slimming an agent rule file (a project's AGENTS.md or CLAUDE.md, a folder's AGENTS.md, or a member's global one), or when deciding where a new rule or a repeated correction should live (写 AGENTS.md, 加一条规则, 这条规则放哪, 规则文件太长, 精简规则, 同样的问题又出现了, 产品不变量). Keeps rule files small: only lasting rules and pointers that say where to read, when, and what goes wrong otherwise; gives the product's own invariants a place beside the process red lines; turns a rule a test or check could hold into that check, leaving a pointer; moves status, todos and logs out; deletes any rule or record whose removal would not change what a capable agent does; turns a correction the owner gave twice into the smallest lasting rule in the right place. Not for project facts such as commands and versions (those go in the project profile), or for writing a module's invariants and tests (use team-build-core)."
---

# AGENTS.md

Rule files are read on every turn, so every line costs attention every time. Keep them to what changes an agent's behaviour, put each rule in the smallest place that reaches the work it governs, prefer a check the machine runs over a sentence an agent must remember, and point to details instead of copying them.

## Inputs and outputs

- **Inputs**: the rule or correction in question, or the file to audit; every rule file in scope (global, project root, folder level) and the docs they route to; the repo's governance rules (who owns what, size caps, the doc check); the project's check command.
- **Outputs**: the edited rule file, owner doc or check, with each new rule citing its source (owner decision and date, or task); a short report of what moved where and why, and which rules a check now holds; the repo's doc check run.

## Precedence

The owner's current request > the repo's governance rules > this skill. The global `~/.claude/CLAUDE.md` is the owner's private file: show the exact change and get their word before editing it.

## Flow

1. **Map what exists.** Global file, project root `AGENTS.md` (and `CLAUDE.md`, which should only point to it), folder-level `AGENTS.md` files, the owner docs they route to, and the check command. Note size caps and the doc check.
2. **Sort the rule.** A rule about how the agent works (approvals, branches, where docs go) is a process rule. A rule about what the product must never do (what it sends, what it may touch, who wins a conflict) is a product invariant: it goes in a "Product invariants" section of the root file or in the architecture doc it belongs to, with its enforcement named, and team-build-core writes its tests. A project with real code and no product invariants is a gap to report.
3. **Can a machine hold it?** If a type, a test, the check command or a hook can enforce the rule, propose that check (code changes follow the repo's task rules; hooks and settings need the owner's word). Once it exists, the rule file keeps only a pointer: "(the check enforces it)". A sentence is the rule only when nothing stronger works.
4. **Place the rule** on the lowest rung that reaches it: [references/placement.md](references/placement.md).
5. **Write it small.**
   - A rule names its trigger and its action: "Before changing any UI, read DESIGN.md."
   - A route row has three parts: when, read what, and what goes wrong if skipped.
   - One rule, one owner: elsewhere, link to it instead of repeating it.
   - Cite the source: owner decision with date, or the task that produced it.
6. **Audit** every line with the no-op test: delete it in your head; would a capable agent decide differently? If not, it is noise ("write high-quality code"). Keep lines like "this repo uses pnpm, not npm". Also remove: status, todos, logs and session notes (they go in progress records); copies of rules the global file, a tool or a check already enforces; long lists of starting points.
7. **Weigh the process.** Process should weigh what the risk weighs. For each kind of record or step a rule requires, name the decision, guarantee or hand-off fact it protects that commits, tests and the remaining docs do not. If there is none, propose removing it; the owner decides.
8. **Repeated corrections.** The same correction from the owner twice becomes the smallest lasting rule, or check, in the doc that owns that area. Once is a reason to watch. A failure seen in one project goes in that project, not the global file.
9. **Check and report.** Run the repo's doc check. If the edit was made in a task worktree, tell the owner other sessions see it only after the branch is merged.

## Rules

- Never put secrets, personal data or real locations in a rule file.
- Never weaken a safety rule, approval rule or permission setting on your own; propose it. Removing a process step or record is the owner's call.
- Folder-level files only when that folder really has its own rules; do not create them for symmetry.

## Done when

Each new rule sits on the lowest rung that reaches it, with a source; product invariants are separate from process rules and name their enforcement; every rule a check can hold is a check with a pointer, or is listed as a proposed check; every audited line passes the no-op test; no status, todo or log remains in a rule file; size caps hold and the doc check passes; the owner knows what moved, which process weight was questioned, and, for worktree edits, when other sessions will see it.
