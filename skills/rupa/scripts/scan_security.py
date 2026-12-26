"""Point at risky patterns in project text files. Read-only, offline, never prints matched values.

Reads files git tracks plus new files it does not ignore. Without git it reads the whole folder.

Usage: python3 scan_security.py PATH_TO_TRUSTED_PROJECT [--fail-on high]
"""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess

CODE = {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".vue", ".svelte", ".astro", ".php", ".py", ".rb", ".java",
        ".kt", ".kts", ".swift", ".dart", ".go", ".cs", ".html", ".sql"}
CONFIG = {".json", ".yml", ".yaml", ".toml", ".ini", ".env", ".xml", ".plist", ".properties", ".conf", ".tf", ".sh"}
SKIP = {"node_modules", "vendor", "dist", "build", ".next", "Pods", ".venv", "__pycache__"}
PLACEHOLDER = re.compile(
    r"your[-_ ]|example|change[-_ ]?me|placeholder|dummy|xxxx|<[^>]+>|\$\{|\{\{|process\.env|import\.meta|os\.environ|getenv|env\(", re.I)
SQL = r"(?:select\s.+?\sfrom|insert\s+into|update\s.+?\sset|delete\s+from)\s"

# (id, severity, pattern, where, what to check)
RULES = [
    ("private-key", "high", r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----", "all", "Rotate the key and keep it out of git"),
    ("provider-key", "high",
     r"\b(?:AKIA[0-9A-Z]{16}|sk_live_[0-9A-Za-z]{16,}|rk_live_[0-9A-Za-z]{16,}|gh[pousr]_[0-9A-Za-z]{30,}|github_pat_\w{40,}"
     r"|xox[baprs]-[0-9A-Za-z-]{20,}|AIza[0-9A-Za-z_-]{35}|sk-ant-[\w-]{20,}|Mid-server-[\w-]{10,}|SG\.[\w-]{16,}\.[\w-]{16,})",
     "all", "Rotate the credential and load it on the server"),
    ("hardcoded-secret", "high",
     r"""(?i)["']?\b\w*(?:password|passwd|secret|api_?key|access_?token|private_?key)["']?\s*(?:=>|[:=])\s*["'][^"'\s]{8,}["']""",
     "all", "Move to protected configuration"),
    ("public-env-secret", "high", r"\b(?:NEXT_PUBLIC|VITE|EXPO_PUBLIC|REACT_APP|NUXT_PUBLIC|PUBLIC)_\w*(?:SECRET|PRIVATE|PASSWORD|SERVICE_ROLE)\w*",
     "all", "This prefix ships the value to every visitor"),
    ("tls-check-disabled", "high",
     r"rejectUnauthorized\s*:\s*false|verify\s*=\s*False|CURLOPT_SSL_VERIFYPEER\s*(?:,|=>)\s*(?:false|0)|NODE_TLS_REJECT_UNAUTHORIZED\s*=\s*['\"]?0|InsecureSkipVerify\s*:\s*true|badCertificateCallback[^\n]*=>\s*true",
     "code", "Restore certificate checks"),
    ("sql-assembled", "high",
     r"(?i)(?:f[\"']{1,3}" + SQL + r"[^\"'\n]*\{|`" + SQL + r"[^`\n]*\$\{|[\"']" + SQL + r"[^\"'\n]*[\"']\s*(?:\+|\.\s*\$|%\s*[\w(])|\"" + SQL + r"[^\"\n]*\$\w)",
     "code", "Bind parameters"),
    ("shell-from-input", "high",
     r"shell\s*=\s*True|os\.system\(|\bexec(?:Sync)?\(\s*`[^`]*\$\{|(?:shell_exec|passthru|system)\s*\([^)]*\$_(?:GET|POST|REQUEST)",
     "code", "Pass an argument list and validate it"),
    ("dynamic-code", "medium", r"(?<![\w.$])eval\s*\(|new Function\s*\(", "code", "Avoid running text as code"),
    ("raw-html", "medium",
     r"dangerouslySetInnerHTML|\bv-html\s*=|\{@html\b|\.innerHTML\s*=(?!=)|insertAdjacentHTML\(|\{!!|\|\s*safe\b|mark_safe\(|bypassSecurityTrustHtml",
     "code", "Confirm the source is trusted or sanitized"),
    ("unsafe-deserialize", "high", r"\bpickle\.loads?\(|yaml\.load\((?![^)\n]*Safe)|\bunserialize\(\s*\$_|ObjectInputStream\(", "code", "Use a data-only format"),
    ("open-cors", "medium",
     r"""(?i)access-control-allow-origin["']?\s*[:,=]\s*["']?\*|allow_origins\s*=\s*\[\s*["']\*|["']allowed_origins["']\s*=>\s*\[\s*["']\*|origin\s*:\s*(?:true\b|["']\*)|CORS_ALLOW_ALL_ORIGINS\s*=\s*True""",
     "all", "List the known origins, especially with cookies"),
    ("token-in-web-storage", "medium", r"(?i)(?:local|session)Storage\.setItem\(\s*[\"'`][^\"'`]*(?:token|jwt|session|auth)", "code", "Prefer a Secure HttpOnly cookie"),
    ("token-in-plain-app-storage", "medium", r"(?i)(?:AsyncStorage\.setItem|prefs?\.setString|UserDefaults[^\n]*\.set)\([^)\n]*(?:token|password|jwt)", "code", "Use Keychain or Keystore-backed storage"),
    ("csrf-disabled", "medium", r"@csrf_exempt|csrf\(\)\.disable|csrf\s*[:=]\s*(?:false|False)|csrf\s*\{\s*it\.disable|protect_from_forgery\s+with:\s*:null_session", "code", "Confirm the route does not rely on cookies"),
    ("mass-assignment", "medium", r"\$guarded\s*=\s*\[\s*\]|(?:create|update|fill)\(\s*\$request->all\(\)|params\.permit!", "code", "List the fields people may set"),
    ("weak-password-hash", "high", r"(?i)\b(?:md5|sha1)\s*\([^)\n]*pass(?:word|wd)?|createHash\(\s*[\"'](?:md5|sha1)[\"']\)[^\n]*pass", "code", "Use the framework password hasher"),
    ("debug-enabled", "medium", r"(?m)^\s*(?:DEBUG\s*=\s*True|APP_DEBUG\s*=\s*true)|debug\s*=\s*True\s*\)|android:debuggable\s*=\s*\"true\"", "all", "Confirm production turns this off"),
    ("cleartext-traffic", "medium", r"usesCleartextTraffic\s*=\s*\"true\"|NSAllowsArbitraryLoads</key>\s*<true", "all", "Require HTTPS"),
    ("webview-bridge", "medium", r"addJavascriptInterface\(|setAllowUniversalAccessFromFileURLs\(\s*true|allowUniversalAccessFromFileURLs", "code", "Restrict to bundled content"),
    ("unpinned-action", "low", r"uses:\s*(?!actions/|\./|docker://)[\w.-]+/[\w./-]+@(?![0-9a-f]{40}\b)\S+", "workflow", "Pin third-party actions to a commit"),
]
COMPILED = [(name, level, re.compile(pattern), where, advice) for name, level, pattern, where, advice in RULES]
ORDER = {"high": 0, "medium": 1, "low": 2}


def project_files(root):
    # A product built an hour ago has no commit yet, so untracked files count too.
    done = subprocess.run(["git", "-C", str(root), "ls-files", "-coz", "--exclude-standard"], capture_output=True)
    if done.returncode == 0:
        names = {Path(n.decode("utf8", "surrogateescape")) for n in done.stdout.split(b"\0") if n}
    else:
        names = set()
        for folder, inner, files in os.walk(root):
            inner[:] = [d for d in inner if d not in SKIP and d != ".git"]
            names.update((Path(folder) / f).relative_to(root) for f in files)
    own = Path(__file__).resolve().parent  # these files hold the patterns themselves
    for path in sorted(names):
        if (root / path).resolve().parent == own:
            continue
        if not SKIP.intersection(path.parts) and os.path.lexists(root / path):
            yield path


def scan(root, limit=400_000):
    findings, read, skipped = [], 0, 0
    for path in project_files(root):
        full, suffix = root / path, path.suffix.lower()
        name = path.name.lower()
        is_env = name == ".env" or name.startswith(".env.")
        sample = name.endswith((".example", ".sample", ".template", ".dist"))
        if is_env and not sample:
            findings.append({"rule": "env-file-exposed", "severity": "high", "file": path.as_posix(), "line": 1,
                             "check": "Ignore it in git. If it was ever committed, rotate every value"})
        if suffix not in CODE and suffix not in CONFIG and not is_env:
            continue
        if name in {"package-lock.json", "composer.lock", "pnpm-lock.yaml"} or name.endswith(".min.js"):
            continue
        if full.is_symlink() or not full.is_file() or full.stat().st_size > limit:
            skipped += 1
            continue
        text = full.read_text(encoding="utf8", errors="replace")
        read += 1
        workflow = ".github/workflows/" in path.as_posix() + "/"
        for rule, level, pattern, where, advice in COMPILED:
            if where == "code" and suffix not in CODE or where == "workflow" and not workflow:
                continue
            for match in pattern.finditer(text):
                if rule == "hardcoded-secret" and (sample or PLACEHOLDER.search(match.group())):
                    continue
                findings.append({"rule": rule, "severity": level, "file": path.as_posix(),
                                 "line": text.count("\n", 0, match.start()) + 1, "check": advice})
    unique = {(f["rule"], f["file"], f["line"]): f for f in findings}
    ordered = sorted(unique.values(), key=lambda f: (ORDER[f["severity"]], f["file"], f["line"]))
    return {"read": read, "skipped": skipped, "findings": ordered,
            "note": "Patterns only. Permissions, business rules, dependencies and git history need their own tests."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("root", type=Path)
    parser.add_argument("--fail-on", choices=list(ORDER), help="exit 1 when a finding is at least this severe")
    options = parser.parse_args()
    try:
        report = scan(options.root.resolve())
    except OSError:
        parser.error("Expected a readable project folder and Git on PATH")
    if not report["read"]:
        parser.error("No source files found, so nothing was checked")
    print(json.dumps(report, indent=2))
    if options.fail_on and any(ORDER[f["severity"]] <= ORDER[options.fail_on] for f in report["findings"]):
        raise SystemExit(1)
