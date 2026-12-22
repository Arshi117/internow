---
type: experiment
status: refutes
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

Run on 2026-12-22. **Verdict: refutes.** Permitted automatic sources gave **16** counted postings; 50 were needed. Two sources did reach 5 each. Only 7 of the 16 are for Malaysia alone; the other 9 accept several countries.

| Source collected | Level | Requests | Intern postings found for Malaysia, all fields | Counted (CS) |
|---|---|---|---|---|
| Greenhouse public job board feed | B | 247 company names tried, 38 had a board | 13 | 6 |
| Workable public job search | B, weak | 9 | 85 | 5 |
| Himalayas remote jobs API | A | 49 | 17, worldwide roles included | 3 |
| Lever public postings feed | B | 247 names tried, 14 had a board | 28 | 2 |
| Ashby public postings feed | B | 247 names tried, 19 had a board | 0 | 0 |

Counting two borderline roles (an AI product intern and an HR data intern) would make 18, so the verdict does not depend on them.

### Sources not collected (level C)

| Source | Why |
|---|---|
| Hiredly | terms forbid aggregating or copying its content |
| MauKerja, Ricebowl | terms forbid scraping without written consent |
| Kabel | terms forbid robots and scrapers |
| JobStreet | refused the request; search results quote its terms as forbidding scraping |
| Indeed | terms allow personal job seeking only |
| SuperJobs | robots.txt allows reading, but terms forbid reproduction or redistribution |
| MyFutureJobs | terms forbid copying or commercial use |
| MyNext | listings are behind a login |
| Glints | the terms page refused the request |
| UM FCSIT career portal | open to robots, but no terms found |
| SmartRecruiters feed | its robots.txt blocks everyone except LinkedIn |
| Employers' Workday sites | employers' terms mostly could not be read; Workday also limited our requests |

Aggregator feeds that need an account were skipped by the contract. One was read: Careerjet's free feed is for showing its listings and sending visitors to it, and its terms forbid building an independent job database. That would clash with F1 to F4, which store and compare postings.

### Counted postings

| Source | Company | Role |
|---|---|---|
| Greenhouse | Bybit | [Database reliability engineer](https://job-boards.eu.greenhouse.io/bybit/jobs/5084234101), [infrastructure operations](https://job-boards.eu.greenhouse.io/bybit/jobs/5084233101), [Java backend](https://job-boards.eu.greenhouse.io/bybit/jobs/5083488101), [test development, fiat](https://job-boards.eu.greenhouse.io/bybit/jobs/5072032101), [test development, trading](https://job-boards.eu.greenhouse.io/bybit/jobs/5078871101) |
| Greenhouse | Binance | [Research data analyst](https://job-boards.eu.greenhouse.io/binance/jobs/5002563101) |
| Workable | Funding Societies | Data intern |
| Workable | EPOS | Data intern; IT operational support intern |
| Workable | Critical Manufacturing | Software engineer intern |
| Workable | Fuku | IT and digital internship |
| Himalayas | Binance | AI agent engineer; data scientist, analytics |
| Himalayas | Oakode | Robotics and software engineering, remote worldwide |
| Lever | Ninja Van | [Internship (IT)](https://jobs.lever.co/ninjavan/134f70fa-94ec-4028-80ad-6e240e3c9802) |
| Lever | Larian Studios | [Engine programming](https://jobs.lever.co/larian/0be702b9-092e-4e3d-b876-c35c32157d6b) |

### What this means for F5

- As the contract says, F5 **does not start as an automatic list**. It starts hand-curated, or employers post (F12).
- Recommended: a small list kept by hand. Someone reads the employer's own page, enters the facts (role, length, allowance, dates) and links to that page, never copying a job board. The feeds above can add about 15 roles as a supplement.
- Asking for permission is the way to scale. First to ask: the UM FCSIT portal and other faculties, then SuperJobs.
- S2 (reading postings automatically) loses most of its value if the list is entered by hand. S3 (university rules) is not affected.

### Limits

- Greenhouse, Lever and Ashby have no country search, so only 247 company names picked by hand were tried. More names would find more postings. Workable was searched across all its companies and still gave 5.
- "Permitted" is our reading of public pages on one day, not legal advice. Greenhouse, Lever and Ashby document their feeds for an employer's own career site and do not mention third parties; no separate ban was found. Workable's search address is not documented. Ask before a public launch.
- One day only: how often postings change was not measured.

### Departures from the contract

- 19 sources were looked at, more than the limit of 12; the limit was kept only for the 5 collected.
- About 100 employer Workday sites were contacted within two minutes, and Workday answered most with "too many requests". That broke the spirit of the one-request-a-second limit. It was stopped and nothing from it is counted.
- Himalayas' robots.txt discourages page-number addresses in general, while its API guide tells users to page that way; the guide was followed.
