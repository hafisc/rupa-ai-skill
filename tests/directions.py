"""The drawn directions must be stable, unlike each other and spread over every option."""
from collections import Counter
from pathlib import Path
import runpy
import subprocess
import sys

script = Path(__file__).resolve().parents[1] / "skills/rupa/scripts/draw_directions.py"
kit = runpy.run_path(str(script))
draw, options, titles = kit["draw"], kit["options"](), kit["TABLES"]
assert [len(options[t]) for t in titles] == [14, 10, 6, 13, 8], {t: len(options[t]) for t in titles}
assert draw("Kedai kopi, Sela!") == draw("kedai  KOPI sela")
assert draw("bikin web kedai kopi Sela") == draw("bikin web kedai kopi Sela, Sela")
seen = {t: Counter() for t in titles}
firsts = Counter()
for number in range(600):
    drawn = draw(f"usaha nomor {number}")
    for title in titles:
        values = [d[title] for d in drawn]
        assert len(set(values)) == 3, values
        seen[title].update(values)
    firsts[tuple(drawn[0].values())] += 1
for title in titles:
    share = 600 * 3 / len(options[title])
    assert set(seen[title]) == set(options[title]), title
    assert all(share * .7 < n < share * 1.3 for n in seen[title].values()), seen[title]
assert max(firsts.values()) <= 4, firsts.most_common(3)
try:
    draw(" !? ")
except ValueError:
    pass
else:
    raise AssertionError("Empty request accepted")
out = subprocess.run([sys.executable, str(script), "bikin web", "Lumba"], capture_output=True, text=True, encoding="utf8", check=True).stdout
assert out.count("Direction ") == 3 and out.count("Page form:") == 3
assert subprocess.run([sys.executable, str(script)], capture_output=True).returncode
print("Directions: stable, never repeated within a draw, every option used evenly")
