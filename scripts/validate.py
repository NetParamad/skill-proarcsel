#!/usr/bin/env python3
"""Validate the static structure and documentation of the proarcsel skill repo."""

from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote

try:
    import yaml
except ModuleNotFoundError:
    print(
        "PyYAML is required. Run: python3 -m pip install -r requirements-dev.txt",
        file=sys.stderr,
    )
    raise SystemExit(2)


EXPECTED_NAME = "proarcsel"
MAX_DESCRIPTION_LENGTH = 500
ALLOWED_SKILL_KEYS = {
    "name",
    "description",
    "whenToUse",
    "metadata",
    "disable-model-invocation",
    "user-invocable",
}
REQUIRED_FILES = (
    "SKILL.md",
    "README.md",
    "README.th.md",
    "LICENSE",
    "references/structure-examples.md",
    "evals/README.md",
    "evals/scenarios.md",
    "scripts/test_validate.py",
    ".github/workflows/validate.yml",
)
LINK_RE = re.compile(r"\[[^\]\n]*\]\(([^)\n]+)\)")
HTML_LINK_RE = re.compile(r"""href=["']([^"']+)["']""")
REFERENCE_DEF_RE = re.compile(r"^ {0,3}\[(?!\^)[^\]\n]+\]:\s*(\S+)", re.MULTILINE)
HEADING_RE = re.compile(r"^#{1,6}\s+(.*\S)\s*$")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
SKIP_PARTS = {".git", "__pycache__"}


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8").replace("\r\n", "\n").replace("\r", "\n")


def mask_fenced_code(text: str) -> str:
    """Blank fenced code blocks while preserving line numbers."""
    result = []
    fence = None
    for line in text.splitlines():
        match = FENCE_RE.match(line)
        if match:
            marker = match.group(1)[0]
            if fence is None:
                fence = marker
            elif fence == marker:
                fence = None
            result.append("")
        elif fence is not None:
            result.append("")
        else:
            result.append(line)
    return "\n".join(result)


def heading_anchors(text: str) -> set[str]:
    """Return GitHub-style anchors for markdown headings outside code fences."""
    anchors = set()
    used: dict[str, int] = {}
    for line in mask_fenced_code(text).splitlines():
        match = HEADING_RE.match(line)
        if not match:
            continue
        heading = match.group(1).strip()
        # GitHub drops punctuation but keeps letters, numbers, marks, spaces,
        # hyphens, and underscores. Thai combining marks must be preserved.
        slug = "".join(
            char
            for char in heading.lower()
            if char in "-_ " or unicodedata.category(char)[0] in {"L", "N", "M"}
        ).replace(" ", "-")
        count = used.get(slug, 0)
        anchors.add(slug if count == 0 else f"{slug}-{count}")
        used[slug] = count + 1
    return anchors


def parse_frontmatter(text: str, errors: list[str]) -> dict | None:
    if not text.startswith("---\n"):
        errors.append("SKILL.md: missing opening YAML frontmatter delimiter")
        return None
    lines = text.splitlines(keepends=True)
    closing = next(
        (i for i in range(1, len(lines)) if lines[i].rstrip("\n") == "---"),
        None,
    )
    if closing is None:
        errors.append("SKILL.md: missing closing YAML frontmatter delimiter")
        return None
    try:
        data = yaml.safe_load("".join(lines[1:closing]))
    except yaml.YAMLError as exc:
        errors.append(f"SKILL.md: invalid YAML frontmatter ({exc})")
        return None
    if not isinstance(data, dict):
        errors.append("SKILL.md: frontmatter must be a mapping")
        return None
    return data


def parse_dsh_boolean(value: object) -> bool | None:
    """Normalize the boolean forms accepted by DSH frontmatter."""
    if isinstance(value, bool):
        return value
    if isinstance(value, int) and value in (0, 1):
        return bool(value)
    if isinstance(value, str):
        normalized = value.strip().lower()
        if normalized in {"true", "yes", "on", "1"}:
            return True
        if normalized in {"false", "no", "off", "0"}:
            return False
    return None


