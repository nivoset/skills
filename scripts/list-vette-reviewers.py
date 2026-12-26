#!/usr/bin/env python3
"""List Vette reviewer metadata, with optional case-insensitive search."""

import argparse
import json
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
REVIEW_DIRECTORIES = (ROOT / "skills/vette/reviewers", ROOT / "skills/vette/reviews")
FRONTMATTER = re.compile(r"\A---\s*\n(.*?)\n---\s*(?:\n|\Z)", re.DOTALL)


def unquote(value):
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] == '"':
        try:
            return json.loads(value)
        except json.JSONDecodeError:
            return value[1:-1]
    if len(value) >= 2 and value[0] == value[-1] == "'":
        return value[1:-1].replace("''", "'")
    return value


def yaml_scalar(header, key, *, nested=False):
    prefix = r"  " if nested else ""
    match = re.search(rf"(?m)^{prefix}{re.escape(key)}:\s*(.*?)\s*$", header)
    return unquote(match.group(1)) if match else None


def section_text(markdown, heading):
    match = re.search(
        rf"(?ms)^##\s+{re.escape(heading)}\s*\n(.*?)(?=^##\s+|\Z)", markdown
    )
    return match.group(1).strip() if match else ""


def reviewer_record(path):
    markdown = path.read_text(encoding="utf-8")
    frontmatter = FRONTMATTER.match(markdown)
    header = frontmatter.group(1) if frontmatter else ""
    body = markdown[frontmatter.end():] if frontmatter else markdown

    title_match = re.search(r"(?m)^#\s+(.+?)\s*$", body)
    short_description = yaml_scalar(header, "short_description", nested=True)
    description = yaml_scalar(header, "description")
    default_prompt = yaml_scalar(header, "default_prompt", nested=True)
    display_name = yaml_scalar(header, "display_name", nested=True)

    if not display_name:
        title = title_match.group(1) if title_match else path.stem.replace("-", " ").title()
        display_name = re.sub(r"\s+(?:Vette\s+)?Review$", "", title, flags=re.IGNORECASE)

    if not short_description:
        purpose = section_text(body, "Purpose")
        short_description = re.split(r"\n\s*\n", purpose, maxsplit=1)[0]
    if not description:
        use_cases = section_text(body, "When to Use")
        first_trigger = re.search(r"(?m)^-\s+(?:Use when|Use for)\s+(.+?)(?:\.|$)", use_cases, re.IGNORECASE)
        description = first_trigger.group(1).strip() if first_trigger else short_description

    return {
        "name": yaml_scalar(header, "name") or path.stem,
        "display_name": display_name,
        "description": description,
        "short_description": short_description,
        "default_prompt": default_prompt,
        "path": path.relative_to(ROOT).as_posix(),
    }


def main():
    parser = argparse.ArgumentParser(description="List Vette reviewers and searchable header metadata.")
    parser.add_argument("--search", metavar="TEXT", help="case-insensitive search across reviewer metadata")
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    args = parser.parse_args()

    paths = sorted(path for directory in REVIEW_DIRECTORIES for path in directory.glob("*.md"))
    reviewers = [reviewer_record(path) for path in paths]
    if args.search:
        query = args.search.casefold()
        reviewers = [
            reviewer for reviewer in reviewers
            if query in " ".join(str(value or "") for value in reviewer.values()).casefold()
        ]

    if args.json:
        print(json.dumps(reviewers, indent=2, ensure_ascii=False))
        return

    print(f"Vette reviewers: {len(reviewers)}")
    for reviewer in reviewers:
        print(f"\n{reviewer['display_name']} [{reviewer['path']}]")
        print(f"  {reviewer['description']}")
        if reviewer["default_prompt"]:
            print(f"  Question: {reviewer['default_prompt']}")


if __name__ == "__main__":
    main()
