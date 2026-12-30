#!/usr/bin/env python3
"""Validate skill structure, frontmatter, and relative markdown links."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / ".agents" / "skills" / "hackathon-idea-discovery"

errors: list[str] = []


def check_frontmatter(skill_md: Path) -> None:
    text = skill_md.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        errors.append(f"{skill_md}: missing YAML frontmatter start '---'")
        return
    parts = text.split("---\n", 2)
    if len(parts) < 3:
        errors.append(f"{skill_md}: missing YAML frontmatter closing '---'")
        return
    fm = parts[1]
    if "name:" not in fm:
        errors.append(f"{skill_md}: frontmatter missing 'name'")
    if "description:" not in fm:
        errors.append(f"{skill_md}: frontmatter missing 'description'")


def check_links(md_file: Path) -> None:
    text = md_file.read_text(encoding="utf-8")
    for match in re.finditer(r"\[[^\]]+\]\((\./[^)#]+)\)", text):
        rel_target = match.group(1)
        target_path = (md_file.parent / rel_target).resolve()
        if not target_path.exists():
            errors.append(f"{md_file}: broken relative link -> {rel_target}")


def main() -> int:
    # Support both workspace layout (.agents/skills/...) and standalone repo root
    base = SKILL_DIR if SKILL_DIR.exists() else ROOT
    skill_md = base / "SKILL.md"
    if not skill_md.exists():
        print("ERROR: SKILL.md not found", file=sys.stderr)
        return 1

    check_frontmatter(skill_md)
    for md in base.rglob("*.md"):
        check_links(md)

    required_refs = ["report-template.md", "judge-rubric.md"]
    for ref in required_refs:
        if not (base / "references" / ref).exists():
            errors.append(f"Missing required reference: references/{ref}")

    if errors:
        print("Validation FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"Validation PASSED ({base})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
