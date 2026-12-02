---
name: idea-template-guide
description: Section-by-section guidance for writing an idea brief from the fixed template AKAM_Projects/templates/idea-template.md. Covers what good looks like, common mistakes, the pursue / park / kill recommendation, and the strict rule that content comes only from the matching context §4 block. Loaded by scope-writer for idea projects.
user-invocable: false
---

# Idea Brief Guide

An idea brief is a short, honest first look at an opportunity. It exists to help the PM decide whether to invest in more work, so clarity about what is *not yet known* matters more than polish.

## Ground rules
- **Narrative, not Q&A.** The template's guidance questions are prompts. Answer in short prose or tight bullets, not one answer per question.
- **Keep it brief.** One screen per section at most. Do not pad.
- **Hypotheses are labeled as hypotheses.** Evidence supports or contradicts them; never present a guess as a finding.
- All sections are required (idea briefs have no Product Brief / EC split) unless the template tags a section `[EC]`.

## Source rule (strict)
- Every section's **only** source is its matching block in the latest context's **§4** (same section ID, as listed in `pm.py questions <Project>`), plus §1 Snapshot (header) and §3 PM decisions (`[PM]` items override sources).
- Answer a template question **only if** that context material answers it. If it doesn't, write nothing for it; the section gets a *Needs PM input* marker listing the open question IDs.
- The "good looks like" notes describe quality **when evidence exists**. They are never a licence to fill gaps.
- Cite everything: `[S#]` `[M#]` `[W#]` `[V#]` `[PM]`.

---

## Section guidance
Match each heading in `templates/idea-template.md` to the entry below by name; if the template differs from this list, follow the template's headings and apply the closest guidance.

### Idea Statement
- **Good looks like:** one or two sentences: who has what problem, and the proposed direction. No jargon, no code names.
- **Mistakes:** a feature list; a solution with no stated problem.

### Problem / Opportunity
- **Good looks like:** the pain or opportunity in the customer's terms, how often it occurs, what it costs (business and technical), and why now.
- **Mistakes:** internal wishes dressed up as customer problems; unsourced size or cost numbers.

### Target Customer
- **Good looks like:** the specific customer segment and persona, named customers or accounts if sourced, and who decides and who pays.
- **Mistakes:** "all enterprises".

### Hypotheses
- **Good looks like:** 2–5 testable statements ("We believe X; we will know it is true if Y"), each tagged with the evidence for or against it.
- **Mistakes:** untestable or vague statements; hypotheses with no way to check them.

### Differentiation
- **Good looks like:** how this differs from what customers or competitors do today, grounded in `[M#]` or `[S#]` evidence, and why Akamai could win.
- **Mistakes:** claims of uniqueness with no competitor evidence.

### Early Evidence
- **Good looks like:** what is already known: customer conversations, data points, incidents, signals, each cited with a strength label (Strong, Moderate, Weak).
- **Mistakes:** treating Weak evidence as proof; evidence that supports only one side.

### Risks & Unknowns
- **Good looks like:** the biggest open risks (market, technical, commercial, legal) and the unknowns that would change the decision, each with why it matters.
- **Mistakes:** generic risk lists; hiding gaps. Open questions from the context §5 belong here.

### Next Experiments
- **Good looks like:** the cheapest steps that would test the riskiest hypotheses, each with an owner or type of person if known and what result would change the decision.
- **Mistakes:** inventing owners, dates or budgets that are not in the context. Use a *Needs PM input* marker.

### Recommendation (pursue / park / kill)
- **Good looks like:** one of **Pursue**, **Park** or **Kill**, with a two-to-four-sentence rationale drawn from the sections above, and what would change it.
- **Source rule:** write a recommendation only if the context contains a PM decision or evidence that supports one. Otherwise write only the marker; **never decide for the PM**.

---

## Final quality checklist
- [ ] Every template heading is present, in order, with the same text and level
- [ ] Every statement traces to the context (`[S#]`, `[M#]`, `[W#]`, `[PM]`); nothing invented
- [ ] Sections without evidence contain **only** the *Needs PM input* marker
- [ ] Hypotheses are labeled as hypotheses; evidence has strength labels
- [ ] No template guidance text or example text left
- [ ] The status file covers every question ID with answered / partial / unanswered
