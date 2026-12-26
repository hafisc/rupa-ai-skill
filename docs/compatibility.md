# Distribution and verification

The installable unit is the rupa folder. It has no automatic network access or install hooks. Read the scripts before running them. Markdown guidance remains usable without Python, JavaScript evaluation or browser access.

| Host | Installation route | Verification boundary |
|---|---|---|
| ChatGPT | Upload the skill where enabled, or supply relevant Markdown files for a single session | Personal installation and third-party ZIP onboarding are separate paths |
| Codex, Cursor, OpenCode and others | `npx skills add hafisc/rupa-ai-skill` | Installed from a local copy for Codex and Claude Code on 26 December 2026, all 43 files present. Running it inside Codex, Cursor or OpenCode is pending |
| Claude | Upload the skill ZIP when custom skills are enabled | Frontmatter and structure pass the public skill validator. Upload pending |
| Claude Code | `/plugin install rupa --marketplace hafisc/rupa-ai-skill`, or copy the rupa directory under .claude/skills | Marketplace file passes strict validation. Installed from a local copy into empty settings with 2.1.358 on Windows, where it is listed as `/rupa:rupa`. Automatic selection from an indirect request pending |
| Film kit | Node with Playwright, ffmpeg, Python with numpy and scipy, installed by the user in their own project | Rendered on Windows with Chrome. macOS and Linux pending. Package, scanner and benchmark checks also pass on Ubuntu 26.04 |
| Native mobile | Use the selected coding host with the platform toolchain | Browser widths do not verify device behavior |

For a clean-host test, install once, start a new session, invoke by name and try an indirect design request. Confirm a review-only task leaves files unchanged. Run a small targeted fix, an offline brief and an unrelated task. Confirm references resolve and optional script restrictions are respected. Record date, product version, feature access and observed behavior. Never infer host acceptance from local archive checks.

## Maintainer release procedure

Use semantic versions. Keep older archives unchanged. Update VERSION, the version in .claude-plugin/marketplace.json, both README links and CHANGELOG. Claude Code users receive an update only when that version changes. Run the checks in CONTRIBUTING.md. Verify the ZIP checksum from packages with sha256sum -c rupa-VERSION.zip.sha256 using the actual version. Review the diff. After approval, push a matching v-prefixed version tag on the reviewed commit. The release workflow validates the archive and creates a draft with its checksum. Review the draft before public publication. Never publish a stable 1.0 based on fixture tests alone.
