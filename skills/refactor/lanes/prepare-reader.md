# Prepare a blind read

Inputs: one private function name, actual import and caller locations, current source, blind reader prompt text and available isolation controls. Prepare the packet; do not infer or grade the behavior.

1. Copy the name, its import if present, and the smallest literal caller excerpts showing arguments and use of the result. For a local function, omit the import. Slice by expression, not file or line. Remove comments. Exclude the definition, test code, prior versions, hints, rationale and expected answer. If no safe usage is available, return `blocked`.
2. Put only the blind reader prompt and this packet in `reader_input`. Separately record the source paths and ranges in `reader_access`. Require a new session without tools, history, repository mounts or shared context. A read-only workspace still exposes the answer. If the runtime cannot enforce isolation, return `blocked`.
3. Return `reader_input` and the separate access record to the coordinator. The coordinator sends only `reader_input` to the small agent. Record the actual enforced limits and verbatim `reader_answer` before attaching any `grader_only` source evidence. Discard any contaminated run. Never send the grading record back to a reader.
