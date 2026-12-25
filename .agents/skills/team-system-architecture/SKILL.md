---
name: team-system-architecture
description: "Team version of system-architecture; use it here instead. Use after the product decisions are approved and, for anything with an interface, its mocks are final, when choosing a platform, framework, language, data store, external service, hosting or module split, or when writing or revising the architecture doc or a technical decision record (架构, 技术选型, 选框架, 选数据库, 用什么服务, 部署方式, 架构决策, 要不要多加一层). Looks up facts, names the trust boundaries the decisions derive from, compares 2–4 substantially different options under fixed constraints, picks the simplest proven one and writes each decision as Guarantee / Why / Rejected / Revisit when, with the cost it accepts, names the riskiest decision and the experiment that would test it, and stops at the owner's approval. Not for a bounded technical question (answer it as advice, not a decision), for what the product promises (use team-product-design), for running the experiment (use team-prototype), or for writing the code (use team-build-core)."
---

# System Architecture

Choose the simplest way to keep the approved promises, derive it from a few stated axioms, and write every choice so that anyone asking "why" later gets an answer: what it guarantees, why it was chosen, what was rejected, what it costs, and when to think again.

## Inputs and outputs

- **Inputs**: confirmed intent; approved product decisions, their hard gates and the states marked "affects architecture"; the finished mocks, when there is an interface; design rules; accepted architecture decisions; the project profile; facts looked up with their date; a reference project, if the owner names one.
- **Outputs**: an architecture doc, or a new version of it, with decisions under stable IDs, state `proposed` until the owner approves; a blueprint (below); the riskiest decision with its experiment; after approval, the hand-off to scaffolding, team-build-core and planning. The owner's words go in the task's progress record.

## Precedence

The owner's current request > the repo's rules (AGENTS.md and what it routes to; accepted architecture records govern the architecture) > this skill. Contradicting an accepted decision needs the owner first. ID letters are the owner's choice, never this skill's: use the letter the repo records for architecture decisions; if none is recorded yet, offer two or three letters that no other kind of ID in the repo uses, recommend one, ask the owner, and record the answer in the repo's ID letters (in a repo made by init-project: `docs/agents/document-governance.md`, ID letters) before writing the first ID. Letters in this skill's examples are illustrative.

## Flow

1. **Read upstream.** Everything under Inputs. Without approved product decisions, stop and say which are missing. The same goes for a new product, version or feature with an interface whose mocks the owner has not called final: stop and name finished mocks (team-product-design, step 11) as the next step, even if a status doc says architecture is next; an approved visual style is not a mock. Go on without them only when there is no interface, no screen changes, or the owner says so after being told.
2. **Sort the task**: new project, refactor, feature or module, platform change, review, or bounded question. A bounded question ("which database here?") gets an answer with a recommendation and why: advice, not a recorded decision, unless the owner makes it one. A review reads and judges; it changes nothing. A refactor also lists the guarantees the old system keeps and the parts it deletes (team-build-core, renovation).
3. **Look up the facts.** Whatever can be looked up, look up and cite with the date checked; ask the owner only the choices with the largest impact. Sign-ups, paid calls and anything with outside effects need the owner's word. If a fact decides whether a feature can exist at all (no data source covers it, the platform forbids it), that is a feasibility gate: take it back to team-product-design or the intent instead of quietly narrowing the product.
4. **Trust boundaries and constraints, then 2–4 options.**
   - **Trust boundaries first**: name the parts that hold power, money or private data (elevated code, billed keys, the user's location, accounts) and, for each, what it may read and what it may send. These few sentences are the axioms: each later decision says which axiom it follows from, and an option that breaks one is removed.
   - **Fixed constraints**: budget, the builder's skills, devices and regions that must work, privacy and legal limits, accepted decisions.
   - **Options**: list 2–4 that really differ. Remove any that break a trust boundary, a constraint or a hard gate, naming which. From the rest choose the simplest proven one: one program before many services, a common database (SQLite when small), contracts written down. Do not copy a large company's stack; do not adopt something released last month; do not add a layer for a future that has only one way today.
   - **A reference project** (one of the owner's that already works) may be followed to save decisions: copy it, then list what is not copied because it breaks an axiom or a constraint, with the reason.
5. **Boundaries.** Compare at least two substantially different options on the same terms (constraints met, risks, cost to migrate later, recommendation); two near-identical options are not a comparison. For a proposed layer, run the deletion test: remove it; do callers get simpler or harder? Simpler means drop it and record it as a reserved need with its trigger. Write the guarantee each decision serves apart from its mechanism, so a later change can swap the mechanism while the guarantee holds.
6. **The riskiest decision.** Name the least certain decision in the recommendation: "if this is wrong, how much has to be redone?". If an experiment could change it, hand that one question to the team-prototype skill; if no result would change it, do not experiment.
7. **Blueprint**: decisions, invariants, contracts and seams, tests, gates, observability and release, then the blueprint check. [references/blueprint.md](references/blueprint.md)
8. **Draft and approval.** Write each decision in the record format: [references/decision-record.md](references/decision-record.md). Show the draft through the repo's draft-review route; approval counts only when the owner says it and names the IDs. Record the words and the date.
9. **Hand off.** After approval: scaffold the chosen stack and extend the project's one check command with its format, type and small-test checks, green on the day they are added; checks that cannot pass yet are listed in the validation doc with why and when. Local first: CI only when the owner asks, and CI runs the same command. Then name the next steps: team-build-core for the first module (it writes the invariants' tests and the seams' fakes), and task planning.

## Rules

- Every decision has Guarantee, Why, Rejected, Revisit when and Consequences, and Consequences name the cost the owner accepts in plain words ("any program can then gain admin rights silently", "each draw costs one billed request"). A decision without them is not ready for approval.
- No language, framework, platform or external service is adopted without the owner's approval of the decision that names it.
- Prefer boring, well-documented technology: agents know it best and its problems have answers.
- This skill writes only the architecture doc, its experiments' hand-off and the task's own records, plus, after approval, the scaffold and checks named in step 9. No push, deploy, global install, CI, sign-up or paid call without the owner's word.

## Done when

The trust boundaries are written and every decision names the one it follows from; each decision has its ID, its guarantee, the three sentences and its accepted cost; constraints and the compared options are written down; every contract has a source of truth and a drift check; every dangerous, paid or private side effect has a seam; the riskiest decision is named with its experiment or the reason none is needed; the blueprint check passes; the owner's approval words are recorded or the doc is clearly `proposed`; the next steps are named.
