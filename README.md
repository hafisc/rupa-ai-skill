![RUPA](docs/rupa.png)

# RUPA · v0.3.0

**Design with intent. Build with precision.**

A portable design and engineering skill for websites, web apps and mobile interfaces. RUPA starts with the task someone needs to finish. It helps an assistant research real products, choose an original composition, source assets and verify the result.

[Bahasa Indonesia](README.id.md) · [Download the skill](https://github.com/hafisc/rupa-ai-skill/raw/main/packages/rupa-0.3.0.zip) · [Read the instructions](skills/rupa/SKILL.md) · [12 design studies](skills/rupa/references/studies.md)

## How RUPA chooses a design

RUPA has no preset visual theme. The user's goal, brand, actual content and device guide each decision.

- [Research](skills/rupa/references/research.md) separates visual inspiration from observed behavior and reusable assets.
- [Direction](skills/rupa/references/directions.md) compares layouts that change what people see and do first.
- [Art direction](skills/rupa/references/art.md) covers image crops, type and data hierarchy.
- [Interaction](skills/rupa/references/interaction.md) covers input, feedback, recovery and reduced motion.
- [Visual review](skills/rupa/references/review.md) combines manual inspection with an optional local browser check.

## What changed in 0.3

RUPA now separates visual review from engineering checks. It can maintain a project's [design system](skills/rupa/references/system.md), document [decisions](skills/rupa/references/memory.md) and choose [motion](skills/rupa/references/motion.md) with a reduced-motion alternative.

[Stack guidance](skills/rupa/references/stacks.md) · [Optional checks](skills/rupa/references/automation.md) · [Compatibility](docs/compatibility.md) · [Checksum](packages/rupa-0.3.0.zip.sha256)

## Install

Review [the skill folder](skills/rupa) before installing. No runtime dependencies. The package contains instructions, reference notes, optional local helpers, metadata and the license. Browsing, asset generation and testing require tools supplied by the host.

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

Run `python3 tests/package.py` with Python 3.10+ to rebuild and check the ZIP. For UI tests install Playwright in a virtual environment, run `python -m playwright install chromium`, then run the [local checks](CONTRIBUTING.md). Set CHROMIUM_PATH for an existing browser.

[Evaluation plan](docs/evaluation.md) · [Contributing](CONTRIBUTING.md) · [Changes](CHANGELOG.md) · [MIT](LICENSE)

The RUPA wordmark was generated for this project. External studies are linked for reference. Their images and trademarks remain with their respective owners.