def validate_skill(root: Path, errors: list[str]) -> None:
    skill_path = root / "SKILL.md"
    if not skill_path.is_file():
        errors.append("SKILL.md: file is missing")
        return
    text = read_text(skill_path)
    data = parse_frontmatter(text, errors)
    if data is None:
        return

    unknown = sorted(set(data) - ALLOWED_SKILL_KEYS)
    if unknown:
        errors.append(f"SKILL.md: unknown frontmatter keys: {', '.join(unknown)}")

    name = data.get("name")
    if name != EXPECTED_NAME:
        errors.append(f"SKILL.md: name must be {EXPECTED_NAME!r}, got {name!r}")

    description = data.get("description")
    if not isinstance(description, str) or not description.strip():
        errors.append("SKILL.md: description must be a non-empty string")
    else:
        if len(description) > MAX_DESCRIPTION_LENGTH:
            errors.append(
                "SKILL.md: description is "
                f"{len(description)} characters; limit is {MAX_DESCRIPTION_LENGTH}"
            )
        for term in ("Monorepo", "Polyrepo", "tech stack"):
            if term.lower() not in description.lower():
                errors.append(f"SKILL.md: description must mention {term!r}")

    invocation_flags = (
        ("disable-model-invocation", True, "must stay model-invocable"),
        ("user-invocable", False, "must stay user-invocable"),
    )
    for key, disallowed, message in invocation_flags:
        if key not in data:
            continue
        parsed = parse_dsh_boolean(data[key])
        if parsed is None:
            errors.append(f"SKILL.md: {key} must be a boolean")
        elif parsed is disallowed:
            errors.append(f"SKILL.md: {message}")


def validate_links(root: Path, errors: list[str]) -> None:
    cache: dict[Path, set[str]] = {}
    for path in sorted(root.rglob("*.md")):
        if any(part in SKIP_PARTS for part in path.parts):
            continue
        rel = path.relative_to(root)
        text = read_text(path)
        scanned = mask_fenced_code(text)
        for pattern in (LINK_RE, HTML_LINK_RE, REFERENCE_DEF_RE):
            for match in pattern.finditer(scanned):
                raw = match.group(1).strip()
                if raw.startswith("<") and ">" in raw:
                    target = raw[1 : raw.index(">")]
                else:
                    target = raw.split()[0] if raw else ""
                if not target or target.startswith("#"):
                    local_part, fragment = "", target.lstrip("#")
                else:
                    if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target):
                        continue
                    local_part, _, fragment = target.partition("#")
                    local_part = unquote(local_part)
                    fragment = unquote(fragment)

                line = scanned.count("\n", 0, match.start()) + 1
                target_path = (
                    path.parent / local_part if local_part else path
                ).resolve()
                try:
                    target_path.relative_to(root)
                except ValueError:
                    errors.append(f"{rel}:{line}: link target escapes the repository: {target}")
                    continue
                if not target_path.exists():
                    errors.append(f"{rel}:{line}: missing link target: {target}")
                    continue
                if fragment and target_path.is_file() and target_path.suffix.lower() == ".md":
                    anchors = cache.setdefault(target_path, heading_anchors(read_text(target_path)))
                    if fragment not in anchors:
                        errors.append(f"{rel}:{line}: missing heading anchor: {target}")


def validate_text_files(root: Path, errors: list[str]) -> None:
    for path in sorted(root.rglob("*")):
        if not path.is_file() or any(part in SKIP_PARTS for part in path.parts):
            continue
        try:
            text = read_text(path)
        except UnicodeDecodeError:
            errors.append(f"{path.relative_to(root)}: file is not valid UTF-8 text")
            continue
        rel = path.relative_to(root)
        for number, line in enumerate(text.splitlines(), 1):
            if line != line.rstrip(" \t"):
                errors.append(f"{rel}:{number}: trailing whitespace")
        if text and not text.endswith("\n"):
            errors.append(f"{rel}: missing final newline")


def validate(root: Path) -> list[str]:
    root = root.resolve()
    errors: list[str] = []
    for rel in REQUIRED_FILES:
        if not (root / rel).is_file():
            errors.append(f"{rel}: required file is missing")
    if errors:
        return errors

    validate_skill(root, errors)
    license_text = read_text(root / "LICENSE")
    if "MIT License" not in license_text or "Copyright" not in license_text:
        errors.append("LICENSE: expected an MIT License with a copyright notice")
    validate_links(root, errors)
    validate_text_files(root, errors)
    return errors


def main() -> int:
    default_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=default_root)
    args = parser.parse_args()
    errors = validate(args.root)
    if errors:
        print(f"{len(errors)} validation error(s):", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1
    print("All static validation checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
