# Screen states

Read at flow step 4 of SKILL.md.

An agent that builds a screen builds the success state unless told otherwise. Listing every state turns the edge cases from a blind spot into acceptance items.

## The states

Every screen gets at least these; add others the product has (permission denied, first run, end of list).

| State | Ask |
|---|---|
| empty | What does it show before there is anything, or when there is nothing to show? |
| loading | What appears first, in what order do the parts arrive? |
| partly loaded | Can the user act on what has arrived? |
| failed | What does the user read, and can they retry? Never a raw error code. |
| succeeded | What confirms it, and what can they do next? |
| offline | Can they still see what was loaded before? What is disabled? |

## Table, one per screen

| Screen | State | User sees | User can | Accepted by |
|---|---|---|---|---|
| S-01 booking | succeeded | free tables | pick, book | test with sample data |
| S-01 booking | empty (fully booked) | "Fully booked today, try another time"; book buttons greyed | change date | sample data with no free table |
| S-01 booking | failed | a plain reason and a retry button | retry | server answers 500 |
| S-01 booking | offline | the tables last loaded, marked offline; booking disabled | look only | airplane mode |

"Accepted by" names a check someone can run: a test, a scripted step, a manual step with its expected result.

## States that shape the architecture

Mark these "affects architecture" and carry them to team-system-architecture:

- offline that still shows earlier data → local cache;
- partly loaded that lets the user act → answers that arrive in parts;
- anything that must survive a restart → stored, not held in memory.

A state missed here comes back as rework after the architecture is set.
