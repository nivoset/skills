"""Validate the creative studio inventory and companion routes without extra packages."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
PRODUCERS = ("creative-producers", "book-producers", "film-producers", "comic-producers")
DESTINATIONS = {"book-producers", "film-producers", "comic-producers", "game-producers"}
errors = []


def read(path):
    if path.is_file():
        return path.read_text(encoding="utf-8")
    errors.append(f"Missing {path.relative_to(ROOT)}")
    return ""


def check_links(path, boundary):
    text = read(path)
    for ref in re.findall(r"\]\(([^()]+)\)", text):
        if ref.startswith(("https://", "http://", "#")):
            continue
        target = (path.parent / ref.partition("#")[0]).resolve()
        if boundary not in target.parents or not target.is_file():
            errors.append(f"{path.relative_to(ROOT)}: invalid local link {ref}")
    return text


def inventory(text):
    return set(re.findall(r"\(skills/([a-z0-9-]+)/SKILL.md\)", text))


def column(text, heading):
    section = text.split("## " + heading + "\n", 1)[-1].split("\n## ", 1)[0]
    rows = [line for line in section.splitlines() if line.startswith("|")]
    return {line.split("|")[2].strip() for line in rows[2:]}


guide = check_links(ROOT / "CREATIVE-STUDIO.md", ROOT)
games = check_links(ROOT / "GAME-SKILLS.md", ROOT)
index = inventory(guide)
original = inventory(games) - {"creative-producers"}
if len(original) < 67:
    errors.append("Game skill inventory has lost entries")

reference = None
for name in PRODUCERS:
    folder = SKILLS / name
    route = read(folder / "references" / "routing.md")
    if reference is None:
        reference = route
    if route != reference:
        errors.append(f"{name}: routing guide differs from creative-producers")
    if column(route, "Producer routes") != DESTINATIONS:
        errors.append(f"{name}: unexpected destination set")
    for key in column(route, "Shared decisions") | DESTINATIONS:
        if key not in index:
            errors.append(f"{name}: {key} missing from studio guide")
    if "game-tester" not in route:
        errors.append(f"{name}: missing gameplay test route")

for name in index - original - {"critics", "infinite-monkeys"}:
    folder = SKILLS / name
    for path in folder.rglob("*.md"):
        check_links(path, folder)
    agent = read(folder / "agents" / "openai.yaml")
    if f"${name} " not in agent:
        errors.append(f"{name}: default prompt points elsewhere")
    if name != "creative-producers" and not re.search(
        rf"(?<![a-z-]){re.escape(name)}(?![a-z-])", reference
    ):
        errors.append(f"{name}: no companion route")
    if name not in PRODUCERS and "Do not delegate again" not in read(folder / "SKILL.md"):
        errors.append(f"{name}: missing delegation boundary")

game = SKILLS / "game-producers"
if "story-handoff.md" not in read(game / "SKILL.md"):
    errors.append("Missing game story handoff")
read(game / "references" / "story-handoff.md")
if "one adaptive tester" not in read(game / "SKILL.md"):
    errors.append("Missing single tester constraint")
if "Never spawn a panel" not in read(SKILLS / "game-tester" / "SKILL.md"):
    errors.append("Check tester delegation policy")

if errors:
    sys.exit("\n".join(errors))
print(f"Checked {len(DESTINATIONS)} destinations, {len(original)} game entries and studio links.")
