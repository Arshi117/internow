# Where a rule goes

Read at flow step 2 of SKILL.md. Choose the lowest rung that solves the problem: one line of rule before a skill, a skill before a hook or an MCP server.

| It is… | It goes in | Example |
|---|---|---|
| a fact, not a rule | the project profile | "tests run with `pnpm check`" |
| current state, a todo, a log | progress records / current status | "waiting on the decider's review" |
| about one member's own environment, for every project | that member's personal global rule file, not this repo | their shell syntax |
| a red line any task can break in this project | root `AGENTS.md` | "ask before every push" |
| a detailed rule with a trigger | the owner doc for that area, routed from `AGENTS.md` | branch and commit rules in a planning doc |
| only about one folder | that folder's `AGENTS.md` | "update the showcase when a user-visible feature changes" in the home page's folder |
| a multi-step procedure that recurs | a skill | clarifying intent |
| something that must happen even when forgotten | a hook or a check in the project's check command (settings changes need the decider's word) | run the formatter after every edit |

## Root AGENTS.md shape

```
# <Project> — Project Rules
<one line: where the project facts are>
<one line: precedence — requester's current request, within their role > this file > profile > skill defaults>

## Red lines
- <rules any task can break>

## Routes
| When | Read | Skip it and |
|---|---|---|
| <trigger> | <owner doc> | <what goes wrong> |

<the one check command>
```

`CLAUDE.md` holds only `@AGENTS.md`, so tools that read either file share one set of rules.
