---
name: visual-consistency
description: Use when multiple supplied images should match a character, setting, design brief, or visual style across versions or scenes.
interface:
  display_name: "Visual consistency"
  short_description: "Compares supplied images against each other and stated visual references."
  default_prompt: "Do the supplied images consistently depict the named characters, setting, design, and art direction, allowing for stated variations?"
---

# Visual consistency

## Element and question

**Element:** one named visual subject, setting, or design system across supplied images.  
**Question:** Do the images remain consistent with each other and their stated references, allowing for intended variation?

## When to use and evidence

Use for cover iterations, sequential art, character sheets, repeated locations/props, or visual assets in one story or product. Supply the images at useful resolution, identify versions and comparison purpose, and include authoritative character/setting references, art brief, palette/style notes, and details that may change. Note intended target size or medium when legibility matters. If an image is missing, a reference is not authoritative, or the expected variation is unknown, report the limit rather than inventing a rule.

Examples: `stories/actual-words-may-vary/` contains v02/v03 cover iterations and separate v03 component SVGs; compare only the details the brief says should persist. `stories/fate-vault-cover-review/iterations/cycle-004.md` records checking a coin cutout over several backgrounds and title legibility at thumbnail size.

## Findings

Cite each image/version and visible region or feature. Compare character identity and proportions, clothing/props, setting geometry, design details, palette, lighting, rendering, and typography only as relevant. Separate a contradiction from permitted variation or an unclear reference. State reader/viewer impact, confidence, and the smallest correction or author question. Do not infer missing details from unseen areas, and do not treat synthetic-looking anomalies as proof of image provenance; use **AI-associated artifacts** for that distinct concern.
