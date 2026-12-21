---
name: refactor
description: Use when refactoring existing code without changing its behavior or public API, especially when splitting large functions, extracting helpers, removing duplicate logic, or separating unrelated responsibilities.
---

# Refactor

Protect one observable responsibility before moving it. A later agent should understand each private function from its name and use without opening its definition.

**Prefer files under 100 lines of code. Aim for under 200 where practical.** Use size to spot cleanup opportunities, not as a quota. Keep related logic together when splitting it would make the behavior harder to follow.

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
| Exercise callers | [Targeted checks](lanes/check-callers.md) | Current test evidence |
| Review change | [Contract reviewer](lanes/review-contract.md) | `pass` for this chunk |
| After all passes | [Final verification](lanes/verify-all.md) | All tests and required checks, then fresh contract review of the combined result |

For each blind read use a fresh **tool-free, history-free** small subagent (Luna or equivalent). Send only the reader prompt text, name, import if present and literal caller expressions. Strip comments, hints and definitions, even on the same line. No repository access. Record `reader_input`, `reader_access`, `reader_answer` and source ranges. Only after recording the answer, add `grader_only` evidence for a different fresh subagent. Discard contaminated attempts and repeat with a new isolated reader.

## Common mistakes and stop signals

| Shortcut | Required action |
|---|---|
| “Keep `works`”; coverage is high | Prove each outcome with a named assertion first. |
| “The lead approves” or “I decide” | Use a separate clean grader. |
| “Retain the trailing comment” or allow read-only tools | Give Luna caller code only. |
| Unclear packet boundaries | Separate reader input from grader evidence. |
| Earlier suite passed | Verify the final revision. |

**Stop signals:** missing evidence, stale checks, leaked context or unreviewed private functions. Correct the work and repeat affected gates. Log each area, changes, untouched work and reasons, commands, results and blockers. Move to a different independent area. Never report blocked work as complete.
