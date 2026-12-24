# Where a rule goes

Read at flow step 4 of SKILL.md. Choose the lowest rung that solves the problem: one line of rule before a skill, a skill before a hook or an MCP server. Separately, a rule a machine can check becomes that check (flow step 3), and the file keeps a pointer.

| It is… | It goes in | Example |
|---|---|---|
| a fact, not a rule | the project profile | "tests run with `pnpm check`" |
| current state, a todo, a log | progress records / current status | "waiting on the owner's review" |
| about the owner's own environment, for every project | global `~/.claude/CLAUDE.md` (owner's word first) | shell syntax, language for docs |
| a red line any task can break in this project | root `AGENTS.md`, Red lines | "ask before every push" |
| something the product must never do | root `AGENTS.md`, Product invariants (or the architecture doc that owns it), with its enforcement | "precise location leaves the phone only inside a draw request (test: …)" |
| a detailed rule with a trigger | the owner doc for that area, routed from `AGENTS.md` | branch and commit rules in a planning doc |
| only about one folder | that folder's `AGENTS.md` | "update the showcase when a user-visible feature changes" in the home page's folder |
| a multi-step procedure that recurs | a skill | clarifying intent |
| something a machine can check | a type, a test or the project's check command; the rule file keeps a pointer | "both locale files have the same keys (a test enforces it)" |
| something that must happen even when forgotten | a hook or a check in the project's check command (settings changes need the owner's word) | run the formatter after every edit |

## Root AGENTS.md shape

```
# <Project> — Project Rules
<one line: where the project facts are>
<one line: precedence — owner's current request > this file > profile > skill defaults>

## Red lines
- <process rules any task can break>

## Product invariants
- <what the product must never do> (<its enforcement: type / test / check / written only, why>)

## Routes
| When | Read | Skip it and |
|---|---|---|
| <trigger> | <owner doc> | <what goes wrong> |

<the one check command>
```

The Product invariants section appears when the first invariant is decided (usually by team-build-core, once there is code), not as an empty heading. `CLAUDE.md` holds only `@AGENTS.md`, so tools that read either file share one set of rules.

## Global file shape

Short and environment-only, with routes to guides read once per session when a task needs them (browser, installs, device tools). Project rules never go here.
