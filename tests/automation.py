"""Local controls for the browser and project checkers. No external traffic."""
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys
from tempfile import TemporaryDirectory

from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
scripts = root / "skills/rupa/scripts"
helpers = runpy.run_path(str(scripts/"responsive.py"))
scan, enlarge = helpers["inspect_widths"], helpers["inspect_large_text"]
with TemporaryDirectory() as temp:
    folder = Path(temp)
    def project():
        return json.loads(subprocess.check_output(
            [sys.executable, scripts/"check_project.py", folder]))["review"]
    subprocess.run(["git","init","-q",temp], check=True)
    for name in (".env", "package.json", "node_modules/demo/index.js"):
        path = folder / name
        path.parent.mkdir(exist_ok=True, parents=True)
        path.touch()
    subprocess.run(["git","add","-f","."], cwd=temp, check=True)
    assert len(project()) == 5
    subprocess.run(["git","rm","-qr","--cached",".env","node_modules"], cwd=temp, check=True)
    for name in ("README.md","test_order.py","package-lock.json",".env.example"):
        (folder/name).touch()
        subprocess.run(["git","add","-f",name], cwd=temp, check=True)
    assert project() == []
    print("Project checks passed on both fixtures")

with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
    page = browser.new_page(offline=True)
    original = page.viewport_size
    page.set_content("""<!doctype html><html><body>
        <h3>PRIVATE</h3><a href="#missing">Link</a><button aria-controls="absent">Open</button>
        <img src="data:image/png;base64,AAAA">
        <div style="width:550px;height:12px"></div></body></html>""")
    opts = {"publicPage": True, "tokens": ["--ink"]}
    reports = scan(page, [360, 800], opts)
    codes = [{i["code"] for i in r["page"]["findings"]} for r in reports]
    assert {"unresolved-root-token", "missing-alt", "unavailable", "page-overflow",
            "missing-lang", "heading-order", "fragment-review", "missing-aria-controls",
            "canonical-review", "description-review", "viewport-review"} <= codes[0]
    assert "page-overflow" not in codes[1]
    assert "PRIVATE" not in str(reports)
    assert not any(i["area"] == "seo" for i in scan(page,[360])[0]["page"]["findings"])
    try:
        scan(page, [360, -1])
    except ValueError:
        assert page.viewport_size == original
    else:
        raise AssertionError("Invalid width accepted")
    page.set_content("""<!doctype html><html lang="id"><title>Katalog</title>
      <meta name="viewport" content="width=device-width,initial-scale=1">
      <meta name="description" content="Katalog uji">
      <link rel="canonical" href="https://example.org/">
      <style>:root{--ink:#101010}a{display:block;min-height:44px}</style>
      <main><h1 id="catalog">Produk</h1><a href="#catalog">Katalog</a></main></html>""")
    for result in scan(page, options=opts):
        assert not result["page"]["findings"] and not result["layout"]["issues"], result
    assert page.viewport_size == original
    # A row that cannot wrap, the same row repaired, and text that ignores the reader's size.
    row = '<!doctype html><html lang="id"><style>body{margin:0}nav{display:flex;%s}a{font-size:%s;white-space:nowrap}i{position:absolute;width:4px;height:1px;overflow:hidden;white-space:nowrap}</style><i>PRIVATE words that only a screen reader should ever announce to people</i><nav><a>PRIVATE menu one</a><a>PRIVATE menu two</a></nav></html>'
    for css, size, wide, grew in (("", "1rem", True, 1), ("flex-wrap:wrap", "1rem", False, 1), ("", "16px", False, 0)):
        page.set_content(row % (css, size))
        before = page.content()
        result = enlarge(page)
        assert (result["overflow"] > 0, bool(result["past"]), result["grew"]) == (wide, wide, grew), result
        assert page.content() == before and page.viewport_size == original and "PRIVATE" not in str(result)
    page.set_content('<!doctype html><html lang="id"><p>Short</p><aside style="overflow:hidden"><b style="display:block;width:900px;height:9px"></b></aside><section><div style="width:15rem;height:9px"></div></section></html>')
    result = enlarge(page)
    assert result["overflow"] and [page.locator(s).evaluate("n => n.localName") for s in result["past"]] == ["div"], result
    page.set_content('<!doctype html><html lang="id"><h2 style="font-size:4rem">Pertanggungjawaban</h2></html>')
    result = enlarge(page)
    assert result["overflow"] and [page.locator(s).evaluate("n => n.localName") for s in result["past"]] == ["h2"], result
    for name in ("rsvp", "program"):
        page.goto((root / "examples" / (name+".html")).as_uri())
        for result in scan(page,[320,360,390,768,921,1050,1366,1440,1920]):
            assert not result["layout"]["issues"] and not result["page"]["findings"], result
    print("Broken and corrected DOM, private scope, restoration and 18 demo views passed")
    browser.close()
