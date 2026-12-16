---
name: team-product-design
description: "Team version of product-design for this repo; here use it instead of product-design. Use after the intent is confirmed, when deciding what a product, version or large feature promises, what it leaves out and how it should look and behave, or when writing or revising the product doc or an experience spec (产品设计, 产品决定, 产品文档, 一句话承诺, 不做清单, 体验规格, 页面状态, 设计方向, 要不要做这个功能). Frames the question, writes a one-line promise and reasoned non-goals, lists every screen's states, puts each option through hard gates before scoring it, recommends one and stops at the decider's approval, then records the decision with stable IDs. Not for an idea that is still unclear (use team-clarify-intent first), for choosing a stack, service or data store (use team-system-architecture), or for one small change inside settled design rules: do that directly."
---

# Product Design

Team version for this repo, adapted from a member's personal skill (INT-02). **Decider** means the member who decides the item at hand as `docs/agents/team.md` says (today: the task's author); **requester** means the member working with you in this session. A decision counts only when recorded as team.md says.

Decide what to build before deciding how: a promise to the user, what this version leaves out, what each screen does in every state, and which option wins once the hard gates are passed. The decider approves; this skill recommends.

## Inputs and outputs

- **Inputs**: confirmed intent items (R-IDs); market or user research; earlier product and design decisions, their hard gates and their IDs; the repo's design rules; the project profile.
- **Outputs**: a product decision doc, or a new version of it, with the promise, non-goals, decisions and state tables under stable IDs, state `proposed` until the decider approves; the decider's words and date in the task's progress record; the next step named. No code, no stack choice.

## Precedence

The requester's current request, within what `docs/agents/team.md` lets them decide > the repo's rules (AGENTS.md and the docs it routes to: locations, ID letters, draft review, design rules) > this skill. Read them first. If the repo already uses a letter used below (for example A- for architecture), keep the repo's and pick another for this skill's IDs.

## Flow

1. **Worth it?** Yes for a new product or version, a large feature, or a request that collides with an approved decision. No for a change inside settled rules.
2. **Read upstream.** Everything under Inputs. Work only from confirmed R-items; a draft item goes back to team-clarify-intent. A new request that breaks an approved decision or hard gate is not quietly done or quietly refused: name the ID it collides with, recommend, and ask.
3. **Frame the question.** One sentence: what is being decided, for which users. Requests from people who are not the target users are named as such, not served by default.
4. **Product view.**
   - **Promise**: one line, user + situation + result, no implementation. "A table is ready when you arrive", not "a booking page".
   - **Non-goals**: each with a one-line reason and when to revisit it (at least three for a new product or version). The reason is what later reopens it.
   - **Sort every candidate** into promise / design means (how it looks, can be swapped) / cut (not this time). A feature list is not a decision: each kept item answers "why this, and why not that".
   - **States**: for every screen, what the user sees and can do when empty, loading, partly loaded, failed, succeeded and offline, and how each is accepted. Mark the states that change the architecture. [references/states.md](references/states.md)
5. **Design view**, when look and behaviour are in scope (the repo's design rules win): several clearly different directions before one is chosen, the cover-the-name test against competitors, the subtraction test for default decoration, and evidence from both standards and real use. [references/design-view.md](references/design-view.md)
6. **Hard gates, then scores.** Every option, at the requirement level and at the solution level, first passes intent, safety, privacy, accessibility, accepted commitments and feasibility; one failure removes it, whatever it would score. Score only what passes, then test whether a small change of weights changes the winner. [references/gates-and-scoring.md](references/gates-and-scoring.md)
7. **Close call?** When the winner flips with the weights, or one fact decides it, run the team-prototype skill with that one question instead of picking by taste.
8. **Recommend.** State the recommendation and why; everything stays `proposed`. An agent's suggestion is a proposal. Never invent users, quotes, numbers or research.
9. **Draft and approval.** Show the draft through the repo's draft-review route. Approval counts only when the decider says it and names the IDs; record the exact words and date in the task's progress record. "Looks good" approves nothing.
10. **Write and hand off.** Layout: [references/product-doc.md](references/product-doc.md). A later change is a new version that supersedes the old one; never rewrite an approved decision in place. Name the next step: usually team-system-architecture, carrying the states and promises that constrain it.

## Rules

- Product before design before architecture: no stack, service or data-store choice here, except naming a feasibility gate that decides whether a feature can exist at all.
- Do not ask what can be looked up; do not leave the decider a bare question (give a recommendation, other options, what changes, a reversible default).
- Every decision, screen, action and flow gets a stable ID; never renumber or reuse one.
- This skill writes only the product doc and the task's own records. No push, deploy, delete, sign-up or paid call without the decider's word.

## Done when

The promise, non-goals with reasons, state tables and decisions are in the doc with IDs; each option shows which gate it failed or how it scored; close calls are settled by an experiment or marked open; the decider's approval words are recorded or the doc is clearly `proposed`; the next step is named.
