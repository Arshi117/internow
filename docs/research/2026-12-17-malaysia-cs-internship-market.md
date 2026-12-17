State: draft

# Malaysia CS internship market — desk research v1

Task: INT-06. Date: 2026-12-17. Method: desk research from public web sources only (no student interviews yet). Every finding cites its source; a claim with no source is marked **Hypothesis**.

## Question

Is there a problem worth solving for **Malaysian local students applying for computer-science-related internships**, and what already serves them?

Product idea as the requester (Arshi117) stated it: one website that helps these students find internships, prepare their resume and interviews, read company reviews and intern experiences, collect internship interview questions found online, and track their applications.

## Key findings

### 1. Internship is often a graduation requirement, not an option

- UTM's Bachelor of Computer Science requires at least 20 weeks of industrial training, taken in the semester before the final one ([UTM Computing](https://comp.utm.my/industrialtraining/?p=43)).
- Universiti Malaya calls industrial training a compulsory subject; duration depends on the programme ([UM CITRA FAQ](https://citra.um.edu.my/faq-students)).
- Durations and rules differ by university and faculty (12 weeks at Monash Malaysia engineering, 4–6 months at a UMK faculty) ([Monash](https://www.monash.edu.my/engineering/industry-and-partnerships/industrial-training), [UMK guidelines](https://fsb.umk.edu.my/download/download/LATIHAN%20INDUSTRI%20GUIDELINES%202nd%20Edition_new.pdf)).
- A student who fails to get a placement may stay longer at university or not graduate; during Covid some students gave up after repeated rejections ([The Sun via PressReader, 2021](https://www.pressreader.com/malaysia/the-sun-malaysia/20210721/281487869368691), [Malaysiakini, 2020](https://www.malaysiakini.com/news/533094)).

**So what:** demand is forced and recurring every semester; deadlines and requirements are set per university, which a generic job board does not model.

### 2. Pay: no general legal minimum, but a new policy sets one for many employers

- No general mandatory internship allowance in Malaysian law; universities say allowance is the employer's choice ([UM referral letter](https://careerportal.fsktm.um.edu.my/downloads/sticky_27_Referral_Letter.pdf), [UMK guidelines](https://fsb.umk.edu.my/download/download/LATIHAN%20INDUSTRI%20GUIDELINES%202nd%20Edition_new.pdf)).
- Government agencies: RM5/hour, 8 hours a day, at most 90 working days, subject to allocation ([MyGov portal](https://www.malaysia.gov.my/en/categories/school--education/industrial-training)).
- **1:3 Internship Policy**: employers holding Employment Pass approvals must take Malaysian interns; placements at least 10 weeks, at least RM500/month (diploma) or RM600/month (other full-time students). Mandatory from 1 June 2026 after pilot extensions ([EY, Feb 2026](https://globaltaxnews.ey.com/news/2026-0362-malaysia-extends-the-internship-policy-pilot-phase-until-31-march-2026), [EY, Apr 2026](https://taxnews.ey.com/news/2026-0828-malaysia-further-extends-the-internship-policy-pilot-phase-until-31-may-2026), [Fragomen](https://www.fragomen.com/insights/malaysia-new-internship-policy-to-require-employers-with-employment-pass-employees-to-hire-interns.html)). Many tech employers hire expatriates, so this likely adds tech internship slots (**Hypothesis**).
- Advertised software / AI intern allowances on JobStreet range roughly RM600–RM1,800 a month ([JobStreet listings](https://my.jobstreet.com/full-stack-developer-intern-jobs-in-information-communication-technology/engineering-software/full-time)); Indeed's software engineer intern average is about RM1,410 a month ([Indeed](https://malaysia.indeed.com/salaries/software-engineer-Salaries)). Small samples, not a survey.
- A blog claims Budget 2027 raises the minimum to RM2,000 from June 2027; no official source found — unverified ([DataOn](https://dataon.com/en-my/blog/intern-allowance-malaysia/)).

**So what:** allowance is a big unknown for students and varies a lot; clear allowance data per listing is a possible differentiator.

### 3. What already exists

| Service | Who runs it | What it gives interns | Gap for CS students (assessment) |
|---|---|---|---|
| JobStreet, Indeed, LinkedIn | private, all-industry | many intern listings, some allowance ranges | not intern- or CS-specific; no university requirements, no interview prep |
| Hiredly | private, Malaysian | job portal, CV building, AI matching; employers post internships free (3 tokens/month); claims 1.2–1.3M job seekers ([Hiredly llms.txt](https://my.hiredly.com/llms.txt), [Hiredly promo](https://hub.hiredly.com/postinternship)) | closest local competitor; all fields, no CS interview prep found |
| MyNext | TalentCorp (government) | national internship platform; profile-based matching, MySIP placements, internship management, 360° review ([mynext about](https://www.mynext.my/about), [mynext article](https://www.mynext.my/articles/view/A-look-into-mynext)) | the channel for 1:3 policy interns; July 2026 report says not fully integrated and malfunctioning ([JETRO, Jul 2026](https://www.jetro.go.jp/ext_images/jetro/overseas/my_kualalumpur/platform/202607-2.pdf)) |
| MyFutureJobs | SOCSO (government) | national job portal incl. industrial training placements; satellite centres at institutions ([MyGov](https://www.malaysia.gov.my/en/digital-services/myfuturejobs-industrial-job-and-training-application), [Bernama](https://bernama.com/misc/rss/news.php?id=2551778)) | general jobs; not CS-focused |
| University career portals | each faculty | company lists, some with CGPA thresholds and allowances ([UM FSKTM list](https://intra.fsktm.um.edu.my/LatihanIndustri/senaraiSyarikat.php)) | one university only; often behind student login |
| Glassdoor, LeetCode discuss, Taro | private, global | interview experiences and questions, company reviews ([Glassdoor Grab interviews](https://www.glassdoor.sg/Interview/Grab-Interview-Questions-E958580.htm)) | Malaysian intern entries are sparse and anecdotal |
| Fairs (e.g. TalentCorp GBS Internship Fair) | government + universities | 500+ openings to 5,000+ students in one day ([Business Today, Jun 2026](https://www.businesstoday.com.my/2026/06/25/talentcorp-connects-students-with-500-internship-opportunities/)) | one-off events; no follow-up tracking |

Not checked yet: Glints, NodeFlair, Ricebowl, GradMalaysia, MauKerja — searches returned nothing usable.

### 4. Interview preparation for Malaysian CS interns

- Reported Grab Malaysia intern processes: online coding test (Codility) first, then a small take-home build (e.g. a FastAPI app), and project-based HR screening; others mention DSA and light system design ([Glassdoor](https://www.glassdoor.sg/Interview/Grab-Interview-Questions-E958580.htm), [Taro](https://www.jointaro.com/interviews/companies/grab/experiences/software-engineerinternship-kuala-lumpur-june-22-2024-accepted-offer-positive-e07f9044/)).
- Data for other Malaysian employers (Shopee, Petronas Digital, banks, local SMEs) was generic or missing ([Indeed Shopee guide](https://sg.indeed.com/career-advice/interviewing/shopee-interview)).

**So what:** Malaysia-specific, company-specific intern interview data is thin — a real content gap, but also a cold-start problem.

### 5. Student pain points

- No current Malaysian survey on internship-search difficulty was found. A UK survey of 75 students found only 17% called the search easy; complaints: unclear job descriptions, opaque recruitment, finding roles that match career goals ([ISE](https://ise.org.uk/knowledge/insights/473/the_problem_of_finding_an_internship/)). Not Malaysian — use only as a hint.
- **Hypotheses to test with students** (not evidence yet): students juggle many sites and spreadsheets; allowance and real work content are unclear before applying; they do not know their university's exact requirements and deadlines; they lack Malaysia-specific interview questions; reviews of SMEs as internship hosts barely exist.

## Risks found

- **Collecting interview questions from other sites.** Glassdoor's terms restrict copying its content for a competing service, and it discourages scraping ([Glassdoor terms](https://glassdoor.com/about/terms.htm), [ScrapeOps](https://scrapeops.io/websites/glassdoor/)). LeetCode's terms were not checked. Copying questions in bulk is a legal risk; safer sources are student submissions, original write-ups, and links to the original pages. Needs a decision in requirements; not legal advice.
- **Personal data.** Resumes and application records are personal data under Malaysia's PDPA; the 2024 amendment (key changes in force 1 April 2025) adds breach notification and direct duties for processors ([Baker McKenzie](https://insightplus.bakermckenzie.com/bm/data-technology/malaysia-personal-data-protection-amendment-act-2024-to-come-into-force), [Deloitte](https://www.deloitte.com/southeast-asia/en/services/consulting-risk/perspectives/my-pdpa-amendments.html)). Storing less data lowers this risk.
- **Cold start.** Reviews and interview experiences need many contributing students before they are useful.
- **Competing with funded platforms** (Hiredly, MyNext) on listings alone is hard; a narrow CS focus is the likely angle (**Hypothesis**).

## Gap hypothesis

No service found combines, for Malaysian CS students specifically: CS internship listings with clear allowance, Malaysia-specific intern interview questions and experiences, intern-focused company reviews, and an application tracker aware of university industrial-training requirements. This is a hypothesis from desk research; it needs student interviews before it becomes a requirement.

## Validation plan (proposed, not run)

1. Interview 8–12 Malaysian CS students who applied for internships in the past year, across public universities, private universities and polytechnics: how they searched, which sites, what was hardest, what they would pay attention to.
2. Ask 2–3 industrial-training coordinators what students most often get wrong.
3. Check the five unchecked platforms above.

Interview notes stay out of this public repo unless anonymised (see document governance, Public or private).

## Open questions for requirements (phase 2)

1. Which of the five feature areas is v1? (listings, resume/interview prep, reviews, question bank, tracker)
2. Where do listings come from: students and employers post, links out to other sites, or hand-curated?
3. Where do interview questions come from, given the copying risk above?
4. Is a student account needed in v1 (tracker, reviews), or can v1 work without storing personal data?
5. Which students first: one university, all public universities, or every CS student in Malaysia?
