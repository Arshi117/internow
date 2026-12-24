---
type: progress
status: in progress
date: 2026-12-22
task: INT-08
scope: Spike S1, whether permitted sources give enough open Malaysian CS internships
topics: [spike, listings, data-sources]
---

# INT-08 · Spike S1: permitted sources of CS internships

## What was done

- Wrote the evidence contract, then read the terms or robots.txt of 19 sources and collected from the 5 that permit it.
- Conclusion: [S1: permitted sources of Malaysian CS internships](../architecture/prototype/2026-12-22-internship-sources.md). Verdict **refutes**: 16 counted postings, 50 needed.
- `.gitignore`: `prototype/` became `/prototype/`.

## Decisions

- Arshi117, 2026-12-22, start of the spike: "开始做 S1".

## Problems met

- Problem: the ignore rule `prototype/` also hid `docs/architecture/prototype/`, so an experiment conclusion could not be committed.
  - Status: solved.
  - How it was solved: the rule is anchored to the repo root; experiment code there is still ignored.
- Problem: Workday answered "too many requests" after about 100 employer sites were contacted within two minutes.
  - Status: solved.
  - How it was solved: stopped; nothing from Workday is counted. Later collection must limit requests per platform, not per address.

## Evidence / checks

- `python3 scripts/check.py`: all checks pass (2026-12-22).
- Every counted posting was read by the agent against the contract's rules; no member has rechecked them.
- Not run: aggregator feeds that need an account, repeated collection on other days.

## Still open

- Arshi117 decides how F5 starts: hand-curated list, employers posting, or asking sites for permission.

## Next step

Spike S3 (do the rules of 5 universities fit one structure), which does not depend on S1.
