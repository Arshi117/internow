# Evidence contract

Read at flow step 3 of SKILL.md. Write it before any code: without criteria fixed in advance, an experiment turns into output that gets explained afterwards.

## Fields

```
Question: <one decision question> (serves <decision ID>)
If <result A> → <choose X>. If <result B> → <choose Y>. (X ≠ Y, or the experiment is cancelled)
Hypothesis: <what we expect and why>
Control: <the baseline or the case it is compared against>
Measure: <what is counted or observed, and how it is recorded>
Success means: <the observable result>
Failure means: <the observable result>
Stop when: <time or attempt limit, e.g. 1,000 runs or 30 minutes>
Real: <the part being asked about> — enough because <one line>
Fake: <what does not change the answer, e.g. sample data> — enough because <one line>
Skipped: <what is unrelated, e.g. screens> — enough because <one line>
```

## Example

```
Question: Can two running copies release the same expired hold twice? (serves A-04)
If yes → release only rows still marked held, in one conditional update. If no → keep the plain scheduled cleanup.
Hypothesis: yes, without a condition both copies read the row before either writes.
Control: one copy running alone.
Measure: count of holds released more than once, from the database log.
Success means: the double-release count is 0 over all runs.
Failure means: any hold released more than once.
Stop when: 1,000 concurrent runs or 30 minutes.
Real: the database and the concurrent release — that is the question.
Fake: tables and bookings — any rows show the race.
Skipped: screens — they do not touch the release.
```

## A demo is not an experiment

"Build a realistic booking page to show people" answers how it looks, not a decision question. To turn it into an experiment, find the decision it is meant to settle, make only that part real, and write the contract above.
