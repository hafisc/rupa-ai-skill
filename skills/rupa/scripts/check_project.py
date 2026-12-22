"""Report structural review hints from tracked paths. No writes or network."""
import argparse
import json
import subprocess
from pathlib import Path


def inspect(root):
    def tracked(*args):
        return subprocess.check_output(
            ["git", "-C", str(root), *args], stderr=subprocess.DEVNULL
        )
    if tracked("rev-parse", "--show-prefix").strip():
        raise ValueError("Select the project root")
    paths = [Path(raw.decode("utf8", "surrogateescape"))
             for raw in tracked("ls-files", "-z").split(b"\0") if raw]
    names = {p.name.lower() for p in paths}
    checks = {
        "readme-review": not any(p.name.lower().startswith("readme") for p in paths if len(p.parts) == 1),
        "tests-review": not any(
            {"test", "tests", "__tests__", "spec"} & set(p.parts) or
            any(s in p.name for s in (".spec.", ".test.", "test_", "_test."))
            for p in paths),
        "environment-file-review": any(
            (name == ".env" or name.startswith(".env.")) and
            not name.endswith((".example", ".sample", ".template", ".dist"))
            for name in names),
        "generated-dependency-review": any("node_modules" in p.parts for p in paths),
        "node-lock-review": "package.json" in names and not names.intersection(
            {"package-lock.json", "yarn.lock", "pnpm-lock.yaml", "bun.lock", "bun.lockb", "npm-shrinkwrap.json"}),
    }
    return {"tracked": len(paths), "review": [key for key, issue in checks.items() if issue]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    try:
        print(json.dumps(inspect(parser.parse_args().root.resolve())))
    except (OSError, ValueError, subprocess.CalledProcessError):
        parser.error("Expected a readable Git project root and Git on PATH")
