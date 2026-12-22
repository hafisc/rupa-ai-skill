![RUPA](docs/rupa.png)

# RUPA · v0.1.0

**Design with intent. Build with precision.**

A portable design and engineering skill for websites, web apps and mobile interfaces. RUPA starts with the task someone needs to finish. It helps an assistant research real products, choose an original composition, source assets and verify the result.

[Bahasa Indonesia](README.id.md) · [Download the skill](https://github.com/hafisc/rupa-ai-skill/raw/main/packages/rupa-0.1.0.zip) · [Read the instructions](skills/rupa/SKILL.md) · [12 design studies](skills/rupa/references/studies.md)

## Two interfaces in use

### Laras & Bima · Wedding invitation

![An olive and ivory invitation with a wedding portrait beside the form on desktop and above it on mobile](docs/rsvp.jpg)

[View the RSVP code](examples/rsvp.html) · Guests can adjust their party size when attending. Declining removes that step.

### Sela · Short film festival

![A still from a night bus scene above a filterable cinema schedule on desktop and mobile](docs/program.jpg)

[View the schedule code](examples/program.html) · Read the opening film's synopsis, filter by studio and bookmark screenings for the session.

[Download the repository](https://github.com/hafisc/rupa-ai-skill/archive/refs/heads/main.zip) and open either HTML file in the extracted examples folder. Both demos use fictional content and work offline. [Assets and credits](examples/README.md)

## Install

Review [the skill folder](skills/rupa) before installing. No runtime dependencies. The package contains instructions, reference notes, metadata and the license. Browsing, asset generation and testing require tools supplied by the host.

- **Codex** — enter the following request in Codex.

```text
$skill-installer install https://github.com/hafisc/rupa-ai-skill/tree/main/skills/rupa
```

- **Claude Code** — copy the extracted rupa folder to .claude/skills/rupa in your project. Open a session there and use /rupa with a brief.
- **Claude** — upload the linked skill ZIP through the custom skill or plugin upload option. Choose the small package above instead of the full repository archive.
- **ChatGPT** — where available, open Plugins → Skills → Add and upload the skill using the file formats accepted by your workspace. If Skills is unavailable, attach SKILL.md and the relevant references to a conversation and ask the assistant to apply them. This is session context only.

See the official guides for [Codex](https://github.com/openai/skills), [Claude Code](https://code.claude.com/docs/en/skills), [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) and [ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt). Availability varies. Host installations have not been independently verified for this version.

## Try it

> Use RUPA to redesign our mobile ticket page for a commuter who has one hand free. Keep the existing API. Show where to go next when the connection drops.

> Use RUPA to review the checkout at 390px. Rank the three biggest obstacles, explain what you observed and leave the code unchanged.

## How it works

[Creative direction](skills/rupa/references/creative.md) → [composition](skills/rupa/references/design.md) → [mobile](skills/rupa/references/mobile.md) → [assets](skills/rupa/references/assets.md) → [engineering](skills/rupa/references/engineering.md) → [security](skills/rupa/references/security.md) → [QA](skills/rupa/references/quality.md) → [critique](skills/rupa/references/critique.md).

The assistant reads what applies to the brief. It should report skipped checks. Security guidance cannot guarantee a vulnerability-free product.

## Development

Run `python3 tests/package.py` with Python 3.10+ to rebuild and check the ZIP. For UI tests install Playwright in a virtual environment, run `python -m playwright install chromium`, then `python tests/browser.py`. Set CHROMIUM_PATH for an existing browser.

[Evaluation plan](docs/evaluation.md) · [Contributing](CONTRIBUTING.md) · [Changes](CHANGELOG.md) · [MIT](LICENSE)

The RUPA wordmark was generated for this project. External studies are linked for reference. Their images and trademarks remain with their respective owners.
