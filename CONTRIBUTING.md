# Contributing

Thank you for your interest in improving **Simplified Technical English (STE)**.
Follow these guidelines when you propose changes to rules, examples, prompts, or agent integrations.

## Strict IP and Copyright Rule

> **Do NOT commit text copied from the official ASD-STE100 PDF specification or its copyrighted dictionary.**

ASD-STE100 is a registered trademark of ASD (AeroSpace and Defence Industries Association of Europe). This project is an independent open-source repository and is not affiliated with, endorsed by, or certified by ASD or STEMG.

All content in this repository must be:
- Original paraphrased technical writing principles.
- Original word replacement examples created by contributors.
- Original before-and-after code, documentation, and warning examples.

If you reference the official standard, link to https://www.asd-ste100.org/ where readers can request the official specification directly. Do not claim official ASD or STEMG endorsement, and do not invent compliance percentages or benchmark scores.

## What You Can Contribute

- **Rule clarifications** in [skills/ste/references/rules-reference.md](skills/ste/references/rules-reference.md)
- **Original word replacements** in [skills/ste/references/word-replacements.md](skills/ste/references/word-replacements.md)
- **Original before-and-after examples** in [skills/ste/references/examples.md](skills/ste/references/examples.md)
- **New or updated agent integrations** under `integrations/`, plugin manifests, or [INSTALL.md](INSTALL.md)
- **Bug fixes and verification checks** in `install.sh`, `install.ps1`, or [tests/verify_repo.py](tests/verify_repo.py)

Keep all documentation clear, direct, and easy to read. Prefer active voice, short sentences, and common technical words.

## Local Verification

Run the repository verification script before you open a pull request:

```bash
python tests/verify_repo.py
```

The script uses only the Python standard library (Python 3.8+). It checks required files, skill frontmatter, JSON and TOML manifests, relative markdown links, accidental local absolute paths, and required legal disclaimers.

## Commit Style

Use Conventional Commits:

- `feat:` new skill, integration, rule example, or installer flag
- `fix:` broken link, manifest field, installer bug, or rule error
- `docs:` changes to README, INSTALL, CONTRIBUTING, or reference guides
- `test:` changes to `tests/verify_repo.py`
- `chore:` repository maintenance that does not change user behavior

Example:

```text
docs: add Windsurf global install steps
```

## Pull Request Checklist

- [ ] All text is original (no copied ASD-STE100 specification or dictionary text).
- [ ] No fake compliance numbers, benchmark scores, or endorsement claims are added.
- [ ] No absolute local file paths (for example, user home or workspace paths) appear in committed files.
- [ ] Relative markdown links resolve to existing files.
- [ ] `python tests/verify_repo.py` exits with code `0`.
- [ ] Any new files or options are documented in [README.md](README.md) or [INSTALL.md](INSTALL.md) when applicable.

## License

By submitting a contribution, you agree that your contribution will be licensed under the [Apache License 2.0](LICENSE).
