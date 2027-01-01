# Creative studio

Use one producer for a standalone project. Bring in Creative Producers when the destination is open, the story spans media, or several teams need the same source. Keep familiar direct entry points. A game with no story, a single sound cue and a one-line edit all have a short path.

## Find the right entry point

| Request | Start here | First result |
|---|---|---|
| A raw idea, team selection or several outputs | [Creative Producers](skills/creative-producers/SKILL.md) | A brief, a representative moment and one lead per output |
| Novel or short story | [Book Producers](skills/book-producers/SKILL.md) | Scene, editorial plan or edition proof |
| Audiobook preparation or narrated edition | [Audiobook Director](skills/audiobook-director/SKILL.md) | Canonical-source pronunciation, performance plan and verified audition |
| Film, trailer or episode | [Film Producers](skills/film-producers/SKILL.md) | Script, staged scene or cut |
| Comic, strip or scrolling series | [Comic Producers](skills/comic-producers/SKILL.md) | Page, viewport sequence or lettered proof |
| Interactive experience | [Game Producers](skills/game-producers/SKILL.md) | Playable decision, feedback and recovery |
| Test an existing game | [Game Tester](skills/game-tester/SKILL.md) | One tester chooses the relevant methods |

## Department directory

**Shared creative work**

[Story Development](skills/story-development/SKILL.md) · [Character Development](skills/character-development/SKILL.md) · [World Building](skills/world-building/SKILL.md) · [Creative Research](skills/creative-research/SKILL.md) · [Continuity and Canon](skills/continuity/SKILL.md) · [Audience Experience](skills/audience-experience/SKILL.md) · [Adaptation](skills/adaptation/SKILL.md) · [critics](skills/critics/SKILL.md)

**Writing and editorial**

[Writers’ Room](skills/writers-room/SKILL.md) · [Manuscript Editing](skills/manuscript-editing/SKILL.md) · [Book Production](skills/book-production/SKILL.md) · [infinite-monkeys](skills/infinite-monkeys/SKILL.md)

**Film**

[Screenwriting](skills/screenwriting/SKILL.md) · [Film Direction](skills/film-direction/SKILL.md) · [Cinematography](skills/cinematography/SKILL.md) · [Performance and Choreography](skills/performance-choreography/SKILL.md) · [Production Design](skills/production-design/SKILL.md) · [Film Post-Production](skills/film-post-production/SKILL.md)

**Comics**

[Sequential Art](skills/sequential-art/SKILL.md) · [Comic Lettering and Proof](skills/comic-lettering/SKILL.md)

**Shared visual, sound and effects work**

[design-session](skills/design-session/SKILL.md) · [character-design](skills/character-design/SKILL.md) · [art-direction](skills/art-direction/SKILL.md) · [typography](skills/typography/SKILL.md) · [sound-session](skills/sound-session/SKILL.md) · [voice-dialogue](skills/voice-dialogue/SKILL.md) · [Audiobook Director](skills/audiobook-director/SKILL.md) · [mix-and-delivery](skills/mix-and-delivery/SKILL.md) · [vfx-session](skills/vfx-session/SKILL.md) · [independent-review](skills/independent-review/SKILL.md)

**Games**

[game-producers](skills/game-producers/SKILL.md) · [mechanics-session](skills/mechanics-session/SKILL.md) · [game-tester](skills/game-tester/SKILL.md)

See the [game design and review inventory](GAME-SKILLS.md) for the selected game craft and checking skills. Skill directories remain flat and independently installable. These groups describe responsibility and do not change existing names. The shared [routing guide](skills/creative-producers/references/routing.md) lists the available handoffs. Install the producer and any companions you want to invoke. For the whole studio use the repository bundle. A standalone producer can still prepare a bounded plan without pretending unavailable specialists ran.

## How to staff the work

1. Start with the user’s requested endpoint. For a raw idea, identify the central experience and compare two treatments of one moment when the format is open. For a draft, review or export, start at that unit.
2. Fix the approved source revision, name one owner for each output and give each shared component a single editor. A producer can borrow two or three specialists for a contested decision. Keep one Blackboard and return one integrated answer. A specialist receiving a bounded assignment never starts another panel.
3. Keep established workflows intact. [Infinite Monkeys](skills/infinite-monkeys/SKILL.md) owns its full novel planning and chapter approval process when selected. [Critics](skills/critics/SKILL.md) owns broad independent review with its own role count. [Game Tester](skills/game-tester/SKILL.md) alone selects gameplay tests. A first-contact reviewer must not receive the intended solution.
4. Carry approved constraints across media. Each adaptation records changes against its source, plus what the audience must still learn. Compare results in their native format. Reopen only affected work if the source changes.
5. Distinguish an idea from a finished artifact and a technical check from a human reaction. A shot plan cannot prove that a cut works. Report unverified stages. Sharing, submitting and publication require their own authorization.

## Start with one shared moment

Try the [project bible](templates/creative-studio/project-bible.md) and [worked example](templates/creative-studio/adaptation-example.md). Use existing project files when available. The example follows a single reveal through prose, a twelve-second film, a page turn and an interactive choice. It also shows what to revisit if a source fact changes.

| Try this request | Route and observable check |
|---|---|
| Turn one strange image into a story without picking a medium yet. | Creative Producers compares two treatments. No full production run. |
| Turn a short story into a film and a comic. Keep the secret until the last beat. | Adaptation identifies what must survive. Film and Comic Producers test the cut and the page boundary separately. |
| Review a chapter for premature knowledge. | Continuity compares knowledge and disclosure. Manuscript Editing can propose a local repair. No automatic rewrite. |
| Show a nervous character without changing their appearance. | Character Development and Performance work on tactics, actions and timing. |
| Check a broken game repair prompt after a save. | Game Tester chooses the reproduction. Game Producers routes the responsible correction only if requested. |
| Prepare an ebook and an audiobook from a revised manuscript. | Book Production and Audiobook Director track the same edition, pronunciation, book-wide emotional flow, affected navigation and new pickups. |

## Optional integrations

If already present, Storyboard can lead fiction planning, writing or reviewing. A project editor can own local manuscript review. Character Forge can help with a game cast’s visual identity and Sierra can handle retro SVG art. These are optional integrations outside this source inventory. Resolve the actual installed workflow before use. Their private content is not bundled here.

## Maintenance

Run the repository's PowerShell validator and the standard-library studio check from the repository root.

```sh
pwsh ./scripts/validate-skills.ps1
python3 scripts/check-creative-studio.py
```

The studio check verifies producer routes, shared references, the game inventory, the single-tester boundary and local guide links. It checks files and contracts only. Use the example requests above to evaluate behavior with an actual agent host and appropriate source material.
