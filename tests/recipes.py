"""Run every HTML block in recipes.md: behavior, keyboard, reduced motion, no-script and phone width."""
import os
from pathlib import Path
import re
import runpy

from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
text = (root / "skills/rupa/references/recipes.md").read_text(encoding="utf8")
blocks = {title: code for title, code in
          re.findall(r"## \d+ (\w[^\n]*)\n.*?```html\n(.*?)```", text, re.S)}
assert list(blocks) == ["Window", "Floor type", "Repaint", "Pinned steps", "Grow into detail", "Dial", "Ring", "Flood", "Plates",
                        "Spoken line", "Held object"]
PHOTO = """<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1000"><rect width="1600" height="1000" fill="#486"/></svg>"""
HOST = "http://recipe.test/"


def shell(code):
    return ('<!doctype html><html lang="id"><meta name="viewport" content="width=device-width">'
            '<title>t</title><style>body{margin:0}</style><body>' + code + '<div style="height:120vh"></div></body></html>')


with sync_playwright() as driver:
    launch = {"executable_path": os.environ["CHROMIUM_PATH"]} if os.getenv("CHROMIUM_PATH") else {}
    browser = driver.chromium.launch(**launch)

    def open_page(name, **options):
        page = browser.new_context(**{"viewport": {"width": 1280, "height": 800}, **options}).new_page()
        page.problems = []
        page.on("pageerror", lambda e: page.problems.append(str(e)))
        page.route("**/*", lambda r: r.fulfill(body=PHOTO, content_type="image/svg+xml")
                   if r.request.url.endswith("photo.jpg") else r.fulfill(body=shell(blocks[name]), content_type="text/html"))
        page.goto(HOST)
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(120)
        return page

    def done(page):
        assert not page.problems, page.problems
        page.context.close()

    def style(page, selector, prop):
        return page.eval_on_selector(selector, f"n => getComputedStyle(n)['{prop}']")

    def scroll(page, y):
        page.evaluate(f"scrollTo(0, {y})")
        page.wait_for_timeout(150)

    # Nothing overflows sideways on a phone, and the content survives without scripts or motion.
    for name in blocks:
        for options in ({"viewport": {"width": 360, "height": 740}}, {"reduced_motion": "reduce"}, {"java_script_enabled": False}):
            page = open_page(name, **options)
            assert page.locator("h1,h2,h3,legend,[role=slider],figcaption,li,.spoken p").first.is_visible(), (name, options)
            if "viewport" in options:
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), name
            done(page)

    page = open_page("Window")
    closed = style(page, ".window img", "clipPath")
    scroll(page, 760)
    assert style(page, ".window img", "clipPath") != closed
    done(page)
    page = open_page("Window", reduced_motion="reduce")
    before = style(page, ".window img", "clipPath")
    scroll(page, 300)
    assert style(page, ".window img", "clipPath") == before
    done(page)

    for width in (360, 1280, 1920):
        page = open_page("Floor type", viewport={"width": width, "height": 800})
        gap = page.evaluate("(() => { const h = document.querySelector('h1').getBoundingClientRect();"
                            "return [h.left, innerWidth - h.right, innerHeight - h.bottom] })()")
        assert all(abs(g - 20) < 3 for g in gap[:2]) and gap[2] >= 0, (width, gap)
        done(page)

    page = open_page("Repaint")
    field = style(page, "body", "backgroundColor")
    page.get_by_label("Pandan").focus()
    page.keyboard.press("ArrowDown")
    page.wait_for_timeout(700)
    assert page.get_by_label("Jahe merah").is_checked() and style(page, "body", "backgroundColor") != field
    done(page)

    page = open_page("Pinned steps")
    cold = style(page, ".kiln", "backgroundColor")
    scroll(page, 1500)
    assert style(page, ".kiln", "backgroundColor") != cold
    assert abs(page.locator(".steps figure").bounding_box()["y"]) < 2
    done(page)

    for motion in ("no-preference", "reduce"):
        page = open_page("Grow into detail", reduced_motion=motion)
        for item in ("Piring abu", "Mangkuk kobalt"):
            page.get_by_role("button", name=item).press("Enter")
            page.wait_for_timeout(500)
            assert page.locator("h2").inner_text() == item
            assert page.evaluate("document.activeElement.tagName") == "H2" and page.locator(".list").is_hidden()
            page.get_by_role("button", name="Kembali").click()
            page.wait_for_timeout(900)
            assert page.locator(".detail").is_hidden()
            assert page.evaluate("document.activeElement.textContent.trim()") == item
            assert page.evaluate("[...document.images].every(i => !i.style.viewTransitionName)")
        page.go_forward()
        page.wait_for_timeout(500)
        assert page.locator("h2").inner_text() == "Mangkuk kobalt"
        done(page)

    page = open_page("Dial")
    dial = page.get_by_role("slider")
    read = lambda: int(dial.get_attribute("aria-valuenow"))
    dial.press("ArrowUp")
    assert read() == 93
    dial.press("End")
    dial.press("ArrowRight")
    assert read() == 100
    dial.press("Home")
    assert read() == 80
    assert style(page, ".dial", "userSelect") == "none"
    box = dial.bounding_box()
    cx, cy, r = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2, box["width"] * .45
    page.mouse.move(cx + r, cy)
    page.mouse.down()
    page.mouse.move(cx + r * .7, cy + r * .7, steps=6)
    page.mouse.move(cx, cy + r, steps=6)
    page.mouse.up()
    assert 86 <= read() <= 88, read()
    page.mouse.move(cx - r, cy)
    assert read() <= 88
    done(page)

    page = open_page("Ring")
    start = style(page, ".ring svg", "rotate")
    scroll(page, 400)
    assert style(page, ".ring svg", "rotate") != start
    done(page)
    for motion in ("no-preference", "reduce"):
        page = open_page("Flood", reduced_motion=motion)
        page.evaluate("(() => { window.runs = 0; const go = document.startViewTransition.bind(document);"
                      "document.startViewTransition = f => { runs++; return go(f) } })()")
        first = style(page, ".flood", "backgroundColor")
        page.get_by_label("Terasi").focus()
        page.keyboard.press("ArrowDown")
        page.wait_for_timeout(200)
        page.keyboard.press("ArrowDown")  # a second choice interrupts the first
        page.wait_for_timeout(900)
        assert page.get_by_label("Ijo").is_checked() and style(page, ".flood", "backgroundColor") == "rgb(143, 185, 62)" != first
        assert page.evaluate("runs") == (2 if motion == "no-preference" else 0)
        done(page)
    page = open_page("Flood", java_script_enabled=False)
    page.get_by_label("Matah").check()
    page.wait_for_timeout(100)
    assert style(page, ".flood", "backgroundColor") == "rgb(243, 223, 200)"
    done(page)

    for options, pinned in (({}, True), ({"reduced_motion": "reduce"}, False), ({"viewport": {"width": 800, "height": 360}}, False)):
        page = open_page("Plates", **options)
        assert (style(page, ".plates article", "position") == "sticky") == pinned, options
        scroll(page, 1200)
        tops = page.eval_on_selector_all(".plates article", "n => n.map(x => Math.round(x.getBoundingClientRect().top))")
        assert not pinned or (tops[0] == 0 and tops[1] == 0 and tops[2] > 0), tops
        done(page)
    page = open_page("Spoken line")
    inks = "n => n.map(x => getComputedStyle(x).color)"
    first = page.eval_on_selector_all(".spoken span", inks)
    assert set(first) == {"rgb(178, 86, 111)"}, first
    scroll(page, 480)
    middle = page.eval_on_selector_all(".spoken span", inks)
    assert middle[0] == "rgb(74, 15, 36)" and middle[-1] == "rgb(178, 86, 111)", middle
    scroll(page, 960)
    assert set(page.eval_on_selector_all(".spoken span", inks)) == {"rgb(74, 15, 36)"}
    done(page)
    page = open_page("Spoken line", reduced_motion="reduce")
    assert set(page.eval_on_selector_all(".spoken span", inks)) == {"rgb(74, 15, 36)"}
    assert page.locator(".spoken").evaluate("n => n.offsetHeight") < 1000
    done(page)

    for size in ({"width": 1280, "height": 800}, {"width": 360, "height": 740}, {"width": 390, "height": 844}):
        page = open_page("Held object", viewport=size)
        spots, grounds = set(), set()
        for step in range(3):
            scroll(page, step * size["height"])
            box, ground, clash = page.evaluate("""() => {
              const r = document.querySelector('.held .thing').getBoundingClientRect(), s = document.querySelector('.held svg').getBoundingClientRect()
              const mid = [s.x + s.width / 2, s.y + s.height / 2], half = document.querySelector('.held svg').clientWidth / 2
              const words = [...document.querySelectorAll('.held h3, .held p')].flatMap(n => { const q = document.createRange(); q.selectNodeContents(n); return [...q.getClientRects()] })
              const hit = words.filter(w => Math.hypot(Math.max(w.left - mid[0], 0, mid[0] - w.right), Math.max(w.top - mid[1], 0, mid[1] - w.bottom)) < half - 1)
              return [[Math.round(r.x), Math.round(r.y)].join(), getComputedStyle(document.elementsFromPoint(4, 4).find(n => n.localName === 'article')).backgroundColor, hit.length]
            }""")
            spots.add(box)
            grounds.add(ground)
            assert not clash, (size, step, "the object covers words")
        assert len(spots) == 1 and len(grounds) == 3, (size, spots, grounds)
        done(page)

    enlarge = runpy.run_path(str(root / "skills/rupa/scripts/responsive.py"))["inspect_large_text"]
    for name in blocks:
        page = open_page(name)
        result = enlarge(page)
        assert not result["overflow"] and not result["past"], (name, result)
        done(page)
    # Every ink in the color recipes stays readable on its own field.
    probe = (root / "skills/rupa/scripts/measure-design.js").read_text(encoding="utf8")
    for name in ("Repaint", "Flood", "Plates", "Spoken line", "Held object"):
        page = open_page(name)
        for choice in range(max(1, page.locator("input").count())):
            if page.locator("input").count():
                page.locator("input").nth(choice).check()
                page.wait_for_timeout(800)
            codes = {s["code"] for s in page.evaluate(probe)["signals"]}
            assert not {"weak-contrast", "unasked-gradient"} & codes, (name, choice, codes)
        done(page)
    browser.close()
print("11 recipes: behavior, keyboard, reduced motion, no-script and 360px checks passed")
