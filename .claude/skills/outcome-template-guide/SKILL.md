---
name: outcome-template-guide
description: Guidance for writing an outcome proposal from the fixed template AKAM_Projects/templates/outcome-proposal-template.md (converted from the Unified New Outcome Proposal Template). Applies the strict rule that content comes only from the matching context §4 block. Section-specific guidance is added once the PM supplies the Markdown template. Loaded by scope-writer for outcome projects.
user-invocable: false
---

# Outcome Proposal Guide

**Setup status:** the outcome template must exist as `AKAM_Projects/templates/outcome-proposal-template.md` (Markdown, same conventions as `product-scope-template.md`: `# <Group>` headings, `## <Section>` headings, italic guidance lines, an optional header table). If it is missing, stop and tell the PM; do not write the proposal.

## How to use this guide
1. Read `templates/outcome-proposal-template.md` and the question index for the project (`pm.py questions <Project> --json`). The template's headings, order and guidance are authoritative.
2. For each section, apply the rules below. Section-specific "good looks like" notes are added to the **Section guidance** list at the end of this file once the PM supplies the template; until then use the template's own guidance text as the quality bar.

## Ground rules
- **Narrative, not Q&A.** Guidance questions are prompts; answer in prose or tight bullets.
- **Outcomes, not outputs.** State the customer or business result and how it is measured, not the list of things to build. Where the template asks for metrics or targets, include only values found in the context.
- **Stages:** sections tagged `[EC]` in the template are required only at the later stage; untagged sections are always required.
- **Tables:** where the template has a table, use its columns; add rows only for evidenced items.

## Source rule (strict)
- Every section's **only** source is its matching block in the latest context's **§4** (same section ID), plus §1 Snapshot (header) and §3 PM decisions (`[PM]` items override sources).
- Answer a template question **only if** that context material answers it. If it doesn't, write nothing for it; the section gets a *Needs PM input* marker listing the open question IDs.
- Never invent numbers, names, dates, targets, owners or quotes. Cite everything: `[S#]` `[M#]` `[W#]` `[V#]` `[PM]`.

## Section guidance
_To be added after `templates/outcome-proposal-template.md` is supplied. Add one entry per template section: "Good looks like" and "Mistakes"._

## Final quality checklist
- [ ] Every template heading is present, in order, with the same text and level
- [ ] Every statement traces to the context; nothing invented
- [ ] Sections without evidence contain **only** the *Needs PM input* marker
- [ ] No template guidance text or example text left
- [ ] The status file covers every question ID with answered / partial / unanswered
