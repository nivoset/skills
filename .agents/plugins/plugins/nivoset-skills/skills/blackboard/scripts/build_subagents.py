#!/usr/bin/env python3
"""Build runnable subagent definitions from the blackboard agent library.

Each library definition in references/agents/<id>.md has a provider-neutral
`tier` (deep | standard | fast). scripts/models.json maps tiers to concrete
models per runtime. This script renders the library for one runtime:

  claude      -> subagents/bb-<id>.md              (Claude Code subagents, `model:` frontmatter)
  codex       -> subagents-codex/bb-<id>.toml       (Codex custom agents)
  openrouter  -> subagents-openrouter/agents.json   (index + per-role prompt records)

Each role output includes its role definition and shared operating rules. Linked
documentation standards are copied into a neighboring `references/` directory;
keep that directory beside the prompts when installing or dispatching agents.

Usage:
  python scripts/build_subagents.py                            # claude, into <skill>/subagents/
  python scripts/build_subagents.py --target codex             # into <skill>/subagents-codex/
  python scripts/build_subagents.py --target openrouter        # into <skill>/subagents-openrouter/
  python scripts/build_subagents.py --target all               # all three
  python scripts/build_subagents.py --out ~/.claude/agents     # install Claude Code subagents user-wide
  python scripts/build_subagents.py --target codex --out .codex/agents
  python scripts/build_subagents.py --tier fast=standard       # remap a tier (e.g. no fast model available)
  python scripts/build_subagents.py --pin skeptic=opus         # pin one role to a specific model (single target only)
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from subagent_library import (
    AGENTS_DIR, DEFAULT_OUT, DOCS_DIR, MODELS, OPERATING_RULES, PLANNING, PREFIX,
    SKILL_DIR, SKIP, VERIFIER_BODY, delink, demote, description, instructions,
    linked_docs, library, parse, resolve,
)
from subagent_renderers import (
    build_claude, build_codex, build_openrouter, toml_basic, toml_str,
)

BUILDERS = {"claude": build_claude, "codex": build_codex, "openrouter": build_openrouter}


def parse_pairs(items: list[str], what: str) -> dict:
    out = {}
    for item in items or []:
        if "=" not in item:
            raise SystemExit(f"--{what} expects key=value, got '{item}'")
        k, v = item.split("=", 1)
        out[k.strip()] = v.strip()
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--target", choices=[*BUILDERS, "all"], default="claude")
    ap.add_argument("--out", type=Path, help="output directory (single target only)")
    ap.add_argument("--models", type=Path, default=MODELS, help="tier-to-model map (default scripts/models.json)")
    ap.add_argument("--tier", action="append", metavar="FROM=TO", help="remap a tier, e.g. fast=standard")
    ap.add_argument("--pin", action="append", metavar="ROLE=MODEL", help="pin a role to a model (single target only)")
    args = ap.parse_args()

    models = json.loads(args.models.read_text())
    tier_map = parse_pairs(args.tier, "tier")
    pins = parse_pairs(args.pin, "pin")
    targets = list(BUILDERS) if args.target == "all" else [args.target]
    if len(targets) > 1 and (args.out or pins):
        raise SystemExit("--out and --pin need a single --target")

    roles = library(models)
    for t in targets:
        out = (args.out.expanduser() if args.out else DEFAULT_OUT[t])
        written = BUILDERS[t](roles, models, tier_map, pins, out)
        print(f"[{t}] wrote {len(written)} file(s) to {out}")


if __name__ == "__main__":
    main()
