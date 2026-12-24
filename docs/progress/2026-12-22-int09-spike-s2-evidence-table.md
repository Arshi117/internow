---
type: progress
status: in progress
date: 2026-12-22
task: INT-09
scope: Spike S2, whether plain rules can split a posting into the job evidence table
topics: [spike, evidence-table, postings]
---

# INT-09 · Spike S2: job evidence table from posting text

## What was done

- Wrote the evidence contract, then split 18 postings with plain rules: 6 to write the rules from, 12 to score.
- Conclusion: [S2: splitting a job posting into an evidence table](../architecture/prototype/2026-12-22-evidence-table-split.md). Verdict **refutes**: 95% of lines right, but must-have and nice-to-have stay under 90%. Recommended: rules sort first, the student corrects.
- `.gitignore`: `prototype/` became `/prototype/`, the same change as in INT-08.

## Decisions

- Arshi117, 2026-12-22, focus that this spike serves: "我觉得我们目前的功能可以主要 focus on：1. 从各方面渠道记录投递记录 2. 帮学生做岗位证据表和大学匹配".
- Arshi117, 2026-12-23, F3 splits with rules first and the student corrects: "可以，开始做 S3", answering "证据表按“规则先分、学生修改”来定".

## Problems met

- Problem: the contract asked for repeated requirements across 3 postings, but the rules were frozen without it.
  - Status: open.
  - How it was solved: reported as not measured instead of adding it after seeing the answers.

## Evidence / checks

- `python3 scripts/check.py`: all checks pass (2026-12-22).
- Rules and answers were frozen by checksum before the scoring run.
- Not run: an AI model, text pasted from LinkedIn, postings in Malay or Chinese, a check of the answers by a member.

## Still open

- A member checks a few of the hand-written answers.

## Next step

Spike S3 runs as INT-10.
