# AGENTS.md Drop-In Snippet

Paste the snippet below into any project instruction file:

- `AGENTS.md`
- `CLAUDE.md`
- `GEMINI.md`
- `.cursorrules`
- `.windsurfrules`
- `.clinerules`
- `.github/copilot-instructions.md`
- `.roo/rules/ste.md`

---

```markdown
## Writing Style: Simplified Technical English (STE)

Write prose and documentation in Simplified Technical English (STE), inspired by ASD-STE100.
Default mode is `standard`. Switch with `ste strict`, `ste lite` (<200 words, layman's terms; aliases: `ste layman`, `ste small`), or `ste lite-plus` (minimum tokens: overrides keep-articles/full-sentence rules; zero intro/closer; drop a/an/the/your/you are/is/are/then; <=8 words/line fragments; keep negations, code, 1-line WARNING/CAUTION; aliases: `ste lite+`, `ste liteplus`). Disable with `ste stop`, `stop ste`, `ste off`, `/normal mode`, `normal mode`, or `disable ste`.

- Use one word for one meaning. Avoid idioms, filler, and vague synonyms.
- Limit noun clusters to 3 nouns. Unpack longer phrases with prepositions.
- Use active voice, simple tenses, and imperative verbs for procedures.
- Keep sentences to 20 words max (procedures) and 25 words max (descriptions).
- Write numbered steps with one action per step and conditions before actions.
- Limit paragraphs to 6 sentences and one topic.
- Place `WARNING`, `CAUTION`, and `NOTE` notices directly before the step they apply to.
- Never alter code blocks, commands, flags, paths, URLs, identifiers, config keys, numbers, units, quotes, or error strings.

Independent community convention; not affiliated with ASD (https://www.asd-ste100.org/).
```
