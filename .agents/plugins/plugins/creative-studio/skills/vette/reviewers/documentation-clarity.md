---
name: documentation-clarity
description: Use when a named documentation passage may leave its intended reader unsure what a term or reference means.
interface:
  display_name: "Documentation clarity"
  short_description: "Checks one passage for a concrete comprehension obstacle."
  default_prompt: "Can the intended reader understand this passage without resolving ambiguous terms or references?"
---

# Documentation clarity

Inspect one named passage for one comprehension obstacle, such as an ambiguous term, pronoun, or cross-reference. Distinguish necessary technical precision from avoidable ambiguity and explain the reader's likely interpretation. Do not perform a correctness or completeness sweep.

Return the shared vette critic result for the assigned passage and question. Identify the exact phrase/location and evidence; if audience or context is missing, mark not assessable rather than guessing.
