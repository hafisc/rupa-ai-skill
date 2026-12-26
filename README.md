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

RUPA has no house style. It reasons from [live websites measured](skills/rupa/references/studies.md) at desktop and phone width and from [19 mobile apps](skills/rupa/references/studies-mobile.md), then checks the design against [habits that give away template work](skills/rupa/references/patterns.md). [Color](skills/rupa/references/color.md) comes from your request and your subject and stays flat. You get a gradient only if you ask for one. Before designing it [draws three unlike page directions](skills/rupa/references/directions.md), so two projects do not end up with the same layout. RUPA includes eleven tested [interaction recipes](skills/rupa/references/recipes.md), [mobile](skills/rupa/references/mobile.md) guidance for iOS and Android and a [method for motion graphics](skills/rupa/references/motion-graphic.md).

## Install

Review [the skill folder](skills/rupa) first. Nothing runs on installation. Browsing, image generation and testing use whatever your assistant already has.

**Claude Code** (2.1.275 or later), typed inside a session:

```text
/plugin install rupa --marketplace hafisc/rupa-ai-skill
```

**Codex, Cursor, OpenCode and others**, from your project folder with Node installed:

```sh
npx skills add hafisc/rupa-ai-skill
```

**Claude on the web or desktop**: download the [ZIP](https://github.com/hafisc/rupa-ai-skill/raw/main/packages/rupa-0.4.0.zip), turn on code execution in Settings → Capabilities, then upload the ZIP where you manage skills.

**ChatGPT**: where available, open Plugins → Skills → Add. Otherwise attach SKILL.md and the relevant references to a conversation.

**By hand**: extract the ZIP and copy the rupa folder to .claude/skills in your project, or the skills folder your assistant reads.

### Your first project

You install RUPA once, not once per website. The Claude Code command above covers every project. With npx, add `-g` for every project or leave it out for the current folder only.

1. Make an empty folder for the new website or app and open your assistant there. For an existing project, open that folder.
2. Type what you want, for example "Use RUPA to build a site for my coffee shop". To call it by name in Claude Code, type `/rupa:rupa` after a plugin install or `/rupa` after a copy by hand, followed by your request.
3. Answer the questions if there are any. The files appear in that folder, with a note on how to open them.

Official guides: [Codex](https://github.com/openai/skills), [Claude Code](https://code.claude.com/docs/en/skills), [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude), [ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

## Limits

No skill can guarantee a product without vulnerabilities, so RUPA reports what it tested and what it did not. See what was checked on each platform in [compatibility](docs/compatibility.md). Results on real phones have not been verified.

## Development

Run `python3 tests/package.py` with Python 3.10+ to rebuild and check the ZIP, then the [other checks](CONTRIBUTING.md).

[Evaluation plan](docs/evaluation.md) · [Changes](CHANGELOG.md) · [Checksum](packages/rupa-0.4.0.zip.sha256) · [Security](SECURITY.md) · [MIT](LICENSE)

The RUPA wordmark was generated for this project. External studies are linked for reference. Their images and trademarks belong to their owners.
