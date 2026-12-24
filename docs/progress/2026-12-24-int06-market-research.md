---
type: progress
status: done
date: 2026-12-24
task: INT-06
scope: Desk research on what Malaysian CS students and employers need around internships
topics: [research, internship, needs]
---

# INT-06 · Product research: Malaysian CS internship market

## What was done

- Desk research (public web sources) on the Malaysian internship market for computer-science students: university industrial-training rules, allowance rules including the 1:3 Internship Policy, existing platforms, interview-question sources, student pain points, legal risks.
- Research doc: [2026-12-17-malaysia-cs-internship-market.md](../research/2026-12-17-malaysia-cs-internship-market.md) (approved 2026-12-24), first written with a gap hypothesis, a validation plan and open questions for phase 2.
- 2026-12-22, v2 of the same draft: reordered to needs, then candidate features, then feasibility spikes. Added employer demand (1:3 policy, 11 sampled postings), student-side evidence, eight needs ranked by evidence, two competitors missed in v1 (Kabel, SuperJobs), interview questions with a pass threshold, and three spike questions. The v1 gap hypothesis is withdrawn as a conclusion.
- Merged `origin/main` and added this record's frontmatter (INT-07).
- 2026-12-22, v3 of the same draft: interviews postponed; twelve candidate features (F1 to F12) with what sets each apart, a proposed first version, and four spikes with pass conditions (S1 to S4). Checked the CS training length at UTM, UPM and APU from their own documents; added the SheCodes job board as a competitor.
- 2026-12-22, v4 of the same draft: features regrouped around the two focuses Arshi117 chose; job list and employer posting dropped after S1; allowance and posting check folded into the application record; ways to record applications compared, with LinkedIn's, BOSS Zhipin's and Google's own rules; LinkedIn's tracker, Simplify, Teal and Huntr added as competitors; spike S5 added.
- 2026-12-23: S3 result (INT-10) added to v4; UM's 24 weeks now comes from its computing faculty. F1 (university fit) and the length field then dropped.
- 2026-12-24: S5 result (INT-12) added; the first version records applications by hand and from LinkedIn's file.
- 2026-12-23: proof library (F11) and interview practice with AI inside the website (F7) added; S4 by hand (INT-11) cancelled.

## Decisions

- Arshi117, 2026-12-17, product idea: a website for Malaysian local students preparing for internships ("我想做一个专门为马来西亚本地学生准备intern的网站").
- Arshi117, 2026-12-17, scope and target user: "我感觉都可以，还有就是汇集一些网上的intern 题目，目标用户就是马来西亚本地 申请计算机相关职位实习的学生,找实习机会,简历与面试准备,公司评价与经验,申请进度追踪". This is input for research, not a confirmed requirement.
- Arshi117, 2026-12-17, next step: start with market research ("先做市场调研 (推荐)").
- Arshi117, 2026-12-22, order of the research: "我们先要去了解马来西亚市场上对于 intern 有什么需求，找到需求后再去决定我们这个网站到底做什么功能。至于这些功能我们是否可以实现，可以做一个简单的 spike。" No feature is chosen yet; the 2026-12-17 feature list is an idea to test.
- Arshi117, 2026-12-22, no interviews for now, features first and then spikes: "咱先别说访谈这些，目前我们没有这个条件。[…] 把能做的功能都列出来，然后我们再去做 Spike，看一下这个功能是否可以实现". The feature list is a proposal; no feature is confirmed.
- Arshi117, 2026-12-22, no job list: "我觉得我们岗位方面好像就没有什么必要做了。因为大家去投实习岗位的话，都是去一些大平台投，比如说领英之类的".
- Arshi117, 2026-12-22, focus: "我觉得我们目前的功能可以主要 focus on：1. 从各方面渠道记录投递记录 2. 帮学生做岗位证据表和大学匹配".
- Arshi117, 2026-12-23, F3 splits with rules first and the student corrects, and S3 uses UM, UTM, UPM, APU and MMU: "可以，开始做 S3".
- Arshi117, 2026-12-23, no university fit (F1) and no internship length in the record: "记录他们实习时长是为什么？" and "我感觉没必要呀".
- Arshi117, 2026-12-23, first version holds the application record, the evidence table and a proof library: "可以，开始准备 S4", answering that proposal.
- Arshi117, 2026-12-23, no S4 run by hand: "不测，只做自查清单". This was first recorded as "no AI"; Arshi117 corrected it the same day: "我们准备的题目当然要接ai，然后这些题目当然ai要判断对不对".
- Arshi117, 2026-12-23, who pays for the AI: "那我们目前先默认由我们付费吧，等后期用户群体变大，我们再改成由用户自己付费".
- Arshi117, 2026-12-24, the first version records applications by hand and from LinkedIn's file; forwarded emails wait until AI has been tested on them: "可以，就这样定", answering that proposal.
- Arshi117, 2026-12-24, the research is approved and INT-06 is done: "调研完成".

## Problems met

- Problem: several searches returned nothing usable for Glints, NodeFlair, Ricebowl, GradMalaysia and MauKerja, and no current Malaysian survey on internship-search difficulty.
  - Status: open.
  - How it was solved: search results now cover Glints and Ricebowl (same company as MauKerja) through their own pages, but those pages were not opened or checked for CS listings; NodeFlair and GradMalaysia stay unchecked. No Malaysian CS student survey was found in the second round either, so the question stays open.
- Problem: JobStreet and NodeFlair refused automated page requests (HTTP 403), so the posting sample comes from other sites.
  - Status: open.
  - How it was solved: not worked around; the sample's limits are stated in the doc.

## Evidence / checks

- `python3 scripts/check.py`: document-authority (93 references), task-id and skills-sync pass (2026-12-17).
- `python3 scripts/check.py`: all checks pass on v2 (2026-12-22).
- `python3 scripts/check.py`: all checks pass on v3 (2026-12-22).
- `python3 scripts/check.py`: all checks pass on v4 (2026-12-22).
- `python3 scripts/check.py`: all checks pass on the approved version (2026-12-24).
- Not run: interviews (postponed); S1 ran as INT-08, S2 as INT-09, S3 as INT-10 and S5 as INT-12; S4 was prepared as INT-11 and cancelled.

## Still open

- The other members have not commented on the research yet; comments are input for phase 2.
- Reading application emails with AI, once a provider is chosen; S5 showed that plain rules are not enough.
- Demand is not checked with students; postponed until the team can.
- Two unchecked platforms: NodeFlair, GradMalaysia.

## Next step

Phase 2 (team-clarify-intent) uses the spike results.
