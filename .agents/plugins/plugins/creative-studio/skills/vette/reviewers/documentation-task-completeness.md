---
name: documentation-task-completeness
description: Use when a documented procedure may omit something its intended reader needs to reach the stated outcome.
interface:
  display_name: "Documentation task completeness"
  short_description: "Checks one procedure for a concrete missing prerequisite, step, or success signal."
  default_prompt: "Does this procedure provide the prerequisites and steps needed to reach its stated outcome?"
---

# Documentation task completeness

Assess one named task, intended audience, and supported environment. Identify a concrete missing prerequisite, step, or success signal that prevents or obscures the stated outcome. Base environment claims on supplied evidence. Do not perform a writing-style sweep or speculate about unsupported platforms.

Return the shared vette critic result for the assigned procedure and question. If audience, supported environment, or outcome is missing, mark not assessable with the missing evidence.
