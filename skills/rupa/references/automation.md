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

- Layout checks report overflow, target size, duplicate identifiers, image and naming issues. Read review.md for details.
- Page checks report language, headings, landmark and ARIA reference hints, asset availability and dimensions, same-document fragments, viewport and optional SEO and token checks. Index is zero-based in each selector group or supplied token list. Check the referenced element manually.
- Asset dimensions may be reserved by CSS. Hash routers and named anchors can generate fragment warnings. No external link crawling occurs. Validate link destinations separately where permitted.
- Performance reports resource entries visible to the browser. Cached and cross-origin transfers may appear as zero. The count excludes document transfer, and repeated scans can share historical entries. Use a fresh navigation for each budget comparison. Review actual performance traces and [field metrics](https://web.dev/articles/vitals) separately. Do not claim a Core Web Vitals pass.
- Root-token checks test nonempty computed custom properties. Verify component overrides, actual colors and contrast separately. A clean scan does not imply accessibility, security or originality.

## Project structure

Run python3 scripts/check_project.py PATH_TO_TRUSTED_PROJECT from this skill with Git and Python 3.10+. It checks tracked names only and returns aggregate JSON. Review possible committed environment files privately. An alert can be a harmless fixture. No credential contents are read. Test naming, lockfiles and dependency directories are hints. Verify monorepo conventions and actual test commands manually. No project commands are executed by this helper.
