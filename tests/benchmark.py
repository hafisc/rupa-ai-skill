"""Prepare paired tasks for human evaluation. Does not call a model or score itself."""
from pathlib import Path
import json
import random
import sys

root = Path(__file__).resolve().parents[1]
briefs = json.loads((root / "docs/briefs.json").read_text())
assert len(briefs) == len({b[0] for b in briefs}) == 10
assert all(len(b) == 3 and all(b) for b in briefs)
out = root / "dist/benchmark" / str(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
out.mkdir(exist_ok=False, parents=True)
rng = random.Random(int(out.name))
assignments, reviews = [], []
for name, prompt, check in briefs:
    for repeat in range(1, 4):
        modes = ["baseline", "rupa"]
        rng.shuffle(modes)
        for letter, mode in zip("AB", modes):
            code = f"{name}-{repeat}-{letter}"
            assignments.append({"id": code, "mode": mode, "prompt": prompt})
            reviews.append({"id": code, "criterion": check, "evidence": None,
                            "blockers": None, "ratings": None})
for filename, records in [("operator",assignments),("reviewer",reviews)]:
    (out / f"{filename}.json").write_text(json.dumps(records, indent=2)+"\n")
print("Prepared", len(reviews), "unscored assignments in", out)
