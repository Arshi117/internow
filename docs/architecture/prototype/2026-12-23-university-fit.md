---
type: experiment
status: draft
date: 2026-12-23
task: INT-10
scope: Whether the internship rules of 5 universities fit one structure, and whether a posting can be judged against them
topics: [spike, university-fit, postings]
---

# S3: university internship rules against real postings

Serves feature F1 (university fit) in the [research draft](https://github.com/Arshi117/internow/pull/5). This contract was committed before the rules were put in one structure and before any judging code was written.

## Contract

- **Question:** do the computer science internship rules of 5 universities fit one simple structure, and can a posting be judged against them?
- **If yes** → build F1 with a verdict on each saved job. **If no** → show each university's rules and link next to the job, without a verdict.
- **Hypothesis:** the length rule fits one structure and can be judged; the other rules are for the student and the faculty to check, not readable from a posting.
- **Universities:** UM, UTM, UPM, APU, MMU, for the Bachelor of Computer Science or its nearest equivalent.
- **Structure:** minimum length in weeks; when in the programme; conditions to start (credits, grades, courses); conditions on the placement (field, company, place); steps and deadlines; source link with its date. Each field is filled from the university's own page or document, or marked "not found".
- **Verdicts for one posting and one university:**
  - `fits`: the posting's length can cover the university's minimum;
  - `too short`: the longest the posting offers is under the minimum;
  - `asks for longer`: the shortest the posting accepts is over the minimum, so the student must check whether the university allows it;
  - `not stated`: the posting gives no length.
  - One month counts as 52/12 weeks. A stated minimum with no maximum has no upper limit.
- **Postings that count:** 20 real internship postings in Malaysia, at least 10 of which state a length. Roles outside computer science may be used to reach 10, because length is worded the same way. The rules for reading length are written from other postings.
- **Answers first:** the length in each posting is written down by hand and frozen by checksum before the code runs on it.
- **Control:** a baseline that answers `not stated` every time.
- **Measure:** fields filled per university from an official source; correct verdicts out of 100 (20 postings × 5 universities); wrong `fits` verdicts, counted apart because they could cost a student a semester; and, on the CS postings only, the share that states a length at all.
- **Success means:** all 5 universities have a minimum length from an official source, at least 95 of 100 verdicts are correct, and no `fits` is wrong.
- **Failure means:** any of these is missed.
- **Also decides:** if fewer than half of the CS postings state a length, F1 must ask the student for the length the company gave, and cannot rely on the posting alone.
- **Stop when:** one run on the postings that count, or 2 hours. No tuning after that run.
- **Real:** university rules and posting text; that is the question.
- **Fake:** nothing.
- **Skipped:** screens, accounts, the start-date countdown; they do not affect the verdict.
