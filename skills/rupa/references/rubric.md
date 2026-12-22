# Two independent reviews

Use the actual brief as the reference. First review visible work without relying on code quality. Then inspect implementation, failure paths and test evidence without relying on polish. Keep evidence separate. Never invent a second reviewer.

## Design

Record screen, viewport, state, observation, impact and repair for each relevant row. Use a numeric score only when requested or running a controlled benchmark. Rate 0 for contradicted, 1 for partly met, 2 for demonstrated. Mark unavailable evidence untested. Use a weighted total only with all rows tested. Multiply each weight by its rating divided by two.

| Dimension | Weight | Evidence to seek |
|---|---:|---|
| Identity | 20 | A product-specific decision survives removal of logo and accent |
| Composition | 15 | First read and next action remain clear at thumbnail and actual size |
| Type | 15 | Actual headings, numbers and long translated strings remain readable |
| Task experience | 15 | Primary journey completes and an error can be corrected |
| Assets | 10 | Art, icons or deliberate type-led treatment support the task with rights and fallbacks |
| Responsive behavior | 10 | Priority and access survive narrow, wide and zoomed states |
| Interaction | 10 | Keyboard, touch, feedback and reduced motion reach equivalent outcomes |
| Consistency | 5 | Repeated roles retain labels, semantics and visual language |

## Engineering

For each applicable item give pass, fail or untested, with command or direct observation. Check architecture and naming, type or schema boundaries, functional paths, server authorization, dependency changes, accessibility, measured performance, public SEO, deployment fit and updated records. Use real results. Avoid an aggregate engineering score.

## Decision

A broken primary task, inaccessible essential control, unsafe data handling, unlicensed required asset or fabricated claim blocks a ready-to-ship verdict regardless of score. In a build, fix and rerun affected checks. In a critique, prioritize findings by consequence. Separate recommendations from observed defects. State which devices or services remain unverified.
