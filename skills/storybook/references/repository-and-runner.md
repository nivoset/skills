# Story repository and continuity runner

## Start or resume a story

Use the current authorized `storys` checkout first. Read its README, package scripts, runner exports, and a representative story before following an example. Avoid guessing which local checkout or remote contains a change. A local commit and a remote branch can have different histories.

| Location | Purpose |
|---|---|
| `main` | Shared TypeScript runtime, stable examples, and story folders. This is the default base for an independent story. |
| `src/story.ts` | Ordered replay, events and chapters, capability definitions, and diagnostics. |
| `src/world.ts` | Opening world state and shared verbs for movement, observation, custody, and item access. |
| `story/<slug>` | Optional branch for work on a story before merging into `main`. |
| `stories/<slug>/<slug>.ts` | Executable chapter beats, reusable story-specific definitions, and a direct runner entry point. |
| `stories/<slug>/<slug>.md` | The chapter prose, written against the executable beats. |
| `test/` | Shared runtime regressions. Keep story-specific tests next to their replay. |

First inspect the checkout and preserve existing changes:

```sh
git status --short --branch
git branch --list main story/the-last-free-bench
git log -1 --oneline main
```

If the story branch already exists, switch to it with `git switch story/the-last-free-bench`. To start it when missing, use the shared base explicitly:

```sh
git switch -c story/the-last-free-bench main
```

Use the corresponding slug for another story. Verify the base against the actual repo before creating a branch. A new story should inherit the core runner, not another story's unpublished prose or experimental rules. Confirm whether a story needs a recurring cast or separate shared world before inheriting world material. Add a shared world convention only when the repo and author establish one. If the core gains a reusable fix, bring the intended core revision into the story branch through a regular merge or the repo's established workflow, then replay the story. Avoid rewriting existing branch history or blindly reconciling unrelated local and remote histories.

Keep story rules in their story module or neighboring story-specific modules. General verbs and shared continuity fixes belong in the core runner with regression coverage. If the story exposes a core defect, reproduce it in a small failing test and isolate the runner fix in a distinct commit or core branch. This lets other stories adopt that fix without inheriting the manuscript. Commit the executable story before drafting or in a separate commit from prose when practical so the prose can be traced to a specific replay.

## Author a beat

Use Node.js 24 or later. At the observed checkout, the authoring calls are:

```ts
import { chapter, event, item, runChapters, storyDate } from "../../src/story.ts";
import { storyWorld } from "../../src/world.ts";

const watch = item<{ minute: number }, { checkTime: number }>("watch", {
  initialState: { minute: 540 },
  capabilities: {
    checkTime: ({ minute }, observed) => observed < minute
      ? { kind: "contradiction", code: "WATCH_WENT_BACKWARD",
          message: "Establish a reset or revise the later reading." }
      : { kind: "resolved", outcome: "time-read", nextState: { minute: observed },
          data: { elapsedMinutes: observed - minute } },
  },
});

const world = storyWorld("example", {
  places: ["hall", "kitchen"],
  characters: { mira: { at: "hall" } },
  items: { [watch.id]: { at: "kitchen", owner: "mira" } },
});
const mira = world.character("mira");

const chapters = [
  chapter("The kitchen", [
    event("Mira walks to the kitchen", storyDate(1, 1000),
      mira.walkTo("kitchen").expect("arrived")),
    event("Mira spots the watch", storyDate(1, 2000),
      mira.looksAt(watch.id).expect("seen")),
    event("Mira picks up the watch", storyDate(1, 3000),
      mira.grabs(watch.id).expect("grasped")),
    event("Mira reads the watch", storyDate(1, 4000),
      mira.uses(watch).checkTime(565).expect("time-read")),
  ]),
];

const replay = runChapters(chapters);
```

Base the standalone entry point on `stories/evan.ts` when present. Have the command print the beat results and formatted diagnostics, and exit unsuccessfully when a diagnostic remains. Keep the story importable without running its CLI entry point.

Use `storyDate(period, position)` with spaced integer positions, e.g. 1000, 2000, 3000. Put a new beat at 1500 to avoid renumbering. The coordinates establish sequence, not minutes. The chapter list establishes manuscript order. A flashback can appear later in that list and still run before its downstream effects. Handle clock readings as item or story facts where elapsed time matters.

| Verb | Behavior in the current core |
|---|---|
| `walkTo(place)` | Updates one current location. A repeated destination returns `already-there` and preserves the earlier arrival. |
| `looksAt(itemId)` | Records a successful observation or reports `out-of-sight` across locations. |
| `grabs(itemId)` | Takes custody of a reachable item. Ownership remains separate. A held item moves with its holder. |
| `uses(item).capability(input)` | Exposes typed item methods. In a tracked world, access is checked before private item state changes. |
| `defineCharacter(...).acts(...)` | Defines character-specific state and abilities, such as an injury. Check what the shared verb actually reads before expecting that injury to affect it. |

Keep handler results deterministic. A normal outcome can be a dry click, empty reach, or spent rune. Return a structured contradiction when the recorded action has incompatible facts. Use earlier beat references where the rule knows the cause. An unauthorized entry or attempted theft can still be a valid story event when its physical outcome and consequences are established.

## Run and verify

Use the exact story command in the checked-out repo. For the pilot, the current local tree supports:

```sh
node stories/evan.ts
pnpm run story
pnpm run typecheck
pnpm test
```

Use `pnpm install --frozen-lockfile` when dependencies are missing. The repository also retains an npm lockfile; update both lockfiles when dependencies change. For a new story, run its standalone file directly, e.g. `node stories/the-last-free-bench/the-last-bench.ts` once that file exists. The runnable story is the primary artifact. Tests can import it to exercise expected failures and alternative versions.

The runner currently validates the encoded actions and expectations. It does not extract facts from prose. Richer belief and trust, institutional knowledge, contracts, religious authority, and all cross-character conditions are planning records unless the checkout has corresponding rules. Propose tests for missing executable behavior and label editorial judgments accurately. Keep explicit unknowns when a path or encounter is unestablished. If an alternative would move an object out of reach, replay from the opening state and compare the actual findings before accepting the rewrite.
