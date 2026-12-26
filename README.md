# Agent Skills Repository

This repository is structured to work cleanly with Vercel's agent skills ecosystem and the `npx skills` CLI.

It is set up as a multi-skill repository: each published skill should live under [`skills/`](./skills) in its own directory and include a `SKILL.md` file with YAML frontmatter.

## Creative studio

Start with [Creative Producers](skills/creative-producers/SKILL.md) for an idea or multi-format project. For one destination use [books](skills/book-producers/SKILL.md), [films](skills/film-producers/SKILL.md), [comics](skills/comic-producers/SKILL.md) or [games](skills/game-producers/SKILL.md) directly. Narrow requests can go straight to a craft skill.

See the [studio guide](CREATIVE-STUDIO.md) for routing, companion skills and an adaptation example. The [game inventory](GAME-SKILLS.md) retains the original game entry points. Use the source branch for unreleased work. Marketplace publication follows the existing main-branch workflow.

## Why This Layout

Vercel's skills tooling expects skills to be discoverable from a repository in standard locations. The safest repository shape for a collection of skills is:

```text
.
├── README.md
├── AGENTS.md
├── skills/
│   └── <skill-name>/
│       ├── SKILL.md
│       ├── references/      # optional
│       ├── scripts/         # optional
│       └── assets/          # optional
├── templates/
│   └── skill-template/
│       └── SKILL.md.example
└── scripts/
    └── validate-skills.ps1
```

This keeps actual installable skills separate from repository docs and templates.

## Skill Contract

Each skill must be a directory containing a `SKILL.md` file. At minimum, the file needs YAML frontmatter with:

```yaml
---
name: my-skill
description: Clear description of what the skill does and when it should be used
---
```

Rules:

- `name` should match the directory name.
- Use lowercase kebab-case for skill names.
- `description` should describe both capability and trigger conditions.
- Optional support files should stay inside that skill's directory.

Example:

```text
skills/
└── release-notes/
    ├── SKILL.md
    ├── references/
    │   └── format.md
    └── scripts/
        └── collect-changes.sh
```

## Creating a Skill

1. Create a new directory under `skills/` using kebab-case.
2. Copy [`templates/skill-template/SKILL.md.example`](./templates/skill-template/SKILL.md.example) into `skills/<your-skill>/SKILL.md`.
3. Replace the placeholder frontmatter and instructions.
4. Add `references/`, `scripts/`, or `assets/` only if the skill needs them.
5. Run the validator:

```powershell
pwsh ./scripts/validate-skills.ps1
```

If PowerShell 7 is not installed:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\validate-skills.ps1
```

## Installing From This Repository

Install all skills from the repository:

```bash
npx skills add https://github.com/nivoset/skills --skill '*'
```

Install a specific skill:

```bash
npx skills add https://github.com/nivoset/skills --skill my-skill
```

List discoverable skills without installing:

```bash
npx skills add https://github.com/nivoset/skills --list
```

## Installing From The Codex Plugin Marketplace

Add the repository's marketplace once:

```bash
codex plugin marketplace add nivoset/skills --ref main --sparse .agents/plugins
```

Then install the bundle containing every published skill:

```bash
codex plugin add nivoset-skills@nivoset
```

When the repository changes, refresh the configured marketplace and reinstall the plugin:

```bash
codex plugin marketplace upgrade nivoset
codex plugin add nivoset-skills@nivoset
```

Start a new Codex thread after installation or upgrade so the updated skills are loaded.

The generated marketplace lives under `.agents/plugins`. A GitHub Actions workflow validates the
source skills, rebuilds the plugin from tracked files under `skills/`, assigns a monotonically
increasing patch version, and commits the refreshed marketplace after each update to `main`.

## Vette Skill

This repository includes a `vette` skill that orchestrates whole-codebase, area-specific, and plan-first risk reviews while keeping focused review briefs nested inside the skill directory.

### Install The Vette Skill

Install the review orchestrator:

```bash
npx skills add https://github.com/nivoset/skills --skill vette
```

### Use The Vette Skill

Use `vette` when you want one combined report across an implementation plan, whole codebase, or named area.

Example prompts:

```text
Use vette on this implementation plan and call out missed risks before we build.
```

```text
Run vette on this repo and focus on the highest-risk user flows.
```

```text
Use vette on the billing area and prioritize payment, retry, and webhook risks.
```

```text
Use vette on the checkout tests and find false confidence.
```

```text
Use vette on the onboarding screens and check whether UI state matches backend behavior.
```

### Vette Behavior

The `vette` skill:

- defaults to whole-codebase review unless the prompt names a narrower area
- reviews a provided implementation plan before launching deeper investigation lanes
- accepts freeform scope such as a path, module, route, workflow, screen, data model, job, integration, or permission boundary
- prefers read-only investigation and existing tests
- follows the codebase's current testing standards first
- recommends the minimum test or harness additions needed when stable verification is not possible with the current setup
- uses a shared report format with severity and confidence, not numeric scoring

List reviewer metadata locally:

```bash
python3 scripts/list-vette-reviewers.py
python3 scripts/list-vette-reviewers.py --search billing
python3 scripts/list-vette-reviewers.py --json
```

The command includes all reviewer briefs, showing YAML header fields where present and the Markdown title/purpose as fallback for engineering briefs.

## Planning Skills

Use `planning` as the main entrypoint for local repository planning. It selects between decision-first planning for material tradeoffs and outcome-to-ticket planning when the desired result is settled. `planning-codebase-researcher` and `planning-decomposer` remain available as focused companions.

Install the planning entrypoint:

```bash
npx skills add https://github.com/nivoset/skills --skill planning
```

Install the focused companions when useful:

```bash
npx skills add https://github.com/nivoset/skills --skill 'planning-*'
```

Example prompts:

```text
Use planning to break this feature into implementation tickets after inspecting the repo first.
```

```text
Use planning to examine this migration request, challenge the premise, and compare approaches before proposing an implementation plan.
```

```text
Use planning-codebase-researcher to map the current invitation flow and identify reuse points before we plan changes.
```

```text
Use planning-decomposer to split this approved feature spec into independently testable tickets.
```

The `.feature-tdd/` directory is a local, gitignored planning workspace for feature scenarios, execution ordering, and traceability. Planning and TDD workflows may use it while present; do not stage or commit its contents.

## Publishing Guidance

- Keep only real, installable skills under `skills/`.
- Keep templates outside `skills/` so they are not treated as published skills.
- Keep repository-wide guidance in root docs such as `README.md` and `AGENTS.md`.
- If a skill is experimental, prefer keeping it out of `skills/` until it is ready to publish.

## Validation

[`scripts/validate-skills.ps1`](./scripts/validate-skills.ps1) checks:

- `skills/` exists
- each skill directory contains `SKILL.md`
- each `SKILL.md` has frontmatter
- frontmatter includes `name` and `description`
- `name` matches the folder name

Run it before commits and before publishing new skills.

## References

- Vercel Agent Skills docs: https://vercel.com/docs/agent-resources/skills
- Vercel `skills` CLI: https://github.com/vercel-labs/skills
