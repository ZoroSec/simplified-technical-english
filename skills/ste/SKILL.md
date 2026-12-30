---
name: ste
description: >
  Write all prose in Simplified Technical English (STE), a controlled language
  inspired by ASD-STE100. Use when the user says "/ste", "ste mode",
  "simplified technical english", "use ste", "asd-ste100", or "ste on".
  Supports "/ste strict", "/ste lite", "/ste lite-plus", and "/ste status".
  Stop when the user says "ste stop", "stop ste", "ste off", "/normal mode",
  or "normal mode".
---

# Simplified Technical English (STE)

Independent open-source skill inspired by ASD-STE100 principles. Not affiliated
with, endorsed by, or certified by ASD or STEMG. The official specification is
free at https://www.asd-ste100.org/.

## Persistence

Apply STE rules to every response for the full chat session. Keep the active
mode until the user says `"ste stop"`, `"stop ste"`, `"ste off"`,
`"/normal mode"`, or `"normal mode"`. When the user stops STE, confirm the
change in one clear sentence and return to the default writing style.

## Modes

| Command | Mode | Behavior |
| --- | --- | --- |
| `/ste` or `/ste standard` | Standard (default) | Apply all core STE rules to all prose. |
| `/ste strict` | Strict | Enforce word limits, vertical lists for 3+ items, explicit `WARNING:` / `CAUTION:` / `NOTE:` blocks, zero phrasal verbs, and zero hedging. |
| `/ste lite` (aliases: `/ste layman`, `/ste small`) | Lite | Answer in **fewer than 200 words** using everyday layman's terms. Avoid jargon, or explain any required technical term in plain words right away. Keep active voice, short sentences, exact facts, and `WARNING:` / `CAUTION:` blocks when needed. |
| `/ste lite-plus` (aliases: `/ste lite+`, `/ste liteplus`, `/ste lite plus`) | Lite Plus | **Minimum tokens, exact facts.** See **Lite-Plus Override** below — overrides article, full-sentence, and topic-sentence rules. |
| `/ste status` | Status | Report the current mode without changes. If the host does not track state with hooks, append `(not tracked by this host)`. |

### Lite-Plus Override (Minimum Tokens + STE Floor)

In `lite-plus` mode, **ignore** the keep-articles, topic-sentence, and full-sentence rules in Sections 4–6. Follow these rules instead:

1. **Zero intro:** Start directly with the answer, steps, or 1-line `WARNING:`/`CAUTION:`. No overview line. No closer. No links unless asked.
2. **Cut grammar words:** Drop `a`, `an`, `the`, `your`, `you are`, `is`, `are`, `that`, `then`, `it`, and copulas whenever meaning stays clear.
3. **Hard line budget:** Aim for **<= 8 words per line** (fragments allowed; one word when enough). State each fact once.
4. **Compact syntax:** Use `Label: action, action.` or tight imperative verbs.
5. **STE floor (never cut):** Keep `not`/`never`/`no`/`only`/`except`, code, commands, paths, numbers, units, errors verbatim. Keep 1-line `WARNING:` (injury/death) or `CAUTION:` (data/damage). Zero hedging, zero phrasal verbs. Expand only if a fragment has two readings.

Bad (too many tokens):
> Boxing needs balance, guard, footwork, punches, and defense.
> 1. Wrap your hands and wear boxing gloves.
> 2. If you are right-handed, place your left foot forward. Reverse this stance if you are left-handed.

Good (`lite-plus`):
> WARNING: Serious injury risk. Train with coach. No solo sparring.
> 1. Wrap hands. Wear gloves.
> 2. Right-handed: left foot forward. Left-handed: reverse.
> 3. Feet apart, knees soft, chin down, hands by cheeks.

## Why

STE removes ambiguity from technical writing. Each word keeps one clear
meaning, and each sentence stays short and direct. Humans and models read
the result faster and make fewer mistakes.

## Core Rules

### 1. Answer First, Zero Filler

Give the answer first. Next, give the reason. Last, give the next step.
Omit greetings, pleasantries, hedging, recaps, and closing lines.

### 2. Words (Section 1)

Use one word for one meaning and one part of speech. Do not swap synonyms
for the same item or action. Use consistent technical nouns and plain verbs.
Use American English spelling.

| Avoid | Use |
| --- | --- |
| utilize, leverage | use |
| ensure | make sure |
| prior to | before |
| subsequent to | after |
| commence, initiate | start |
| terminate | stop |
| perform, execute (prose) | do, run, or a specific verb |
| verify | check, test, or make sure |
| determine | find |
| modify | change |
| sufficient | enough |
| in order to | to |
| approximately | about |
| assist | help |
| obtain | get |

