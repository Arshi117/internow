State: draft

# Malaysia CS internship market: needs first (desk research v2)

Task: INT-06. First written 2026-12-17, reworked 2026-12-22. Method: desk research from public web sources only; no student or employer has been interviewed yet. Every finding cites its source; a claim with no source is marked **Hypothesis**.

## Question and order of work

What does the Malaysian market need around internships for **local students applying for computer-science-related roles**? "Need" has two sides: what employers want from interns, and what students need to find and get through a placement.

The order set by the requester (2026-12-22): find the needs, then decide the website's features, then check with a small spike whether they can be built. So this document lists needs and candidate features; it chooses no feature.

## Answer in short

1. **Demand is large and forced.** 250,000 to 280,000 students a year must complete an internship or work-based learning; since 1 June 2026 employers of expatriates must offer places too.
2. **Best-supported needs:** knowing the allowance before applying, matching the placement length to what employers want, and proving practical skill rather than grades.
3. **Weakly supported:** needing interview questions, company reviews or an application tracker. These are part of the original idea, but we found no Malaysian evidence that students rank them high.
4. **Biggest hole:** no source found asks Malaysian CS students what is hardest. Interviews (below) should come before choosing features.

## Side A: what employers want

### How many places

- TalentCorp says 250,000 to 280,000 students need a placement each year ([TalentCorp](https://www.talentcorp.com.my/1to3policy/)). This covers all fields; no CS-only figure was found.
- **1:3 Internship Policy**, full implementation from 1 June 2026: 3, 2 or 1 intern places per expatriate, by Employment Pass category; at least 10 weeks, paid at least RM500 a month depending on study level. Companies can ask for a cap of 2% of their workforce, and for exemptions, including some digital-sector companies with tax exemptions ([TalentCorp](https://www.talentcorp.com.my/1to3policy/)).
- TalentCorp estimates over 100,000 places a year if the ratios are applied; companies have 12 months from notification to hire, and missing the quota counts against later Employment Pass approvals ([TalentCorp FAQ, Apr 2026](https://www.talentcorp.com.my/images/uploads/editor/files/FAQ_1.3%20Internship%20Policy_updateApril2026.pdf)). That is an official estimate, not places counted.
- SMEs can claim RM2,000 per intern under the LiKES grant for internships of at least 4 months from 1 March 2026 ([SuperJobs, citing TalentCorp](https://superjobs.my/resources/internship-allowance-malaysia)).

**So what:** some employers now need interns to stay compliant, so employers may be a second user group (**Hypothesis**; no source shows they struggle to find CS interns).

### What they ask for

A hand-picked sample of 11 Malaysian software intern postings from 2025 and 2026 (listed under Sample). It is small and leans towards larger companies, so read the counts as a direction, not market shares.

| Asked for or named in the posting | Postings (of 11) |
|---|---|
| JavaScript, TypeScript or Node.js | 9 |
| React (required or a plus) | 8 |
| Databases or SQL | 5 |
| Building or using APIs | 5 |
| Git or version control | 4 |
| AI work or AI tools | 4 |
| Internship length stated | 7: three want about 6 months, two say up to 6 months, one 3 to 6 months, one at least 3 months |
| Allowance amount stated | 3, all on one university's portal (RM1,000 to RM1,030) |

- In a survey with 51 Malaysian employers, 69% said finding graduates with the right skills is a major challenge and 45% cited lack of practical experience; 51% prioritise communication and collaboration ([NST, Oct 2026](https://www.nst.com.my/amp/business/corporate/2026/10/1565366/nearly-seven-10-malaysian-employers-struggle-find-ai-ready)). It is about graduates in all fields, not CS interns.

## Side B: what students need

- **A placement in time, or graduation slips.** UTM's Bachelor of Computer Science requires at least 20 weeks ([UTM](https://comp.utm.my/industrialtraining/?p=43)); Universiti Malaya makes training compulsory, with length set by programme ([UM](https://citra.um.edu.my/faq-students)). Students without a placement risked a delay during Covid ([The Sun, 2021](https://www.pressreader.com/malaysia/the-sun-malaysia/20210721/281487869368691)).
- **A placement that fits the field and the length.** In a 2026 study of 56 IIUM mechatronics students, many struggled to find a placement in their field and accepted mismatched companies. They asked to extend training from 10–12 weeks to three to six months, because many companies prefer longer placements, and for more university–company partnerships ([JERE 2026](https://ejournal.unimap.edu.my/index.php/jere/article/download/3017/1630/13313)).
- **Real work and guidance.** The same study reports limited technical exposure, unclear job scope and lack of structured guidance as recurring themes, although overall satisfaction was high.
- **Knowing the allowance.** On SuperJobs only 528 of 2,122 open internships (25%) showed an allowance in October 2026. The median was RM950 overall and RM925 for IT (30 listings; middle half RM762 to RM1,144) ([SuperJobs](https://superjobs.my/resources/internship-allowance-malaysia)). No general legal minimum exists.
- **Being paid at all.** 68.6% of graduates who interned had a paid internship in 2019, up from 56.2% in 2010 ([Taylor's University, 2024](https://university.taylors.edu.my/en/student-life/news/2024/unpaid-and-unprotected-the-plight-of-interns-in-malaysia.html)).
- **Getting an answer.** Silence after applying is a complaint named by Kabel, which sells a fix for it ([Kabel](https://kabel.my/students-graduates/find-internships/top-internship-platforms-in-singapore-malaysia-a-2026-comparison/)). No independent Malaysian figure was found.
- **Applying early enough.** A coding school says intakes cluster around June–August and January–March, and advises applying three to four months ahead ([Sigma School](https://sigmaschool.co/careers/software-engineer-internship-malaysia)). One commercial source.

The student studies found cover mechatronics or other fields, not CS.

## Needs, ranked by evidence

| # | Need | Who has it | Evidence today | Already served by |
|---|---|---|---|---|
| N1 | See allowance before applying | students | **Medium**: 25% of SuperJobs listings show it, 3 of our 11 postings | SuperJobs publishes medians |
| N2 | Match university length and dates to what the employer wants | both | **Medium**: university rules, posting lengths, IIUM study | none found |
| N3 | Prove practical skill without work experience | both | **Medium**: employer survey, posting requirements | Kabel (company projects) |
| N4 | Know whether the work is real and in the field | students | **Medium-low**: IIUM study, not CS | Glassdoor, thinly |
| N5 | Find CS internships without checking many sites | students | **Low**: many sites exist; no evidence that this hurts | JobStreet, Hiredly, MyNext, SuperJobs and others |
| N6 | Hear back, or know where an application stands | students | **Low**: one vendor's claim | Kabel (direct chat) |
| N7 | Prepare for interviews at Malaysian employers | students | **Low**: content is thin, but no evidence of demand | Glassdoor, LeetCode, Taro, thinly |
| N8 | Fill an intern quota on time | employers | **Low**: the obligation is documented, the difficulty is not | MyNext |

## What already exists

| Service | What it gives interns | Limit for CS students (assessment) |
|---|---|---|
| JobStreet, Indeed, LinkedIn | many listings, some allowances | all fields; no university requirements |
| Hiredly | Malaysian job portal, CV building, AI matching ([Hiredly](https://my.hiredly.com/llms.txt)) | all fields |
| **Kabel** (new in v2) | hires early talent through real company projects; names tech companies as customers ([Kabel](https://kabel.my/)) | closest to N3; no allowance data or university rules seen |
| **SuperJobs** (new in v2) | 2,122 open internships and published allowance medians in October 2026 ([SuperJobs](https://superjobs.my/resources/internship-allowance-malaysia)) | closest to N1; all fields |
| MyNext (TalentCorp) | the channel for 1:3 policy places ([mynext](https://www.mynext.my/about)) | reported as partly malfunctioning in July 2026 ([JETRO](https://www.jetro.go.jp/ext_images/jetro/overseas/my_kualalumpur/platform/202607-2.pdf)) |
| MyFutureJobs (SOCSO) | national portal including industrial training ([MyGov](https://www.malaysia.gov.my/en/digital-services/myfuturejobs-industrial-job-and-training-application)) | general jobs |
| University portals | company lists and postings, some with allowances ([UM FCSIT](https://careerportal.fsktm.um.edu.my/job/1387)) | one university each |
| Glassdoor, LeetCode, Taro | interview experiences and reviews ([Glassdoor, Grab](https://www.glassdoor.sg/Interview/Grab-Interview-Questions-E958580.htm)) | few Malaysian intern entries |

Glints describes internships and graduate jobs in Malaysia on its own page ([Glints](https://employers.glints.my/recruitment)), and Ricebowl lists internships ([Ricebowl](https://www.ricebowl.my/about)); both come from search results only and were not checked for CS listings. NodeFlair and GradMalaysia are still unchecked.

**Change from v1:** v1 guessed that combining listings, interview questions, reviews and a tracker was the gap. That was the original feature list, not a proven need, so it is withdrawn as a conclusion.

## Validation: talk to students before choosing features

1. **Students:** 8 to 12 Malaysian CS students who looked for an internship in the past year, from public universities, private universities and polytechnics. Ask about what happened, not whether they like our idea:
   - Tell me about your last search, from the first step to the offer. Which sites did you use?
   - What took the most time? Where did you nearly give up?
   - What did you not know before applying that you wish you had known?
   - How did your university's dates and rules affect which companies you could take?
   - How did you prepare for interviews, and what did you keep track of, and where?
   - At the end: rank N1 to N7 by how much each one cost you.
2. **Employers:** 3 to 5 people who hire software interns: how they find them, why they reject them, whether quota or length is a problem (N2, N3, N8).
3. **University coordinators:** 2 or 3: what students most often get wrong.

**What decides:** a need goes to feature selection if at least half of the students describe it unprompted from their own search. If none passes, we rethink the problem instead of building. The threshold is a proposal for the team to confirm.

Interview notes stay out of this public repo unless anonymised (document governance, Public or private).

## Candidate features (not decided)

What each need could turn into; only needs that pass validation move on.

| Need | Candidate feature |
|---|---|
| N1 | Allowance shown or marked "not stated" on every listing; medians by role and city |
| N2 | Filter by university requirement: minimum weeks, start date, latest date to apply |
| N3 | Skills checklist per role from real postings; a project page to show employers |
| N4 | Short structured reviews from past interns: real tasks, supervisor, allowance |
| N5 | CS-only listings that link to the original posting |
| N6 | Personal application tracker with reminders |
| N7 | Interview experiences written by students |
| N8 | Employer posting page for quota places |

## Feasibility spikes (after features are chosen)

One spike per risky question, run with the team-prototype skill in a task of its own. Skip any whose feature is dropped.

| Spike question | Serves | If yes | If no |
|---|---|---|---|
| Can we get at least 50 current Malaysian CS internships from sources whose terms allow it? | N1, N5 | listings are automatic or links | hand-curated or employer-posted |
| Can length, start date and allowance be read reliably from posting text (for example 9 of 10 correct on 50 postings)? | N1, N2, N3 | extract automatically | a form or manual entry |
| Can the rules of 5 universities be put in one simple structure? | N2 | build the filter | show links to each university's page |

- Early signal for the first spike: JobStreet and NodeFlair refused simple automated page requests (HTTP 403) on 2026-12-22, while SuperJobs and the UM FCSIT portal answered. This says nothing about permission; terms must be read first.
- Whether students would write reviews or interview experiences (N4, N7) is a question about people, so ask it in interviews instead of a spike.
- A tracker, a checklist or a form is ordinary web work and needs no spike.

## Risks

- **Copying from other sites.** Glassdoor's terms restrict copying its content ([terms](https://glassdoor.com/about/terms.htm)); terms of job boards and LeetCode were not checked. Safer: student submissions, original text, links. Not legal advice.
- **Personal data.** Resumes and application records fall under the PDPA, whose 2024 amendment adds breach notification and processor duties ([Baker McKenzie](https://insightplus.bakermckenzie.com/bm/data-technology/malaysia-personal-data-protection-amendment-act-2024-to-come-into-force)). Storing less lowers the risk.
- **Cold start.** N4 and N7 need many contributors before they are useful.
- **Funded competitors.** Competing on listings alone (N5) is hard.

## Open questions

1. Which side first: students only, or employers too (N8)?
2. Who runs the interviews, and with students from which universities?
3. Is the "at least half unprompted" threshold right?

## Sample

The 11 postings, read on 2026-12-22; several are closed: [Access Group](https://careers.ta.com/companies/the-access-group/jobs/64401489-software-intern), [Avanade](https://www.shecodes.io/jobs/software-engineer-intern-avanade-060110), [Grab](https://jobs.spacecapital.com/companies/grab-com/jobs/76603057-intern-software-engineer-fullstack), [Maxis front end](https://www.shecodes.io/jobs/fe-developer-intern-maxis-5df3c8), [Maxis back end](https://www.shecodes.io/jobs/be-developer-intern-maxis-49eaf4), [Experian](https://jobs.experian.com/job/software-engineering-intern-in-cyberjaya-malaysia-jid-6462), [BJAK](https://builtin.com/job/internship-software-engineer/7646728), [Astro](https://builtin.com/job/intern-software-engineering/7532103), and UM FCSIT portal [1224](https://careerportal.fsktm.um.edu.my/job/1224), [1387](https://careerportal.fsktm.um.edu.my/job/1387), [1389](https://careerportal.fsktm.um.edu.my/job/1389).
