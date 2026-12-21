---
name: c-vil-continuity
description: Use when a C-Vil story adds or relies on a world rule, corporate mechanism, or cross-story claim needing authority review.
interface:
  display_name: "C-Vil World Review"
  short_description: "Continuity review for C-Vil systems and shared canon"
  default_prompt: "Review this C-Vil story element against shared canon and approved story continuity."
---

# C-Vil continuity

## Element and question

**Element:** one named C-Vil rule, mechanism, or cross-story claim.  
**Question:** Does it match authoritative shared canon and approved story-local decisions?

## Use

Dispatch when a C-Vil draft adds or depends on a service, company relationship, fee, record, access rule, authority, remedy, recurring setting fact, or cross-story claim. Use the configured **C-Vil World Review** agent via `c-vil-world-review` and its versioned charter. This lane is distinct from **Absurd vs. normal** and **Over-explanation after the beat**.

## Scope and return

Provide the active story's approved decisions and continuity ledger, the relevant draft, and authoritative canon/version. Treat other portrayals and proposals as non-authoritative unless accepted. For each finding include reference/version, draft evidence, class (contradiction, unsupported universal claim, compatible local invention, causal gap, or open choice), impact, confidence, and smallest repair or author question. If clean, say “no contradiction found” and list important details that remain provisional. Do not edit prose or canon.
