"""Optional offline RSVP checks. Run with Playwright and Chromium installed."""
from os import getenv
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=getenv("CHROMIUM_PATH"))
    page = browser.new_page(offline=True, reduced_motion="reduce")
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    for width in (360, 390, 768, 1366, 1440, 1920):
        page.set_viewport_size({"width": width, "height": 850})
        page.goto((root / "examples/rsvp.html").as_uri())
        page.locator("button").click()
        assert page.locator("form:invalid").count() == 1
        page.get_by_label("Ya, aku hadir").check()
        page.locator("select").select_option("2")
        page.locator("button").press("Enter")
        assert "2 orang" in page.locator("output").inner_text()
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        if width in (390, 1366):
            (root / "dist").mkdir(exist_ok=True)
            page.screenshot(path=root / f"dist/{width}.png", full_page=True)
        page.get_by_label("Maaf, belum bisa hadir").check()
        assert page.locator("select").is_disabled()
        assert page.locator("select").is_hidden()
        page.locator("button").click()
        assert "Belum bisa" in page.locator("output").inner_text()
        page.goto((root / "examples/program.html").as_uri())
        for label, total in [("Studio B", 1), ("Studio A", 2), ("Semua", 3)]:
            page.get_by_role("button", name=label).click()
            assert page.locator("article:visible").count() == total
            assert page.locator("output").inner_text() == f"{total} pemutaran"
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        if width in (390, 1366):
            page.screenshot(path=root / f"dist/program-{width}.png", full_page=True)
        assert not errors, errors
        print(width, "OK")
    browser.close()
