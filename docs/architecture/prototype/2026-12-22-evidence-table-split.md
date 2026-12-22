---
type: experiment
status: not tested
date: 2026-12-22
task: INT-09
scope: Whether posting text can be split into the columns of the job evidence table, and whether that needs an AI service
topics: [spike, evidence-table, postings]
---

# S2: splitting a job posting into an evidence table

Serves feature F3 (job evidence table), and the length and allowance fields of F6, in the [research draft](https://github.com/Arshi117/internow/pull/5). This contract was committed before any splitting code was written.

## Contract

- **Question:** can plain rules, with no AI service, split a pasted internship posting into the evidence table well enough?
- **If yes** → build F3 with rules: free, instant, and the text never leaves our server. **If no** → F3 needs an AI model, or the student sorts the lines. An AI model is then tested as a second step, which needs the requester's word first.
- **Hypothesis:** no. Rules should read length and allowance well, but postings name their sections too differently for the columns.
- **Method:** each posting is cut into its own lines. Every line gets one label: `must` (required skill or knowledge), `deliver` (work or result the intern is responsible for), `nice` (optional or a plus), `other` (company text, benefits, duration, how to apply). The table shows the posting's own lines, so a requirement cannot be invented, only put in the wrong column.
- **Answers first:** the agent labels every line by hand and the answers are frozen by checksum before the rules run on them.
- **Separate postings:** rules are written while looking at 6 postings only, then run once on the rest. Only the rest counts.
- **Control:** a baseline that gives every line the most common label.
- **Measure, on the postings that count:**
  - share of lines with the correct label, and for each of `must`, `deliver` and `nice`: how many were found, and how many shown were right;
  - length and allowance, each correct or not per posting, "not stated" included;
  - repeated requirements across 3 postings of one direction: do the skills that repeat in the answers come out on top?
- **Success means:** at least 90% of `must`, `deliver` and `nice` lines found and at least 90% of those shown right; length and allowance correct in at least 90% of postings each.
- **Failure means:** any of these below 90%.
- **Stop when:** one run on the postings that count, or 2 hours. No tuning after that run.
- **Real:** posting text from the sources S1 found permitted, the roles S1 counted plus its two borderline ones; that is what a student would paste.
- **Fake:** nothing.
- **Skipped:** screens, accounts, storage, and the student's own proof column; they do not affect the split.

## Result

Not run yet.
