# Decision record

Read at flow step 8 of SKILL.md. The repo's location, ID and language rules win; these are defaults.

## Location

`docs/architecture/YYYY-MM-DD-architecture-vN.md`, decisions numbered under the letter the repo records for architecture decisions. None recorded yet: offer two or three unused letters (for example D-, AD-, ARCH-), recommend one, ask the owner and record the answer (SKILL.md, Precedence). A later version supersedes the earlier one and keeps its IDs. To change one statement of an accepted decision, write a short amendment that names exactly what it supersedes; do not edit the accepted text, but add one quoted line under the old doc's frontmatter that names the task and date and links the amendment.

A small project may instead keep one record per decision, `docs/decisions/NNNN-<slug>.md` (Context, Decision, Deleted, Not copied, Consequences), where a later record supersedes an earlier one by number. Changing one decision then touches one short file instead of a new version of the whole doc. Which layout to use is the owner's call; record it in the repo's document governance.

## Doc sections

1. **Frontmatter and header.** Frontmatter by the repo's rule (in a repo made by init-project: `docs/agents/document-governance.md`, Frontmatter). Without one: `type: architecture`; `status`: proposed, accepted or superseded; `date`; `task`; `scope` (one line); `topics` (a list); `supersedes` / `superseded_by` (paths). Then one or two lines: builds on (intent and product versions with their IDs), and which IDs are accepted.
2. **Starting facts**: the fixed constraints (budget, skills, devices and regions, privacy and legal), each with its source and date.
3. **Trust boundaries**: the parts that hold power, money or private data; what each may read and send. Decisions cite these.
4. **The system in one picture**: the smallest diagram that shows the parts and how data moves, followed by a plain reading.
5. **Decisions**, one block each (below).
6. **For a refactor**: the guarantees kept, the parts deleted, not ported (each with a reason), and what was not copied from a reference project (each with the boundary or constraint it would break).
7. **Blueprint** (references/blueprint.md).
8. **Riskiest decision and its experiment.**
9. **Open questions and risks.**
10. **Sources**, with the date each was checked.

## One decision

```
### A-04 · Hold release: a scheduled database cleanup (P-03)
- Context: holds expire after 10 minutes; one program; a small database.
- Guarantee: an expired hold is released within a minute, even after a restart.
- Options: (a) scheduled cleanup in the database; (b) a timer inside the program; (c) a queue service.
- Why: one program, so a scheduled cleanup releases expired holds with no extra part.
- Rejected: (b) every timer is lost when the program restarts; (c) a new service to run for one job.
- Revisit when: more than one copy of the program runs at the same time.
- Consequences: a hold can outlive its 10 minutes by up to one cleanup interval (accepted).
- Owner: accepted YYYY-MM-DD ("<exact words>").
```

- **Guarantee** is what must stay true if the mechanism is ever replaced. A later version may change the mechanism without reopening the guarantee.
- **Why** is concrete: the constraint, trust boundary or promise it serves, not "best practice".
- **Rejected** names each option and the reason, including the gate or boundary it failed.
- **Revisit when** is a condition someone can observe ("a second program instance", "over 1,000 users a day", "a budget for paid data"), not "if needed".
- **Consequences** say plainly what the owner gives up or risks, including the uncomfortable part. A decision whose costs are unstated is not ready for approval.

## Comparison report

When asking an agent to compare options, require this shape for each option: constraints and trust boundaries met or broken, risks, cost to migrate later, recommendation with its reason. End with the least certain point of the recommended option and the smallest experiment that would settle it.

## Deletion test

For a proposed layer (a service split, an abstraction "for later", a second database): suppose it is removed. List what gets simpler and what gets harder for its callers and users. If removing it makes things simpler, drop it and record the need as reserved, with the condition that brings it back. A seam around a dangerous, paid or private side effect passes this test when tests need it to avoid the real thing.
