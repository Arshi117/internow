---
name: team-build-core
description: "Team version of build-core; use it here instead. Use when starting the real code of a module or feature after its architecture is approved, or when refactoring, rewriting or replacing existing code (写代码, 开始实现, 实现这个模块, 重构, 重写, 迁移, 换实现, 旧代码怎么处理). Writes the module's invariants before code and holds each at the strongest rung it can (type, test, check, written rule); builds a pure core that decides and a thin shell that acts; puts every dangerous, paid, private or outside side effect behind a seam with a recording fake, so tests never touch the real thing; for a refactor, keeps the old system's guarantees, drops its mechanisms and lists what was deleted, not ported. Not for choosing a stack or service (use team-system-architecture), for a throwaway experiment (use team-prototype), or for a small fix inside code that already follows these rules: do that directly."
---

# Build Core

Write code so that a stranger can check what it does, and what it will never do, without trusting the author. The order is fixed: guarantees, then the checks that hold them, then the core that keeps them, then the shell around it.

## Inputs and outputs

- **Inputs**: the accepted architecture decisions and confirmed requirements the module serves; the repo's rules, check command and project profile; for a refactor, the existing code, its docs, tests and git history.
- **Outputs**: the module's invariants, written where the repo keeps them, each with its enforcement; the code, with a pure core, a thin shell, and seams with fakes; tests named as sentences of behaviour; for a refactor, a guarantee inventory and a decision record with its deleted-not-ported list; the check command green.

## Precedence

The owner's current request > the repo's rules (AGENTS.md and what it routes to; accepted architecture) > this skill. An invariant that contradicts an accepted decision or a confirmed requirement goes to the owner first.

## Flow

1. **Sort the task**: a new module, a change inside a module, or a refactor or rewrite. A refactor runs step 2 first; the others start at step 3.
2. **Refactor: guarantees before code.** List what the old system promises (not its features, not its code). For each, decide keep or drop, with the owner wherever behaviour changes. Then pick the simplest new mechanism for each kept guarantee. Everything else is deleted, not ported, and listed. A reference project may be copied once it is filtered through the invariants, with a "not copied" list. [references/renovation.md](references/renovation.md)
3. **Write the invariants.** Three to seven sentences that stay true whatever features change: what the module never does, the only ways it touches the outside, who wins when someone else writes the same value, what it trusts. Write them before the code, in the repo's rule file or architecture doc. When an invariant must change, change its text in its own commit, before the code. [references/invariants.md](references/invariants.md)
4. **Give each invariant its enforcement**, strongest first: a type or parser that makes the wrong state impossible to build > a test > a check in the check command or release workflow > a written rule. A written rule is the last resort and says why nothing stronger works. [references/invariants.md](references/invariants.md)
5. **Core and shell.** A decision is a pure function from (what we want, what we see now) to a plan, returned as data. A thin shell observes, carries out the plan and logs; it holds no rule. Prefer reconciling to scheduling: run the same decision at start and on every change, so any step can fail and the next pass repairs it. Name who owns each shared value, and never write back a value someone else changed. [references/core-and-seams.md](references/core-and-seams.md)
6. **Seams with fakes.** Every side effect that is dangerous, paid, private or outside this machine (a system setting, a billed API, the user's location, the network, the clock, randomness) sits behind an interface. Tests use a fake that records every call and assert the history of side effects, not only the end state. Tests never call the real thing. [references/core-and-seams.md](references/core-and-seams.md)
7. **Order and failure.** Order the writes so that a crash between any two leaves a state the next pass handles, and say the order in a comment. Each step of a multi-step operation reports which step failed; a half-done install or migration removes what it created. Write the manual recovery for anything a user could be left stuck with.
8. **Tests as the spec.** Name tests as sentences of behaviour ("a later value written elsewhere wins"). Every invariant maps to at least one test or names its other enforcement. Derive what can be derived from the code (screenshots, generated docs, version numbers) instead of copying it by hand.
9. **Check and report.** Run the check command. Report which invariant each new test holds, which invariants are held by something else, and which are still written-only and why.

## Rules

- No rule in the shell; no I/O in the core.
- Never run a dangerous, paid or private side effect for real in a test, check or CI. Real runs happen only where the repo's rules allow (a disposable device or VM, the owner's word).
- In a refactor, port guarantees, not code. Nothing is kept "just in case": keep it with a reason, or list it as deleted. Deleting files still needs the owner's word where the repo's rules say so.
- Do not add a layer that the deletion test removes (team-system-architecture). A seam earns its place by guarding a side effect or by letting a decision be tested.
- No push, deploy, paid call or real-device run beyond the repo's rules without the owner's word.

## Done when

The invariants are written, each with its enforcement; the core is pure and tested through fakes, with the side-effect history asserted; no test touches a real dangerous, paid or private effect; write order and failure paths are deliberate and stated; for a refactor, the guarantee inventory, the decision record and the deleted-not-ported list exist; the check command passes; the report names every written-only invariant and why.
