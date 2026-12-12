#!/usr/bin/env python3
"""Check that every skill in skills/ is complete and its two files agree.

Usage:
  python3 scripts/check-skills.py              # structure checks only
  python3 scripts/check-skills.py origin/main  # also check what changed since that ref

Exits 1 and prints each problem if anything fails. Standard library only.
"""
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
SHA = re.compile(r"\b[0-9a-f]{40}\b")
problems = []


def fail(msg):
    problems.append(msg)


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    fields = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip().strip('"').strip("'")
    return fields


skill_dirs = sorted(p for p in SKILLS.iterdir() if p.is_dir())
names = [p.name for p in skill_dirs]
skills_readme = (SKILLS / "README.md").read_text()
root_readme = (ROOT / "README.md").read_text()

for d in skill_dirs:
    name = d.name
    skill_md, portable_md = d / "SKILL.md", d / "PORTABLE.md"
    if not skill_md.exists():
        fail(f"{name}: missing SKILL.md")
        continue
    if not portable_md.exists():
        fail(f"{name}: missing PORTABLE.md")
        continue
    skill, portable = skill_md.read_text(), portable_md.read_text()

    fm = frontmatter(skill)
    if fm is None:
        fail(f"{name}: SKILL.md has no frontmatter")
    else:
        if fm.get("name") != name:
            fail(f"{name}: SKILL.md name is {fm.get('name')!r}, expected {name!r} (the folder name)")
        if not fm.get("description"):
            fail(f"{name}: SKILL.md has no description")

    if "SKILL.md" not in portable or "source of truth" not in portable:
        fail(f"{name}: PORTABLE.md must point to SKILL.md as the source of truth")

    # A PORTABLE.md that loads SKILL.md by link pins it to a release commit, not
    # main. That self-link's commit is left out of the comparison below, since
    # SKILL.md can't name the commit it was released in.
    if f"/main/skills/{name}/SKILL.md" in portable:
        fail(f"{name}: PORTABLE.md loads SKILL.md from main; pin it to a release commit")
    self_pins = set(re.findall(rf"/([0-9a-f]{{40}})/skills/{re.escape(name)}/SKILL\.md", portable))

    # A pinned commit (e.g. the review guide release) must be the same in both files.
    skill_pins, portable_pins = set(SHA.findall(skill)), set(SHA.findall(portable)) - self_pins
    if skill_pins != portable_pins:
        fail(f"{name}: pinned commits differ (SKILL.md {sorted(skill_pins)}, "
             f"PORTABLE.md {sorted(portable_pins)})")

    if f"({name}/)" not in skills_readme:
        fail(f"{name}: not listed in skills/README.md")
    if f"skills/{name}/" not in root_readme:
        fail(f"{name}: not listed in README.md")

# Changed together: a SKILL.md change needs a PORTABLE.md change in the same
# diff, unless PORTABLE.md loads SKILL.md by link instead of copying it, or
# only the frontmatter changed (name and description are Claude-only metadata;
# PORTABLE.md has its own ROLE wording).
def body(text):
    return re.sub(r"^---\n.*?\n---\n", "", text, count=1, flags=re.S)


if len(sys.argv) > 1:
    base = sys.argv[1]
    changed = subprocess.run(
        ["git", "diff", "--name-only", f"{base}...HEAD"],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout.split()
    for name in names:
        s, p = f"skills/{name}/SKILL.md", f"skills/{name}/PORTABLE.md"
        if s in changed and p not in changed:
            portable = (SKILLS / name / "PORTABLE.md").read_text()
            before = subprocess.run(
                ["git", "show", f"{base}:{s}"], cwd=ROOT, capture_output=True, text=True,
            ).stdout
            body_changed = body(before) != body((SKILLS / name / "SKILL.md").read_text())
            if body_changed and f"/skills/{name}/SKILL.md" not in portable:
                fail(f"{name}: SKILL.md changed but PORTABLE.md didn't. Update both in the same PR.")

if problems:
    print("Skill check failed:")
    for p in problems:
        print(f"  - {p}")
    sys.exit(1)
print(f"Skill check passed: {len(names)} skills ({', '.join(names)}).")
