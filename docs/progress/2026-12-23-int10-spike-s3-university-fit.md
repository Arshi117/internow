---
type: progress
status: in progress
date: 2026-12-23
task: INT-10
scope: Spike S3, whether 5 universities' internship rules fit one structure and a posting can be judged against them
topics: [spike, university-fit, postings]
---

# INT-10 · Spike S3: university internship rules against real postings

## What was done

- Wrote the evidence contract, collected the internship rules of UM, UTM, UPM, APU and MMU from their own documents, and judged 20 postings against them.
- Conclusion: [S3: university internship rules against real postings](../architecture/prototype/2026-12-23-university-fit.md). Verdict **refutes**: 4 of 5 universities publish a length, and 68 of 80 verdicts were right. Recommended: the student confirms the two lengths and the site compares them.
- `.gitignore`: `prototype/` became `/prototype/`, the same change as in INT-08 and INT-09.

## Decisions

- Arshi117, 2026-12-23, "可以，开始做 S3", answering whether to run S3 with UM, UTM, UPM, APU and MMU.

## Problems met

- Problem: MMU's computing faculty publishes no internship length that we could find.
  - Status: open.
  - How it was solved: marked "not found"; the length of another MMU faculty was not used in its place.
- Problem: UTM's industrial training pages no longer open, so its placement conditions could not be read.
  - Status: open.
  - How it was solved: length and credits come from the 2025/26 guidebook; placement conditions are marked as not found.

## Evidence / checks

- `python3 scripts/check.py`: all checks pass (2026-12-23).
- The rules, the hand answers and the 20 postings were frozen by checksum before the scoring run.
- Not run: a check of the answers by a member; asking any faculty.

## Still open

- Arshi117 decides how F1 works: student confirms the lengths, or rules and links only.
- MMU's length: someone who studies there could tell us, with the document it comes from.

## Next step

Phase 2, requirements, once the research draft is read; S5 when real confirmation emails exist.
