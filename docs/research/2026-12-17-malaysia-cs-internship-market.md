State: approved (Arshi117, 2026-12-24)

# Malaysia CS internship market: needs first (desk research v4)

Task: INT-06. First written 2026-12-17, reworked 2026-12-22, S3 result added 2026-12-23, S5 result and the first version's ways in added 2026-12-24. Method: desk research from public web sources only; no student or employer has been interviewed yet. Every finding cites its source; a claim with no source is marked **Hypothesis**.

## Question and order of work

What does the Malaysian market need around internships for **local students applying for computer-science-related roles**? "Need" has two sides: what employers want from interns, and what students need to find and get through a placement.

The order set by the requester (2026-12-22): find the needs, then decide the website's features, then check with a small spike whether they can be built. Interviews are not possible now (requester, 2026-12-22), so features are listed from desk evidence and tested for feasibility by spikes. This document proposes; it decides no feature.

## Answer in short

1. **Demand is large and forced.** 250,000 to 280,000 students a year must complete an internship or work-based learning; since 1 June 2026 employers of expatriates must offer places too.
2. **Best-supported needs:** knowing the allowance before applying, matching the placement length to what employers want, and proving practical skill rather than grades.
3. **Weakly supported:** needing interview questions, company reviews or an application tracker. These are part of the original idea, but we found no Malaysian evidence that students rank them high.
4. **Focus (Arshi117, 2026-12-22, narrowed 2026-12-23):** record a student's applications from every channel, then help with a job evidence table. University fit was part of it and is dropped. Students keep finding jobs on LinkedIn and similar sites; we do not list jobs. The record is the way in; the evidence table is what should set us apart.
5. **Known limit:** no source found asks Malaysian CS students what is hardest, and we have not asked them, so the feature order is a judgement, not a proven demand.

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

