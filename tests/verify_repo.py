#!/usr/bin/env python3
"""Verify repository structure, manifests, links, and disclaimers.

Uses only the Python standard library (Python 3.8+).
Exits with code 0 when all checks pass, or 1 if any check fails.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

try:
    import tomllib  # Python 3.11+
except ImportError:  # pragma: no cover
    tomllib = None  # type: ignore[assignment]


REPO_ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    "skills/ste/SKILL.md",
    "skills/ste-help/SKILL.md",
    "skills/ste-rewrite/SKILL.md",
    "skills/ste-review/SKILL.md",
    "skills/ste/references/rules-reference.md",
    "skills/ste/references/word-replacements.md",
    "skills/ste/references/examples.md",
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
    ".codex-plugin/plugin.json",
    ".cursor-plugin/plugin.json",
    "gemini-extension.json",
    "GEMINI.md",
    "commands/ste.toml",
    "commands/ste-help.toml",
    "commands/ste-rewrite.toml",
    "commands/ste-review.toml",
    "prompts/SYSTEM_PROMPT.md",
    "prompts/SYSTEM_PROMPT_COMPACT.md",
    "prompts/AGENTS.snippet.md",
    "integrations/opencode/README.md",
    "integrations/deepseek/README.md",
    "install.sh",
    "install.ps1",
    "LICENSE",
    "CONTRIBUTING.md",
    "INSTALL.md",
    "README.md",
]

SHIPPED_SKILLS = ["ste", "ste-help", "ste-rewrite", "ste-review"]

# Patterns for accidental absolute local paths (Windows user/workspace dirs, macOS/Linux user homes).
ABSOLUTE_PATH_PATTERNS = [
    re.compile(r"[A-Za-z]:\\Users\\[^\\\s\"'`)]+"),
    re.compile(r"[A-Za-z]:/Users/[^/\s\"'`)]+"),
    re.compile(r"[A-Za-z]:\\REA\\", re.IGNORECASE),
    re.compile(r"[A-Za-z]:/REA/", re.IGNORECASE),
    re.compile(r"/Users/[A-Za-z0-9._-]+/"),
    re.compile(r"/home/[A-Za-z0-9._-]+/"),
]

# Markdown inline links: [label](target) — skip image syntax only if desired; both are fine to validate.
MD_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def parse_frontmatter(text: str) -> Tuple[Optional[Dict[str, str]], Optional[str]]:
    """Parse minimal YAML frontmatter between leading --- delimiters."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, "Missing opening '---' YAML frontmatter delimiter"

    end_idx: Optional[int] = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return None, "Missing closing '---' YAML frontmatter delimiter"

    data: Dict[str, str] = {}
    current_key: Optional[str] = None
    for raw in lines[1:end_idx]:
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if raw.startswith((" ", "\t")) and current_key is not None:
            # Continuation of a multiline scalar value (e.g. folded/block scalar).
            data[current_key] = (data[current_key] + " " + stripped).strip()
            continue
        if ":" not in raw:
            return None, f"Invalid frontmatter line: {raw!r}"
        key, val = raw.split(":", 1)
        key = key.strip()
        val = val.strip()
        if val in (">", "|", ">-", "|-"):
            val = ""
        elif (len(val) >= 2) and (val[0] == val[-1]) and val[0] in ("'", '"'):
            val = val[1:-1]
        data[key] = val
        current_key = key

    return data, None


def strip_fenced_code_blocks(text: str) -> str:
    """Replace fenced code blocks with blank lines to avoid false-positive link checks."""
    out: List[str] = []
    in_fence = False
    fence_marker = ""
    for line in text.splitlines():
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            marker = stripped[:3]
            if not in_fence:
                in_fence = True
                fence_marker = marker
                out.append("")
                continue
            if marker == fence_marker:
                in_fence = False
                fence_marker = ""
                out.append("")
                continue
        out.append("" if in_fence else line)
    return "\n".join(out)


