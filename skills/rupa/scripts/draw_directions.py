"""Draw three unlike starting directions from references/directions.md. Same words, same draw."""
from hashlib import sha256
from pathlib import Path
import re
import sys

TABLES = ("Page form", "What is largest in the first view", "Color spread", "Ground family", "Main gesture")


def options():
    text = (Path(__file__).resolve().parents[1] / "references/directions.md").read_text(encoding="utf8")
    found = {}
    for title in TABLES:
        body = text.split(f"### {title}\n", 1)[1].split("\n#", 1)[0]
        rows = re.findall(r"^\| (.+?) \| (.+?) \|$", body, re.M)[1:]
        found[title] = [f"{name} ({note[0].lower() + note[1:]})" for name, note in rows]
    return found


def draw(words, count=3):
    # Repeated words count once, so adding a name the sentence already holds changes nothing.
    seed = " ".join(dict.fromkeys(re.findall(r"\w+", words.casefold())))
    if not seed:
        raise ValueError("Give the request or the project name")
    # Sorting by hash gives the same draw on every system and Python version.
    picks = {title: sorted(rows, key=lambda row: sha256(f"{seed}|{title}|{row}".encode()).hexdigest())[:count]
             for title, rows in options().items()}
    return [{title: picks[title][n] for title in TABLES} for n in range(count)]


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit('Usage: draw_directions.py "request and name"')
    for number, direction in enumerate(draw(" ".join(sys.argv[1:])), 1):
        print(f"Direction {number}")
        for title, value in direction.items():
            print(f"  {title}: {value}")
