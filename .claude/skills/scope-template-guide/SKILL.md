---
name: scope-template-guide
description: Section-by-section guidance for writing the Akamai Product Scope / Product Req Document from the fixed template (AKAM_Projects/templates/product-scope-template.md). Covers stage requirements (Product Brief vs EC), what good looks like, common mistakes, and the strict rule that content comes only from the matching context §4 block. Loaded by scope-writer.
user-invocable: false
---

# Product Scope Template Guide (Akamai S/PACE template, July 2024)

## Ground rules from the template
- **Narrative, not Q&A.** The guidance questions are prompts. Answer them in flowing prose, not one question per bullet.
- **Stages:** Product Brief (PB) is due before Concept Commit (CC). Execute Commit (EC) is due before Execute Commit. PB sections are also required at EC.
- **MoSCoW in every requirement table:** P1 = MUST (the MVP; missing one means you can't launch), P2 = SHOULD (needed for market success), P3 = COULD (differentiator if time allows). WON'T items go in **Not Doing**.
- **Requirement table rows:** short Title · a Req Definition written as "<user> needs to <do X> so that <outcome>" · Priority · Notes (sources, links, issues).

## Source rule (strict)
- Every section's **only** source is its matching block in the latest context's **§4 Scope evidence** (same section ID, e.g. `WHY-1`), plus §1 Snapshot (header) and §3 PM decisions (`[PM]` items override sources).
- Answer a template question **only if** that context material answers it. If it doesn't, write nothing for it. The section gets a *Needs PM input* marker listing the open question IDs.
- The "Good looks like" notes below describe quality **when evidence exists**. They're never a licence to fill gaps.

---

## Header table
- **Fill from:** context §1 Snapshot only. Leave unknown fields blank and list them in the header marker; don't guess people's names.

## WHY

### Customer Problem [PB]
- **Good looks like:** names *who* is hurting, both the business pain (revenue, risk, cost) and the technical pain (what breaks, how often), in customer language, with evidence.
- **Mistakes:** describing the solution; internal problems dressed up as customer problems.

### External Solution Concept [PB]
- **Good looks like:** a short press-release style pitch: headline, one-paragraph summary, a customer-benefit sentence, and a customer quote only if a real, cited quote exists in the context.
- **Mistakes:** jargon, internal code names, listing features without outcomes.

### Value Proposition [PB]
- **Good looks like:** two labeled parts, **Customer benefit** and **Akamai benefit** (revenue, retention, cost/COGS, platform leverage), each specific.

### Strategic Rationale [PB]
- **Good looks like:** a quantified business case (churn reduction, risk avoided, revenue unlocked), *named* requesting customers or deals, and a tie to the product line strategy.
- **Mistakes:** "customers want this" with no names or numbers. Use a *Needs PM input* marker instead.

### Market & Competitive Analysis [PB]
- **Good looks like:** competitor approaches (who does what and how), TAM method, adoption at 12/24/36 months, usage per customer (UOM), willingness to pay, and % of delivery spend.
- **Mistakes:** made-up TAM or adoption numbers. These almost always need a *Needs PM input* marker unless a source gives them.

## WHO

### Use Cases [PB]
- **Good looks like:** 2–4 use cases in the template's table format (Title, Summary, Persona with a name, Preconditions, step-by-step Description with an outcome, Importance High/Med/Low). Include cross-product use cases where relevant (for example App & API Protector + Prolexic + Edge DNS).
- **Mistakes:** copying the template's Banco Bradesco example; use cases with no persona or outcome.

### Customer Feedback (aka the Pilot) [PB]
- **Good looks like:** named pilot candidates or segments, the personas and use cases tested, why they'd take part, and what success looks like for the pilot.

### Ideal Customer Profiles [PB]
- **Good looks like:** one or more profiles, each with industry, size/revenue, current Akamai products, and the trigger that makes them buy.

### Target User Persona [PB]
- **Good looks like:** role (SecOps, NetOps, SRE, developer…), familiarity with Akamai, tools they use (SIEM, Terraform, Control Center, APIs), and daily goals and frustrations.

## WHAT

### Ideal Customer Experience [EC]
- Describe the end-to-end usage through UI, API, and developer tooling (Terraform, CLI).

### Buying Criteria [EC]
- Must-meet criteria (compliance, performance) and the criteria used to compare against competitors.

### Buyer's Journey [EC]
- Direct or partner, PLG or SLG, and the see/try/buy/use/grow motion.

### Services & Support [EC] (table TS#)
- Global Services troubleshooting, monitoring, and integration needs, and customer support expectations.

### Internal Visibility [EC] (table IV#)
- Health, performance, usage, and cost for internal teams; PM views of adoption, COGS impact, and revenue attribution.

### External Visibility [EC] (table EV#)
- How customers see health, proof of working, benefit (for example, attacks mitigated), and usage and charges.

### Interoperability [EC] (table IO#)
- Akamai and 3rd-party compatibility, how the products behave together, and compatibility test cases.

### Product Requirements [PB] (table PR#)
- **Good looks like:** functional, testable requirements, each with a MoSCoW priority. Known/initial requirements at PB, the full list at EC. P1s together should equal a coherent MVP.
- **Mistakes:** implementation detail instead of user need; everything marked P1.

### Compliance Requirements [PB] (table CR#)
- **Good looks like:** target markets, industries, and geographies; frameworks split into **barrier to entry (P1)** and **market expander (P2/P3)**; and any architectural implications (data residency, FIPS, air-gapped).
- **Mistakes:** copying the template's FedRAMP and GDPR example rows when they don't apply.

### User Interaction & Design [EC]
- User journey, entry and exit points, prerequisites, and links to mockups. Use `a *Needs PM input* marker (mockups)` if there are none.

### SLA [EC] (table SLA#)
- Customer-facing promises (for example time-to-mitigate, availability). Never invent SLA numbers.

### Pricing [PB high-level; EC detailed]
- **PB:** whether it's chargeable, the pricing model direction, and how competitors charge. **EC:** pricing architecture, cost and margin targets.
- Never invent prices.

## HOW

### Technical Feasibility [PB]
- **Good looks like:** why it's solvable, what existing platform or technology it builds on, and the key technical risks.

### Operational & Business KPIs (Success Metrics) [PB]
- **Good looks like:** split into **Operational** (health, performance) and **Business** (adoption, revenue, retention), each with a metric, a baseline if known, and a target or a *Needs PM input* marker.

## WHEN

### Timing Dependencies [PB]
- MVP date, customer commitments and compelling events, dependencies on other teams, and what comes after this release.

### Versioning [PB]
- One row per meaningful revision: version, date (DD MMM YYYY), description, and sign-off if any.

### Questions [EC]
- Open questions with an outcome column. Include the unresolved items from brief §8 and §9 even at PB.

### Not Doing [EC]
- WON'T-have items and features discussed but deferred, with a reason.

---

## Final quality checklist
- [ ] Every template heading is present, in order, with the same text and level
- [ ] Every statement traces to the context (`[S#]`, `[M#]`, `[W#]`, `[PM]`); nothing invented, no numbers without a source
- [ ] Sections without evidence contain **only** the *Needs PM input* marker
- [ ] Narrative prose, not answered question lists; no template guidance text or example rows left
- [ ] Requirement tables use IDs and MoSCoW priorities, built only from evidenced requirements
- [ ] The status file covers every question ID with answered / partial / unanswered
