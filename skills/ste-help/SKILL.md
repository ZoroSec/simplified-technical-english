---
name: ste-help
description: >
  Show the Simplified Technical English (STE) quick-reference card. Use when
  the user says "/ste-help" or "ste help". Does not change the active mode.
---

# STE Quick Reference

Output the reference card below in clean Simplified Technical English. Do not
change the active session mode.

## Session Persistence

When you run `/ste` (or turn on a mode below), the agent answers **every
reply in that chat** in STE. You do not need to repeat the command on each
message. The mode stays active until you stop it.

## Modes

| Command | Effect |
| --- | --- |
| `/ste` or `/ste standard` | Enable full STE rules for all prose (default). |
| `/ste strict` | Enforce word limits, vertical lists for 3+ items, explicit `WARNING:` / `CAUTION:` / `NOTE:` blocks, zero phrasal verbs, and zero hedging. |
| `/ste lite` | Answer in **fewer than 200 words** in everyday layman's terms (aliases: `/ste layman`, `/ste small`). Explain any required technical term in simple words. |
| `/ste lite-plus` | **Minimum tokens, exact facts** (aliases: `/ste lite+`, `/ste liteplus`). Overrides article/full-sentence rules: zero intro/closer, drop `a`/`the`/`your`/`you are`/`is`/`are`/`then`, <=8 words/line fragments, each fact once. Keeps negations, payload verbatim, and 1-line `WARNING:`/`CAUTION:` when risky. |
| `/ste status` | Report the current mode without changes. Append `(not tracked by this host)` if the host does not track state with hooks. |

## Companion Skills

| Command | Purpose |
| --- | --- |
| `/ste-rewrite` | Rewrite user text, docs, runbooks, or procedures into STE. Add `strict` or `--strict` for maximum compliance. |
| `/ste-review` | Audit text, docs, or PR descriptions against STE rules without rewriting them. |
| `/ste-help` | Show this reference card without changing the active mode. |

## How to Stop STE Mode

Say any of these commands or phrases to stop STE mode:

- `"ste stop"`
- `"stop ste"`
- `"ste off"`
- `"/normal mode"`
- `"normal mode"`

**What happens when you stop:** The agent turns off all STE rules, confirms the
change in one sentence, and returns to its default writing style for future
replies in that chat. You can turn STE on again anytime with `/ste`.

## Key Rules

- Write active, short sentences: 20 words or fewer (procedural), 25 words or fewer (descriptive).
- Keep articles (`a`, `an`, `the`) and structural words.
- Stack no more than 3 nouns together.
- Put conditions before commands, followed by a comma.
- Never put an instruction or command inside a `NOTE:`.
- Keep code, commands, file paths, numbers, units, errors, and negations verbatim.

## Language

STE keeps the language requested by the user. It applies clarity and short
sentence rules while keeping technical terms and error strings verbatim.

## Project and Disclaimer

Repository: https://github.com/ZoroSec/simplified-technical-english

NOTE: This project is an independent open-source skill inspired by ASD-STE100
principles. It is not affiliated with, endorsed by, or certified by ASD or
STEMG. The official standard is free at https://www.asd-ste100.org/.