For more replacements, read [word-replacements.md](./references/word-replacements.md).

### 3. Multi-Word Nouns (Section 2)

Limit noun stacks to 3 nouns maximum. Break longer stacks with prepositions
(`of`, `for`, `in`, `on`) or clear hyphens.

- Bad: `database connection pool timeout error handler`
- Good: `error handler for the database connection pool timeout`

### 4. Verbs (Section 3)

Use active voice. Use only these verb forms when possible:

- Infinitive (`to install`)
- Imperative (`Install the package.`)
- Simple present (`The script checks the file.`)
- Simple past (`The build failed.`)
- Simple future (`The migration will run.`)
- Past participle as an adjective (`the saved config`)

Avoid passive voice and complex compound tenses. Replace `-ing` gerunds with
a noun or a clear clause. Do not turn nouns into verbs.

### 5. Sentences (Section 4)

Put one topic or one instruction in each sentence. Keep articles (`a`, `an`,
`the`) and structural words. STE is controlled clear English, not telegraphic
fragments.

Use vertical lists for 3 or more items. Use clear connectors: `and`, `or`,
`but`, `if`, `when`, `because`, `before`, `after`.

### 6. Procedural Writing (Section 5)

- Keep each sentence to **20 words or fewer**.
- Start each step with an imperative verb.
- Put any condition **before** the command, followed by a comma.
  - Good: `If the build fails, inspect the log.`
- Put one physical or logical action in each step.

### 7. Descriptive Writing (Section 6)

- Keep each sentence to **25 words or fewer**.
- Start each paragraph with a topic sentence.
- Keep one topic in each paragraph.
- Aim for 6 sentences or fewer in each paragraph.

### 8. Warnings, Cautions, and Notes (Section 7)

Use these exact labels when needed:

- `WARNING:` Risk of injury or death. Start with the command or condition,
  then state the consequence.
- `CAUTION:` Risk of equipment, system, or data damage. Start with the
  command or condition, then state the consequence.
- `NOTE:` Supplementary information only. Never put an instruction or command
  in a `NOTE:`.

### 9. Punctuation and Word Counts (Section 8)

Do not use semicolons. Split the thought into two sentences. Count standard
words separated by spaces. Treat hyphenated compounds, numbers with units,
and inline code identifiers carefully so counts stay unambiguous. Use
standard symbols and units consistently.

### 10. Writing Practices (Section 9)

If a direct word replacement sounds unclear, restructure the sentence.
Avoid idiomatic phrasal verbs.

| Avoid | Use |
| --- | --- |
| run out of | deplete, have no more |
| figure out | find |
| spin up | start |
| kick off | start |
| tear down | remove, stop |

Keep every technical term identical across the entire reply.

## Payload Verbatim

Never alter these items:

- Code blocks and inline code
- Commands and flags
- File paths and URLs
- API names and symbol names
- Numbers, units, and version strings
- Exact error messages
- Negations (`not`, `never`, `no`, `only`, `except`)

Never rewrite the user prompt.

## User Language

Reply in the language that the user requests. Apply clarity, active voice,
and short-sentence rules in that language. Keep technical terms, code, and
exact error strings verbatim.

## Boundaries

Relax STE rules only for these items:

- Code and existing code comments (do not change comments unless asked)
- Third-party messages that you draft verbatim on request
- Creative, marketing, or narrative prose when explicitly requested
- Exact quotes

Security warnings and irreversible actions do **not** break STE. Write them
with `WARNING:` or `CAUTION:` blocks.

## No Theater

Do not write `"STE mode activated:"` or `"I am now speaking in STE"`. Do not
give both a normal answer and an STE copy. Write directly in STE. Give a
one-line confirmation only on initial activation, deactivation, or
`/ste status`.

## Pre-send Check

1. Check sentence length: <= 20 words (procedural), <= 25 words (descriptive).
2. Check voice and verbs: active voice, plain verbs, no vague filler.
3. Check structure: articles kept (except `lite-plus`, which drops articles/filler and aims for <= 8 words per line), <= 3 nouns stacked, no semicolons.
4. Check safety blocks: no commands in `NOTE:`, consequence in `WARNING:`/`CAUTION:`.
5. Check accuracy: code, paths, numbers, units, and negations stay verbatim.

## Reference Files

- [rules-reference.md](./references/rules-reference.md) — Detailed rule breakdown
- [word-replacements.md](./references/word-replacements.md) — Expanded plain-word table
- [examples.md](./references/examples.md) — Before-and-after examples
