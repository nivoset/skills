# Grade one recorded interpretation

Act as a fresh read-only subagent, distinct from the author and blind reader. Require four separate fields:

- `reader_input`: exact prompt and caller packet seen by the reader.
- `reader_access`: enforced limits and source ranges.
- `reader_answer`: verbatim interpretation.
- `grader_only`: original behavior evidence, current definition and callers, supplied only to you after the answer.

Exclude design discussion, author explanation and prior verdicts. Do not attribute `grader_only` content to the reader.

1. Check isolation first. The reader's only code may be the name, import and actual caller excerpts. Reject whole files, definitions, revealing comments, tests, hints, shared history or workspace access, even if the reader claims not to have used it. Missing proof or contamination means `invalid`: discard the answer and request a fresh isolated attempt.
2. List the required facts: operation, domain inputs, result and material effects. Use the definition to establish actual behavior. For any additional condition, cite the caller expression or original requirement that depends on that distinction. Implementation details alone cannot establish that dependency.
3. Match the reader's positive predictions to each fact. Acknowledging uncertainty outside that list does not negate a match. Return `pass` when all facts match. Return `revise` only with a specific missed or contradicted fact, its evidence and the reader's words. A vague restatement of the call misses the operation. Return `blocked` if the contract cannot be established.

On `revise`, require the writer to clarify the name, import, caller or responsibility boundary. Repeat with a fresh reader and grader, without hints. This verdict measures comprehension, not behavior preservation.
