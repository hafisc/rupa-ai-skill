"""The measuring helper must name both template waves, stay quiet on a deliberate page and never return copy."""
import os
from pathlib import Path

from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
probe = (root / "skills/rupa/scripts/measure-design.js").read_text(encoding="utf8")
HEAD = '<!doctype html><html lang="en"><title>t</title><style>*{box-sizing:border-box}body{margin:0}'
card = '<div class="card"><svg width="20" height="20"></svg><h3>PRIVATE fast</h3><p>PRIVATE text about nothing at all.</p></div>'
FIRST = HEAD + """body{background:#fff;color:#111;font-family:Inter,sans-serif;text-align:center}
  h1{font-size:52px;background:linear-gradient(90deg,#6366f1,#8b5cf6);-webkit-background-clip:text;color:transparent}
  .badge{font-size:12px;text-transform:uppercase}.hero{padding:80px;background:linear-gradient(#ede9fe,#8b5cf6)}
  a{display:inline-block;padding:10px 24px;border-radius:999px;background:#6366f1;color:#fff}
  .row{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;padding:40px}
  .card{height:180px;border-radius:16px;box-shadow:0 4px 20px #0002;padding:24px}</style>
  <div class="hero"><p class="badge">New release</p><h1>PRIVATE Ship faster</h1><a>Go</a> <a>More</a> <a>Try</a> <a>Buy</a></div>""" + "".join(
    f'<p class="badge">Features</p><h2>PRIVATE Everything</h2><div class="row">{card * 3}</div>' for _ in range(3))
SECOND = HEAD + """body{background:#f4f1ea;color:#1f1e1c;font-family:Georgia,serif}h1{font:400 90px/1 'Playfair Display',serif}
  a{color:#d97757}.k{font:12px 'JetBrains Mono',monospace;letter-spacing:.1em;text-transform:uppercase}</style>
  <p class="k">01 The craft of calm things</p><h1>Made with <em>care</em> and time</h1>
  <p>We work slowly in a small room by the river, and every piece leaves the bench only when the person who made it is ready to let it go.</p>
  <p class="k">02 What we believe in here</p><h2>Slow is good</h2><p class="k">03 Notes from the long table</p><h2>Our story</h2>
  <a href="#a">Read more →</a> <a href="#b">See work →</a> <a href="#c">Visit us →</a> <a href="#d">Write →</a>"""
CHOSEN = HEAD + """body{background:#f3c3cb;color:#b3170f;font-family:Archivo,sans-serif}h1{margin:0;font:400 19vw/.8 Bayon,Impact,sans-serif}
  table{width:100%;font-size:20px}td{padding:12px;border-top:2px solid}</style>
  <h1>Walkies</h1><p>Two walks a day in Prahran, rain included.</p>
  <table><tr><td>Morning loop</td><td>45 min</td></tr><tr><td>Beach run</td><td>90 min</td></tr></table><button>Book Tuesday</button>"""

with sync_playwright() as driver:
    launch = {"executable_path": os.environ["CHROMIUM_PATH"]} if os.getenv("CHROMIUM_PATH") else {}
    browser = driver.chromium.launch(**launch)
    page = browser.new_page(viewport={"width": 1440, "height": 900}, offline=True)

    def measure(html, options=None):
        page.set_content(html)
        before = page.content()
        result = page.evaluate(probe, options) if options else page.evaluate(probe)
        assert page.content() == before and "PRIVATE" not in str(result)
        return result, {s["code"] for s in result["signals"]}

    result, codes = measure(FIRST, {"expressive": True})
    assert {"default-sans-throughout", "violet-gradient", "gradient-text", "eyebrow-habit", "all-pills", "twin-card-rows",
            "one-radius-boxes", "mostly-centered", "timid-display"} <= codes, codes
    assert result["layout"]["twinRows"] == 3 and result["type"]["display"]["family"] == "Inter"
    _, codes = measure(FIRST)
    assert "timid-display" not in codes
    result, codes = measure(SECOND)
    assert {"cream-serif-clay", "italic-accent-word", "eyebrow-habit", "mono-as-decoration", "arrow-suffixes"} <= codes, codes
    assert "violet-gradient" not in codes and result["color"]["canvas"] == "#f4f1ea"
    result, codes = measure(CHOSEN, {"expressive": True})
    assert not codes, codes
    assert result["type"]["display"]["vw"] == 19 and result["color"]["canvas"] == "#f3c3cb"
    dark = HEAD + "body{background:#120a10;color:#eee}b{color:#c6ff00}i{display:block;height:60px}</style><p>PRIVATE night <b>shift</b></p><i></i><i></i>"
    assert "dark-single-neon" in measure(dark)[1]
    woven = dark.replace("</style>", "i::before{content:'';display:block;height:60px;background:linear-gradient(90deg,#e8b23a,#4fa394,#e8768a,#7f9fd6)}</style>")
    assert "dark-single-neon" not in measure(woven)[1]
    assert measure("<!doctype html><title>empty</title>")[0]["type"]["display"] is None
    browser.close()
print("Both template waves named, deliberate page clean, empty page safe, copy stays private")
