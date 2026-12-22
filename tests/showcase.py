"""Render both viewport sizes directly from the examples for offline fixture comparison."""
from os import getenv
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
stage = root / "dist/stage.html"
stage.parent.mkdir(exist_ok=True)
with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=getenv("CHROMIUM_PATH"))
    page = browser.new_page(offline=True, viewport={"width": 1600, "height": 978})
    for name, background in [("rsvp", "#d2cbbc"), ("program", "#403533")]:
        stage.write_text(f"""<!doctype html><style>
        body{{margin:0;background:{background};height:100vh;display:flex;
        gap:46px;justify-content:center;align-items:center}}
        iframe{{border:0;box-shadow:0 20px 42px #100a032f;border-radius:12px}}
        iframe+iframe{{border-radius:34px;outline:7px solid #19191a}}
        </style>
        <iframe src="../examples/{name}.html" width="1050" height="820"></iframe>
        <iframe src="../examples/{name}.html" width="390" height="850"></iframe>""")
        page.goto(stage.as_uri())
        for frame in page.frames[1:]:
            if name == "rsvp":
                frame.get_by_label("Ya, aku hadir").check()
            else:
                frame.locator("article button").first.click()
            frame.evaluate("document.fonts.ready")
            frame.evaluate("document.activeElement.blur()")
            frame.evaluate("scrollTo(0,0)")
        page.screenshot(path=root / f"docs/{name}.jpg", quality=93)
    browser.close()
