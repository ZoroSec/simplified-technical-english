# Installation Guide

This guide explains how to install **Simplified Technical English (STE)** across supported coding agents, editors, API workflows, and web chats.

For a quick overview of the skills and rule areas, see [README.md](README.md).

## Compatibility Overview

| Tool / Platform | Install Method | Skills Directory / Config File |
| --- | --- | --- |
| Universal (`npx skills`) | `npx skills add` | `~/.agents/skills` |
| Claude Code | Plugin marketplace, skill copy, or `CLAUDE.md` | `~/.claude/skills`, `CLAUDE.md` |
| OpenAI Codex | Skill copy, `AGENTS.md`, or custom command | `~/.codex/skills`, `AGENTS.md`, `commands/ste.toml` |
| OpenCode | See [integrations/opencode/README.md](integrations/opencode/README.md) | `~/.config/opencode/skills`, `AGENTS.md` |
| Cursor | Plugin manifest, skill copy, or `.cursorrules` | `~/.cursor/skills`, `.cursorrules` |
| Windsurf | Skill copy or `.windsurfrules` | `~/.codeium/windsurf/skills`, `.windsurfrules` |
| Cline / Roo Code | Skill copy or `.clinerules` | `~/.cline/skills`, `.clinerules` |
| GitHub Copilot | Repository instructions file | `.github/copilot-instructions.md` |
| Gemini CLI | Extension manifest, `GEMINI.md`, or skill copy | `~/.gemini/skills`, `GEMINI.md` |
| Antigravity | Skill copy | `~/.gemini/antigravity/skills` |
| DeepSeek / OpenAI-compatible APIs | See [integrations/deepseek/README.md](integrations/deepseek/README.md) | `prompts/SYSTEM_PROMPT.md` |
| Ollama / LM Studio / OpenRouter | System prompt | `prompts/SYSTEM_PROMPT.md` or `prompts/SYSTEM_PROMPT_COMPACT.md` |
| ChatGPT / Claude / Gemini / DeepSeek Web | Copy-paste system prompt or first message | `prompts/SYSTEM_PROMPT.md` |

## 1. Install with `npx skills`

If you use the Skills CLI, install all four skills (`ste`, `ste-help`, `ste-rewrite`, `ste-review`) with one command:

```bash
# Install globally for your default agent(s)
npx skills add ZoroSec/simplified-technical-english -g

# Install into the current project only
npx skills add ZoroSec/simplified-technical-english

# Target a specific agent
npx skills add ZoroSec/simplified-technical-english -g -a claude-code
npx skills add ZoroSec/simplified-technical-english -g -a codex
npx skills add ZoroSec/simplified-technical-english -g -a cursor
npx skills add ZoroSec/simplified-technical-english -g -a gemini-cli
npx skills add ZoroSec/simplified-technical-english -g -a opencode
```

## 2. Install with Included Scripts

Clone this repository first:

```bash
git clone https://github.com/ZoroSec/simplified-technical-english.git
cd simplified-technical-english
```

### macOS and Linux (`install.sh`)

```bash
# Preview actions without writing files
./install.sh --dry-run

# Install to default target
./install.sh

# Install to a specific target, comma-separated list, or all targets
./install.sh --target claude
./install.sh --target agents,codex
./install.sh --target all

# Uninstall previously installed skills
./install.sh --uninstall
./install.sh --uninstall --target agents
```

### Windows PowerShell (`install.ps1`)

```powershell
# Preview actions without writing files
.\install.ps1 -DryRun

# Install to default target
.\install.ps1

# Install to a specific target, comma-separated list, or all targets
.\install.ps1 -Target claude
.\install.ps1 -Target agents,codex
.\install.ps1 -Target all

# Uninstall previously installed skills
.\install.ps1 -Uninstall
.\install.ps1 -Uninstall -Target agents
```

Supported target names for both scripts: `agents`, `claude`, `codex`, `opencode`, `cursor`, `windsurf`, `cline`, `gemini`, `antigravity`, or `all`. When you omit `--target` / `-Target`, the installer selects every target whose parent directory exists, or falls back to `agents` (`~/.agents/skills`).

## 3. Universal Skills Directory (`~/.agents/skills`)

Many agents read the shared Agent Skills directory at `~/.agents/skills`. Copy the four skill folders into it:

```bash
mkdir -p ~/.agents/skills
cp -r skills/ste skills/ste-help skills/ste-rewrite skills/ste-review ~/.agents/skills/
```

On Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\.agents\skills" | Out-Null
Copy-Item -Recurse -Force skills\ste, skills\ste-help, skills\ste-rewrite, skills\ste-review "$HOME\.agents\skills\"
```

## 4. Per-Agent Setup

### Claude Code

You can install through the plugin manifest, copy the skills, or paste the rule snippet into `CLAUDE.md`.

**Option A — Plugin / Marketplace**

This repository includes [.claude-plugin/plugin.json](.claude-plugin/plugin.json) and [.claude-plugin/marketplace.json](.claude-plugin/marketplace.json). In Claude Code:

```text
/plugin marketplace add ZoroSec/simplified-technical-english
/plugin install ste@ste
```

**Option B — Copy Skills**

```bash
mkdir -p ~/.claude/skills
cp -r skills/ste skills/ste-help skills/ste-rewrite skills/ste-review ~/.claude/skills/
```

**Option C — Always-On `CLAUDE.md` Snippet**

Append the contents of [prompts/AGENTS.snippet.md](prompts/AGENTS.snippet.md) to your project or global `CLAUDE.md`.

### OpenAI Codex

This repository includes [.codex-plugin/plugin.json](.codex-plugin/plugin.json) and custom prompt commands under `commands/`.

**Option A — Copy Skills**

```bash
mkdir -p ~/.codex/skills
cp -r skills/ste skills/ste-help skills/ste-rewrite skills/ste-review ~/.codex/skills/
```

**Option B — Always-On `AGENTS.md`**

Append [prompts/AGENTS.snippet.md](prompts/AGENTS.snippet.md) to your project `AGENTS.md` or `~/.codex/AGENTS.md`.

**Option C — Custom Commands**

Copy [commands/ste.toml](commands/ste.toml) (and optionally `ste-help.toml`, `ste-rewrite.toml`, `ste-review.toml`) into your Codex custom commands directory if your Codex setup loads TOML command definitions.

### OpenCode

Follow the full setup steps in [integrations/opencode/README.md](integrations/opencode/README.md).

In short, you can copy the `skills/*` directories into OpenCode's skills path or add [prompts/AGENTS.snippet.md](prompts/AGENTS.snippet.md) to `AGENTS.md`.

### Cursor

This repository includes [.cursor-plugin/plugin.json](.cursor-plugin/plugin.json).

**Option A — Copy Skills**

```bash
mkdir -p ~/.cursor/skills
cp -r skills/ste skills/ste-help skills/ste-rewrite skills/ste-review ~/.cursor/skills/
```

**Option B — `.cursorrules`**

Append [prompts/AGENTS.snippet.md](prompts/AGENTS.snippet.md) (or [prompts/SYSTEM_PROMPT_COMPACT.md](prompts/SYSTEM_PROMPT_COMPACT.md)) to your project `.cursorrules` file.

### Windsurf

**Option A — Copy Skills**

```bash
mkdir -p ~/.codeium/windsurf/skills
cp -r skills/ste skills/ste-help skills/ste-rewrite skills/ste-review ~/.codeium/windsurf/skills/
```

**Option B — `.windsurfrules`**

Append [prompts/AGENTS.snippet.md](prompts/AGENTS.snippet.md) to your project `.windsurfrules` file.

### Cline / Roo Code

**Option A — Copy Skills**

```bash
mkdir -p ~/.cline/skills
cp -r skills/ste skills/ste-help skills/ste-rewrite skills/ste-review ~/.cline/skills/
```

**Option B — `.clinerules`**

Append [prompts/AGENTS.snippet.md](prompts/AGENTS.snippet.md) to your project `.clinerules` file.

### GitHub Copilot

Create or update `.github/copilot-instructions.md` in your repository and append [prompts/AGENTS.snippet.md](prompts/AGENTS.snippet.md) or [prompts/SYSTEM_PROMPT_COMPACT.md](prompts/SYSTEM_PROMPT_COMPACT.md).

### Gemini CLI

This repository includes [gemini-extension.json](gemini-extension.json), [GEMINI.md](GEMINI.md), and TOML slash commands under `commands/`.

**Option A — Extension Install**

```bash
gemini extensions install https://github.com/ZoroSec/simplified-technical-english
```

**Option B — Copy Skills**

```bash
mkdir -p ~/.gemini/skills
cp -r skills/ste skills/ste-help skills/ste-rewrite skills/ste-review ~/.gemini/skills/
```

**Option C — Project `GEMINI.md`**

Copy or append [GEMINI.md](GEMINI.md) into your repository root or `~/.gemini/GEMINI.md`.

### Antigravity

Copy the four skill folders into the Antigravity skills directory:

```bash
mkdir -p ~/.gemini/antigravity/skills
cp -r skills/ste skills/ste-help skills/ste-rewrite skills/ste-review ~/.gemini/antigravity/skills/
```

On Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\.gemini\antigravity\skills" | Out-Null
Copy-Item -Recurse -Force skills\ste, skills\ste-help, skills\ste-rewrite, skills\ste-review "$HOME\.gemini\antigravity\skills\"
```

### DeepSeek, OpenAI-Compatible APIs, Ollama, LM Studio, and OpenRouter

See [integrations/deepseek/README.md](integrations/deepseek/README.md) for complete API examples and tips for reasoning models.

Choose the prompt file that fits your context budget:
- [prompts/SYSTEM_PROMPT.md](prompts/SYSTEM_PROMPT.md) — full rules, modes, and safety conventions.
- [prompts/SYSTEM_PROMPT_COMPACT.md](prompts/SYSTEM_PROMPT_COMPACT.md) — shorter version for smaller context windows or local models.

For **Ollama** or **LM Studio**, paste the prompt into your model's System Prompt box (or `SYSTEM` block in a Modelfile). For **OpenRouter** and other OpenAI-compatible APIs, pass the prompt content as the `system` role message.

### Web Chats (ChatGPT, Claude, Gemini, DeepSeek Chat)

1. Open [prompts/SYSTEM_PROMPT.md](prompts/SYSTEM_PROMPT.md) (or [prompts/SYSTEM_PROMPT_COMPACT.md](prompts/SYSTEM_PROMPT_COMPACT.md)).
2. Copy the entire file.
3. Paste it into Custom Instructions, a Project/Gem instruction field, or as the first message in a new chat.
4. Type `/ste strict`, `/ste lite`, or `"stop ste"` during the chat to switch modes.

## Verify Your Setup

After installation, start a new session with your agent and ask:

```text
/ste status
```

Or send a short test prompt:

```text
/ste
Explain why a React component re-renders too often.
```

You should receive clear, active-voice prose with short sentences and exact terminology.
