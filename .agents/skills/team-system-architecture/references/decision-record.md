# Decision record

Read at flow step 8 of SKILL.md. The repo's location, ID and language rules win; these are defaults.

## Location

`docs/architecture/YYYY-MM-DD-architecture-vN.md`, decisions A-01, A-02, … (or the repo's letter). A later version supersedes the earlier one and keeps its IDs. To change one statement of an accepted decision, write a short amendment that names exactly what it supersedes; do not edit the accepted text.

## Doc sections

1. **Header**: date, task ID, builds on (intent and product versions with their IDs), state (`proposed`, or `accepted` with which IDs), what it supersedes.
2. **Starting facts**: the fixed constraints (budget, skills, devices and regions, privacy and legal), each with its source and date.
3. **The system in one picture**: the smallest diagram that shows the parts and how data moves, followed by a plain reading.
4. **Decisions**, one block each (below).
5. **Blueprint** (references/blueprint.md).
6. **Riskiest decision and its experiment.**
7. **Open questions and risks.**
8. **Sources**, with the date each was checked.

## One decision

```
### A-04 · Hold release: a scheduled database cleanup (P-03)
- Context: holds expire after 10 minutes; one program; a small database.
- Options: (a) scheduled cleanup in the database; (b) a timer inside the program; (c) a queue service.
- Why: one program, so a scheduled cleanup releases expired holds with no extra part.
- Rejected: (b) every timer is lost when the program restarts; (c) a new service to run for one job.
- Revisit when: more than one copy of the program runs at the same time.
- Consequences: …
- Decider: accepted YYYY-MM-DD ("<exact words>").
```

- **Why** is concrete: the constraint or promise it serves, not "best practice".
- **Rejected** names each option and the reason, including the gate it failed.
- **Revisit when** is a condition someone can observe ("a second program instance", "over 1,000 users a day", "a budget for paid data"), not "if needed".

## Comparison report

When asking an agent to compare options, require this shape for each option: constraints met or broken, risks, cost to migrate later, recommendation with its reason. End with the least certain point of the recommended option and the smallest experiment that would settle it.

## Deletion test

For a proposed layer (a service split, an abstraction "for later", a second database): suppose it is removed. List what gets simpler and what gets harder for its callers and users. If removing it makes things simpler, drop it and record the need as reserved, with the condition that brings it back.
