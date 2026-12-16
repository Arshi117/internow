# Classifying uncertainties and asking questions

Read at flow steps 5 and 6 of SKILL.md.

## Four classes

| Class | Meaning | Example (study-room booking) | Who answers |
|---|---|---|---|
| established | common knowledge, or derivable | a 10-minute hold = 600 s | nobody: use it |
| discoverable | found by reading the repo, docs or the decider's material | does the database support scheduled jobs | the agent, with a cited source |
| open choice | a trade-off only the decider can make | send a notice when a booking succeeds? | the decider |
| research | cannot be answered now | real peak load in exam week | research agenda |

"Derivable" folds into established. Half of a typical question list is established or discoverable; asking those wastes the decider's attention.

## Decision frontier

Picture the questions as a dependency tree. The frontier is every open choice whose prerequisites are already answered.

- On the frontier now: "Allow cancelling a booking?", "How many active bookings per person?"
- Not yet: "After cancelling, is the seat freed at once or at the end of the hold?" (needs: cancelling allowed)

Rank frontier questions by impact (how much design the answer changes) × information (how many other unknowns it settles). There is no limit on count or rounds; the frontier is the limit. A question off the frontier is listed with what it waits for, or moved to Non-goals if the decider rules it out.

## Four-part question

A bare question pushes the research back onto the decider. Each question carries four parts. Write it in the decider's language:

```
Q-03 是否允许取消预约？
- 推荐：允许；暂留期内取消，座位立即释放。理由：……（来源）
- 其他选项：不允许取消 / 只允许管理员取消
- 会改变什么：座位释放逻辑、通知、统计口径
- 可逆默认值：先按"允许"做，之后能改
```

The decider may answer "选推荐", pick another option, write their own, or defer.

## Numbering

If the repo numbers open questions separately (for example Q-xx) and requirements as R-xx, keep that. Otherwise number uncertainties R-01, R-02… directly. IDs never change once given.

## Not answered or deferred

- An open choice the decider has not picked is never treated as decided. It stays UNRESOLVED; the reversible default only keeps work from blocking, and is labelled as a default.
- "暂缓" / "以后再定" → state `deferred`, with the date, the reason and the options already offered. When it comes back, start from that record ("当时推荐过 A 和 B，你都不满意，现在怎么定？").
