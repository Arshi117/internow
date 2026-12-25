# Intent doc layout

Read at flow step 7 of SKILL.md. Repo rules on location, file name and language win; these are defaults.

## Location and name

- Default: `docs/intent/YYYY-MM-DD-<name>.md`. For a repo with versioned intent docs, `YYYY-MM-DD-intent-vN.md`: a new version supersedes the old one, keeps its IDs and marks the old file superseded without deleting it.
- Owner-facing docs are written in the owner's language.

## Sections

1. **Frontmatter and header.** Frontmatter by the repo's rule (in a repo made by init-project: `docs/agents/document-governance.md`, Frontmatter). Without one: `type: intent`; `status`: proposed, confirmed, compiled or superseded; `date`; `task`; `scope` (one line); `topics` (a list); `supersedes` / `superseded_by` (paths). Then one or two lines: which R-IDs are confirmed, and which progress records hold its history.
2. **One line and users**: who it is for, the situation, how they cope today, why ours is different.
3. **Glossary**, when terms are new.
4. **Goals** of this version, and how success is judged (or that it is not judged yet).
5. **Requirements**: one table. Columns: ID, requirement, acceptance, priority, source tag, state.
6. **Non-goals**: the most useful section for cutting guesswork. Each has an ID and a one-line reason (the reason says when to reopen it); acceptance is "there is no entry point for it".
7. **Assumptions and risks**: which items they affect and the evidence so far.
8. **Open questions**: ID, question, class, on frontier or waiting for what, related R-items, which step decides it.
9. **Research agenda**: the research-class items and how each would be answered.
10. **Diagram**, if one helps (below).

No change log or confirmation record in the doc: they are process, not intent. Write what changed, which new IDs supersede which old ones, and the owner's exact confirmation words with the date in the task's progress record. Only in a repo that keeps no such records, end the doc with a short change log and confirmation record instead.

## Source tags

Every claim gets one:

- EXPLICIT: the owner said it; cite where (decision ID, comment, date).
- INFERRED: derived by the agent; cite the basis. A small inference must never pass as authority.
- UNRESOLVED: not decided yet; points to its question ID.

In a Chinese doc, write 明确 / 推断 / 未定.

## Smallest diagram

Use one diagram at most, the smallest that shows the point. Nodes are things; arrows are actions. Follow it with a plain-language reading the owner can finish in a minute.

| To show | Use |
|---|---|
| containment (building → room → seat) | tree |
| branching (free seat? → book : queue) | flowchart |
| who calls whom, in order | sequence diagram |
| one thing's lifecycle (free → held → in use → free) | state diagram |

Mermaid in Markdown is fine.
