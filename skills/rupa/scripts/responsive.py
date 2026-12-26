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


LARGE_TEXT = """scale => {
  const root = document.documentElement, width = root.clientWidth
  // One-pixel boxes hold words meant only for screen readers.
  const words = [...document.body.querySelectorAll('*')].filter(n => !n.closest('svg') && Math.min(n.getBoundingClientRect().width, n.getBoundingClientRect().height) > 1 &&
    [...n.childNodes].some(c => c.nodeType === 3 && c.data.trim()))
  const size = n => parseFloat(getComputedStyle(n).fontSize)
  const before = words.map(size), kept = root.getAttribute('style')
  root.style.setProperty('font-size', size(root) * scale + 'px', 'important')
  try {
    const path = n => { const p = []; for (; n.parentElement; n = n.parentElement) p.unshift(n.localName + ':nth-child(' + ([...n.parentElement.children].indexOf(n) + 1) + ')'); return p.join(' > ') }
    const out = n => n.getBoundingClientRect().right > width + 1
    const overflow = Math.max(0, root.scrollWidth - width)
    // Measure the letters, because a long word can stick out of a box that still fits.
    const ink = n => [...n.childNodes].some(c => { if (c.nodeType !== 3 || !c.data.trim()) return false; const r = document.createRange(); r.selectNodeContents(c); return r.getBoundingClientRect().right > width + 1 })
    let past = words.filter(n => out(n) || ink(n))
    // No word is cut, yet the page is wider: point at the innermost boxes instead.
    const clipped = n => { for (let p = n.parentElement; p && p !== document.body; p = p.parentElement) if (getComputedStyle(p).overflowX !== 'visible' && !out(p)) return true; return false }
    const wide = n => out(n) && !n.parentElement.closest('svg') && !clipped(n)
    if (overflow && !past.length) past = [...document.body.querySelectorAll('*')].filter(n => wide(n) && ![...n.children].some(wide))
    return {
      grew: words.length ? words.filter((n, i) => size(n) > before[i] + .5).length / words.length : null,
      overflow,
      past: past.slice(0, 12).map(path),
    }
  } finally {
    root.getAttribute('style') // Chrome leaves an empty attribute behind unless it is read first
    if (kept === null) root.removeAttribute('style')
    else root.setAttribute('style', kept)
  }
}"""


def inspect_large_text(page, width=360, scale=2):
    """Enlarge the root text on a phone width. Reports what no longer fits, then restores the page."""
    original = page.viewport_size
    if not original:
        raise ValueError("Use a test page with a fixed viewport")
    try:
        page.set_viewport_size({"width": width, "height": original["height"]})
        page.evaluate("document.fonts.ready")
        return {"requested": width, "scale": scale, **page.evaluate(LARGE_TEXT, scale)}
    finally:
        page.set_viewport_size(original)
