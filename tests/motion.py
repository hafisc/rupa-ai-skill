"""The film kit must draw the same picture for the same time, refuse broken scenes and deliver picture and sound together."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import playwright

root = Path(__file__).resolve().parents[1] / "skills/rupa"
driver = Path(playwright.__file__).parent / "driver"
node = shutil.which("node") or str(next(driver.glob("node*")))
ffmpeg = os.getenv("FFMPEG") or shutil.which("ffmpeg")
if not ffmpeg:
    try:
        import imageio_ffmpeg
        ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        sys.exit("ffmpeg is required: put it on PATH, set FFMPEG or pip install imageio-ffmpeg")

with tempfile.TemporaryDirectory() as folder:
    film = Path(folder).resolve() / "film"
    shutil.copytree(root / "assets/motion-starter", film)
    module = film / "node_modules/playwright"
    module.mkdir(parents=True)
    (module / "index.js").write_text(f"module.exports = require({json.dumps(str(driver / 'package'))})", encoding="utf8")

    def render(*args, ok=True):
        done = subprocess.run([node, str(root / "scripts/render-motion.mjs"), str(film), *map(str, args)], capture_output=True,
                              text=True, encoding="utf8", timeout=120, env={**os.environ, "FFMPEG": ffmpeg})
        assert (done.returncode == 0) == ok, (args, done.stdout, done.stderr)
        return done.stdout + done.stderr

    # Same time, different order, separate browsers: identical bytes.
    times, shots = (.5, .75, 1.9, 3.2, 3.99), film / "out/photo"
    render("photo", *times)
    before = {p.name: p.read_bytes() for p in shots.iterdir()}
    render("photo", *reversed(times))
    assert before == {p.name: p.read_bytes() for p in shots.iterdir()} and len(set(before.values())) == len(times)

    assert "8 frames" in render("sheet", .5) and (film / "out/sheet.jpg").stat().st_size > 10_000
    render("cues")
    cues = json.loads((film / "cues.json").read_text(encoding="utf8"))
    assert cues["length"] == 4 and all(0 <= c["at"] < 4 for c in cues["cues"])

    def sound(target, data=None, ok=True):
        source = film / "cues.json"
        if data:
            source = film / "other.json"
            source.write_text(json.dumps(data), encoding="utf8")
        done = subprocess.run([sys.executable, str(root / "scripts/motion_sound.py"), str(source), str(film / target)], capture_output=True, text=True)
        assert (done.returncode == 0) == ok, done.stderr
        return done.stderr

    sound("a.wav")
    sound("b.wav")
    assert (film / "a.wav").read_bytes() == (film / "b.wav").read_bytes()
    with wave.open(str(film / "a.wav")) as track:
        assert (track.getnchannels(), track.getframerate(), track.getnframes()) == (2, 48000, 192000)
    every = ["whoosh", "pop", "click", "key", "thud", "chime", "rise"]
    sound("all.wav", {"length": 4, "cues": [{"sound": s, "at": i / 2, "step": i} for i, s in enumerate(every)]})
    assert "unknown sound" in sound("no.wav", {"length": 4, "cues": [{"sound": "airhorn", "at": 1}]}, ok=False)
    assert "at must be" in sound("no.wav", {"length": 4, "cues": [{"sound": "pop", "at": 9}]}, ok=False)

    render("video", "--fps", 10, "--blur", 2, "--sound", "a.wav", "--name", "test")
    facts = subprocess.run([ffmpeg, "-hide_banner", "-i", str(film / "out/test.mp4")], capture_output=True, text=True).stderr
    assert re.search(r"Duration: 00:00:0(4\.0|3\.9)", facts) and "1080x1920" in facts and "Audio: aac" in facts, facts

    render("video", "--name", "../outside", ok=False)
    render("video", "--fps", 0, ok=False)
    scene = (film / "scene.js").read_text(encoding="utf8")
    (film / "scene.js").write_text(scene.replace("function draw(t) {", "function draw(t) {\n  if (t > 1) missing()"), encoding="utf8")
    assert "missing" in render("photo", 2, ok=False)
    (film / "scene.js").write_text(scene, encoding="utf8")
    page = (film / "index.html").read_text(encoding="utf8")
    (film / "index.html").write_text(page.replace('<div id="piece">', '<img src="../secret.png" alt=""><div id="piece">'), encoding="utf8")
    render("photo", 1, ok=False)
print("Film kit: order-independent frames, repeatable sound, 4 s video with audio, broken scenes refused")
