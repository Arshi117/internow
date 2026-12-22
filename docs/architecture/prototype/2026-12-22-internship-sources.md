---
type: experiment
status: not tested
date: 2026-12-22
task: INT-08
scope: Can we get enough open Malaysian CS internships from sources that permit it
topics: [listings, data-sources, spike]
---

# S1: permitted sources of Malaysian CS internships

Serves feature F5 (CS internship list) in the INT-06 research draft ([pull request 5](https://github.com/Arshi117/internow/pull/5)). F1 to F4 depend on F5. No feature is confirmed yet.

## Evidence contract

Written before any collection code.

- **Question:** can we get at least 50 open Malaysian CS internships from at least 2 permitted sources?
- **If yes** → F5 fills its list automatically from those sources. **If no** → F5 starts as a hand-curated list, or employers post (F12).
- **Hypothesis:** yes in number, but only if a job board permits it; employers' own public job feeds alone will fall short of 50.
- **Control:** hand-checking. Every counted posting is read against the rules below, so the script's own count is not the result.
- **Permitted**, one level per source, from its terms and robots.txt read on the day:
  - **A**: the source publishes the data for others to use (a documented public feed or API that needs no account).
  - **B**: its terms do not forbid automated reading or reuse, and robots.txt allows the pages used. We would keep facts and a link only.
  - **C**: its terms forbid it, robots.txt blocks it, it refuses the request, or no terms can be found. Not collected, not counted. Never worked around.
- **A posting counts when** it is open on the day, located in Malaysia (or remote for Malaysia), is an internship or industrial training, and is a software, data, AI, network, security or IT role. The same company and title counts once, across sources.
- **Measure:** counted postings per source, after hand-checking.
- **Success means:** 50 or more counted postings, from 2 or more level A or B sources that each add at least 5.
- **Failure means:** anything less once every candidate source has been tried.
- **Stop when:** 12 sources are tried, or 2 hours pass. At most one request a second to a site, and at most 300 to a site.
- **Real:** the terms, the sites and the postings; they are the question.
- **Fake:** nothing.
- **Skipped:** screens, a database, scheduled refresh, sources that need an account or payment; they do not change whether the data exists.

## Result

Not run yet.
