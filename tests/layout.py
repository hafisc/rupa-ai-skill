"""Exercise the distributed helper on failing and repaired local documents."""
from os import getenv
from pathlib import Path
from zipfile import ZipFile

from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
version = (root / "VERSION").read_text().strip()
with ZipFile(root / f"packages/rupa-{version}.zip") as archive:
    inspect = archive.read("rupa/scripts/inspect-layout.js").decode()

with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=getenv("CHROMIUM_PATH"))
    page = browser.new_page(offline=True, viewport={"width": 360, "height": 800})
    page.set_content("""<!doctype html>
        <div id="a" style="width:700px;height:10px"></div><div id="a"></div>
        <input value="PRIVATE" aria-label="Reference">
        <img width="60" height="60" src="data:image/png;base64,AAAA">
        <button style="width:18px;height:18px"></button>
        <button style="width:40px;overflow:hidden;white-space:nowrap">Long label</button>
        <button hidden></button>""")
    before = page.content()
    result = page.evaluate(inspect)
    assert page.content() == before and "PRIVATE" not in str(result)
    assert result["overflow"] > 0
    assert {i["code"] for i in result["issues"]} == {
        "name-review", "duplicate-id", "small-target", "clipped-control",
        "broken-image", "missing-alt",
    }
    for item in result["issues"]:
        assert page.locator(item["selector"]).count() == 1
    print("6 basic issue categories, overflow, selectors, privacy and DOM checks OK")
    page.set_content("""<!doctype html>
        <label style="display:block;height:44px"><input type="checkbox">Delivery</label>
        <button style="height:44px;width:100px" aria-label="Save"></button>
        <button hidden></button>""")
    assert page.evaluate(inspect) == {"width": 360, "overflow": 0, "issues": []}
    bar = '<!doctype html><style>body{margin:0}h1{margin:0;padding-top:%dpx;font:80px/1 sans-serif}nav{position:fixed;inset:auto 0 0;height:90px;background:#000}</style><h1>Title</h1><nav></nav>'
    page.set_content(bar % 710)
    assert [i["code"] for i in page.evaluate(inspect)["issues"]] == ["covered-heading"]
    page.set_content(bar % 600)
    assert not page.evaluate(inspect)["issues"]
    # A tail that lands on the next line, the same heading with room, and a hidden control that shows.
    tail = '<!doctype html><style>body{margin:0}h2{margin:0;font:120px/%s Arial}p{margin:0;font:20px/1.4 Arial}</style><h2>%s</h2><p>PRIVATE words below it</p>'
    for height, word, codes in ((".7", "Byg", ["overlapping-text"]), ("1.2", "Byg", []), (".78", "BAH", [])):
        page.set_content(tail % (height, word))
        before = page.content()
        result = page.evaluate(inspect)
        assert [i["code"] for i in result["issues"]] == codes, (height, word, result)
        assert page.content() == before and "PRIVATE" not in str(result)
    assert not codes
    ghost = '<!doctype html><style>a{display:inline-block;padding:12px}%s</style><a href="#x" hidden>Call us now</a>'
    page.set_content(ghost % "")
    assert [i["code"] for i in page.evaluate(inspect)["issues"]] == ["hidden-but-shown"]
    page.set_content(ghost % "[hidden]{display:none}")
    assert not page.evaluate(inspect)["issues"]
    for name in ("rsvp", "program"):
        for width in (360, 768, 1440):
            page.set_viewport_size({"width": width, "height": 850})
            page.goto((root / "examples" / (name + ".html")).as_uri())
            page.evaluate("document.fonts.ready")
            result = page.evaluate(inspect)
            assert result["overflow"] == 0 and not result["issues"], result
            print(name, width, "OK")
    browser.close()
