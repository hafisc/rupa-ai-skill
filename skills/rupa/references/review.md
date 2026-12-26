# Review with evidence

Run the relevant journey using synthetic data. Compare a small phone and a large screen, a width just across each breakpoint and an awkward width in between. Check the resting state, an interaction and a failure. Use the critique checklist in the skill index for editorial judgment.

## Optional browser inspection

Only use in an authorized test environment that supports script evaluation. Read scripts/inspect-layout.js at the skill root. Pass the entire source as a function expression to the existing Playwright page after the relevant state settles. Example for Python with a Path named skill_root and an open page:

```python
source = (skill_root / "scripts/inspect-layout.js").read_text(encoding="utf8")
page.evaluate("document.fonts.ready")
report = page.evaluate(source)
```

The helper is a read-only snapshot. It returns viewport width, horizontal overflow in CSS pixels and potential problems identified by tag and sibling position. It does not transmit data, read field values, save screenshots or modify the app. Rerun after relevant interactions. When scripts are unavailable perform visual and keyboard checks manually.

- **broken-image** — check source and load state, especially intentionally deferred media.
- **missing-alt** — supply a meaningful alternative, or an empty one for decorative media.
- **name-review** — verify the computed accessible name in the accessibility tree. The helper looks for common naming cues only.
- **small-target** — inspect touch spacing and associated label size. The 24px heuristic is a review trigger, not a compliance determination.
- **clipped-control** — check whether truncation hides the action. Inspect longer labels and zoom.
- **covered-heading** — a sticky or fixed bar sits on the main heading before any scrolling. Reserve the bar's height at that width.
- **overlapping-text** — large letters land on other words, usually the tail of a g, j or y above a short line of copy. Add space below the heading before loosening its line height.
- **hidden-but-shown** — the element has the hidden attribute but a display rule wins. Add `[hidden] { display: none !important }`.
- **duplicate-id** — check label and control associations, including hidden duplicates.

The helper covers the current document's light DOM. Inspect canvas content, CSS imagery, embedded frames, shadow roots, actual contrast and visual overlap separately. Zero findings do not establish accessibility or design quality.

## Look where defects hide

- **First view with bars.** Sticky headers, bottom actions and browser chrome take space on a phone that a desktop view never shows.
- **Both ends of every control.** Drag each slider, dial and size setting to its lowest and highest value. Text that grows or leans usually breaks at the end nobody tried.
- **Color that drifted.** Search the code for `gradient(` and `Gradient`. Remove every blend the user did not ask for, including fades and skeletons.
- **The largest value at the largest text.** Put the longest name and the biggest realistic amount on the smallest phone at 200% text. Totals, the top menu and long words in headings are usually clipped there first.
- **The first screen to a stranger.** Cover everything below it. Can someone who never saw the brief say what this is, for whom and where?
- **The still version.** Turn on reduced motion and look at every screen on a phone and a desktop. Counting zero animations proves nothing: objects may float beside their support and whole screens may be empty.
- **Things that travel.** Stop the scroll at twenty or more points on a phone and a desktop. Nothing that moves may cover a word someone is reading. Cross sides only in the gap between two texts.
- **Marks drawn over words.** A strike, stamp or progress line must not cover text someone still needs. Strike only what is finished, and test it with a wrapped line.
- **The result while choosing.** On a phone, check that the total, count or answer stays visible while the person is still picking.
- **Words against state.** Read the message, the button and the picture together after each action. They must describe the same outcome.

## Repair loop

1. Identify concrete evidence. Example: at 360px, the search filters wrap and cover the selected date.
2. Fix the relationship. Put the date on its own line and keep the selected filter visible. Avoid concealing overflow globally.
3. Recheck the exact state, nearby widths and keyboard flow. Capture evidence when allowed.
4. Report remaining blockers first. A broken core action, clipped critical information, lost input, or unapproved media blocks a ready-to-ship claim. State untested areas without inventing pass rates.
