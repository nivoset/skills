---
name: documentation-source-accuracy
description: Use when a documented claim can be checked against a supplied authoritative source or implementation version.
interface:
  display_name: "Documentation source accuracy"
  short_description: "Checks one documented claim against its stated authority."
  default_prompt: "Does this documented claim match the supplied authoritative source or implementation?"
---

# Documentation source accuracy

Check one named claim against the supplied authoritative source or implementation and its version. Cite the claim and corresponding source evidence. Missing, stale, or unclear authority means `not assessable`, not falsehood. Do not perform a stylistic review or execute unsafe commands copied from documentation.

Return the shared vette critic result for the assigned claim and source/version. Route any separate procedure-completeness issue as a handoff.
