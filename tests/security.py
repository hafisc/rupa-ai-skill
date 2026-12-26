"""Each rule must catch its unsafe sample, ignore the safe version and never print the matched value."""
import json
from pathlib import Path
import runpy
import subprocess
import sys
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parents[1]
script = root / "skills/rupa/scripts/scan_security.py"
module = runpy.run_path(str(script))
MARK = "Zq9" + "MarkerValue77"  # joined at runtime so this file holds no secret-shaped literal

UNSAFE = {
    "private-key": ("key.sh", "-----BEGIN " + "RSA PRIVATE KEY-----\n" + MARK),
    "provider-key": ("pay.js", "const k = '" + "sk_live_" + MARK * 2 + "'"),
    "hardcoded-secret": ("db.php", "'password' => '" + MARK + "',"),
    "public-env-secret": ("client.ts", "const s = import.meta.env.VITE_STRIPE_SECRET"),
    "tls-check-disabled": ("http.py", "requests.get(url, verify=False)"),
    "sql-assembled": ("find.php", '$q = "SELECT * FROM users WHERE id = $id";'),
    "shell-from-input": ("run.py", "subprocess.run(cmd, shell=True)"),
    "dynamic-code": ("calc.js", "const r = eval(input)"),
    "raw-html": ("note.vue", '<p v-html="note"></p>'),
    "unsafe-deserialize": ("load.py", "data = pickle.loads(body)"),
    "open-cors": ("app.py", "app.add_middleware(CORSMiddleware, allow_origins=['*'])"),
    "token-in-web-storage": ("login.js", "localStorage.setItem('access_token', t)"),
    "token-in-plain-app-storage": ("login.tsx", "await AsyncStorage.setItem('token', t)"),
    "csrf-disabled": ("views.py", "@csrf_exempt\ndef pay(request): ..."),
    "mass-assignment": ("User.php", "protected $guarded = [];"),
    "weak-password-hash": ("auth.php", "$h = md5($password);"),
    "debug-enabled": ("settings.py", "DEBUG = True"),
    "cleartext-traffic": ("AndroidManifest.xml", '<application android:usesCleartextTraffic="true">'),
    "webview-bridge": ("Web.kt", 'view.addJavascriptInterface(Bridge(), "app")'),
    "unpinned-action": (".github/workflows/ci.yml", "      - uses: someone/deploy@v2"),
    "env-file-exposed": (".env", "APP_NAME=demo"),
}
SAFE = {
    "db.php": "'password' => env('DB_PASSWORD'),",
    "find.php": "$q = $db->prepare('SELECT * FROM users WHERE id = ?'); $label = 'Select a seat from the map';",
    "find.py": 'cursor.execute("SELECT * FROM seats WHERE id = %s", (seat,))',
    "find.js": "await sql.query('SELECT * FROM seats WHERE id = $1', [id])",
    "run.py": "subprocess.run(['git', 'status'], check=True)\nconfig = yaml.load(f, Loader=yaml.SafeLoader)",
    "note.vue": "<p>{{ note }}</p>",
    "login.js": "localStorage.setItem('theme', 'dark'); page.evaluate(source); const password = ''",
    "User.php": "protected $fillable = ['name']; User::create($request->validated());",
    "auth.php": "$h = password_hash($password, PASSWORD_ARGON2ID); $etag = md5($body);",
    "settings.py": "DEBUG = env.bool('DEBUG', False)\nCORS_ALLOWED_ORIGINS = ['https://example.org']",
    ".github/workflows/ci.yml": "      - uses: actions/checkout@v5\n      - uses: someone/deploy@" + "a" * 40,
    ".env.example": "API_KEY='replace-this-value'\nSTRIPE_SECRET='your-key-here'",
}
assert {r[0] for r in module["RULES"]} | {"env-file-exposed"} == set(UNSAFE), "every rule needs a sample"


def run(files, *flags):
    with TemporaryDirectory() as temp:
        subprocess.run(["git", "init", "-q", temp], check=True)
        for name, body in files.items():
            path = Path(temp) / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(body, encoding="utf8")
        subprocess.run(["git", "add", "-f", "."], cwd=temp, check=True, stderr=subprocess.DEVNULL)
        done = subprocess.run([sys.executable, str(script), temp, *flags], capture_output=True, text=True)
        return done.returncode, done.stdout, json.loads(done.stdout)


# One repository per file name would be slow, so give each rule its own folder.
code, raw, report = run({(name if name.startswith(".github") else f"{rule}/{name}"): body
                         for rule, (name, body) in UNSAFE.items()}, "--fail-on", "high")
found = {}
for item in report["findings"]:
    found.setdefault(item["file"].split("/")[0], set()).add(item["rule"])
for rule in UNSAFE:
    assert rule in found.get(".github" if rule == "unpinned-action" else rule, set()), (rule, found)
assert code == 1 and MARK not in raw
assert [i["severity"] for i in report["findings"]] == sorted(
    (i["severity"] for i in report["findings"]), key=["high", "medium", "low"].index)

code, _, report = run(SAFE, "--fail-on", "low")
assert code == 0 and not report["findings"], report["findings"]

# New files count before the first commit and without git. Ignored files do not.
with TemporaryDirectory() as temp:
    place = Path(temp)
    (place / "find.php").write_text(UNSAFE["sql-assembled"][1], encoding="utf8")
    (place / ".env").write_text("APP_NAME=demo", encoding="utf8")
    (place / "node_modules").mkdir()
    (place / "node_modules/x.js").write_text("eval(input)", encoding="utf8")
    outside = {f["rule"] for f in module["scan"](place)["findings"]}
    subprocess.run(["git", "init", "-q", temp], check=True)
    assert outside == {f["rule"] for f in module["scan"](place)["findings"]} == {"sql-assembled", "env-file-exposed"}
    (place / ".gitignore").write_text(".env\n", encoding="utf8")
    assert {f["rule"] for f in module["scan"](place)["findings"]} == {"sql-assembled"}
# An installed copy of the skill must not report its own pattern list.
assert not [f for f in module["scan"](root)["findings"] if f["file"].endswith("scan_security.py")]
with TemporaryDirectory() as temp:
    assert subprocess.run([sys.executable, str(script), temp], capture_output=True).returncode == 2

result = module["scan"](root)
assert not [f for f in result["findings"] if f["severity"] == "high" and not f["file"].startswith("tests/")], result
print(len(UNSAFE), "rules catch their unsafe sample, safe code stays quiet, values stay private")
