---
name: outcome-template-guide
description: Section-by-section guidance for writing an outcome proposal from the fixed template AKAM_Projects/templates/outcome-proposal-template.md (converted from the Unified New Outcome Proposal Template PDF). Covers what good looks like, common mistakes, and the strict rule that content comes only from the matching context §4 block. Loaded by scope-writer for outcome projects.
user-invocable: false
---

# Outcome Proposal Guide

The outcome template is `AKAM_Projects/templates/outcome-proposal-template.md` (converted from the PDF; header table = the PDF's *Metadata & Governance*; groups Strategic Alignment, Business Case & Definition, Deliverables & Readiness). If it is missing, stop and tell the PM; do not write the proposal.

## How to use this guide
1. Read `templates/outcome-proposal-template.md` and the question index for the project (`pm.py questions <Project> --json`). The template's headings, order and guidance are authoritative.
2. For each section, apply the rules below and the **Section guidance** entries. If the template changes, follow its headings and apply the closest guidance.

## Ground rules
- **Narrative, not Q&A.** Guidance questions are prompts; answer in prose or tight bullets.
- **Outcomes, not outputs.** State the customer or business result and how it is measured, not the list of things to build. Where the template asks for metrics or targets, include only values found in the context.
- **Stages:** the template has no stage tags, so every section is required. A proposal is short: a crisp summary beats long explanations.
- **Select-one fields** (*Impact/Aligned CTG Goal*, *Key Value Area*): the PDF does not list the choices. Fill them only from a context value or a `[PM]` decision; never guess a choice.
- **Tables:** where the template has a table, use its columns; add rows only for evidenced items.

## Source rule (strict)
- Every section's **only** source is its matching block in the latest context's **§4** (same section ID), plus §1 Snapshot (header) and §3 PM decisions (`[PM]` items override sources).
- Answer a template question **only if** that context material answers it. If it doesn't, write nothing for it; the section gets a *Needs PM input* marker listing the open question IDs.
- Never invent numbers, names, dates, targets, owners or quotes. Cite everything: `[S#]` `[M#]` `[W#]` `[V#]` `[PM]`.

## Section guidance
### Header table (Outcome Name, PLT, Outcome Owner, Date Proposal Sent to VBU/Value Stream)
- **Good looks like:** the outcome named as a result (not a feature), the owning PLT, a named owner, the date sent. Values come from §1 Snapshot.
- **Mistakes:** inventing an owner or a date; naming the outcome after the solution.

### Impact/Aligned CTG Goal and Key Value Area
- **Good looks like:** one choice each, with a one-line reason tied to evidence.
- **Mistakes:** picking several; choosing without a source. Leave a *Needs PM input* marker if the context has no answer.

### Ranking / Relative Priority within the PLT
- **Good looks like:** the PLT's own ranking if one exists; otherwise the named Outcomes it should fall between, with the reason.
- **Mistakes:** claiming a rank with no ranking source in the context.

### Proposed Funding Source
- **Good looks like:** either "within the PLT's current envelope" with how (for example completing or deprioritizing a named Outcome), or the investment case (such as a headcount request).
- **Mistakes:** vague "existing budget"; inventing amounts or headcount.

### Business Case for Proposing
- **Good looks like:** need, background and the revenue, performance, cost or security impact. It is clear which metrics the Outcome intends to move, each cited with strength.
- **Mistakes:** unsourced market or revenue figures; a feature pitch with no metric.

### Risks if Not Funded
- **Good looks like:** concrete impacts of doing nothing on revenue, compliance, competitive parity, toil or churn, each tied to evidence.
- **Mistakes:** generic fear language; impacts with no source.

### What We're Planning to Deliver
- **Good looks like:** high-level deliverables that fulfill the business case and solve the customer or end-user problem. Optionally one sentence: "We believe [deliver] will result in [business case], otherwise [risks]."
- **Mistakes:** a detailed design or plan; deliverables that do not map to the business case.

### Success Metrics & Criteria
- **Good looks like:** quantifiable measures of delivered business value, measurable near the time the expected Outputs are completed. Prefer improvements to existing KPIs where they fit. Examples: customer adoption or usage, satisfaction scores, customer or internal acceptance, performance improvements, cost savings.
- **Mistakes:** listing deliverables as success criteria; targets or baselines not found in the context. Use a *Needs PM input* marker instead.

## Final quality checklist
- [ ] Every template heading is present, in order, with the same text and level
- [ ] Every statement traces to the context; nothing invented
- [ ] Sections without evidence contain **only** the *Needs PM input* marker
- [ ] No template guidance text or example text left
- [ ] The status file covers every question ID with answered / partial / unanswered
