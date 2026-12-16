---
name: team-fix-prompts
description: "Team version of fix-prompts for this repo; here use it instead of fix-prompts. Use when asked to fix, tighten or review a prompt, or to write a prompt or brief that hands a task to another agent, session or model (改 prompt, 修 prompt, 优化提示词, 帮我写个 prompt, 交接给另一个会话, 写个 brief). Restates what the prompt must achieve, lists assumptions and at most three open decisions, checks it for quietly widened permission and a missing stop condition, and returns the fixed prompt last in its own code block: goal, inputs, success criteria, constraints and permission boundary, output, stop condition. Never runs the prompt. Not for an idea that is not decided yet (use team-clarify-intent) or for doing the task the prompt describes."
---

# Fix Prompts

Team version for this repo, adapted from a member's personal skill (INT-02). **Decider** means the member who decides the item at hand as `docs/agents/team.md` says (today: the task's author); **requester** means the member working with you in this session. A decision counts only when recorded as team.md says.

Turn a rough prompt or task description into one another agent can run without guessing and without doing more than the decider allowed. This skill writes prompts; it never executes them.

## Inputs and outputs

- **Inputs**: the prompt or task description; who will run it (another session, another agent, a model); the files it depends on (intent doc, plan, repo rules).
- **Outputs**: the answer in the fixed order below, with the final prompt last; for a hand-off, the prompt also saved as a file the next session can read. Nothing executed.

## Precedence

The requester's current request, within what `docs/agents/team.md` lets them decide > the repo's rules (AGENTS.md: approvals, language, where plans live) > this skill.

## Flow

1. **Understand it.** What result does the decider want, and who will run the prompt? Read the files it refers to; a prompt that points at a file beats one that pastes chat.
2. **Not decided yet?** If the goal itself is unclear or contested, say so and suggest team-clarify-intent instead of polishing a guess.
3. **Check it.**
   - Goal: a result, not an activity ("R-01 to R-03 pass their acceptance", not "work on bookings").
   - Inputs: named files and IDs, not "what we discussed".
   - Success criteria: checkable by someone else.
   - Permission: compare every verb with what the decider actually authorized. "While you're at it", "fix anything you find", "and deploy", "clean up the database" widen it; cut them or move them to "ask first". Add the permission boundary: [references/permission-boundary.md](references/permission-boundary.md).
   - Stop condition: when to stop and report, and what makes it stop and ask instead.
   - Length: delete lines a capable agent would follow anyway. More headings, words and constraints are not improvements; small tasks are a few plain lines.
4. **Write the answer in this order**, final prompt last so it can be copied without the commentary:
   1. Understanding and notes
   2. Assumptions
   3. Decisions still needed from the decider (at most 3)
   4. Evaluation: what was wrong with the original and what changed
   5. Final prompt, in its own code block
5. **Hand-off.** If another session or agent will run it, save it as a Markdown file where the repo keeps plans (or next to the intent doc), and give the path. Never include secrets in it.

## The final prompt contains

Goal · Inputs · Success criteria · Constraints and permission boundary · Output (what to report) · Stop condition. Written in English unless the target needs another language. Add the repo's own approval rules where they are stricter than the boundary block.

## Rules

- Never run the prompt or start the task it describes.
- Never widen permission beyond what the decider said; when unsure whether something is allowed, put it under "ask first".

## Done when

The answer follows the fixed order; the final prompt has all six parts and is last; no verb grants more than the decider authorized; a hand-off prompt is saved as a file and its path given.
