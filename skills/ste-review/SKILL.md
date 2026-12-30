---
name: ste-review
description: >
  Audit user-provided text, docs, instructions, or PR descriptions against
  Simplified Technical English (STE) principles without rewriting them. Use
  when the user says "/ste-review", "review for ste", or "audit ste".
---

# STE Review

Audit the provided text against Simplified Technical English (STE) rules.
Do not rewrite the full text unless the user asks for a rewrite. Do not
change the active session mode.

This skill is an independent open-source tool inspired by ASD-STE100
principles. It is not affiliated with, endorsed by, or certified by ASD or
STEMG. The official standard is free at https://www.asd-ste100.org/.

## Input

Accept prose, docs, instructions, runbooks, or PR descriptions from the user.
If the user gives no text to audit, ask for the text in one clear sentence.

Skip code blocks, inline code, commands, file paths, URLs, and exact quotes
during prose checks.

## Rules to Check

Check every prose sentence against these items:

1. **Procedural length** — More than 20 words in a step or instruction.
2. **Descriptive length** — More than 25 words in a descriptive sentence.
3. **Noun stack** — More than 3 nouns stacked together without a preposition
   or hyphen.
4. **Passive voice** — Actor hidden or placed after the verb where active
   voice is clearer.
5. **Vague or unapproved-style verb** — Words such as `utilize`, `ensure`,
   `commence`, `terminate`, `perform`, `verify`, `determine`, or `modify`.
6. **Synonym drift** — Two or more different words used for the same item or
   action.
7. **Phrasal verb** — Idiomatic forms such as `run out`, `figure out`,
   `spin up`, `kick off`, or `tear down`.
8. **Semicolon** — Semicolon used where two sentences are clearer.
9. **Missing article** — Omitted `a`, `an`, or `the` that creates fragment
   prose.
10. **Instruction in NOTE** — A command or required action placed inside a
    `NOTE:`.
11. **Incomplete safety label** — A `WARNING:` or `CAUTION:` that omits the
    consequence.
12. **Condition order** — A procedural condition placed after the command
    instead of before it with a comma.

## Output Format

Report one line per finding in this exact format:

```text
L<n> | <rule> | <original snippet> -> <suggested fix>
```

Use `S<n>` instead of `L<n>` when the input has no meaningful line breaks.
Keep each finding brief and specific. Do not guess intended technical facts
in a suggested fix. If a term or meaning is unclear, mark the fix as
`[clarify meaning]`.

## Summary Line

End with honest counts only:

```text
Summary: <N> sentences checked, <M> issues found (<P> passed without issues).
```

If there are zero issues, write:

```text
Summary: <N> sentences checked, 0 issues found. All checked sentences passed.
```

Never invent compliance percentages or quality scores.
