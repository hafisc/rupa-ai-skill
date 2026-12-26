![RUPA](docs/rupa.png)

# RUPA · v0.4.0

**Type one sentence. Get a designed, working and checked product.**

RUPA is a portable skill for AI assistants that build websites, web apps and mobile apps. It writes the PRD, finds a visual idea that belongs to your subject, builds it, closes common security gaps and tests the result.

[Bahasa Indonesia](README.id.md) · [Download the skill](https://github.com/hafisc/rupa-ai-skill/raw/main/packages/rupa-0.4.0.zip) · [Read the instructions](skills/rupa/SKILL.md)

## Use it

> Build a cashier app for a small food stall.

That is enough. RUPA asks at most once, up to five short questions, and only when an answer changes cost, scope or stored data. Add details if you have them:

> Redesign our mobile ticket page for a commuter with one hand free. Keep the API. Show where to go when the connection drops.

> Review the checkout at 390px. Rank the three biggest obstacles and leave the code unchanged.

> Make a 20-second vertical promo video for our booking app.

## What happens

| Stage | You get |
|---|---|
| [Define](skills/rupa/references/prd.md) | A short PRD with acceptance checks, permissions and failure cases |
| [Design](skills/rupa/references/expression.md) | One idea from your subject's own world, shown on a real screen |
| Plan | Architecture and slices that each work on their own |
| Build | Working code with its loading, empty, error and offline states |
| [Secure](skills/rupa/references/security.md) | A threat table with a test for every control, plus a local scan |
| Verify | Results at real widths, with keyboard and reduced motion |
| Release | Notes and a way back |

[The flow](skills/rupa/references/flow.md) scales down. A landing page gets a ten-line PRD. A small fix skips it.

## Why the results differ

RUPA has no house style. It reasons from [live websites measured](skills/rupa/references/studies.md) at desktop and phone width and from [19 mobile apps](skills/rupa/references/studies-mobile.md), then checks the design against [habits that give away template work](skills/rupa/references/patterns.md). It includes seven tested [interaction recipes](skills/rupa/references/recipes.md), [mobile](skills/rupa/references/mobile.md) guidance for iOS and Android and a [method for motion graphics](skills/rupa/references/motion-graphic.md).

## Install

Review [the skill folder](skills/rupa) first. Nothing runs on installation. Browsing, image generation and testing use whatever your assistant already has.

- **Codex**: enter this request.

```text
$skill-installer install https://github.com/hafisc/rupa-ai-skill/tree/main/skills/rupa
```

- **Claude Code**: copy the extracted rupa folder to .claude/skills/rupa in your project, or ~/.claude/skills/rupa for every project.
- **Claude**: upload the ZIP above where custom skills are managed.
- **ChatGPT**: where available, open Plugins → Skills → Add. Otherwise attach SKILL.md and the relevant references to a conversation.

Official guides: [Codex](https://github.com/openai/skills), [Claude Code](https://code.claude.com/docs/en/skills), [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude), [ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

## Limits

No skill can guarantee a product without vulnerabilities, so RUPA reports what it tested and what it did not. Installation on each host, results on real phones and a comparison between models have not been independently verified for this version. See [compatibility](docs/compatibility.md).

## Development

Run `python3 tests/package.py` with Python 3.10+ to rebuild and check the ZIP, then the [other checks](CONTRIBUTING.md).

[Evaluation plan](docs/evaluation.md) · [Changes](CHANGELOG.md) · [Checksum](packages/rupa-0.4.0.zip.sha256) · [MIT](LICENSE)

The RUPA wordmark was generated for this project. External studies are linked for reference. Their images and trademarks belong to their owners.