def parse_toml_fallback(text: str) -> Tuple[Dict[str, str], List[str]]:
    """Minimal TOML validator for Python 3.8-3.10 command files."""
    errors: List[str] = []
    values: Dict[str, str] = {}
    in_multiline: Optional[str] = None
    active_key: Optional[str] = None
    buf: List[str] = []

    for lineno, raw in enumerate(text.splitlines(), start=1):
        if in_multiline is not None:
            end_pos = raw.find(in_multiline)
            if end_pos != -1:
                buf.append(raw[:end_pos])
                if active_key:
                    values[active_key] = "\n".join(buf).strip()
                in_multiline = None
                active_key = None
                buf = []
            else:
                buf.append(raw)
            continue

        stripped = raw.strip()
        if not stripped or stripped.startswith("#") or stripped.startswith("["):
            continue
        if "=" not in raw:
            errors.append(f"Line {lineno}: expected key = value")
            continue
        key, rhs = raw.split("=", 1)
        key = key.strip()
        rhs = rhs.strip()
        if not key:
            errors.append(f"Line {lineno}: empty key")
            continue

        if rhs.startswith('"""') or rhs.startswith("'''"):
            delim = rhs[:3]
            rest = rhs[3:]
            end_pos = rest.find(delim)
            if end_pos != -1:
                values[key] = rest[:end_pos].strip()
            else:
                in_multiline = delim
                active_key = key
                buf = [rest]
        elif rhs.startswith('"') or rhs.startswith("'"):
            quote = rhs[0]
            if len(rhs) < 2 or not rhs.endswith(quote):
                errors.append(f"Line {lineno}: unbalanced quote for key {key!r}")
            else:
                values[key] = rhs[1:-1]
        else:
            values[key] = rhs

    if in_multiline is not None:
        errors.append(f"Unclosed multiline string for key {active_key!r}")

    return values, errors


def check_required_files(errors: List[str]) -> int:
    count = 0
    for rel in REQUIRED_FILES:
        count += 1
        if not (REPO_ROOT / rel).is_file():
            errors.append(f"[required-file] Missing: {rel}")
    return count


def check_skills(errors: List[str]) -> int:
    skill_files = sorted(REPO_ROOT.glob("skills/*/SKILL.md"))
    if not skill_files:
        errors.append("[skills] No skills/*/SKILL.md files found")
        return 0
    for path in skill_files:
        rel = path.relative_to(REPO_ROOT).as_posix()
        expected_name = path.parent.name
        text = path.read_text(encoding="utf-8")
        fm, err = parse_frontmatter(text)
        if err:
            errors.append(f"[skill-frontmatter] {rel}: {err}")
            continue
        assert fm is not None
        actual_name = fm.get("name", "").strip()
        description = fm.get("description", "").strip()
        if actual_name != expected_name:
            errors.append(
                f"[skill-frontmatter] {rel}: name {actual_name!r} does not match directory {expected_name!r}"
            )
        if not description:
            errors.append(f"[skill-frontmatter] {rel}: missing or empty 'description'")
    return len(skill_files)


def check_json_manifests(errors: List[str]) -> int:
    candidates = [
        REPO_ROOT / ".claude-plugin" / "plugin.json",
        REPO_ROOT / ".claude-plugin" / "marketplace.json",
        REPO_ROOT / ".codex-plugin" / "plugin.json",
        REPO_ROOT / ".cursor-plugin" / "plugin.json",
        REPO_ROOT / "gemini-extension.json",
    ]
    checked = 0
    for path in candidates:
        if not path.is_file():
            continue
        checked += 1
        rel = path.relative_to(REPO_ROOT).as_posix()
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"[json-manifest] {rel}: invalid JSON ({exc})")
            continue
        if not isinstance(data, dict):
            errors.append(f"[json-manifest] {rel}: top-level value must be an object")
            continue

        if path.name == "marketplace.json":
            for field in ("name", "description"):
                val = data.get(field)
                if (not val) and isinstance(data.get("metadata"), dict):
                    val = data["metadata"].get(field)
                if not isinstance(val, str) or not val.strip():
                    errors.append(f"[json-manifest] {rel}: missing or empty required field {field!r}")
            plugins = data.get("plugins")
            if not isinstance(plugins, list) or not plugins:
                errors.append(f"[json-manifest] {rel}: missing or empty 'plugins' array")
            else:
                for idx, entry in enumerate(plugins):
                    if not isinstance(entry, dict):
                        errors.append(f"[json-manifest] {rel}: plugins[{idx}] must be an object")
                        continue
                    for field in ("name", "version", "description"):
                        val = entry.get(field)
                        if not isinstance(val, str) or not val.strip():
                            errors.append(
                                f"[json-manifest] {rel}: plugins[{idx}] missing or empty field {field!r}"
                            )
        else:
            for field in ("name", "version", "description"):
                val = data.get(field)
                if not isinstance(val, str) or not val.strip():
                    errors.append(f"[json-manifest] {rel}: missing or empty required field {field!r}")
    return checked


def check_toml_commands(errors: List[str]) -> int:
    toml_files = sorted(REPO_ROOT.glob("commands/*.toml"))
    if not toml_files:
        errors.append("[toml-commands] No commands/*.toml files found")
        return 0
    for path in toml_files:
        rel = path.relative_to(REPO_ROOT).as_posix()
        text = path.read_text(encoding="utf-8")
        if tomllib is not None:
            try:
                data = tomllib.loads(text)
            except Exception as exc:  # tomllib.TOMLDecodeError
                errors.append(f"[toml-commands] {rel}: invalid TOML ({exc})")
                continue
        else:
            data, parse_errs = parse_toml_fallback(text)
            for pe in parse_errs:
                errors.append(f"[toml-commands] {rel}: {pe}")
            if parse_errs:
                continue

        for field in ("description", "prompt"):
            val = data.get(field)
            if not isinstance(val, str) or not val.strip():
                errors.append(f"[toml-commands] {rel}: missing or empty required field {field!r}")
    return len(toml_files)


