---
name: team-prototype
description: "Team version of prototype for this repo; here use it instead of prototype. Use when a product or architecture decision hangs on a fact only an experiment can settle, or when asked for a spike, proof of concept, test app or quick experiment (探针, 小实验, 验证一下行不行, 试一下能不能, 做个测试 app, spike, POC). Writes an evidence contract before any code: one decision question, what is measured, what each result decides and when to stop; cancels the experiment when every result leads to the same decision; builds real only the part being asked; reports one of four verdicts and carries only the conclusion back to the decision. Not for a demo to show people, for the real feature, or for checks that run every time (those belong in the project's check command)."
---

# Prototype

Team version for this repo, adapted from a member's personal skill (INT-02). **Decider** means the member who decides the item at hand as `docs/agents/team.md` says (today: the task's author); **requester** means the member working with you in this session. A decision counts only when recorded as team.md says.

Settle one uncertain decision with a small, throwaway experiment. Not guessing, not a polished demo: a question, a contract written before the code, a verdict, and a conclusion carried back. The code is thrown away.

## Inputs and outputs

- **Inputs**: the decision it serves (its ID and the options it chooses between); the facts already known; the repo's rules on where experiments and conclusions go.
- **Outputs**: an evidence contract, the experiment in a throwaway place, a conclusion doc with one of four verdicts, and the decision it serves updated to point at the conclusion. The experiment code never becomes product code.

## Precedence

The requester's current request, within what `docs/agents/team.md` lets them decide > the repo's rules (which ignored folder holds experiment code, where conclusions live) > this skill. Experiment code stays out of git either way.

## Flow

1. **One decision question.** Tie it to a decision ID and its options: "Can two running copies release the same hold twice? (A-04: keep the scheduled cleanup, or add a conditional update)". One experiment, one question; the smaller the question, the clearer the answer.
2. **Discrimination check.** Write the results and what each would decide: "if yes → X; if no → Y". If X and Y are the same, stop and tell the decider the experiment is not worth running.
3. **Evidence contract**, written before any code: [references/evidence-contract.md](references/evidence-contract.md). Show it to the decider when the experiment costs money, signs up for anything, uses real personal data or touches anything outside this machine; those need their word.
4. **Build it throwaway.** Default place: a `prototype/` folder at the repo root that git ignores (add it to `.gitignore` if missing). Experiment code is never committed, even where the repo did so before; the repo's rules may choose another ignored folder, nothing more. Product code never imports it. Keys stay in ignored local files.
5. **Run to the stop condition.** Real only where the question is; fake data where it does not change the answer; no screens unless the question is about a screen.
6. **Verdict**, exactly one: **supports**, **refutes**, **inconclusive** (it ran, the result does not decide), **not tested** (it did not run properly). A broken tool, environment or script is "not tested", never evidence either way. A result that looks good is not evidence unless the contract said what counts.
7. **Carry back the conclusion.** Write it where the repo keeps experiment conclusions (default `docs/architecture/prototype/YYYY-MM-DD-<question>.md`): question, contract, verdict, the numbers, what was real, fake or skipped, and what was not checked. Update the decision it serves with the verdict and a link. Leave the code in the ignored folder or delete it; never move it into the product.

## Rules

- No contract, no code.
- Never let the experiment grow into the feature: once the question is answered, stop.
- No push, deploy, sign-up or paid call without the decider's word; real personal data only with the decider's word and kept out of git.

## Done when

The contract was written before the code; the verdict is one of the four; the conclusion doc exists with what was and was not checked; the decision it serves points at it; no experiment code is in the product.
