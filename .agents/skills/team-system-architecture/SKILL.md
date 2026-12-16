---
name: team-system-architecture
description: "Team version of system-architecture for this repo; here use it instead of system-architecture. Use after the product decisions are approved, when choosing a platform, framework, language, data store, external service, hosting or module split, or when writing or revising the architecture doc or a technical decision record (架构, 技术选型, 选框架, 选数据库, 用什么服务, 部署方式, 架构决策, 要不要多加一层). Reads the approved upstream decisions, sorts the task, looks up facts, compares 2–4 substantially different options under fixed constraints, picks the simplest proven one and writes each decision as Why / Rejected / Revisit when, names the riskiest decision and the experiment that would test it, and stops at the decider's approval. Not for a bounded technical question (answer it as advice, not a decision), for what the product promises (use team-product-design), or for running the experiment (use prototype)."
---

# System Architecture

Team version for this repo, adapted from a member's personal skill (INT-02). **Decider** means the member who decides the item at hand as `docs/agents/team.md` says (today: the task's author); **requester** means the member working with you in this session. A decision counts only when recorded as team.md says.

Choose the simplest way to keep the approved promises, and write every choice so that anyone asking "why" later gets an answer: why it was chosen, what was rejected, and when to think again.

## Inputs and outputs

- **Inputs**: confirmed intent; approved product decisions, their hard gates and the states marked "affects architecture"; design rules; accepted architecture decisions; the project profile; facts looked up with their date.
- **Outputs**: an architecture doc, or a new version of it, with decisions under stable IDs, state `proposed` until the decider approves; a blueprint (below); the riskiest decision with its experiment; after approval, the hand-off to scaffolding and planning. The decider's words go in the task's progress record.

## Precedence

The requester's current request, within what `docs/agents/team.md` lets them decide > the repo's rules (AGENTS.md and what it routes to; accepted architecture records govern the architecture) > this skill. Contradicting an accepted decision needs the decider first.

## Flow

1. **Read upstream.** Everything under Inputs. Without approved product decisions, stop and say which are missing.
2. **Sort the task**: new project, refactor, feature or module, platform change, review, or bounded question. A bounded question ("which database here?") gets an answer with a recommendation and why: advice, not a recorded decision, unless the decider makes it one. A review reads and judges; it changes nothing.
3. **Look up the facts.** Whatever can be looked up, look up and cite with the date checked; ask the decider only the choices with the largest impact. Sign-ups, paid calls and anything with outside effects need the decider's word. If a fact decides whether a feature can exist at all (no data source covers it, the platform forbids it), that is a feasibility gate: take it back to team-product-design or the intent instead of quietly narrowing the product.
4. **Fixed constraints, then 2–4 options.** Write the constraints first: budget, the builder's skills, devices and regions that must work, privacy and legal limits, accepted decisions. Then list 2–4 options that really differ. Remove any that break a constraint or a hard gate, naming which. From the rest choose the simplest proven one: one program before many services, a common database (SQLite when small), contracts written down. Do not copy a large company's stack; do not adopt something released last month; do not add a layer for a future that has only one way today.
5. **Boundaries.** Compare at least two substantially different options on the same terms (constraints met, risks, cost to migrate later, recommendation); two near-identical options are not a comparison. For a proposed layer, run the deletion test: remove it; do callers get simpler or harder? Simpler means drop it and record it as a reserved need with its trigger.
6. **The riskiest decision.** Name the least certain decision in the recommendation: "if this is wrong, how much has to be redone?". If an experiment could change it, hand that one question to the team-prototype skill; if no result would change it, do not experiment.
7. **Blueprint**: decisions, contracts, tests, gates, observability and release, then the blueprint check. [references/blueprint.md](references/blueprint.md)
8. **Draft and approval.** Write each decision in the record format: [references/decision-record.md](references/decision-record.md). Show the draft through the repo's draft-review route; approval counts only when the decider says it and names the IDs. Record the words and the date.
9. **Hand off.** After approval: scaffold the chosen stack and extend the project's one check command with its format, type and small-test checks, green on the day they are added; checks that cannot pass yet are listed in the validation doc with why and when. Local first: CI only when the decider asks, and CI runs the same command. Then name the next step: task planning.

## Rules

- Every decision has Why, Rejected and Revisit when. A decision without them is not ready for approval.
- No language, framework, platform or external service is adopted without the decider's approval of the decision that names it.
- Prefer boring, well-documented technology: agents know it best and its problems have answers.
- This skill writes only the architecture doc, its experiments' hand-off and the task's own records, plus, after approval, the scaffold and checks named in step 9. No push, deploy, global install, CI, sign-up or paid call without the decider's word.

## Done when

Each decision has its ID and the three sentences; constraints and the compared options are written down; every contract has a source of truth and a drift check; the riskiest decision is named with its experiment or the reason none is needed; the blueprint check passes; the decider's approval words are recorded or the doc is clearly `proposed`; the next step is named.
