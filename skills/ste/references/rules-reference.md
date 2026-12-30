# STE Rules Reference

> **Disclaimer:** This document is an independent, open-source reference inspired by the widely known principles of ASD-STE100 (Simplified Technical English). It is not affiliated with, endorsed by, or certified by ASD or STEMG. It does not reproduce the official ASD-STE100 specification text or its controlled dictionary. For the official standard (free on request), visit [https://www.asd-ste100.org/](https://www.asd-ste100.org/).

This guide organizes the core principles into the **9 rule sections** used in modern ASD-STE100 structure (through Issue 9), adapted for practical software engineering, DevOps, API documentation, and hardware maintenance.

---

## Section 1: Words

Use clear, exact, consistent words so that readers do not guess your meaning.

### Core Principles
- **One word, one meaning, one part of speech.** Do not use the same word as both a noun and a verb, or with two different meanings in the same document.
- **No synonyms for style.** If you pick `delete` for removing a record, do not switch to `erase`, `purge`, or `remove` in the next sentence.
- **Use technical nouns carefully.** Domain-specific terms (for example, `Kubernetes pod`, `webhook`, `TLS certificate`, `hydraulic actuator`) are allowed when no common word preserves the exact meaning. Define them once and keep them consistent.
- **Use technical verbs only when required.** Standard engineering verbs (for example, `compile`, `deploy`, `encrypt`, `torque`) are acceptable when plain verbs would lose precision.
- **Use American English spelling consistently.** For example: `color`, `analyze`, `behavior`, `center`, `catalog`, `license`, `program`.

### Examples

| Rule | Before | After (STE) |
| --- | --- | --- |
| One meaning per word | Check the valve, write a check for the part, and check the log for errors. | Inspect the valve. Pay the supplier for the part. Examine the log for errors. |
| One part of speech | Oil the bearing with clean oil. | Apply clean oil to the bearing. |
| One part of speech | SSH into the host and grep the log. | Connect to the host with SSH. Search the log for the error text. |
| No synonyms | First remove the old token, then delete the cache entry, and finally erase the temp file. | 1. Delete the old token. 2. Delete the cache entry. 3. Delete the temporary file. |

---

## Section 2: Multi-Word Nouns

Long chains of nouns force readers to guess which word modifies which.

### Core Principles
- **Maximum of 3 nouns in a row.** If a phrase has 4 or more stacked nouns, break it with prepositions (`of`, `for`, `in`, `on`, `to`, `with`).
- **Keep compound names readable.** Even 3-noun clusters can be ambiguous if the reader does not know your domain. Break them when clarity improves.
- **Use hyphens consistently for unit modifiers** before a noun (for example, `read-only token`, `high-pressure hose`, `low-latency path`). Do not chain hyphens to smuggle in a 5-noun cluster.

### Examples

| Before (Noun Stack) | Nouns | After (STE) |
| --- | --- | --- |
| Run the production database backup verification script. | 5 | Run the verification script for the backup of the production database. |
| Replace the hydraulic pump pressure relief valve. | 5 | Replace the relief valve for the pressure of the hydraulic pump. |
| Check the user authentication token expiration policy. | 5 | Check the expiration policy for user authentication tokens. |
| Open the container image vulnerability scan report. | 5 | Open the scan report for container image vulnerabilities. |

---

## Section 3: Verbs

Predictable verb forms make instructions easier to read, translate, and review.

### Allowed Verb Forms Matrix

| Form | Purpose | Compliant Example |
| --- | --- | --- |
| Infinitive (`to + verb`) | Purpose or complement | Use this flag to start the worker. |
| Imperative (`verb`) | Procedural commands | Disconnect the power cable before you open the panel. |
| Simple present | Facts, system behavior, states | The service sends a heartbeat every 30 seconds. |
| Simple past | Completed past events | The migration failed at step 3. |
| Simple future (`will + verb`) | Expected future outcomes | The server will restart after the update completes. |
| Past participle (adjective only) | Resulting state, not action | Keep the cover locked during the test. |

### Forms to Avoid

| Form | Before | After (STE) |
| --- | --- | --- |
| Passive voice | The config file is loaded by the daemon on startup. | The daemon loads the configuration file when it starts. |
| Present / past perfect | The deployment has finished and the old pods have been terminated. | The deployment finished. The controller stopped the old pods. |
| Progressive `-ing` bloat | The worker is currently experiencing delays while processing requests. | The worker delays incoming requests. |
| Noun-to-verb conversion | Please action the ticket and impact the schedule. | Complete the ticket. Update the schedule if the work changes the release date. |
| Formal `be to` modals | The operator is to confirm that the valve is closed. | Make sure that the valve is closed. |

> **Note:** True technical nouns that end in `-ing` (such as `warning`, `wiring`, `bearing`, `logging`, and `coupling`) are nouns, not progressive verbs.

---

## Section 4: Sentences

Write short, direct, complete sentences that carry one clear idea.

### Core Principles
- **One topic or instruction per sentence.** Split compound statements into separate sentences or numbered steps.
- **Keep articles and structural words.** Do not drop `a`, `an`, `the`, or `that` to save space. Telegraphic fragments create ambiguity and fail STE.
- **Use vertical lists** for 3 or more items, conditions, or steps. Introduce each list with a complete sentence ending in a colon, and keep items parallel.
- **Use simple, single-meaning connectors:** `and`, `or`, `but`, `if`, `when`, `before`, `after`, `until`, `because`, `so that`, and `while` (for time only, not contrast). Avoid `whilst`, `hence`, `thus`, `moreover`, `furthermore`, `nevertheless`, `whereas`, `in order to`, and `due to the fact that`.

### Examples

| Rule | Before | After (STE) |
| --- | --- | --- |
| One instruction per sentence | Stop the service, back up the database, and verify that disk space exceeds 20 GB before you apply the patch. | 1. Stop the service. 2. Back up the database. 3. Make sure that the disk has more than 20 GB of free space. 4. Apply the patch. |
| Keep articles (not caveman) | Remove screw. Pull cover. Check fuse. | 1. Remove the screw. 2. Pull off the cover. 3. Inspect the fuse. |
| Keep `that` | Make sure the cable is connected. | Make sure that the cable is connected. |
| Vertical list | You need Python 3.11+, a valid API token, and write access to the target bucket. | You need these items: (bulleted list: Python 3.11 or newer, a valid API token, write access to the target bucket.) |

---

## Section 5: Procedural Writing

Procedural text tells the reader **what to do** in a repeatable order.

### Core Principles
- **Maximum 20 words per sentence.** Aim for 8 to 18 words for comfortable margin.
- **Start with an imperative verb** (for example, `Open`, `Set`, `Delete`, `Connect`, `Run`).
- **Put conditions first, followed by a comma.** Tell the reader *when* or *if* a step applies before telling them *what to do*.
- **Use sequential numbering** for ordered steps. Put one action in each step.
- **Make the actor clear.** Imperative steps address the reader (`you`). When software or hardware acts automatically, name that subject explicitly with a simple present verb.

### Examples

| Rule | Before | After (STE) |
| --- | --- | --- |
| Condition first | Run the rollback script if the health check fails after deployment. | If the health check fails after deployment, run the rollback script. |
| Split actions | Log into the console, locate the expired certificate, revoke it, and issue a replacement. | 1. Sign in to the console. 2. Find the expired certificate. 3. Revoke the expired certificate. 4. Issue a new certificate. |
| Clear system actor | A backup folder is then created automatically. | The installer creates a backup folder. |

---

## Section 6: Descriptive Writing

Descriptive text explains **how something works**, what changed, or why an issue occurs.

### Core Principles
- **Maximum 25 words per sentence.** Aim for 10 to 22 words.
- **Use active voice.** Name who or what performs the action.
- **Put the topic sentence first.** State the main point in the first sentence of the paragraph.
- **One topic per paragraph.** Keep each paragraph to **6 sentences or fewer**.

### Compliant Example (5 sentences, all active, max 13 words)

> The retry queue prevents message loss during short network outages. When a webhook call fails, the queue stores the message in memory. It waits 5 seconds before it tries again. After 5 failed attempts, the queue moves the message to the dead-letter log. Operators can inspect that log and send the message again.

---

## Section 7: Warnings, Cautions, and Notes

Separate safety hazards, damage risks, and helpful context so readers never miss critical alerts.

### Definitions

| Label | Use For | Structure |
| --- | --- | --- |
| **WARNING:** | Risk of personal injury, electric shock, toxic exposure, or death (physical safety). | Command or condition + specific injury consequence. |
| **CAUTION:** | Risk of damage to equipment, hardware, data, systems, or property (including irreversible data loss or production outages). | Command or condition + specific damage consequence. |
| **NOTE:** | Helpful background information, timing, or clarification. **No hazards and no instructions.** | Pure factual statement(s). |

### Placement Rules
- Place **WARNING:** and **CAUTION:** **immediately before** the step that causes the risk. Never hide them after the step or in a footnote.
- Never put commands or required actions inside a **NOTE:**. Move any required action into a numbered step.
- Do not stack vague labels like `IMPORTANT:` where a clear **CAUTION:** or numbered step belongs.

### Examples

- **Hardware safety (`WARNING:`):**
  > **WARNING:** Disconnect the main power before you open the cabinet. High voltage can cause electric shock or death.

- **Software data loss (`CAUTION:`):**
  > **CAUTION:** Back up the production database before you run this migration. The command deletes obsolete columns and cannot restore their data.

- **Software security (`CAUTION:`):**
  > **CAUTION:** Store the API key in a secret manager, not in source code. Public commits expose the account to unauthorized access.

- **Valid context (`NOTE:`):**
  > **NOTE:** The first build takes about 4 minutes because it downloads dependencies.

- **Invalid `NOTE:` (contains an instruction):**
  - *Bad:* `NOTE: Rotate the token after you finish this test.`
  - *Good:* `4. Rotate the token after you finish the test.`

---

## Section 8: Punctuation and Word Counts

Keep punctuation minimal and count words consistently.

### Punctuation Principles
- **Avoid semicolons (`;`).** Split the thought into two sentences with a period.
- **Minimize parentheses and em-dash asides.** Nested parenthetical notes break reading flow.
- **Use consistent units and symbols.** Put one space between numbers and units (`5 MB`, `30 s`, `25 °C`). Keep `%` formatting consistent across the document.
- **Spell out acronyms on first use.** Write the full name followed by the acronym in parentheses, then use the acronym consistently:
  > Configure Transport Layer Security (TLS) on the gateway. Use TLS 1.3 for all public endpoints.

### Practical Word-Counting Rules for Docs and Code
- Split text on whitespace.
- Count a short hyphenated compound (such as `read-only` or `two-step`) as 1 word. Avoid long hyphenated chains.
- Count an inline code token (`npm test`, `--dry-run`, `config.yaml`) or URL as 1 word when checking prose readability.
- Exclude step numbers (`1.`, `a.`) and alert labels (`WARNING:`, `CAUTION:`, `NOTE:`) from the sentence count.
- Exempt fenced code blocks, CLI output, JSON payloads, stack traces, and exact error strings from word-count limits.
- When a sentence hits 19–20 words (procedural) or 24–25 words (descriptive), split it instead of debating edge cases.

---

## Section 9: Writing Practices

Good technical writing comes from clear structure, not mechanical find-and-replace.

### Core Principles
- **Restructure instead of doing awkward synonym swaps.**
  - *Bad:* "This setting permits the facilitation of faster builds."
  - *Good:* "This setting makes builds faster."
- **Avoid idiomatic phrasal verbs.** Non-native readers and translation tools misread idioms like `hold off on`, `figure out`, `tear down`, and `kick off`.
  - *Bad:* "Hold off on tearing down the cluster until the team figures out the alert."
  - *Good:* "Do not delete the cluster until the team finds the cause of the alert."
- **Maintain document-wide consistency.** Keep terminology, UI button names, capitalization, tense, and unit formats identical from start to finish.
- **Preserve verbatim payloads and user inputs.** Never rewrite user prompts, quoted speech, CLI flags, API payloads, error strings, code identifiers, or legal clauses to force STE compliance.

---

## Quick Comparison: STE vs Plain English vs Caveman

| Dimension | Plain English | STE (Simplified Technical English) | Caveman / Telegraphic |
| --- | --- | --- | --- |
| Primary goal | Natural, readable communication | Zero ambiguity, safety, translation accuracy | Minimum token usage and speed |
| Grammar | Standard, flexible | Strict complete grammar (keeps `a`, `an`, `the`, `that`) | Fragments allowed (drops articles and filler) |
| Word choice | Broad everyday vocabulary | One meaning per word, no synonyms, avoid idioms | Compressed shorthand and abbreviations |
| Sentence length | Flexible (often 15–30+ words) | Max 20 words (procedural), max 25 words (descriptive) | As short as possible (often 3–10 words) |
| Best for | Blog posts, memos, broad prose | Runbooks, safety docs, maintenance, incident guides, API docs | Fast internal chat, compact coding prompts, triage notes |
| Token efficiency | Moderate | High (removes fluff without losing clarity) | Maximum |
| Translation safety | Moderate | Very high | Low (ambiguity rises across languages) |