- **A placement in time, or graduation slips.** UTM's Bachelor of Computer Science requires at least 20 weeks ([UTM](https://comp.utm.my/industrialtraining/?p=43)); UPM's computer science faculty requires 24 weeks ([UPM guideline](https://fsktm.upm.edu.my/upload/dokumen/202509171021363._INDUSTRIAL_TRAINING_GUIDELINE_4TH_EDITION.pdf)) and APU at least 16 ([APU](https://www.apu.edu.my/course/bsc-hons-in-computer-science)); Universiti Malaya's computing faculty requires 24 weeks ([UM](https://careerportal.fsktm.um.edu.my/downloads/sticky_27_Referral_Letter.pdf)). Students without a placement risked a delay during Covid ([The Sun, 2021](https://www.pressreader.com/malaysia/the-sun-malaysia/20210721/281487869368691)).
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
| N2 | Match university length and dates to what the employer wants | both | **Medium**: CS rules of 16, 20 and 24 weeks at four universities, posting lengths, IIUM study | none found in two searches |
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
| **SuperJobs** (new in v2) | 2,122 open internships and published allowance medians in October 2026 ([SuperJobs](https://superjobs.my/resources/internship-allowance-malaysia)) | closest to N1; also offers a CV check and a pay check ([home page](https://superjobs.my/)); all fields |
| MyNext (TalentCorp) | the channel for 1:3 policy places ([mynext](https://www.mynext.my/about)) | reported as partly malfunctioning in July 2026 ([JETRO](https://www.jetro.go.jp/ext_images/jetro/overseas/my_kualalumpur/platform/202607-2.pdf)) |
| MyFutureJobs (SOCSO) | national portal including industrial training ([MyGov](https://www.malaysia.gov.my/en/digital-services/myfuturejobs-industrial-job-and-training-application)) | general jobs |
| University portals | company lists and postings, some with allowances ([UM FCSIT](https://careerportal.fsktm.um.edu.my/job/1387)) | one university each |
| Glassdoor, LeetCode, Taro | interview experiences and reviews ([Glassdoor, Grab](https://www.glassdoor.sg/Interview/Grab-Interview-Questions-E958580.htm)) | few Malaysian intern entries |
| **LinkedIn job tracker** (new in v4) | lists applications made on LinkedIn, with the resume used ([LinkedIn](https://www.linkedin.com/help/linkedin/answer/a512329)) | knows only applications made on LinkedIn |
| **Simplify** (new in v4) | free tracker that saves applications by itself and shows which resumes perform ([Simplify](https://simplify.jobs/job-application-tracker)) | closest to N6; no university rules seen |
| **Teal, Huntr** (new in v4) | trackers that compare a resume with one posting's keywords ([Teal](https://www.tealhq.com/tool/resume-job-description-match), [Huntr](https://help.huntr.co/en/articles/11030569-keyword-extraction-matching); search results only) | keywords, not proof of work; no university rules seen |
| **SheCodes job board** (new in v3) | global board that lists Malaysian software internships, with skill match, AI interview practice and an applied mark ([example](https://www.shecodes.io/jobs/software-engineer-intern-avanade-060110)) | not built for Malaysia; no university rules or allowance data seen |

Glints describes internships and graduate jobs in Malaysia on its own page ([Glints](https://employers.glints.my/recruitment)), and Ricebowl lists internships ([Ricebowl](https://www.ricebowl.my/about)); both come from search results only and were not checked for CS listings. NodeFlair and GradMalaysia are still unchecked.

**Change from v1:** v1 guessed that combining listings, interview questions, reviews and a tracker was the gap. That was the original feature list, not a proven need, so it is withdrawn as a conclusion.

## Features

The two focuses below were chosen by Arshi117 on 2026-12-22. The details inside them are proposals; requirements are confirmed in phase 2.

**One-line pitch:** apply wherever you like; we keep the record, show what you still need to prove for the jobs you want most, and check that they count for your degree.

IDs are kept from v3, so older notes still point to the right feature.

### Focus 1: record applications from every channel

| # | Feature | What the student gets | Need | Difference | Can we build it |
|---|---|---|---|---|---|
| F6 | **Application record** | one list of every application: company, role, date, platform, status, resume version | N6 | weak alone: Simplify, Teal and Huntr track applications | yes by hand and from LinkedIn's file (S5) |
| F4 | **Posting check**, now part of F6 | when a full posting is saved: allowance and tasks it does not state, with questions to ask the company | N4 | small addition | spike S2 |
| F2 | **Allowance**, now one field of F6 | the amount the posting states, or "not stated", to compare offers | N1 | none: the posting already shows it | spike S2 |

How an application gets in. The first version has entry by hand and the LinkedIn file (Arshi117, 2026-12-24):

| Way in | Covers | Student does | When |
|---|---|---|---|
| Forwarded confirmation emails | platforms and company sites that send one | sets one forwarding rule | later: needs AI to read them, to be tested once a provider is chosen (S5) |
| LinkedIn's own data export | older applications made on LinkedIn: date, company, title, link ([LinkedIn](https://www.linkedin.com/help/linkedin/answer/50191)) | downloads and uploads one file; later status changes stay by hand | first version |
| Save button or phone share | company sites that send no email | one tap | not decided |
| By hand | everything else | types company and role | first version |

Ruled out:

- **Reading LinkedIn or BOSS Zhipin pages with an extension.** LinkedIn bans unauthorised extensions that copy data and may restrict the member's account ([LinkedIn](https://www.linkedin.com/help/linkedin/answer/a1341387)); BOSS Zhipin forbids unlicensed plug-ins that take data ([terms](https://about.zhipin.com/agreement?id=registerprotocol)). The save button therefore stays off on such sites.
- **Reading a student's Gmail directly**, for now: an app whose server can reach that data needs a security assessment every year ([Google](https://developers.google.com/identity/protocols/oauth2/production-readiness/restricted-scope-verification)).

**Hypothesis:** company sites usually send a confirmation email, while chat-based platforms such as BOSS Zhipin do not. The resume version is probably missing from emails, so the student confirms it.

### Focus 2: job evidence table

| # | Feature | What the student gets | Need | Difference | Can we build it |
|---|---|---|---|---|---|
| F3 | **Job evidence table** | choose 3 real jobs; each is split into must-have skills, results to deliver, and my proof; nice-to-haves stay apart; repeated requirements stand out; one biggest gap becomes a plan for the next one to two months | N3 | **medium**: Teal and Huntr match keywords for one posting; no tool seen in two searches compares several postings by proof of work. A US career centre teaches a similar exercise by hand ([VCU](https://careers.vcu.edu/applying-and-interviewing/preparing-to-apply/gap-analysis/)) | spike S2 |

| F11 | **Proof library**, part of F3 | a project is written up once (what I did, link) and reused in every table | N3 | small: Teal keeps a career profile that it reuses for resumes ([Teal](https://www.tealhq.com/teal-4)) | no spike |
| F7 | **Interview practice with AI** | topics such as SQL or Linux, taken from the student's postings and projects; per topic, questions to answer or to read with the answer; AI says what is right, wrong and missing, with links to documentation | N7 | small to medium: Teal also makes interview questions from a posting ([Teal](https://www.tealhq.com/teal-4)); ours starts from the gap in F3 | S4, run by script |

**How F7 works** (idea and payment by Arshi117, 2026-12-23; the points marked *proposed* are not decided):

- AI is built into the website and the team pays for it now. When there are many users, they pay for their own use.
- *Proposed:* a daily limit per student, so the cost stays bounded.
- *Proposed:* two kinds of question. Knowledge questions have a model answer, made once, checked and shared by everyone. Questions about the student's own project get only the points a good answer needs, because the AI does not know what the student did.
- *Proposed:* the AI judges against that model answer or those points, and says so when it is unsure. The page says that the AI can be wrong.
- *Proposed:* links come from a list of official documentation that we keep, because an AI can invent addresses. Algorithm practice links to LeetCode and copies no question.
- **Cost, an estimate and not measured:** about US$1 to 7 for 1,000 questions made and judged, at 3,000 tokens read and 1,000 written each, with lower-priced models at [prices listed on 2026-12-23](https://openrouter.ai/api/v1/models). No provider is chosen; that is an architecture decision.
- **Ways for users to pay later:** signing in with an [OpenRouter account](https://openrouter.ai/docs/use-cases/oauth-pkce) is open to any site today and bills the user. Using a student's ChatGPT plan needs OpenAI's approval through a [waitlist](https://developers.openai.com/siwc/request-client-id) and a [paid plan](https://help.openai.com/en/articles/20001542-using-your-chatgpt-plan-in-other-apps-and-sites). Students never paste an API key into our site: [OpenAI's rules forbid sharing keys](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety).

Only these 3 jobs need the full posting text, pasted by the student. Mass applications need only the basic record.

### Dropped

- **F1 University fit**, and the internship length as a field of the record: not needed (Arshi117, 2026-12-23). S3 also showed that fewer than half of the CS postings state a length. The cost: N2 stays unanswered, and F3 alone has to set us apart.
- **F5 CS internship list** and **F12 employer posting**: students already apply on large platforms (Arshi117, 2026-12-22), S1 found too few postings from permitted sources, and N5 has weak evidence. The cost: no listings to bring visitors from search.

### Later, not in the focus

F8 question bank as a feature of its own, F9 resume check, F10 intern reviews, F11 as a public project showcase.

## Feasibility spikes

Each spike answers one question with throwaway code and follows the team-prototype skill, in a task of its own.

| # | Question | Serves | Passes when | If it fails | State |
|---|---|---|---|---|---|
| S1 | Can we get enough current Malaysian CS internships from sources whose rules allow it? | F5 | at least 50 open postings from at least 2 permitted sources | hand-curated list or employers post | **failed**: 16 of 50 ([INT-08](https://github.com/Arshi117/internow/pull/7)); F5 dropped |
| S2 | Can posting text be split correctly into must-have skills, results to deliver and nice-to-haves, with length and allowance read or marked "not stated"? | F3, F4, F2 | at least 9 of 10 correct on about 20 postings with answers written beforehand, and no invented requirement | the student fills the table with guidance | **close, but failed** with plain rules: 95% of lines right, two of three columns under 90% ([INT-09](https://github.com/Arshi117/internow/pull/8)). Rules sort first, the student corrects (Arshi117, 2026-12-23) |
| S3 | Do the CS rules of 5 universities fit one simple structure, and can a posting be judged against them? | F1 | all 5 fit, each with an official source, and 20 postings are judged correctly | show each university's page without judging | **failed** as an automatic verdict: 4 of 5 universities publish a length, 68 of 80 verdicts right, 9 of 22 CS postings state a length ([INT-10](https://github.com/Arshi117/internow/pull/9)). F1 dropped |
| S4 | Does the AI judge entry-level answers well enough to practise with? | F7 | to be set again for AI inside the website | show the model answer without a verdict | **not tested**: prepared for free chat products run by hand, cancelled ([INT-11](https://github.com/Arshi117/internow/pull/10)). Its 18 answers can be reused in a scripted test once a provider is chosen |
| S5 | Can confirmation emails and LinkedIn's export be turned into correct records, without catching unrelated mail? | F6 | at least 9 of 10 correct on 20 real records, about half from company sites | save button and entry by hand | run with public samples: LinkedIn's file works; plain rules are not enough for emails (10 of 16 real platform emails right) ([PR 11](https://github.com/Arshi117/internow/pull/11)) |

- S5 ran on 2026-12-23 with public samples, because nobody on the team has confirmation emails yet (Arshi117, 2026-12-22). Emails need AI to read them, with the student confirming; this is not tested. No real email from a company site was available.
- S3 lengths: UM 24 weeks, UPM 24, UTM 20, APU 16; none found for MMU's computing faculty.

## Later: check demand with students

Not possible now. Until it is, treat the feature order as a guess. Cheapest first step when conditions allow: show the first version to a few CS students and watch which feature they use.

## Risks

- **Copying from other sites.** Glassdoor's terms restrict copying its content ([terms](https://glassdoor.com/about/terms.htm)); terms of job boards and LeetCode were not checked. Safer: student submissions, original text, links. Not legal advice.
- **Personal data.** Resumes and application records fall under the PDPA, whose 2024 amendment adds breach notification and processor duties ([Baker McKenzie](https://insightplus.bakermckenzie.com/bm/data-technology/malaysia-personal-data-protection-amendment-act-2024-to-come-into-force)). Storing less lowers the risk.
- **Cold start.** N4 and N7 need many contributors before they are useful.
- **Funded competitors.** Recording applications alone is already free elsewhere (Simplify), so focus 2 has to carry the difference.
- **Forwarded emails.** They hold personal data and a loose rule could catch unrelated mail; keep only the fields of the record and delete the email.

## Open questions

None now. The last one, which focus comes first, was answered on 2026-12-24: a simple record (by hand and from LinkedIn's file) with the evidence table; reading emails comes later.

## Sample

The 11 postings, read on 2026-12-22; several are closed: [Access Group](https://careers.ta.com/companies/the-access-group/jobs/64401489-software-intern), [Avanade](https://www.shecodes.io/jobs/software-engineer-intern-avanade-060110), [Grab](https://jobs.spacecapital.com/companies/grab-com/jobs/76603057-intern-software-engineer-fullstack), [Maxis front end](https://www.shecodes.io/jobs/fe-developer-intern-maxis-5df3c8), [Maxis back end](https://www.shecodes.io/jobs/be-developer-intern-maxis-49eaf4), [Experian](https://jobs.experian.com/job/software-engineering-intern-in-cyberjaya-malaysia-jid-6462), [BJAK](https://builtin.com/job/internship-software-engineer/7646728), [Astro](https://builtin.com/job/intern-software-engineering/7532103), and UM FCSIT portal [1224](https://careerportal.fsktm.um.edu.my/job/1224), [1387](https://careerportal.fsktm.um.edu.my/job/1387), [1389](https://careerportal.fsktm.um.edu.my/job/1389).
