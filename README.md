# Creative Studio

A curated collection of creative production and review skills for books, film, comics, games, sound, and visual effects. This branch keeps creative craft and checking skills; engineering and software delivery workflows remain on the main repository branch.

Start with [Creative Producers](skills/creative-producers/SKILL.md) for an open idea or a project spanning formats. For one destination, use [Book Producers](skills/book-producers/SKILL.md), [Film Producers](skills/film-producers/SKILL.md), [Comic Producers](skills/comic-producers/SKILL.md), or [Game Producers](skills/game-producers/SKILL.md). For narrated editions, use [Audiobook Director](skills/audiobook-director/SKILL.md) for pronunciation, performance planning, render-ready sidecars and listening QA. For review, use the relevant checker in the [studio guide](CREATIVE-STUDIO.md).

See [CREATIVE-STUDIO.md](CREATIVE-STUDIO.md) for routing and [GAME-SKILLS.md](GAME-SKILLS.md) for the selected game design and testing skills. The examples live in [templates/creative-studio](templates/creative-studio).

## Install a skill

```bash
npx skills add https://github.com/nivoset/skills --ref creative-studio --skill creative-producers
```

Replace `creative-producers` with any directory under `skills/`, or use `--skill '*'` to install this branch's full collection.

## Validate

Run the repository checks from the root:

```bash
pwsh ./scripts/validate-skills.ps1
python3 scripts/check-creative-studio.py
```

The PowerShell check validates skill structure and metadata. The Python check validates local links in the studio docs and skill references.
