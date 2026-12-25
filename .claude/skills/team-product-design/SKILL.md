---
name: team-product-design
description: "Team version of product-design; use it here instead. Use after the intent is confirmed, when deciding what a product, version or large feature promises, what it leaves out and how it should look and behave, or when writing or revising the product doc, an experience spec or the screen mocks (产品设计, 产品决定, 产品文档, 一句话承诺, 不做清单, 体验规格, 页面状态, 设计方向, 设计稿, 设计图, 要不要做这个功能). Frames the question, writes a one-line promise and reasoned non-goals, lists every screen's states, puts each option through hard gates before scoring it, recommends one and stops at the owner's approval, records the decision with stable IDs, then takes the screens to finished mocks the owner calls final. Not for an idea that is still unclear (use team-clarify-intent first), for choosing a stack, service or data store (use team-system-architecture), or for one small change inside settled design rules: do that directly."
---

# Product Design

Decide what to build before deciding how: a promise to the user, what this version leaves out, what each screen does in every state, and which option wins once the hard gates are passed. The owner approves; this skill recommends.

## Inputs and outputs

- **Inputs**: confirmed intent items (R-IDs); market or user research; earlier product and design decisions, their hard gates and their IDs; the repo's design rules; the project profile.
- **Outputs**: a product decision doc, or a new version of it, with the promise, non-goals, decisions and state tables under stable IDs, state `proposed` until the owner approves; the owner's words and date in the task's progress record; for anything with an interface, finished mocks of every screen in every state; the next step named. No app code, no stack choice.

## Precedence

The owner's current request > the repo's rules (AGENTS.md and the docs it routes to: locations, ID letters, draft review, design rules) > this skill. Read them first. ID letters are the owner's choice, never this skill's: use the letters the repo records; for a kind of ID with no letter yet, offer two or three letters that no other kind of ID in the repo uses, recommend one, ask the owner, and record the answer in the repo's ID letters (in a repo made by init-project: `docs/agents/document-governance.md`, ID letters) before writing the first ID. Letters in this skill's examples are illustrative.

## Flow

1. **Worth it?** Yes for a new product or version, a large feature, a request that collides with an approved decision, and any new or changed decision ID, even one line added to an approved doc. No for a change inside settled rules that adds or changes no decision.
2. **Read upstream.** Everything under Inputs. Work only from confirmed R-items; a draft item goes back to team-clarify-intent. A new request that breaks an approved decision or hard gate is not quietly done or quietly refused: name the ID it collides with, recommend, and ask.
3. **Frame the question.** One sentence: what is being decided, for which users. Requests from people who are not the target users are named as such, not served by default.
4. **Product view.**
   - **Promise**: one line, user + situation + result, no implementation. "A table is ready when you arrive", not "a booking page".
   - **Non-goals**: each with a one-line reason and when to revisit it (at least three for a new product or version). The reason is what later reopens it.
   - **Sort every candidate** into promise / design means (how it looks, can be swapped) / cut (not this time). A feature list is not a decision: each kept item answers "why this, and why not that".
   - **States**: for every screen, what the user sees and can do when empty, loading, partly loaded, failed, succeeded and offline, and how each is accepted. Mark the states that change the architecture. [references/states.md](references/states.md)
5. **Design view**, when look and behaviour are in scope (the repo's design rules win): several clearly different directions before one is chosen, the cover-the-name test against competitors, the subtraction test for default decoration, and evidence from both standards and real use. [references/design-view.md](references/design-view.md)
6. **Hard gates, then scores.** First the project's own gates: a short list of lines it never crosses, drawn from the confirmed items under six headings (intent, safety, privacy, accessibility, accepted commitments, feasibility), each with an ID, approved by the owner. If the repo has no such list, draft it before the first decision. Then every option, at the requirement level and at the solution level, is held against that list; crossing one line removes it, whatever it would score. **Every decision gets a record, scored or not**: the gates it touches and the result; what was not tried is written `unproven`. Score only when two or more options pass, then test whether a small change of weights changes the winner. Never score afterwards a choice the owner has already made. [references/gates-and-scoring.md](references/gates-and-scoring.md)
7. **Close call?** When the winner flips with the weights, or one fact decides it, run the team-prototype skill with that one question instead of picking by taste.
8. **Recommend.** State the recommendation and why; everything stays `proposed`. An agent's suggestion is a proposal. Never invent users, quotes, numbers or research.
9. **Draft and approval.** Show the draft through the repo's draft-review route, and say with it what is unproven and which steps of this flow were skipped. Approval counts only when the owner says it and names the IDs; record the exact words and date in the task's progress record. "Looks good" approves nothing.
10. **Write the doc.** Layout: [references/product-doc.md](references/product-doc.md). An approved doc is finished: never edit it, not even to add one decision or reference. A later change is a new version, a new file that holds the whole content and supersedes the old one. The owner's yes to a change is not leave to edit the old file.
11. **Finished mocks, then hand off.** With an interface, the approved doc is not the end: the next step is the mocks, not the architecture. The owner picks a layout from several clearly different ones for the main screen; then draw every screen in every state of its table, and stop until the owner calls them final. An approved visual style alone is not a mock. [references/design-view.md](references/design-view.md) (Finished mocks). Then name team-system-architecture as the next step, carrying the mocks, states and promises that constrain it. No interface, or no screen changes: say so and go straight there. If the mocks are left to a later task, name them as the next step.

## Rules

- Product before design before architecture: no stack, service or data-store choice here, except naming a feasibility gate that decides whether a feature can exist at all.
- Do not ask what can be looked up; do not leave the owner a bare question (give a recommendation, other options, what changes, a reversible default).
- Every decision, screen, action and flow gets a stable ID; never renumber or reuse one.
- This skill writes only the product doc, the mocks and the task's own records. No push, deploy, delete, sign-up or paid call without the owner's word.

## Done when

The promise, non-goals with reasons, state tables and decisions are in the doc with IDs; the project's hard gates are listed and approved; every decision has its record against them; each rejected option shows which gate it failed or how it scored; close calls are settled by an experiment or marked open; the owner's approval words are recorded or the doc is clearly `proposed`; the owner has called the mocks final, or the mocks (not the architecture) are named as the next step, or there is no interface; the next step is named.
