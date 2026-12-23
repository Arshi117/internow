---
type: experiment
status: refutes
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

## Result

Run once on 2026-12-23. **Verdict: refutes.** The five universities fit one structure, but not every university publishes the length, and rules alone read a posting's length wrongly too often to hand out a verdict unchecked.

| Measure | Result | Needed | Reached |
|---|---|---|---|
| Universities with a minimum length from an official source | 4 of 5 | 5 | no |
| Correct verdicts (20 postings × the 4 universities with a length) | 68 of 80 (85%) | 95% | no |
| Wrong `fits` | 4, all from one posting | 0 | no |
| Baseline, always `not stated` | 24 of 80 (30%) | | |
| CS postings that state a length at all | 9 of 22 (41%) | half | no |

### University rules, read on 2026-12-23

| | Minimum | When | To start | Placement | Source |
|---|---|---|---|---|---|
| **UM** | 24 weeks; "24 weeks is not equivalent to 6 months" | Year 3, semester 1 | all faculty and programme core courses taken, except the two academic projects | related to the field; no family company; UM itself usually not allowed; department must approve | [company guideline](https://careerportal.fsktm.um.edu.my/downloads/sticky_27_Referral_Letter.pdf) (undated), [briefing map](https://careerportal.fsktm.um.edu.my/downloads/sticky_23_Mind_Map_for_Industrial_Training_Overview.pdf) (2021), [undergraduate kit 2024/25](https://fsktm.um.edu.my/fsktm/doc/undergraduate/UGKit/UGKitS2425.pdf) |
| **UTM** | 20 weeks | Year 4, semester 1 | 92 credits and CGPA 2.0 | not found on a page that still opens | [guidebook 2025/26](https://comp.utm.my/wp-content/uploads/filebase/academic_resource/SECVH-Student%20Guidebook_Undergraduate%2025-26%20Sem1.pdf), graphics and multimedia programme |
| **UPM** | 24 weeks | not found | one or two named courses per programme, or department approval | relevant to CS or ICT; a company not on the faculty's list needs approval | [guide, 4th edition](https://fsktm.upm.edu.my/upload/dokumen/202509171021363._INDUSTRIAL_TRAINING_GUIDELINE_4TH_EDITION.pdf) (2022) |
| **APU** | 16 weeks | between level 2 and level 3 | not found | not found | [programme page](https://www.apu.edu.my/course/bsc-hons-in-computer-science) (undated) |
| **MMU** | **not found** for the computing faculty | listed under Year 2 | "certain subject requirements", not named | supervised by a faculty committee | [programme page](https://www.mmu.edu.my/programmes/bachelor-of-computer-science-hons/), [academic handbook 2025](https://creative.mmu.edu.my/wp-content/uploads/2025/11/Academic-Handbook-MMU-2025_Revision_1_T2510.pdf) |

MMU's engineering faculty publishes 12 weeks for its own students ([2024 guideline](https://fet1.mmu.edu.my/itp/other_files/2024_T3_ITP_Guidelines.pdf), seen in search results only). It is not used here, because it is another faculty.

### Where the verdicts went wrong

- Two postings from one company call the internship a "6 months contract basis"; the rules did not connect that to the internship: 8 verdicts said `not stated`.
- One posting offers "4-8 week duration with opportunity to extend"; the rules took that as open-ended: 4 wrong `fits`.
- Lengths themselves: 16 of 20 read exactly. The fourth miss ("minimum of 6 months, and up to 1 year") did not change a verdict.

### What this means for F1

**F1 was dropped after this result (Arshi117, 2026-12-23).** The points below apply only if it comes back.

- **The student confirms two numbers, the site does the sum.** Once: how many weeks their faculty requires, filled in for them where we have an official source and linked to it. Per saved job: the length the company offers, filled in from the posting when it states one. This works for MMU and for every university we never looked up.
- **Do not show a verdict from an unconfirmed length.** One wrong `fits` could cost a student a semester.
- **Show the gap in weeks, not only a verdict.** All 7 `asks for longer` results at UM and at UPM come from 6 months being 26 weeks against 24. The student needs to see "2 weeks longer", not a warning.
- **When the posting says nothing**, which is more than half of the CS postings here, F1 gives the question to ask the company.
- **Other rules** (credits, field of work, approval) go on a short checklist with the source link. They cannot be read from a posting.
- Rules need a "last checked" date: two of the sources are undated and one is from 2022.

### Not covered

- The hand answers were written by the same agent that wrote the rules, after the rules were frozen; no member has checked them. The strict reading of "opportunity to extend" was chosen before the run.
- 14 of the 20 postings state a length because they were picked that way, and most are not CS roles. The 41% comes only from CS postings: 18 from S2 and 4 from UM's portal.
- Whether a faculty lets a student stay longer than its minimum was not checked, except that UM's 2021 briefing gives 24 to 26 weeks.
- No faculty was contacted. Older intakes and other programmes may have other rules.

### Departures from the contract

- MMU has no length, so 80 verdicts could be judged instead of 100.
- The rules ran once on the counted postings and were not changed afterwards.
