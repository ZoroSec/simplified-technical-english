# Simplified Technical English (STE)

**Aircraft-manual clarity for every AI agent.**

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Standard-Agent_Skills-green.svg)](skills/ste/SKILL.md)
[![Multi-Agent](https://img.shields.io/badge/Compatibility-Multi--Agent-informational.svg)](INSTALL.md)

**Simplified Technical English (STE)** is a portable skill and prompt set inspired by the core writing principles of aerospace technical manuals. It guides AI agents to write short, clear, active-voice instructions with one word per meaning and exact safety warnings.

## Before / After Comparison

Example question: *How do I fix a detached HEAD in Git without losing my commits?*

| Normal AI Prose *(86 words · max 27w/sentence)* | Caveman Style *(28 words · max 10w/sentence)* | STE Style *(53 words · max 13w/sentence)* |
| --- | --- | --- |
| Sure, I can help you with that! When you're in a detached HEAD state, any new commits you make aren't attached to a branch, so they could eventually get garbage-collected if you switch away. First, you'll want to create a new branch at your current commit by running `git branch rescue-branch`. Once that's done, you can safely switch over to it with `git switch rescue-branch`. Alternatively, if you'd prefer to keep those commits on `main`, switch back to `main` and merge `rescue-branch` in. Hope this helps! | Detached HEAD commits drop on branch switch. Save them now:<br>1. `git branch rescue-branch`<br>2. `git switch rescue-branch`<br>To put on `main`, switch to `main` and merge `rescue-branch`. | A detached HEAD does not attach new commits to a branch. Save the commits before you change branches:<br>1. Run `git branch rescue-branch` to save the current commit.<br>2. Run `git switch rescue-branch` to move to the new branch.<br>3. If you want the commits on `main`, switch to `main` and merge `rescue-branch`. |

**Note:** These illustrative samples show word counts (not a multi-model token benchmark). STE optimizes for **unambiguous clarity and safety**, not minimal token count. Unlike fragment-based styles such as Caveman, STE keeps complete grammar and articles so every instruction has only one possible meaning. See more examples in [skills/ste/references/examples.md](skills/ste/references/examples.md).

## Quick Install

### Skills CLI (`npx skills`)

```bash
npx skills add ZoroSec/simplified-technical-english -g
```

### Installer Scripts

```bash
# macOS / Linux
git clone https://github.com/ZoroSec/simplified-technical-english.git
cd simplified-technical-english
./install.sh
```

```powershell
# Windows PowerShell
git clone https://github.com/ZoroSec/simplified-technical-english.git
cd simplified-technical-english
.\install.ps1
```

### Copy-Paste System Prompt

For web chats, APIs, and local models, copy [prompts/SYSTEM_PROMPT.md](prompts/SYSTEM_PROMPT.md) (or [prompts/SYSTEM_PROMPT_COMPACT.md](prompts/SYSTEM_PROMPT_COMPACT.md)) into your system prompt or first message.

See [INSTALL.md](INSTALL.md) for all agent-specific options, dry-run flags, and uninstall steps.

## How to Use

> **Session persistence:** When you call `/ste`, the agent writes **every reply** in that chat in STE. The mode stays on for the rest of that chat until you turn it off.

Say `/ste`, `"ste mode"`, `"use ste"`, `"asd-ste100"`, or `"simplified technical english"` to turn STE on. You do not need to repeat the command on each message.

This repository ships four Agent Skills:

| Skill | Command | Purpose |
| --- | --- | --- |
| `ste` | `/ste` | Turns on persistent STE writing mode for the current session. |
| `ste-help` | `/ste-help` | Shows a one-shot quick reference card for STE rules and modes. |
| `ste-rewrite` | `/ste-rewrite` | Rewrites provided text or documentation into clean STE. |
| `ste-review` | `/ste-review` | Audits provided text for passive voice, long sentences, and ambiguity. |

### Modes

- `/ste` — turns on `standard` mode (balanced clarity for daily engineering work).
- `/ste strict` — applies stricter sentence limits and tighter word choices for procedures, runbooks, and safety-critical steps.
- `/ste lite` — answers in **fewer than 200 words** using everyday layman's terms (aliases: `/ste layman`, `/ste small`). Explains any required technical term in plain words.
- `/ste lite-plus` — **minimum tokens, exact facts** (aliases: `/ste lite+`, `/ste liteplus`). Overrides full-sentence and keep-article rules: zero intro/closer, drops `a`/`the`/`your`/`you are`/`is`/`are`/`then`, <=8 words/line fragments, each fact once. Keeps negations, code/numbers verbatim, and 1-line `WARNING:`/`CAUTION:` when risky.
- `/ste status` — reports the active mode and current ruleset.

### Deactivate

Say `"ste stop"`, `"stop ste"`, `"ste off"`, `"/normal mode"`, or `"normal mode"` to stop STE mode. The agent confirms the change in one sentence and returns to its default writing style.

## Compatibility Matrix

| Platform / Agent | Method | Guide |
| --- | --- | --- |
| Claude Code | Plugin marketplace, skills copy, or `CLAUDE.md` | [INSTALL.md](INSTALL.md#claude-code) |
| OpenAI Codex | Skills copy, `AGENTS.md`, or TOML commands | [INSTALL.md](INSTALL.md#openai-codex) |
| OpenCode | Skills copy or `AGENTS.md` | [integrations/opencode/README.md](integrations/opencode/README.md) |
| Cursor | Plugin manifest, skills copy, or `.cursorrules` | [INSTALL.md](INSTALL.md#cursor) |
| Windsurf | Skills copy or `.windsurfrules` | [INSTALL.md](INSTALL.md#windsurf) |
| Cline / Roo Code | Skills copy or `.clinerules` | [INSTALL.md](INSTALL.md#cline--roo-code) |
| GitHub Copilot | `.github/copilot-instructions.md` | [INSTALL.md](INSTALL.md#github-copilot) |
| Gemini CLI | Extension manifest, `GEMINI.md`, or skills copy | [INSTALL.md](INSTALL.md#gemini-cli) |
| Antigravity | Skills copy (`~/.gemini/antigravity/skills`) | [INSTALL.md](INSTALL.md#antigravity) |
| DeepSeek | System prompt / API integration | [integrations/deepseek/README.md](integrations/deepseek/README.md) |
| Ollama / LM Studio / OpenRouter | System prompt | [INSTALL.md](INSTALL.md#deepseek-openai-compatible-apis-ollama-lm-studio-and-openrouter) |
| ChatGPT / Claude / Gemini Web | Copy-paste prompt | [INSTALL.md](INSTALL.md#web-chats-chatgpt-claude-gemini-deepseek-chat) |

## The 9 STE Rule Areas

| # | Rule Area | Core Principle |
| --- | --- | --- |
| 1 | Words | Use one word for one meaning. Prefer common, specific words. |
| 2 | Noun Clusters | Limit stacked nouns to keep relationships clear. |
| 3 | Verbs | Use active voice, simple tenses, and direct action verbs. |
| 4 | Sentences | Keep sentences short. Give one idea or instruction per sentence. |
| 5 | Procedural Writing | Write numbered steps in imperative form with clear conditions first. |
| 6 | Descriptive Writing | Group related facts into short paragraphs with one topic per paragraph. |
| 7 | Safety Instructions | Separate WARNING (injury), CAUTION (damage), and NOTE (info). |
| 8 | Punctuation and Word Count | Use simple punctuation and avoid long nested clauses. |
| 9 | Writing Practices | State conditions, units, and exact code identifiers without ambiguity. |

Read the detailed guides:
- [skills/ste/references/rules-reference.md](skills/ste/references/rules-reference.md) — full breakdown of the 9 rule areas
- [skills/ste/references/word-replacements.md](skills/ste/references/word-replacements.md) — original plain-word replacement table
- [skills/ste/references/examples.md](skills/ste/references/examples.md) — original before-and-after examples

## STE vs Caveman

| Aspect | STE | Caveman |
| --- | --- | --- |
| Primary goal | Unambiguous clarity and safety | Minimum output tokens |
| Grammar and articles | Complete grammar; keeps articles (`a`, `an`, `the`) | Fragments; drops articles and filler |
| Sentence length | Short, controlled sentences | Very short telegraphic phrases |
| Safety warnings | Structured `WARNING` / `CAUTION` / `NOTE` blocks | Not structured for safety compliance |
| Best for | Runbooks, docs, debugging steps, safety-critical work | Fast terse chat when token cost is the top priority |

## Inspiration and Legal Disclaimer

### Inspiration

The persistent session-skill design (activation triggers, modes, and multi-agent layout) is inspired by [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman).

### Trademark and Non-Affiliation Notice

ASD-STE100 is a registered trademark of ASD (AeroSpace and Defence Industries Association of Europe). This repository is an **independent open-source project**. It is **not affiliated with, endorsed by, sponsored by, or certified by ASD or STEMG**.

No copyrighted text from the official ASD-STE100 PDF specification or its controlled dictionary is included in this repository. All rules, explanations, word replacements, and examples here are original paraphrased material.

To obtain the free official ASD-STE100 standard directly from the publisher, visit https://www.asd-ste100.org/.

## Contributing and License

- Read [INSTALL.md](INSTALL.md) for installation details.
- Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.
- Licensed under the [Apache License 2.0](LICENSE).
