---
type: experiment
status: refutes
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

Run once on 2026-12-22. **Verdict: refutes.** Plain rules alone do not reach 90% on every column. They come close enough to do the first sort, with the student correcting it.

18 postings from the roles S1 counted plus its two borderline ones (9 companies): 6 to write the rules from, 12 that count (394 scored lines).

| Measure, on the 12 postings that count | Found | Shown right | 90% reached |
|---|---|---|---|
| Must-have skills (`must`) | 60 of 61 (98%) | 60 of 72 (83%) | no |
| Results to deliver (`deliver`) | 71 of 71 (100%) | 71 of 75 (95%) | yes |
| Nice-to-have (`nice`) | 19 of 24 (79%) | 19 of 23 (83%) | no |
| Length | 11 of 12 postings (92%) | | yes |
| Allowance | 12 of 12, all "not stated" | | not really tested |

All lines together: 374 of 394 right (95%); the baseline gets 60%. That is 20 wrong lines, fewer than 2 per posting on average. The four postings from companies the rules had never seen did about as well (94%).

### Where it went wrong

- Benefits written like requirements or duties ("Hands-on experience in deployment"): 6 lines.
- A heading the rules did not know ("Nice to Haves"): 3 lines; optional items worded unusually ("highly valued"): 2 lines.
- Sub-headings taken for skills: 5 lines.
- Length requirements placed under skills, a closing sentence, and one line that is required but also mentions an advantage: 4 lines.
- Length missed once: "preferably 6 months".

### What this means for F3

- Recommended: the rules sort first, the student moves a wrong line with one tap. The table shows the posting's own lines, so nothing is invented and mistakes are easy to see. No AI service, no cost per use, and the text stays on our server.
- An AI model stays an option if students find the correcting tiresome. It was not tested; that needs the requester's word.
- None of the 18 postings states an allowance amount, so "not stated" plus a question to ask is the usual case for F2 and F4.

### Not covered

- **Repeated requirements across 3 postings** were in the contract but the rules were frozen without a way to count them, so this is not measured. By hand, in the three data postings that count, SQL and Python appear in all three.
- The answers were written by the same agent that wrote the rules, after the rules were frozen. No member has checked them.
- 16 lines were left out of the score as ambiguous: role summaries and "who may apply".
- These postings come from recruiting systems with clear headings and bullets, all in English. Text pasted from LinkedIn, or postings in Malay or Chinese, may be messier; not tested.
- Eight of the 12 counted postings come from companies that also appear in the practice set, some with near-identical text.

### Departures from the contract

- Only the repeated-requirements measure above was missed. The rules ran once on the counted postings and were not changed afterwards.
