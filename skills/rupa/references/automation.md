# Optional local checks

Only run reviewed helpers in an authorized development environment with synthetic data. Respect host tooling restrictions. They are never required for using the Markdown guidance. Nothing should run on skill installation. Keep the scripts outside deployed products.

## Browser

Use an existing controlled test page. In synchronous Python Playwright set skill_root to the installed skill directory and page to the currently loaded page. Review the helper first.

```python
import runpy
from pathlib import Path

scripts = Path(skill_root) / "scripts"
scan = runpy.run_path(str(scripts / "responsive.py"))["inspect_widths"]
reports = scan(page, widths=(360, 768, 1280),
               options={"publicPage": True, "tokens": ["--surface", "--action"]})
```

Use publicPage only for intended public indexed content. Supply actual project root variables and an optional byteBudget in bytes only if agreed. Omit irrelevant options. The wrapper resizes and restores the viewport in finally. The application may change state or make requests on resize. Prefer offline fixtures or isolated staging. Use prepare(page, width) to wait for known app state or reset a fixture where needed. For other hosts evaluate the reviewed inspect-page.js function with the same options and inspect-layout.js without arguments if allowed.

For larger text run `inspect_large_text(page, width=360)` from the same file. It doubles the root text size, reports `overflow` and the elements in `past` the right edge, then restores the page. `grew` is the share of text that followed: near 0 means sizes are in `px` and ignore the reader's setting. It cannot trigger `rem` breakpoints, so confirm on a real phone.

- Layout checks report overflow, target size, duplicate identifiers, covered headings, image and naming issues. Read review.md for details.
- Page checks report language, headings, landmark and ARIA reference hints, asset availability and dimensions, same-document fragments, viewport and optional SEO and token checks. Index is zero-based in each selector group or supplied token list. Check the referenced element manually.
- Asset dimensions may be reserved by CSS. Hash routers and named anchors can generate fragment warnings. No external link crawling occurs. Validate link destinations separately where permitted.
- Performance reports resource entries visible to the browser. Cached and cross-origin transfers may appear as zero. The count excludes document transfer, and repeated scans can share historical entries. Use a fresh navigation for each budget comparison. Review actual performance traces and [field metrics](https://web.dev/articles/vitals) separately. Do not claim a Core Web Vitals pass.
- Root-token checks test nonempty computed custom properties. Verify component overrides, actual colors and contrast separately. A clean scan does not imply accessibility, security or originality.

## Design measurement

measure-design.js reads the rendered page and returns type, color, shape, layout, media and motion as JSON, plus `signals` that often appear together in template output. It changes nothing and returns no page copy.

```python
probe = (scripts / "measure-design.js").read_text(encoding="utf8")
result = page.evaluate(probe, {"expressive": True})
```

Pass `"gradient": True` only when the user asked for a gradient, otherwise every blend is reported as `unasked-gradient`. `color.pairs` lists the weakest text and ground pairs that sit on a known solid color. Text over pictures still needs your eyes.

Set expressive only for campaign, brand, portfolio and event pages, where small type is a weakness. Run it on a reference and on your own page after fonts and loaders finish.

A signal is a question. Strong products trip one or two: a clay accent may be the brand, mono may be the right voice for code. Several together on a new design usually mean nobody chose. Answer each with a reason from the subject or change it. Never edit a page only to silence the script.

Three signals watch for the assistant's own habits: `habit-orange`, when an expressive page stands on full orange with near-black brown text and nobody asked for it, `one-heading-spot`, when more than three quarters of the large lines start in the same place, and `early-picker`, when an expressive page opens with a row of choices.

## Drawing directions

`python3 scripts/draw_directions.py "request and name"` prints three unlike page directions, each with a ground family, from the tables in [directions](directions.md). It reads only that file, uses no network and gives the same three for the same words. A word that appears twice counts once.

## Security scan

Run `python3 scripts/scan_security.py PROJECT` on a trusted checkout. It reads tracked files, new files git does not ignore, or the whole folder when there is no git. It reports rule, severity, file, line and what to check, and never prints a matched value. Add `--fail-on high` in CI. It finds known dangerous patterns such as committed keys, string-built SQL, disabled TLS checks and unsafe HTML. It cannot see a missing permission check, so the denied-access tests in [security](security.md) still decide.

## Film rendering

render-motion.mjs and motion_sound.py serve [motion graphic](motion-graphic.md) only. They need Playwright, ffmpeg, numpy and scipy in the user's own project. Do not install these for an interface task.

## Project structure

Run python3 scripts/check_project.py PATH_TO_TRUSTED_PROJECT from this skill with Git and Python 3.10+. It checks tracked names only and returns aggregate JSON. Review possible committed environment files privately. An alert can be a harmless fixture. No credential contents are read. Test naming, lockfiles and dependency directories are hints. Verify monorepo conventions and actual test commands manually. No project commands are executed by this helper.
