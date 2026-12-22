"""Use an existing Playwright page and context. Caller controls navigation and fixtures."""
from pathlib import Path


def inspect_widths(page, widths=(360, 390, 768, 1366, 1440, 1920), options=None, prepare=None):
    directory = Path(__file__).parent
    scripts = [(directory / name).read_text(encoding="utf8")
               for name in ("inspect-layout.js", "inspect-page.js")]
    original = page.viewport_size
    if not original:
        raise ValueError("Use a test page with a fixed viewport")
    reports = []
    try:
        for width in widths:
            if type(width) is not int or width <= 0:
                raise ValueError("Expected positive integer CSS widths")
            page.set_viewport_size({"width": width, "height": original["height"]})
            if prepare:
                prepare(page, width)
            page.evaluate("document.fonts.ready")
            page.evaluate("new Promise(r => requestAnimationFrame(() => requestAnimationFrame(() => r())))")
            reports.append({"requested": width, "layout": page.evaluate(scripts[0]),
                            "page": page.evaluate(scripts[1], options or {})})
    finally:
        page.set_viewport_size(original)
    return reports
