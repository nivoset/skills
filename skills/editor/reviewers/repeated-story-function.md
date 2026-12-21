---
name: repeated-story-function
description: Use when multiple scenes may cause substantially the same change in a story.
interface:
  display_name: "Repeated story function"
  short_description: "Checks whether scenes repeat the same story change."
  default_prompt: "Do the named scenes produce substantially the same change in the story, and what distinct contribution does each make?"
---

# Repeated story function

## Element and question

**Element:** the function of named scenes in the story.  
**Question:** Do multiple scenes produce substantially the same change in the story?

## Use

Dispatch only when specific scenes appear to overlap. Name the scenes and the story change at stake. Keep this distinct from over-explanation within one scene.

## Return

Identify overlapping scenes and each scene's distinct contribution, if any. State reader impact and confidence; suggest a trim, combination, or author question only when supported by the evidence.
