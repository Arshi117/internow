---
name: team-clarify-intent
description: "Team version of clarify-intent for this repo; here use it instead of clarify-intent. Use when a member brings a new product idea, a new version or a large feature that is not decided yet, or asks to write or revise the intent or requirements doc (新想法, 新版本, 新功能, 澄清需求, 写需求, 意图文档, 改需求文档). Clarifies intent before anything is built: sorts every uncertainty, looks up what can be looked up, asks the decider only the open choices that are ready, each with a recommended answer, writes a proposed intent doc with stable R-IDs and stops at the decider's confirmation; compiles a prompt only after confirmation and never executes it. Not for small or already-decided changes such as one button, one bug fix or an approved plan: do those directly. Once the intent is confirmed, what the product promises and leaves out goes to team-product-design; tightening one prompt goes to team-fix-prompts."
---

# Clarify Intent

Team version for this repo, adapted from a member's personal skill (INT-02). **Decider** means the member who decides the item at hand as `docs/agents/team.md` says (today: the task's author); **requester** means the member working with you in this session. A decision counts only when recorded as team.md says.

Turn a half-formed idea into an understanding the decider has explicitly confirmed, and only then, if asked, compile it into a prompt. This skill is an understanding compiler, not a task executor: it never writes code or does the work.

Provenance: a member's course notes and three hand-run intent passes in one project. Examples below come from those passes.

## Inputs and outputs

- **Inputs**: the requester's idea in their own words; the repo's rules (AGENTS.md, CLAUDE.md and the docs they route to); existing intent docs, decision records, research and project profile.
- **Outputs**: one intent doc in the repo's intent folder, with its state at the top and open questions (change history and the decider's confirmation words go in the repo's task or progress records, not in the doc); after confirmation and on request, a compiled prompt file next to it. Nothing else: no code, no plan execution.

## Precedence

The repository's own rules win over this skill: file locations, ID formats, document language, draft review, confirmation wording, task IDs, branch and session hygiene. Read them first; use the defaults here only where the repo is silent.

## States

`proposed → confirmed → compiled`. `executed` belongs to a later step, never to this skill.

- The document and each R-item carry a state; write the document state at the top of the file.
- A substantive change to a confirmed item (its requirement, acceptance or priority, including filling in an answer it was waiting on) sends that item back to `proposed` until the decider confirms it again.
- Approving a draft for writing into the repo is not confirmation of any item.
- `deferred`: the decider chose to decide later. Record the reason and the options already offered, so a later session can pick it up.

## Flow

1. **Worth it?** Yes for a new project, a new version or a large feature. No for one button, one fix or an already-decided change: do those directly.
2. **Own session, saved home.** Keep the back-and-forth out of execution sessions. A folder for intent docs must exist before you start; in a repo with task IDs, claim one.
3. **Read before asking.** Everything under Inputs. What the decider already said is EXPLICIT; do not ask it again.
4. **Freeze the boundary.** What we do, what we do not do (Non-goals) and the form of the result. Ask for non-goals early: they cut guessing more than any list of goals. Give each non-goal a one-line reason; the reason says when it may be reopened.
5. **List and classify every uncertainty.** Number them and put each in one class: established → use it; discoverable → look it up yourself and cite the source; research → research agenda, do not guess; open choice → the decider. Lookups that cost money, sign up for anything or have external effects still need the decider's approval. The aim is the prompt, not the architecture: which data source, database or service to use is settled later, unless it decides whether a feature can exist at all; then record it as a feasibility question (discoverable or research), not a choice of stack.
6. **Ask only the frontier.** Ask open choices whose prerequisites are answered, ranked by impact × information; hold the rest. No cap on count or rounds: the frontier is the limit. Each question has four parts. Format and deferral: [references/questions.md](references/questions.md).
7. **Model and write.** Tag every claim EXPLICIT / INFERRED / UNRESOLVED; add the smallest diagram that helps, with a plain reading. Layout: [references/intent-doc.md](references/intent-doc.md).
8. **Show the draft and revise.** Use the repo's draft-review route if it has one.
9. **Confirmation gate.** Only an explicit statement that names an ID range confirms ("确认 R-01 到 R-08"; "确定 R01 到 R22" was also accepted). Record the exact words and the date in the task's progress record. Silence, "OK", "看起来不错", continued discussion, approving one diagram or approving a file write do not confirm. If unsure, ask "确认 R-xx 到 R-yy 吗？" instead of inferring.
10. **Compile, then stop.** Only after confirmation, and only when the decider asks or the next step needs a prompt: [references/compile-prompt.md](references/compile-prompt.md). The state ends at `compiled`.

## Researching an option mid-way

If the decider wants to study an option before deciding, hand it to a new session (not a side chat), giving it the saved draft's path and the question. Keep the item `proposed` in the doc. A choice that lives only in chat cannot be handed off.

## Rules

- Before confirmation: no executable prompt, no code, no choice of stack or external service.
- Do not ask what you can look up or compute; do not leave a real decision under-researched.
- Do not let a guess become a requirement unlabelled.
- IDs are stable: never renumber or reuse; mark a dropped item as dropped.
- This skill writes only the intent doc and the task's own records. No push, deploy, delete or paid call without the decider's say-so.

## Done when

The doc is saved with its state at the top; every open choice is confirmed, deferred or still listed with its frontier status; the decider's exact confirmation words and date are in the task's progress record; the next step is named (for a new product or version, usually team-product-design).
