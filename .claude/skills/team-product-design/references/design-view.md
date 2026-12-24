# Design view

Read at flow steps 5 and 11 of SKILL.md, when how it looks and behaves is in scope. The repo's design rules (DESIGN.md or similar) win over anything here.

## Directions before a design

Ask for 8–12 clearly different directions for the screen before choosing one; a single proposal is almost always the average one. Choose one with the owner; it becomes the design means for that screen and a template for similar ones.

## Cover-the-name test

Hide the screen's title and labels. Can someone still tell what the screen is for and how to use it? Then put a competitor's screen for the same job next to it with its labels hidden too. If theirs is clearer without words, ours is not done.

## Subtraction test

Temporarily remove the decoration agents add by default: emoji as icons, divider lines, default green or gradient buttons, card shadows, explanatory text. If the screen loses its structure, its hierarchy was carried by decoration, not by layout and spacing. Design the spacing, controls and motion by hand.

## Evidence, two kinds

Keep both, in two columns; neither replaces the other.

| Normative (what standards say) | Empirical (what real use shows) |
|---|---|
| accessibility guidelines (WCAG), the platform's design guidelines, system controls | observed use, competitors' screens, the owner's own use, a prototype watched in use |

Standards keep the design from failing some users; observation finds what is pleasant to use. A list of generic design principles from a chatbot is neither.

## UI and UX

UI is how it looks; UX is how it behaves and feels: motion, haptics, sound, hover, the response to a drag. Both get decisions and evidence.

## Finished mocks

After the product doc is approved and before any architecture: changing a picture is cheap, changing code is not, and states such as offline or partly loaded constrain the architecture.

1. **Layout first.** Draw the main screen in several clearly different layouts, in the approved style. The owner picks one.
2. **Every screen, every state.** One mock for each row of each state table, not only the success state, with realistic made-up content, the longest text and the fullest list. Light and dark, and each supported screen size, where the product has them.
3. **Exact enough to build from**: colours, type, sizes, spacing, borders, and what moves and how. Draw a complex effect on its own first, then place it in the screen.
4. **Rules.** Write what repeats across the mocks into the repo's design rules, so later screens follow them.
5. **Final only on the owner's word.** Record the words and the date. A later change updates the mock first, then the code.

Use whatever the owner prefers: a design tool or plain HTML pages. HTML mocks are pictures, not the start of the app, and choose no stack. Mocks go where the repo keeps them; if it has no place yet, propose one.

## IDs

Give each screen, action and flow an ID once it becomes a design decision, under the letters the repo records for screens, actions and flows. For a kind with no letter yet, offer two or three letters that no other kind of ID in the repo uses, recommend one, ask the owner, and record the answer in the repo's ID letters (in a repo made by init-project: `docs/agents/document-governance.md`, ID letters) before writing the first ID; for example, for actions: A-, ACT- or U-. "When F-02 step 3 fails, show S-04's failed state" is exact; "that page in the booking flow" is not.
