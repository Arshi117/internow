# Invariants and their enforcement

Read at flow steps 3 and 4 of SKILL.md.

## What an invariant is

A sentence that stays true whatever features are added: the module's identity, not its feature list. Good invariants are mostly exclusive ("only", "never", "always wins"), so they bound what can go wrong.

| Kind | Example from the source repo (a UAC tray utility) | Shape for a location-based app (its owner confirms the real ones) |
|---|---|---|
| Only this touches the outside | "The only policy value the app writes is `ConsentPromptBehaviorAdmin`." | "The only network calls go to the place service and the map tiles." |
| Exactly these paths to power or money | "Two elevation paths: the install prompt and the logon task it registers." | "A billed API is called only with the user's own key." |
| Someone else's later choice wins | "A value written outside the app wins; the app turns its own mode off and says so." | "A place the user hid never comes back from a sync." |
| Trust boundary | "The elevated process reads code and settings only from admin-protected places." | "Precise location leaves the phone only inside a draw request." |
| Never sent, never kept | "Nothing is sent anywhere." | "Visited places are never logged." |

Write three to seven. More than that means some of them are features or wishes.

## Where they live

The repo's rule file or architecture doc owns the list (in the source repo, AGENTS.md "Safety invariants"). Each copy for another reader (the README's "what it will and won't touch", the security model, the contributing guide) says the same thing in that reader's words and links to the owner.

When an invariant must change, change its text first, in its own commit, then the code. In the source repo, commit `9c5c9fd` changed only AGENTS.md and the decision record; the code followed in the next commit.

## Enforcement ladder

Put each invariant on the strongest rung that can hold it:

1. **Type or parser**: the wrong state cannot be built. Source: the locale struct uses `deny_unknown_fields`, so a missing or extra key fails to parse.
2. **Test**: runs on every check. Source: `tests/repo_hygiene.rs` (no machine paths, emails or tokens; relative links resolve), identical locale keys, "every control explains itself", "controls stay inside the panel".
3. **Check or workflow guard**: the check command or the release workflow refuses. Source: a release needs an annotated tag whose version matches `Cargo.toml`, and it only drafts the release; publishing is a manual step.
4. **Written rule**: only when none of the above can hold it ("never run `--install` on CI"). Say why.

A manual checklist ("run the audit before each release") becomes a test that runs every time. A written rule that a test now holds shrinks to a pointer: "(a test enforces it)".
