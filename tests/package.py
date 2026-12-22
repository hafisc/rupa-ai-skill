"""Check local links and build a deterministic skill archive."""
from pathlib import Path
import re
from zipfile import ZipFile, ZipInfo

root = Path(__file__).resolve().parents[1]
skill = root / "skills/rupa"
instructions = (skill / "SKILL.md").read_text(encoding="utf8")
assert instructions.startswith("---\nname: rupa\ndescription: ")
assert len(instructions.split("---\n", 2)) == 3
refs = list((skill / "references").glob("*.md"))
assert len(refs) == 9
for ref in refs:
    assert f"(references/{ref.name})" in instructions
for doc in root.rglob("*.md"):
    for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf8")):
        if not link.startswith(("https://", "#")):
            assert (doc.parent / link).exists(), (doc, link)
files = [skill / "SKILL.md", skill / "agents/openai.yaml", skill / "LICENSE", *refs]
assert (skill / "LICENSE").read_bytes() == (root / "LICENSE").read_bytes()
archive = root / "packages/rupa-0.1.0.zip"
archive.parent.mkdir(exist_ok=True)
with ZipFile(archive, "w") as output:
    for path in sorted(files):
        assert path.is_file() and not path.is_symlink() and path.stat().st_size
        assert path.resolve().is_relative_to(skill.resolve())
        info = ZipInfo(path.relative_to(skill.parent).as_posix())
        info.create_system = 3
        info.external_attr = 0o100644 << 16
        output.writestr(info, path.read_bytes())
with ZipFile(archive) as result:
    assert result.testzip() is None
    assert result.read("rupa/SKILL.md") == instructions.encode()
    print(archive.name, len(result.namelist()), "files OK")
