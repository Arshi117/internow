# Hard gates, then scores

Read at flow step 6 of SKILL.md.

Gates decide whether an option may be done at all (yes or no). Scores decide which passing option is better (how much). A high score never makes up for a failed gate: scoring serves the gates.

Apply both twice: to requirements (should this feature exist?) and to solutions (which way of doing it?).

## Hard gates

| Gate | Fails when | Example |
|---|---|---|
| intent | it is not what the confirmed intent asks for, or serves people who are not the target users | voice input asked for a keyboard whose promise is typing accuracy |
| safety | it can hurt the user or others | |
| privacy | it exposes personal data beyond what the user agreed to | storing exact locations on a server when the promise was "stays on the phone" |
| accessibility | people with poor sight, hearing or movement lose a function they had | a screen on each lift button that covers the braille |
| accepted commitments | it breaks an approved decision or promise (cite its ID) | |
| feasibility | the platform, data, budget or law makes it impossible | video in an iOS keyboard extension, which has a small memory limit |

For each option record: passed, or failed with the gate's name and one line of evidence. A gate the repo has already recorded (with an ID) is cited, not argued again.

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

Move each weight by ±5 (rebalancing the rest) and see whether the winner changes. If it does, the decision depends on a preference, not on the options: say "close call", name the preference, and propose the one experiment that would settle it (prototype skill), or ask the decider to choose the preference.

## Record

| Option | Gates | Score | Notes |
|---|---|---|---|
| A | all passed | 405 | wins at every ±5 |
| B | failed: privacy (sends exact location) | — | |

Keep the table in the decision doc. When a later request collides with a recorded gate, the record is what lets the agent say "this conflicts with P-07, a privacy gate".
