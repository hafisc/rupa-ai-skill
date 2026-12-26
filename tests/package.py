"""Build and verify the reproducible distribution. Run with Python 3.10+."""
from hashlib import sha256
import json
from pathlib import Path
import re
from zipfile import ZipFile, ZipInfo

root = Path(__file__).resolve().parents[1]
skill = root / "skills/rupa"
version = (root / "VERSION").read_text().strip()
assert re.fullmatch(r"(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*)){2}", version)
archive = root / f"packages/rupa-{version}.zip"
instructions = (skill / "SKILL.md").read_text(encoding="utf8")
assert instructions.startswith("---\nname: rupa\ndescription: ")
assert len(instructions.split("---\n", 2)) == 3
assert len(instructions.splitlines()) < 100
refs = sorted((skill / "references").glob("*.md"))
for ref in refs:
    assert f"(references/{ref.name})" in instructions, ref
market = json.loads((root / ".claude-plugin/marketplace.json").read_text(encoding="utf8"))
entry, = market["plugins"]
assert (entry["name"], entry["version"]) == ("rupa", version), "marketplace version must match VERSION"
assert (root / entry["source"]).resolve() == skill.resolve()
for filename in ("README.md", "README.id.md"):
    guide = (root / filename).read_text(encoding="utf8")
    assert archive.name in guide and "/plugin install rupa --marketplace " in guide
    assert not any(key in guide.lower() for key in ("docs/rsvp", "docs/program", "examples/", "laras & bima"))
    assert set(re.findall(r"!\[.*?\]\((.*?)\)", guide)) <= {"docs/rupa.png"}
scripts = [skill / "scripts" / name for name in
           ("inspect-layout.js", "inspect-page.js", "measure-design.js", "responsive.py", "check_project.py",
            "scan_security.py", "render-motion.mjs", "motion_sound.py")]
starter = [skill / "assets/motion-starter" / name for name in ("index.html", "engine.js", "scene.js")]
files = [*scripts, *starter, skill/"SKILL.md", skill/"agents/openai.yaml", skill/"LICENSE", *refs]
assert (skill / "LICENSE").read_bytes() == (root / "LICENSE").read_bytes()
assert all(p.is_file() and not p.is_symlink() and p.stat().st_size
           and p.resolve().is_relative_to(skill.resolve()) for p in files)
assert set(files) == {p for p in skill.rglob("*") if p.is_file() and "__pycache__" not in p.parts}, "unlisted file in the skill folder"
archive.parent.mkdir(exist_ok=True)
with ZipFile(archive, "w") as output:
    for path in sorted(files):
        info = ZipInfo(path.relative_to(skill.parent).as_posix())
        info.create_system = 3
        info.external_attr = 0o100644 << 16
        output.writestr(info, path.read_bytes())
with ZipFile(archive) as result:
    assert result.testzip() is None
    assert len(files) == len(result.namelist())
    assert {p.relative_to(skill.parent).as_posix() for p in files} == set(result.namelist())
    for path in files:
        assert result.read(path.relative_to(skill.parent).as_posix()) == path.read_bytes()
archive.with_suffix(".zip.sha256").write_bytes(
    (sha256(archive.read_bytes()).hexdigest() + "  " + archive.name + "\n").encode())
print(archive.name, len(files), "files OK")

for doc in [*root.glob("*.md"), *root.glob("docs/*.md"), *skill.rglob("*.md"), root/"examples/README.md"]:
    for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf8")):
        if not link.startswith(("https://", "#")):
            assert (doc.parent / link.split("#")[0]).exists(), (doc, link)
