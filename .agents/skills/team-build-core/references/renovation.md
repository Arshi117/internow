# Renovation: refactor or rewrite

Read at flow step 2 of SKILL.md.

## 1. Guarantee inventory

From the old code, docs, tests and history, list what the system promises its users and the machine, one line each: a guarantee, not a feature or a mechanism. Example from the source repo's 1.x: "a stale restore never overwrites a later administrator choice" (the mechanism was a SYSTEM task with a generation token).

Mark each one **keep** (with the owner where behaviour changes), **drop** (say why: usually the owner's need changed) or **new**.

## 2. The simplest mechanism for each kept guarantee

Find the smallest mechanism that keeps the guarantee under the new design. Source: the token-bound restore task became `owned` plus "a later value wins", giving the same guarantee with no second elevated process.

## 3. Everything else is deleted

- **Deleted, not ported**: every part that no kept guarantee needs, each with a one-line reason. The list goes in the decision record and in the commit body. In the source repo it included 1.x's core feature (the timed mode), its PowerShell runner, language packs on disk, and its build and audit scripts (the audit became a test).
- **Not copied** from a reference project: whatever would break an invariant, naming the invariant. Source: frun's Run-key autostart and self-update were refused because the tray runs elevated.

## 4. Decision record before code

Sections: Context (the owner's wants, in their words), Decision (numbered), Deleted, Not copied, Consequences (including the cost the owner accepts, stated plainly). The repo's decision format wins; add these sections to it. Approval follows the repo's rules.

## 5. Commit order

1. Docs only: the invariants and the decision record.
2. The rewrite. When the old code must keep running, replace it one guarantee at a time behind the same seam; a small system may be rewritten at once (the source repo replaced about 1,800 lines with about 4,200 in one commit).
3. Design and docs brought in line: generated artifacts regenerated, and each doc marked canonical, historical or generated.

## 6. Before removing behaviour that users rely on

When a guarantee is kept, pin today's behaviour with a characterization test first, and keep that test through the rewrite. Write an upgrade path for users of the old version (source: the README's "Coming from 1.x").
