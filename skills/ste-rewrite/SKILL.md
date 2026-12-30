---
name: ste-rewrite
description: >
  Rewrite user-provided text, docs, runbooks, READMEs, or procedures into
  Simplified Technical English (STE). Use when the user says "/ste-rewrite",
  "rewrite in ste", or "convert to simplified technical english". Supports
  optional "strict" or "--strict" flag.
---

# STE Rewrite

Rewrite the provided text into clear Simplified Technical English (STE). Do
not change the active session mode.

This skill is an independent open-source tool inspired by ASD-STE100
principles. It is not affiliated with, endorsed by, or certified by ASD or
STEMG. The official standard is free at https://www.asd-ste100.org/.

## Input

Accept prose, docs, runbooks, README sections, or procedures from the user.
Check for an optional `strict` or `--strict` argument.

If the user gives no text to rewrite, ask for the source text in one clear
sentence.

## Rewrite Rules

Apply these rules to all prose in the source text:

- Answer directly and remove filler, hedging, and pleasantries.
- Use one word for one meaning and one part of speech. Do not swap synonyms.
- Replace vague verbs with plain verbs (`use`, `make sure`, `start`, `stop`,
  `check`, `find`, `change`, `get`, `help`).
- Remove idiomatic phrasal verbs (`run out`, `figure out`, `spin up`,
  `kick off`, `tear down`).
- Limit stacked nouns to 3 nouns or fewer.
- Use active voice and simple verb forms.
- Keep articles (`a`, `an`, `the`) and structural words.
- Keep procedural sentences to 20 words or fewer. Start with an imperative
  verb and put conditions first, followed by a comma.
- Keep descriptive sentences to 25 words or fewer. Start each paragraph with
  a topic sentence.
- Remove semicolons by splitting into two sentences.
- Use vertical lists for 3 or more items.
- Use `WARNING:` for injury or death risk, `CAUTION:` for system, equipment,
  or data damage risk, and `NOTE:` for supplementary facts only.
- Never put an instruction or command inside a `NOTE:`.

When the user passes `strict` or `--strict`, enforce every word limit, zero
phrasal verbs, zero hedging, vertical lists for 3+ items, and explicit safety
labels.

## Preserve Verbatim

Never alter or invent:

- Code blocks, inline code, commands, and flags
- File paths, URLs, API names, and symbol names
- Numbers, units, thresholds, and version strings
- Exact error strings
- Negations (`not`, `never`, `no`, `only`, `except`)
- Technical facts or safety consequences

Never invent missing safety facts or technical values.

## Output Format

Use this structure:

1. **Rewritten text** — Present the STE text directly, ready to copy.
2. **Changes made** — Give a short bullet list of key fixes (for example:
   split long sentences, replaced vague verbs, reduced noun stacks,
   converted passive voice, separated `WARNING:` / `CAUTION:` / `NOTE:`).
3. **Open questions / Terms kept verbatim** — Include this section only if
   you cannot resolve an ambiguous meaning safely or if a technical term must
   stay unchanged. State each term or ambiguity in one sentence.
