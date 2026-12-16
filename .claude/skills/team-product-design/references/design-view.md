# Design view

Read at flow step 5 of SKILL.md, when how it looks and behaves is in scope. The repo's design rules (DESIGN.md or similar) win over anything here.

## Directions before a design

Ask for 8–12 clearly different directions for the screen before choosing one; a single proposal is almost always the average one. Choose one with the decider; it becomes the design means for that screen and a template for similar ones.

## Cover-the-name test

Hide the screen's title and labels. Can someone still tell what the screen is for and how to use it? Then put a competitor's screen for the same job next to it with its labels hidden too. If theirs is clearer without words, ours is not done.

## Subtraction test

Temporarily remove the decoration agents add by default: emoji as icons, divider lines, default green or gradient buttons, card shadows, explanatory text. If the screen loses its structure, its hierarchy was carried by decoration, not by layout and spacing. Design the spacing, controls and motion by hand.

## Evidence, two kinds

Keep both, in two columns; neither replaces the other.

| Normative (what standards say) | Empirical (what real use shows) |
|---|---|
| accessibility guidelines (WCAG), the platform's design guidelines, system controls | observed use, competitors' screens, the decider's own use, a prototype watched in use |

Standards keep the design from failing some users; observation finds what is pleasant to use. A list of generic design principles from a chatbot is neither.

## UI and UX

UI is how it looks; UX is how it behaves and feels: motion, haptics, sound, hover, the response to a drag. Both get decisions and evidence.

## IDs

Give each screen, action and flow an ID once it becomes a design decision: screens S-01…, actions A-01… (use ACT-01… if A- is taken), flows F-01…. "When F-02 step 3 fails, show S-04's failed state" is exact; "that page in the booking flow" is not.