def check_readme_skills(errors: List[str]) -> int:
    readme = REPO_ROOT / "README.md"
    if not readme.is_file():
        return 0
    text = readme.read_text(encoding="utf-8")
    for skill in SHIPPED_SKILLS:
        if f"`{skill}`" not in text:
            errors.append(f"[readme-skills] README.md does not mention `{skill}` in backticks")
    return len(SHIPPED_SKILLS)


def iter_doc_files() -> List[Path]:
    files: List[Path] = []
    for fixed in ("README.md", "INSTALL.md", "CONTRIBUTING.md", "GEMINI.md"):
        p = REPO_ROOT / fixed
        if p.is_file():
            files.append(p)
    for pattern in ("skills/**/*.md", "prompts/*.md", "integrations/**/*.md"):
        for p in sorted(REPO_ROOT.glob(pattern)):
            if p.is_file() and p not in files:
                files.append(p)
    return files


def check_markdown_links(doc_files: List[Path], errors: List[str]) -> int:
    checked = 0
    for path in doc_files:
        rel = path.relative_to(REPO_ROOT).as_posix()
        text = strip_fenced_code_blocks(path.read_text(encoding="utf-8"))
        for match in MD_LINK_RE.finditer(text):
            raw_target = match.group(1).strip()
            # Drop optional link title: path "title"
            target = raw_target.split()[0] if raw_target else ""
            if not target:
                continue
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            # Strip #anchor fragment and ?query if present.
            file_part = target.split("#", 1)[0].split("?", 1)[0]
            if not file_part:
                continue
            checked += 1
            resolved = (path.parent / file_part).resolve()
            if not resolved.exists():
                errors.append(f"[broken-link] {rel}: target {target!r} does not exist")
    return checked


def check_no_local_paths(doc_files: List[Path], errors: List[str]) -> int:
    for path in doc_files:
        rel = path.relative_to(REPO_ROOT).as_posix()
        text = path.read_text(encoding="utf-8")
        for lineno, line in enumerate(text.splitlines(), start=1):
            for pat in ABSOLUTE_PATH_PATTERNS:
                m = pat.search(line)
                if m:
                    errors.append(
                        f"[local-path] {rel}:{lineno}: found accidental local absolute path {m.group(0)!r}"
                    )
    return len(doc_files)


def check_legal_disclaimers(errors: List[str]) -> int:
    targets = [REPO_ROOT / "README.md", REPO_ROOT / "skills" / "ste" / "SKILL.md"]
    non_affil_terms = ("not affiliated", "independent", "not endorsed")
    checked = 0
    for path in targets:
        if not path.is_file():
            continue
        checked += 1
        rel = path.relative_to(REPO_ROOT).as_posix()
        lower = path.read_text(encoding="utf-8").lower()
        if "asd-ste100.org" not in lower:
            errors.append(f"[disclaimer] {rel}: missing reference to asd-ste100.org")
        if not any(term in lower for term in non_affil_terms):
            errors.append(f"[disclaimer] {rel}: missing non-affiliation statement")
    return checked


def main() -> int:
    errors: List[str] = []

    req_count = check_required_files(errors)
    skill_count = check_skills(errors)
    json_count = check_json_manifests(errors)
    toml_count = check_toml_commands(errors)
    readme_skill_count = check_readme_skills(errors)
    doc_files = iter_doc_files()
    link_count = check_markdown_links(doc_files, errors)
    path_count = check_no_local_paths(doc_files, errors)
    disclaimer_count = check_legal_disclaimers(errors)

    print("Simplified Technical English — Repository Verification")
    print("=" * 56)
    print(f"Required files checked : {req_count}")
    print(f"Skill files checked    : {skill_count}")
    print(f"JSON manifests checked : {json_count}")
    print(f"TOML commands checked  : {toml_count}")
    print(f"README skills checked  : {readme_skill_count}")
    print(f"Relative links checked : {link_count}")
    print(f"Docs scanned for paths : {path_count}")
    print(f"Disclaimers checked    : {disclaimer_count}")

    if errors:
        print("\nFAILED:")
        for err in errors:
            print(f"  - {err}")
        print(f"\nTotal errors: {len(errors)}")
        return 1

    print("\nPASSED: All checks succeeded.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
