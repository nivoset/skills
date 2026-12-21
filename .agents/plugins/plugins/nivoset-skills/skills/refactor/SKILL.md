---
name: refactor
description: Use when refactoring existing code without changing its behavior or public API, especially when splitting large functions, extracting helpers, removing duplicate logic, or separating unrelated responsibilities.
---

# Refactor

Protect one observable responsibility before moving it. A later agent should understand each private function from its name and use without opening its definition.

**Prefer files under 100 lines of code. Aim for under 200 where practical.** Clarity takes priority. Keep primary screen behaviors and their connections visible in the main page, not buried in a single page hook or wrapper.

## Dispatch

Each link is a standalone prompt. Append only listed inputs. The coordinator sequences passes, logs results and may perform non-review work. Serialize writers.

**Every review or grade requires a fresh, read-only subagent, including retries.** Start with no inherited conversation, memory or access to agent histories. Supply only the named evidence, not the author's reasoning, decisions, plans, preferred verdict, prior reviews or work log. Use scoped snapshots when necessary. Never self-grade. If isolation or a required reviewer is unavailable, mark the gate `blocked`.

## Pass order

| Practice | Prompt | Required result |
|---|---|---|
| Map | [Scope and contract](lanes/map.md) | One chunk and baseline |
| Check readiness | [Test reviewer](lanes/review-tests.md) | `pass` on unchanged production code |
| On `revise` only | [Test writer](lanes/strengthen-tests.md) | Repeat readiness before production edits |
| Plan and edit | [Refactor](lanes/refactor.md) | Bounded change and private function inventory |
| Isolate each use | [Prepare caller excerpts](lanes/prepare-reader.md) | One packet per private function |
| Read each use | [Blind reader](lanes/infer-helper.md) | Recorded inference per function |
| Grade each inference | [Comprehension grader](lanes/grade-helper.md) | Independent `pass` per function |
| Discover each affected screen | [Entry-point reader](lanes/discover-screen.md) | Behavior map from the main file alone |
| Grade each screen | [Screen grader](lanes/grade-screen.md) | Independent `pass` against the original behavior contract |
| Exercise callers | [Targeted checks](lanes/check-callers.md) | Current test evidence |
| Review change | [Contract reviewer](lanes/review-contract.md) | `pass` for this chunk |
| After all passes | [Final verification](lanes/verify-all.md) | All tests and required checks, then fresh contract review of the combined result |

## Separate blind reads

Use a new **tool-free, history-free** small subagent (Luna or equivalent) per read. Send the selected prompt text plus only:

- **Helper:** name, import if present and literal caller expressions. Strip comments, hints and definitions even on the same line.
- **Screen:** the current main page file alone, without comment hints. Run both screen lanes for each affected page or screen, including changes to delegated behavior. Skip them for non-screen work. Never reuse a helper reader.

Record `reader_input`, `reader_access` (snapshot, path, ranges and enforced limits) and verbatim `reader_answer`. Only then supply `grader_only` evidence to a separate fresh grader. Discard invalid attempts. On `revise`, clarify the code. Repeat with fresh readers and graders after contamination, corrections or later changes to the file or behavior. No pass without current evidence.

## Common mistakes and stop signals

| Shortcut | Required action |
|---|---|
| “Keep `works`”; coverage is high | Prove each outcome with a named assertion first. |
| “The lead approves” or “I decide” | Use a separate clean grader. |
| Read-only tools or comment hints | Isolate the reader and strip hints. |
| Unclear packet boundaries | Separate reader input from grader evidence. |
| “The page is short” or “helpers passed” | Require independent screen discovery too. |
| Earlier suite passed | Verify the final revision. |

**Stop signals:** missing evidence, stale checks, leaked context or unreviewed private functions. Correct the work and repeat affected gates. Log each area, changes, untouched work and reasons, commands, results and blockers. Move to a different independent area. Never report blocked work as complete.
