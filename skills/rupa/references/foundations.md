# Build visual hierarchy from content

## Work in reading order

Write the first three things a person should perceive. Try the first viewport with colors removed. Reduce to thumbnail size and identify the dominant mass, then return to actual size and check labels. When a decorative element wins, reduce its contrast, scale or isolation before enlarging more text.

- **Proximity and common region.** Place a unit next to its value, a helper beside its input and more air between unrelated groups. Remove outlines one at a time. Keep those that prevent a mistaken tap or clarify ownership.
- **Similarity and continuity.** Reserve shared silhouettes for shared behavior. Align numbers on their decimal edge, keep row actions in predictable positions and use one alignment axis across sections. Offset an object deliberately when a change of pace matters.
- **Balance.** Large muted imagery can balance a smaller dark headline. Check visual weight beyond grid widths. Account for a subject looking toward or away from the copy. In narrow layouts move caption and subject together.
- **Cognitive load.** Keep options being compared visible together. Reveal detail after a choice if it would distract beforehand. Replace recall with visible selection and review. Make costs and irreversible consequences explicit.

## Typesetting trial

Set the longest real heading, a paragraph, a price, a validation error and an identifier. Pick a family for the hardest case. Try its own weight, width and optical size axes before adding a second face. If pairing, assign clear jobs and check apparent height and stroke contrast. Test local diacritics, currency, digits, punctuation, weights and fallback. Never synthesize missing glyphs with images.

Start reading copy around 45–75 characters per line and adjust by script and device. Check descenders with actual line spacing. Tighten display tracking only when letter pairs stay distinct. Inspect awkward pairs in large brand text and align optically at curved edges. Use tabular figures in changing numeric columns. At 200% zoom keep actions and help reachable. Avoid line breaks tuned to a single viewport.

Set reading text, labels and controls in `rem`, because text in `px` ignores the size a person chose in their browser. Size display type by its longest word against the screen, such as `min(12vw, 6rem)`. A `rem` minimum inside `clamp()` doubles with the text and pushes a long word off a phone. Let menus and button rows wrap. Use `minmax(0, 1fr)` for columns that hold text, let card grids drop a column by themselves with `repeat(auto-fit, minmax(min(100%, 9rem), 1fr))`, and stack table rows once they stop fitting.

## Color and structure

For the palette itself follow [color](color.md). Keep fields flat. In a tool, establish the plain surfaces and foregrounds first, then add one field and one signal from the brand or subject. Compare a warm and cool neutral against the actual art. Reserve a consistent action role and independent semantic states. Vary lightness to separate layers. Use shape, text or position to reinforce color cues.

Check ordinary text at 4.5:1 and large text at 3:1 against its actual background, including hover states and changing crops. Check essential control boundaries at 3:1 where applicable. See [WCAG contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) and [non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html). Test dark surfaces independently.

## Breakpoint rehearsal

At the narrowest width identify what becomes unusable first. Move the breakpoint to that constraint. Introduce a rail only when the main task retains enough room. At wide widths cap reading measure and expand useful comparison space. Test touch on wide screens and keyboards on narrow ones.
