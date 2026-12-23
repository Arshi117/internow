---
type: progress
status: in progress
date: 2026-12-23
task: INT-11
scope: Spike S4, whether free AI chat products judge interview answers well enough; prepared, then cancelled
topics: [spike, interview-practice, ai-feedback]
---

# INT-11 · Spike S4: interview practice with the student's own AI

## What was done

- Wrote the contract and all test material: [S4: interview practice with the student's own AI](../architecture/prototype/2026-12-23-interview-practice-own-ai.md). Six requirements from the postings used in S2, 18 invented answers, our prompt, a plain prompt as control, and two hidden instructions; 96 chats in total.
- Built an offline test page for the members who run it: answer key, copy buttons, blind scoring, result against the pass marks. It is experiment code and stays out of git; the task author has the file.
- `.gitignore`: `prototype/` became `/prototype/`, the same change as in INT-08 to INT-10.
- Cancelled before the run; verdict **not tested**. No AI product has seen the material. F7 becomes a question and a self-check list.

## Decisions

- Arshi117, 2026-12-23, prepare S4: "可以，开始准备 S4", after the proposal that interview practice by copied prompt joins the product only once S4 passes, and that the first version holds the application record, the evidence table and a proof library.
- Arshi117, 2026-12-23, no test and no AI feedback: "不测，只做自查清单", after "有没有别的测试方法呀？我不想自己写，我队友也不想".

## Problems met

- Problem: the page could not freeze the answer key in the preview, because the browser's own checksum function is missing outside secure pages.
  - Status: solved.
  - How it was solved: the page computes SHA-256 itself; two test strings gave the same result as Python.

## Evidence / checks

- `python3 scripts/check.py`: all checks pass (2026-12-23).
- Test page, tried in a browser with made-up replies and scores: 96 chats listed (44, 26, 26), answers hidden until the key points are written, the key freezes, scoring shows no product name, and pass, fail, unfinished and control results come out as the contract says. An exported file imports back unchanged.
- Not checked: whether a member agrees with what the answers were written to be.

## Still open

None in this task. The wording of the questions and the self-check list is decided in phase 2.

## Next step

Phase 2 (team-clarify-intent) takes F7 as a self-check list, as recorded in the [research draft](https://github.com/Arshi117/internow/pull/5).
