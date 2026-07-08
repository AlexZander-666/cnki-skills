#!/usr/bin/env python3
"""Validate the CNKI skill pack for Codex personal-skill use."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
REQUIRED_SKILLS = {
    "cnki-advanced-search",
    "cnki-download",
    "cnki-export",
    "cnki-journal-index",
    "cnki-journal-search",
    "cnki-journal-toc",
    "cnki-navigate-pages",
    "cnki-paper-detail",
    "cnki-parse-results",
    "cnki-search",
    "cnki-researcher",
}
ABS_PATH_RE = re.compile(r"(?<![A-Za-z])[A-Za-z]:[\\/]")


def frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        raise ValueError("missing YAML frontmatter")
    end = text.find("\n---", 4)
    if end == -1:
        raise ValueError("unterminated YAML frontmatter")
    data: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"')
    return data


def main() -> int:
    failures: list[str] = []
    skill_names = {p.name for p in SKILLS_DIR.iterdir() if p.is_dir()} if SKILLS_DIR.exists() else set()
    missing = REQUIRED_SKILLS - skill_names
    if missing:
        failures.append(f"missing skill directories: {', '.join(sorted(missing))}")

    for skill in sorted(skill_names):
        skill_dir = SKILLS_DIR / skill
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.exists():
            failures.append(f"{skill}: missing SKILL.md")
            continue
        text = skill_md.read_text(encoding="utf-8")
        try:
            fm = frontmatter(text)
        except ValueError as exc:
            failures.append(f"{skill}: {exc}")
            continue
        if fm.get("name") != skill:
            failures.append(f"{skill}: frontmatter name must match directory")
        description = fm.get("description", "")
        if not description.startswith("Use when"):
            failures.append(f"{skill}: description must start with 'Use when'")
        if "mcp__chrome-devtools__" in text:
            failures.append(f"{skill}: uses Claude-style chrome-devtools tool name")
        if ABS_PATH_RE.search(text):
            failures.append(f"{skill}: contains hardcoded absolute path")
        openai_yaml = skill_dir / "agents" / "openai.yaml"
        if not openai_yaml.exists():
            failures.append(f"{skill}: missing agents/openai.yaml")

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if "Claude Code" in readme:
        failures.append("README.md: still describes the pack as Claude Code skills")
    if ".claude" in readme:
        failures.append("README.md: still uses .claude installation paths")

    if failures:
        print("Codex skill-pack validation failed:")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print(f"Codex skill-pack validation passed ({len(skill_names)} skills).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
