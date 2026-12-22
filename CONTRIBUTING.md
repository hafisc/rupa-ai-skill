# Contributing

Describe a reproducible user task, the failure and the smallest useful correction. Include a counterexample where a visual preference should be relaxed. Keep examples independent from the skill's design direction. Link external studies, preserve license records and remove private data.

## Local verification

Use Python 3.10+, Git and a virtual environment. Install Playwright and Chromium for browser tests.

```sh
python -m pip install playwright==1.62.0
python -m playwright install chromium
python tests/package.py
python tests/layout.py
python tests/automation.py
python tests/browser.py
```

Use CHROMIUM_PATH for an existing executable. Review generated archives and checksums. Keep published historical downloads immutable. Run python tests/benchmark.py with a new integer to prepare a study. This step does not run a model.

Use scoped conventional commits. Include observed results and remaining limitations. Do not post security-sensitive evidence or customer data in issues.
