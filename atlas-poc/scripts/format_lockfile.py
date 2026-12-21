#!/usr/bin/env python3
"""Format package-lock.json with one searchable package record per line."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

LOCKFILE = Path(__file__).resolve().parents[1] / "package-lock.json"


def compact_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def format_lock(data: dict[str, Any]) -> str:
    lines = ["{"]
    top_level = list(data.items())
    for index, (key, value) in enumerate(top_level):
        suffix = "," if index < len(top_level) - 1 else ""
        encoded_key = json.dumps(key, ensure_ascii=False)
        if key != "packages":
            lines.append(f"  {encoded_key}: {compact_json(value)}{suffix}")
            continue

        lines.append(f"  {encoded_key}: {{")
        packages = list(value.items())
        for package_index, (name, metadata) in enumerate(packages):
            package_suffix = "," if package_index < len(packages) - 1 else ""
            lines.append(
                f"    {json.dumps(name, ensure_ascii=False)}: "
                f"{compact_json(metadata)}{package_suffix}"
            )
        lines.append(f"  }}{suffix}")
    lines.append("}")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if the lockfile needs formatting")
    args = parser.parse_args()

    original = LOCKFILE.read_text(encoding="utf-8")
    data = json.loads(original)
    formatted = format_lock(data)
    if json.loads(formatted) != data:
        raise ValueError("formatted lockfile data does not match the original")

    if args.check:
        if original != formatted:
            print("package-lock.json is not in compact format; run npm run lockfile:format")
            return 1
        print("package-lock.json is valid and formatted")
        return 0

    LOCKFILE.write_text(formatted, encoding="utf-8")
    print(f"Formatted {len(data['packages'])} packages in {LOCKFILE.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
