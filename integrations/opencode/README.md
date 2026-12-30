# Simplified Technical English (STE) for OpenCode

This guide shows how to add the Simplified Technical English (STE) skills and commands to OpenCode.

## Option 1: Install with `npx skills add`

Run this command:

```sh
npx skills add ZoroSec/simplified-technical-english
```

Follow the prompts to install the skills for OpenCode.

## Option 2: Copy Skills Manually

Clone the repository and run the installer for OpenCode:

### macOS and Linux

```sh
git clone https://github.com/ZoroSec/simplified-technical-english.git
cd simplified-technical-english
sh ./install.sh --target opencode
```

### Windows (PowerShell 5.1+)

```powershell
git clone https://github.com/ZoroSec/simplified-technical-english.git
Set-Location simplified-technical-english
.\install.ps1 -Target opencode
```

The installer copies these four skill directories into `~/.config/opencode/skills/`:

- `ste`
- `ste-help`
- `ste-rewrite`
- `ste-review`

## Option 3: Add `AGENTS.md` Instructions

If you want STE active in every session without loading a skill, copy the block from [`prompts/AGENTS.snippet.md`](../../prompts/AGENTS.snippet.md) into one of these files:

- Project scope: `<your-repo>/AGENTS.md`
- Global scope: `~/.config/opencode/AGENTS.md`

## Add a Custom `/ste` Command

You can configure a `/ste` slash command in two ways.

### Method A: Markdown Command File

Create `~/.config/opencode/commands/ste.md`:

```markdown
---
description: Activate Simplified Technical English (STE) mode (standard, strict, or lite)
---

Activate Simplified Technical English (STE) mode inspired by ASD-STE100.

Arguments: $ARGUMENTS

- If arguments contain `strict`, use `strict` mode.
- If arguments contain `lite`, use `lite` mode.
- Otherwise, use `standard` mode.
- Follow the `ste` skill rules until the user says `stop ste`, `normal mode`, or `disable ste`.
- Never alter code blocks, commands, file paths, identifiers, URLs, numbers, units, or quoted errors.
```

### Method B: `opencode.json`

Add a `command` entry to your global or project `opencode.json`:

```json
{
  "command": {
    "ste": {
      "description": "Activate Simplified Technical English (STE) mode",
      "template": "Activate Simplified Technical English (STE) mode using the ste skill. Mode or task: $ARGUMENTS. Default to standard mode. Keep code, commands, paths, identifiers, numbers, units, and quoted errors unchanged. Deactivate on stop ste, normal mode, or disable ste."
    }
  }
}
```

## Verify the Installation

1. Start OpenCode.
2. Check that `ste`, `ste-help`, `ste-rewrite`, and `ste-review` appear in your available skills.
3. Run `/ste` or say `ste strict` to activate STE mode.
4. Say `stop ste` or `normal mode` to return to normal prose.

## Uninstall

Run the installer with the uninstall flag:

```sh
sh ./install.sh --target opencode --uninstall
```

Or in PowerShell:

```powershell
.\install.ps1 -Target opencode -Uninstall
```

This removes only the four STE skill directories. It does not delete other OpenCode skills or config files.
