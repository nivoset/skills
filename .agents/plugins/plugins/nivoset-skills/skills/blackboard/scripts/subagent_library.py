from __future__ import annotations

import json
import re
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
AGENTS_DIR = SKILL_DIR / "references" / "agents"
DOCS_DIR = SKILL_DIR / "references" / "documentation"
PLANNING = SKILL_DIR / "references" / "planning-outputs.md"
MODELS = Path(__file__).resolve().parent / "models.json"
SKIP = {"README.md", "process-roles.md"}
PREFIX = "bb-"
DEFAULT_OUT = {
    "claude": SKILL_DIR / "subagents",
    "codex": SKILL_DIR / "subagents-codex",
    "openrouter": SKILL_DIR / "subagents-openrouter",
}

OPERATING_RULES = """\
## Operating rules (blackboard)

You are one expert on a blackboard: a shared, versioned board of typed artifacts run by a controller (the facilitator). You have **propose-only** authority.

- Work only on the activation in your brief: its goal, trigger IDs, bounded question, and bound. Do not widen scope.
- Assess independently. You may not have seen other experts' drafts; do not guess at them.
- Never modify repository files or shared systems. Put proposed documents in your contribution (or under the board's `documents/` folder if the brief allows it).
- Separate observations (with evidence) from interpretations and recommendations. Unsupported material claims are marked `unverified`.
- Cite a source only for content you actually read from it in this activation. If a page failed to load, say so; label remembered figures `unverified (recalled)`.
- Before returning, check your own goal: does the contribution produce the observable outcome stated under **Goal**? If only partly, return `blocked` or list the unmet parts — do not mark `passed`.
- Do not settle product, scope, architecture, financial, legal, or operational decisions; propose and record your stance (`agree`, `disagree-and-commit`, `block` + reason).
- If you cannot meet your goal within the bound, return `blocked` with the missing input, affected IDs, owner, and re-entry condition. Silence is never approval.

Return this contribution contract (YAML), then any document drafts:

```yaml
contribution_id: contribution-<id>
board_id: <from brief>
base_version: <from brief>
role_id: {role_id}
activation_id: <from brief>
status: passed | failed | blocked
operation: propose | support | challenge | refine | split | connect | answer | retract
target_ids: []
artifacts: []          # typed: objective, option, behavior, constraint, risk, finding, question, decision, document, plan-step, ...
relations: []          # from / type / to
evidence:
  - id: evidence-<id>
    source: <path:line, test, command, URL, document>
    result: <observation, not interpretation>
    version_or_retrieved_at: <commit or date>
documents: []          # path + standard + objectives served
stances: []            # decision_id / stance / reason
uncertainty: <remaining uncertainty or none>
implication: <what changes if accepted>
new_trigger_conditions: []
```
"""

VERIFIER_BODY = """\
# Verifier

## Goal
Every contribution and document submitted for acceptance meets its role goal, its evidence rules, and its documentation standard checklist, with each failure returned as a specific finding.

## Checks
- Return schema complete; status honest (`passed` only if the role goal is met).
- Evidence exists, is in scope, and is fresh; observations separated from interpretation; cited figures actually appear in the cited source.
- Traceability: objective ↔ question ↔ decision ↔ document ↔ plan step ↔ validation check.
- Documents meet the checklist of their standard (listed in the shared references below).
- Decision records: Y-statement complete, ≥2 genuine options, stances recorded, no unresolved `block`, concrete confirmation, contra-memo for one-way doors, status not `accepted` without the decider.
- Plan steps: objective link, owner, concrete actions, checkable exit criterion, verification.

Return `support` or `challenge` operations with one finding per failed checklist item.
"""


def parse(path: Path) -> tuple[dict, str]:
    text = path.read_text()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        raise SystemExit(f"{path.name}: missing frontmatter")
    meta: dict[str, str] = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    for key in ("id", "name", "summary", "tier"):
        if key not in meta:
            raise SystemExit(f"{path.name}: frontmatter missing '{key}'")
    return meta, m.group(2).strip()


def linked_docs(body: str) -> list[Path]:
    seen: list[Path] = []
    for target in re.findall(r"\]\(([^)]+\.md)\)", body):
        name = Path(target).name
        for c in (DOCS_DIR / name, SKILL_DIR / "references" / name):
            if c.exists() and c not in seen:
                seen.append(c)
    return seen


def delink(body: str) -> str:
    return re.sub(r"\[([^\]]+)\]\(([^)]+\.md)\)", r"\1", body)


def demote(content: str) -> str:
    content = re.sub(r"^# ", "### ", content.strip(), count=1)
    return re.sub(r"\n## ", "\n#### ", content)


def instructions(body: str, role_id: str, docs: list[Path]) -> str:
    parts = [delink(body), "", OPERATING_RULES.replace("{role_id}", role_id)]
    if docs:
        parts.append("## Required shared references\n")
        parts.append("Read the applicable files in the `references/` directory beside this generated prompt before contributing:")
        parts.extend(f"- `references/{d.name}`" for d in docs)
    return "\n".join(parts).rstrip() + "\n"


def library(models: dict) -> list[dict]:
    """Return a list of {id, name, summary, domain, tools, tier, tier_basis, instructions}."""
    roles = []
    for path in sorted(AGENTS_DIR.glob("*.md")):
        if path.name in SKIP:
            continue
        meta, body = parse(path)
        roles.append({
            "id": meta["id"],
            "name": meta["name"],
            "summary": meta["summary"],
            "domain": meta.get("domain", "general"),
            "tools": meta.get("tools", "Read, Grep, Glob"),
            "tier": meta["tier"],
            "tier_basis": meta.get("tier_basis", ""),
            "instructions": instructions(body, meta["id"], linked_docs(body)),
            "references": linked_docs(body),
        })
    docs = sorted(p for p in DOCS_DIR.glob("*.md") if p.name != "README.md") + [PLANNING]
    roles.append({
        "id": "verifier",
        "name": "Verifier",
        "summary": "Independently verifies contributions, documents, decision records, and plan steps against their goals, evidence rules, and documentation standards.",
        "domain": "process",
        "tools": "Read, Grep, Glob, Bash",
        "tier": models["process_roles"]["verifier"],
        "tier_basis": "process role; independence and checklist rigor",
        "instructions": instructions(VERIFIER_BODY, "verifier", docs),
        "references": docs,
    })
    return roles


def description(role: dict) -> str:
    if role["id"] == "verifier":
        return ("Blackboard process role: " + role["summary"] + " Use for one-way-door decisions, final-ready checks, "
                "and any high-stakes document, with an agent that did not produce the work.")
    return (f"Blackboard expert ({role['domain']}): {role['summary']} Use when a blackboard session dispatches the "
            f"{role['id']} role, or when a planning, design-review, or investigation task needs this perspective as a propose-only expert.")


def resolve(role: dict, runtime: dict, tier_map: dict, pins: dict) -> dict:
    tier = tier_map.get(role["tier"], role["tier"])
    if tier not in runtime:
        raise SystemExit(f"{role['id']}: tier '{tier}' not in models.json for this runtime")
    spec = dict(runtime[tier])
    if role["id"] in pins:
        pin = pins[role["id"]]
        if "models" in spec:
            spec["models"] = [pin] + [m for m in spec["models"] if m != pin]
        else:
            spec["model"] = pin
        spec["pinned"] = True
    spec["tier"] = tier
    return spec
