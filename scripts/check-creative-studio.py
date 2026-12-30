"""Check local Markdown links in the Creative Studio source collection."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []
files = [ROOT / name for name in ("README.md", "CREATIVE-STUDIO.md", "GAME-SKILLS.md")]
files += list((ROOT / "skills").rglob("*.md"))
files += list((ROOT / "templates").rglob("*.md"))

for path in files:
    if not path.is_file():
        errors.append(f"Missing {path.relative_to(ROOT)}")
        continue
    text = path.read_text(encoding="utf-8")
    for reference in re.findall(r"\]\(([^()]+)\)", text):
        if reference.startswith(("https://", "http://", "mailto:", "#")):
            continue
        target_name = reference.partition("#")[0].partition("?")[0]
        if not target_name:
            continue
        target = (path.parent / target_name).resolve()
        if ROOT not in target.parents and target != ROOT:
            errors.append(f"{path.relative_to(ROOT)}: link escapes repository: {reference}")
        elif not target.exists():
            errors.append(f"{path.relative_to(ROOT)}: missing local link: {reference}")

skill_dirs = [path for path in (ROOT / "skills").iterdir() if path.is_dir()]
for folder in skill_dirs:
    skill = folder / "SKILL.md"
    if not skill.is_file():
        errors.append(f"{folder.relative_to(ROOT)}: missing SKILL.md")
        continue
    match = re.search(r"(?m)^name:\s*([^\s]+)\s*$", skill.read_text(encoding="utf-8"))
    if not match or match.group(1) != folder.name:
        errors.append(f"{skill.relative_to(ROOT)}: skill name does not match folder")

if errors:
    sys.exit("\n".join(errors))
print(f"Checked {len(skill_dirs)} creative and checking skills plus {len(files)} Markdown files.")
