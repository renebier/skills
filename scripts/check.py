#!/usr/bin/env python3
"""Check skills, the output style and docs.

Checks frontmatter and the mechanical unslop rules. Exit code 1 on any problem.
Usage: python3 scripts/check.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Mechanical unslop rules. Numbers match skills/unslop/SKILL.md.
WORDS = {
    7: ["additionally", "crucial", "delve", "enhance", "foster", "landscape",
        "pivotal", "showcase", "testament", "underscore", "vibrant"],
    8: ["serves as", "stands as", "boasts"],
    9: ["not just"],
    20: ["i hope this helps", "let me know if"],
    23: ["in order to", "it is important to note"],
    26: ["substrate", "wedge", "nexus", "paradigm", "ratchet", "north star", "flywheel"],
    31: ["utilize", "leverage"],
}
# unslop lists the banned words itself, and notices quote other licenses.
SKIP_WORDS = {"skills/unslop/SKILL.md", "THIRD_PARTY_NOTICES.md"}


def prose_lines(text):
    """Yield (line number, line) outside fenced code blocks and frontmatter."""
    fence = False
    front = text.startswith("---\n")
    for n, line in enumerate(text.splitlines(), 1):
        if front:
            if n > 1 and line == "---":
                front = False
            continue
        if line.lstrip().startswith("```"):
            fence = not fence
            continue
        if not fence:
            yield n, line


def check_prose(rel, text, problems):
    for n, line in prose_lines(text):
        plain = re.sub(r"`[^`]*`", "", line)
        if "—" in plain or "–" in plain:
            problems.append(f"{rel}:{n}: rule 13, dash character")
        if re.search(r"\S - \S", plain):
            problems.append(f"{rel}:{n}: rule 13, hyphen used as a dash")
        if re.search("[“”‘’]", plain):
            problems.append(f"{rel}:{n}: rule 19, curly quote")
        if rel in SKIP_WORDS:
            continue
        low = plain.lower()
        for rule, words in WORDS.items():
            for w in words:
                if re.search(r"\b" + re.escape(w) + r"\b", low):
                    problems.append(f"{rel}:{n}: rule {rule}, '{w}'")


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    fields = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            fields[k.strip()] = v.strip()
    return fields


def check_skill(path, problems):
    rel = path.relative_to(ROOT).as_posix()
    fm = frontmatter(path.read_text())
    if fm is None:
        problems.append(f"{rel}: missing frontmatter")
        return
    if fm.get("name") != path.parent.name:
        problems.append(f"{rel}: name '{fm.get('name')}' differs from folder '{path.parent.name}'")
    desc = fm.get("description", "")
    if not desc:
        problems.append(f"{rel}: missing description")
    if len(desc) > 1024:
        problems.append(f"{rel}: description over 1024 characters")
    for ref in re.findall(r"\.\./([a-z0-9-]+)/SKILL\.md", path.read_text()):
        if not (ROOT / "skills" / ref / "SKILL.md").exists():
            problems.append(f"{rel}: links to missing skill '{ref}'")


def main():
    problems = []
    skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
    for p in skills:
        check_skill(p, problems)
    for p in sorted((ROOT / "output-styles").glob("*.md")):
        if frontmatter(p.read_text()) is None:
            problems.append(f"{p.relative_to(ROOT)}: missing frontmatter")
    for p in sorted(ROOT.rglob("*.md")):
        if ".git" in p.parts:
            continue
        rel = p.relative_to(ROOT).as_posix()
        check_prose(rel, p.read_text(), problems)
    readme = (ROOT / "README.md").read_text() if (ROOT / "README.md").exists() else ""
    ref = (ROOT / "docs/skills.md").read_text() if (ROOT / "docs/skills.md").exists() else ""
    for p in skills:
        name = p.parent.name
        if f"`{name}`" not in readme:
            problems.append(f"README.md: skill '{name}' is not listed")
        if not re.search(rf"^#{{2,3}} {re.escape(name)}$", ref, re.M):
            problems.append(f"docs/skills.md: skill '{name}' has no section")
    for line in problems:
        print(line)
    print(f"{len(skills)} skills checked, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
