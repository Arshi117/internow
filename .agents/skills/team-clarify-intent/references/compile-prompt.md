# Compiling the confirmed intent into a prompt

Read at flow step 10 of SKILL.md, only after the decider has confirmed the items the prompt covers.

## Output order

Always in this order. The final prompt goes last, in its own code block, so the decider can copy it without the commentary:

1. Understanding and notes
2. Assumptions
3. Decisions still needed from the decider (at most 3)
4. Evaluation
5. Final prompt

More headings, more words and more constraints are not improvements; aim for accuracy, not length.

## The final prompt

Write it in English. It contains:

- **Goal**: the result wanted, naming the confirmed IDs (for example R-01…R-03).
- **Inputs**: the intent doc's path and any other files to read.
- **Success criteria**: taken from the acceptance column.
- **Constraints and permission boundary**: the block below.
- **Output**: what to report.
- **Stop condition**: when to stop and report, and what makes it stop and ask instead.

Small tasks can be a few plain lines; add headings only for large ones. Save the compiled prompt as a Markdown file next to the intent doc or in the plans folder, so another session or agent can pick it up. The state becomes `compiled`; executing it is a separate step.

## Permission boundary

The most dangerous drift is a prompt that quietly grants more than the decider approved ("finish the feature and fix the database while you're at it"). End every execution prompt with:

```
Permission boundary:
- Change only local files related to this task.
- Do not deploy, publish, push, rewrite git history or delete data.
- Do not read, rotate or expose credentials.
- Stop and ask before changing a database schema, installing global software, changing CI or calling a paid API.
When done, list the files changed, the checks actually run, and the checks not run with the reason.
```

Add the repo's own approval rules (from AGENTS.md or equivalent) where they are stricter.
