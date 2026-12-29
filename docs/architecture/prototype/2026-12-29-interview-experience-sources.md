---
type: experiment
status: refutes
date: 2026-12-29
task: INT-16
scope: Which platforms lawfully let internow show interview experiences for CS internships in Malaysia, how, at what cost and how many
topics: [interview-experiences, data-sources, licensing, spike]
---

# S6: lawful sources of interview experiences

Serves Q-22 of the draft intent v2 ([INT-15 branch](https://github.com/Arshi117/internow/blob/claude/int-15-intent-v2/docs/intent/2026-12-29-intent-v2.md)): where company questions and experiences come from. Nothing new in that draft is confirmed yet.

This is a reading of public terms on one day, not legal advice.

## Evidence contract

Written and committed before anything was counted.

- **Question:** do sources that lawfully allow it hold enough interview experiences for CS internships in Malaysia for internow to open with them? (serves Q-22)
- **If yes** → internow opens with that material, and members and students add theirs. **If no** → internow opens with what members and students contribute; AI-made questions, marked as such, remain an option.
- **Hypothesis:** no. The experiences sit on sites whose terms forbid reuse, and open collections are mostly about other countries or copied from those sites.
- **Control:** reading by hand. Every counted experience is read against the rules below; a script's or a search's own number is not the result.
- **Levels**, one per source, from its terms and robots.txt read on the day (model: S1, INT-08):
  - **A**: the content is offered for reuse: an open licence given by those who wrote it, or a documented API whose terms allow showing the content in a product like ours.
  - **B**: the terms do not forbid automated reading or reuse, and robots.txt allows the pages used. We would keep facts and a link only.
  - **C**: the terms forbid it, robots.txt blocks it, it refuses the request, or no terms can be found. Not collected; never worked around.
  - A collection under an open licence whose content was copied from a site that forbids copying is C for that content.
  - A source that needs an account, payment or approval is judged from its public terms and prices only, and marked so; nothing is collected from it.
- **An experience counts when** all of these hold: it is one person's report of one application; the internship is in Malaysia; the role is software, web, mobile, data, AI, QA, network, security or IT; the company is named; it gives at least one question or topic asked. The same report seen twice counts once. Month and year are noted when given but not required, as R-28 shows "not stated".
- **Usable** means it counts and its source is level A or B, so that internow may at least store its facts (company, role, date, rounds, topics) with a link. A source that allows only a link gives no usable experience: R-28 and R-33 need the facts on our page.
- **Measure:** usable experiences per source and per company, after reading. For level C, what public search results show is noted apart as "seen, not usable": it tells whether asking for permission is worth it, and never counts towards the pass mark.
- **Success means:** at least 5 companies with at least 5 usable experiences each, all sources together. R-33 needs 5 experiences for a company and role before it compares questions; counting per company and not per role makes this mark the easier one to reach.
- **Failure means:** anything less once the source kinds below have been tried.
- **Source kinds to cover:** interview-review sites; forums and social platforms with an official API; openly licensed collections; licensed or paid data providers; Malaysian university and student communities; asking a platform or its authors for permission.
- **Stop when:** the verdict is clear and at least 10 sources are judged, or 15 sources are judged, or 2 hours pass. At most one request a second and 300 requests to a platform.
- **Real:** the terms, prices and experiences; they are the question.
- **Fake:** nothing.
- **Skipped:** an importer, screens, storage; sources behind an account or payment, beyond their public terms. They do not change whether lawful material exists today.

## Result

Run on 2026-12-29 and 2026-12-30. **Verdict: refutes.** All lawful sources together gave **1** usable experience, at 1 company. The mark was 5 companies with at least 5 each.

Fifteen sources were judged. Every page below was read, or refused us, on 2026-12-29 or 2026-12-30.

| # | Source | What its terms and robots.txt say | Level | Lawful method | We may keep | Price | Usable |
|---|---|---|---|---|---|---|---|
| 1 | Glassdoor | The site refused our request for its [terms](https://www.glassdoor.com/about/terms/) ("Humans only"). A search summary quotes older versions ([2017](https://www.glassdoor.com/about/terms-2017-10-03.htm), [2018](https://www.glassdoor.com/about/terms-2018-05-22.htm)) as forbidding scraping and copying without written permission | C | link only, or permission | link only | not published | 0 |
| 2 | Indeed | [Terms](https://www.indeed.com/legal) (updated 2026-09-29), Site Rules: no access to data "by automated means or otherwise, without permission", no use for own commercial gain | C | link only, or permission | link only | not published | 0 |
| 3 | Taro | Refused our requests for its [terms](https://www.jointaro.com/terms/) and robots.txt (browser check). No reuse licence seen in search results | C | link only, or permission | link only | not published | 0 |
| 4 | LeetCode Discuss | [Terms](https://leetcode.com/terms/) strictly forbid crawling and scraping and claim all content | C | link only, or permission | link only | not published | 0 |
| 5 | Blind | [robots.txt](https://www.teamblind.com/robots.txt) blocks AI crawlers, Claude's included; no terms found at the address tried | C | link only, or permission | link only | not published | 0 |
| 6 | GeeksforGeeks | [Terms](https://www.geeksforgeeks.org/legal/terms-of-use/) (2023-06-02) forbid automated access; its [copyright page](https://www.geeksforgeeks.org/legal/copyright-information/) forbids use without written permission | C | link only, or permission | link only | not published | 0 |
| 7 | Reddit | [robots.txt](https://www.reddit.com/robots.txt) blocks everyone. [Data API terms](https://redditinc.com/policies/data-api-terms) (revised 2026-07-20) let an app copy and display posts, only for its approved use, but [press](https://www.cpomagazine.com/digital/reddits-2026-api-changes-what-enterprise-data-and-privacy-teams-need-to-know/) and [vendor](https://octolens.com/blog/reddit-api-pricing) reports say new public API requests stopped on 2026-10-31 and public access ends in March 2027; Reddit's own notice could not be read. [Developer terms](https://redditinc.com/policies/developer-terms) (revised 2026-03-24) require written approval for any business or monetized use. [Embed terms](https://redditinc.com/policies/embeds-terms-of-use) (revised 2023-04-18) let a site show a post through Reddit's own embed, unaltered; selling access to it needs written approval | C | link or official embed; the text itself only under a written agreement | link or embed only | link and embed: no fee stated; agreement: not published | 0, not collected |
| 8 | Lowyat.NET forum | [Forum rules](https://forum.lowyat.net/index.php?act=boardrules) say nothing about crawling or reuse; [robots.txt](https://forum.lowyat.net/robots.txt) allows topic pages. Posts belong to their authors, who gave us no licence | B, weak | read topics slowly | facts and a link | free | **1** |
| 9 | Stack Exchange | Documented [API](https://api.stackexchange.com/docs), no account needed for small use; it marks posts CC BY-SA. The terms page refused our request | A | API | text, with credit and the same licence | free | 0 |
| 10 | DEV (dev.to) | [Terms](https://dev.to/terms): personal viewing only; no copying and no public display | C | link only, or the author's permission | link only | not published | 0, not searched on its own |
| 11 | GitHub collections | [GitHub's terms](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service), section D.5: without a licence, others may only view and fork a public repo inside GitHub | A with a licence from the authors, otherwise C | the repo's licence | text, under that licence | free | 0 |
| 12 | Open datasets made from Glassdoor (Kaggle, Hugging Face) | See "Open licences on copied text" below | C | none | nothing | free to download | 0 |
| 13 | OpenWeb Ninja, Glassdoor data API | [Terms](https://www.openwebninja.com/terms) (2026-12-15) license its output only "to the extent of our rights" and leave the original source's terms and rights to the buyer | C for this content | none | nothing | [free for 100 requests a month, then USD 25, 75 or 150 a month](https://www.openwebninja.com/api/real-time-glassdoor-data) | 0, not collected |
| 14 | Coresignal | Licensed company data; its [price page](https://coresignal.com/pricing/) does not mention interviews | C: no such content seen | none | nothing | from USD 49 a month | 0 |
| 15 | Prosple Malaysia (students and graduates) | [General terms](https://prosple.com/general-terms), quoted in a search result: no use of its content for business purposes without permission | C | permission | link only | not published | 0 |

"Link only" is our reading: none of the pages read forbids an ordinary link.

### How the experiences were counted

- **Lowyat.** 101 pages from 42 topics were fetched; topics came mostly from seven web searches limited to the forum. A script split them into about 7,000 posts and picked those that mention both an internship and an interview; the agent read what it picked.
  - Counted: 1. [Motorola, Penang, software engineering intern, March 2011](https://forum.lowyat.net/topic/717709/all): phone interview; Java basics (data structures, inheritance, arrays) and the candidate's own projects.
  - Not counted: Intel, 2010 (role not stated); HP, 2005 (role not stated); Shell, 2006, and Accenture, 2012 (not computing roles). Counting the first two would give 3 experiences at 3 companies, so the verdict does not depend on them.
  - The biggest internship topic holds applicants' adverts, not experiences. Most topics date from 2005 to 2015.
- **Stack Exchange.** A search for "malaysia intern interview" on 4 sites (The Workplace, Stack Overflow, Software Engineering, Academia) returned nothing.
- **GitHub.** 15 repository searches and 1 code search found no collection about Malaysia. The 4 general internship collections checked have no licence; a search for "Malaysia" inside them found nothing, though GitHub's search does not seem to cover one of them (Interview-Diaries).
- **Student communities.** Three web searches in English and one in Malay for blogs, university pages and local forums found no interview report. Groups on Facebook, WhatsApp, Telegram and Discord need an account and were not opened.

### Seen, not usable

From search results only; no page was opened. These are the least that exist, not totals.

| Source | Reports by computing interns in Malaysia | Companies |
|---|---|---|
| Taro | 6 | Grab 3, Guidewire 1, Intel 1, Motorola 1 |
| Glassdoor | 9 | B2BE, Grab, Hilti, iFAST, iMocha, Keysight, SeeSharp, Setel, Western Digital: 1 each |

Even with permission from both, what was seen puts no company at 5. Grab is closest with 4, and some of its reports may be the same one on both sites.

### Open licences on copied text

- [Glassdoor Interview Experiences: 95 US Employers](https://www.kaggle.com/datasets/scrapifier/glassdoor-interview-experiences-top-us-employers) is offered as CC0 (public domain). Its own description says its 9,236 reports were collected from Glassdoor. The uploader cannot give away rights that belong to Glassdoor or the candidates, so it is **not usable**. It also covers US employers.
- [glassdoor_reviews](https://huggingface.co/datasets/sohaibmalik/glassdoor_reviews) (Apache-2.0) and [Glassdoor Job Reviews](https://www.kaggle.com/datasets/davidgauthier/glassdoor-job-reviews) (CC BY-SA 4.0) have the same problem. They hold employee reviews, not interviews.
- Paid scrapers do not solve this: they sell access, not the rights.

## What this means for Q-22

As the contract says, **internow opens with what members and students contribute.** Recommended:

1. Members enter their own interviews first and students add theirs, each checked before it is shown. This is the option already recommended in Q-22.
2. Company pages may add outside reports as links, and Reddit posts also through Reddit's own embed, picked by hand (table below). Nothing is copied, and these reports do not count towards R-33.
3. AI-made questions remain an option, always marked as such (R-27) and never counted as reported.
4. Keep NG-22 as it is: no source found here gives a reason to reopen it.
5. Do not wait for permission or pay a data provider. Asking Taro or Glassdoor could be worth it later, but would not fill the pages at launch.

### What a company page can show

| Source | Full text on our page | Link | Counts towards R-33 |
|---|---|---|---|
| Members and students | yes, with their consent | not needed | yes |
| Reddit | only inside Reddit's own [embed](https://redditinc.com/policies/embeds-terms), unaltered | yes | no |
| Lowyat.NET | no: facts in our own words | yes | yes, once read and checked |
| Glassdoor, Taro, Indeed, LeetCode, Blind and the other level C sites | no | yes | no |
| Made by AI | yes, marked as such | none | no |

Reddit embeds come with conditions: using one accepts Reddit's embed terms; a site that earns money needs Reddit's written approval (developer terms, 4.1); Reddit may crawl the pages that show embeds and may withdraw them at any time. An embed must not suggest that Reddit supports internow. A plain link has none of these conditions.

For Q-25, the companies should follow from what members and their friends can report.

## Limits

- This is a reading of public terms, not legal advice. Whether facts taken from a forum post may be shown under Malaysian copyright and data protection law was not checked.
- Glassdoor's, Taro's, Stack Exchange's and Prosple's current terms could not be read directly.
- Reddit was not searched at all: it blocks our search tool too. Its number is unknown, not zero.
- Long Lowyat topics were read only in part (often the first 500 posts), and the forum has no search open to us. More reports probably exist there, but the ones found are old and rarely name questions.
- Not judged: Medium, NodeFlair, AmbitionBox, Levels.fyi, Cari, Facebook groups, LinkedIn, YouTube. The limit of 15 sources was reached.
- No platform or person was asked for permission. No account was created and nothing was paid.
- The count was made by the agent; no member has rechecked it.

## Departures from the contract

- Lowyat's forum rules sit under an address that its robots.txt disallows (`/index.php`). That page was opened once, to read the rules.
- Applicants' adverts in Lowyat's biggest internship topic contain names and phone numbers. They were fetched before this was known, are only in the git-ignored folder, and nothing from them is used here.
