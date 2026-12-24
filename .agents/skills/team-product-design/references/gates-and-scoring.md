# Hard gates, then scores

Read at flow step 6 of SKILL.md.

Gates decide whether an option may be done at all (yes or no). Scores decide which passing option is better (how much). A high score never makes up for a failed gate: scoring serves the gates.

Apply both twice: to requirements (should this feature exist?) and to solutions (which way of doing it?).

## Hard gates

A hard gate is a line this product never crosses, written so that yes or no can be answered. It is not a requirement (what users want), not a decision (how it is done), and not a fact still to be looked up.

| Statement | It is |
|---|---|
| "blind people must be able to feel the button" | a hard gate |
| "a small screen on each lift button" | a requirement; it covers the braille, so it is dropped |
| "how does the other site write its times?" | something to verify |

**First write the project's own list.** Go through the six headings and take the lines from confirmed items, citing their IDs. About five to ten; each concrete, none a bare heading. The owner approves the list and picks its ID letter.

| Heading | Ask | Example of a line |
|---|---|---|
| intent | what is this not for, and for whom not? | voice input stays out of a keyboard whose promise is typing accuracy |
| safety | what could hurt the user or others? | never changes anything on another site without the user's press |
| privacy | what never leaves, and what is never touched? | exact locations stay on the phone |
| accessibility | which function must no one lose? | everything works by keyboard |
| accepted commitments | which promise was already made? | free |
| feasibility | what do the platform, data, budget or law rule out? | no video in an iOS keyboard extension, which has a small memory limit |

**Then hold every option against the list.** Crossing one line removes the option: record the gate's ID and one line of evidence. Do not fill in a cell per heading for every decision: rows of "no effect" hide the ones that matter.

## Scores

Score each passing option 1–5 on each dimension; total = Σ weight × score (maximum 500).

| Dimension | Weight |
|---|---|
| user outcome | 20 |
| clarity | 15 |
| trust and accessibility | 15 |
| visual consistency | 15 |
| fit to the situation | 12 |
| feasibility | 10 |
| room to grow | 8 |
| verifiability | 5 |

These are defaults. A repo or owner may set its own weights; use theirs and say so.

## Sensitivity

Move each weight by ±5 (rebalancing the rest) and see whether the winner changes. If it does, the decision depends on a preference, not on the options: say "close call", name the preference, and propose the one experiment that would settle it (team-prototype skill), or ask the owner to choose the preference.

## Record

Two tables, both kept in the decision doc.

**Gates, one record for every decision**, scored or not, naming only the gates it touches; `none` is an answer. `pass:` says why; `unproven:` says what was not tried. A decision that crosses a gate does not stand. The repo's own format wins if it has one.

| Decision | Hard gates touched | Result |
|---|---|---|
| P-07 | H-02, H-04 | pass: only reads, and nothing leaves the phone |
| P-08 | H-06 | unproven: contrast can be measured only on the mocks |

Facts nobody has tried yet go in their own list: what, which decisions, what settles it, when.

**Scores, only where two or more options passed the gates:**

| Option | Gates | Score | Notes |
|---|---|---|---|
| A | all passed | 405 | wins at every ±5 |
| B | failed: H-04 (sends exact location) | — | |

When a decision changes, judge its record again. When a later request collides with a recorded gate, the record is what lets the agent say "this crosses H-04, a privacy gate". If the repo has a check command, have it refuse a decision without a record: a step nothing checks is skipped sooner or later.
