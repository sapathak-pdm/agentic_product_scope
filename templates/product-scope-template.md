<!--
SOURCE: Product Scope Template (July 2024).pdf, converted to markdown for agent use.
This is the ONLY scope template. Agents read this file, never the PDF.
Text in *italics* under each heading is guidance: replace it with narrative content in the scope.
Stage legend: [PB] = required at Product Brief stage · [EC] = required at Execute Commit stage. PB sections are also required at EC.
-->

# <Product or Program Name> - Scope/Product Req Document

| Field | Value |
|---|---|
| **Target Release Date** | |
| **Aha Epic(s) Link** | |
| **Document Status** | <Draft, Final> |
| **Document Stage** | <Product Brief, EC> |
| **Document Owner** | |
| **Product Manager** | |
| **Product Architect** | |
| **Engineering Manager** | |
| **Program Manager** | |

<!-- TEMPLATE-ONLY (do not copy into scope): "How to use this document"
- Write as a narrative, not Q&A. The guidance questions inspire content; they are not headings to answer one by one.
- Product Brief = limited requirements known early; required before Concept Commit (CC) in S/PACE.
- Execute Commit (EC) = fully developed requirements; required before Execute Commit in S/PACE.

Section / Sub-section / Stage:
Why:  Customer Problem [PB] · External Solution Concept [PB] · Value Proposition [PB] · Strategic Rationale [PB] · Market & Competitive Analysis [PB]
Who:  Use Cases [PB] · Customer Feedback (aka the Pilot) [PB] · Ideal Customer Profiles [PB] · Target User Persona [PB]
What: Ideal Customer Experience [EC] · Buying Criteria [EC] · Buyer's Journey [EC] · Services & Support [EC] · Internal Visibility [EC] · External Visibility [EC] · Interoperability [EC] · Product Requirements [PB] · Compliance Requirements [PB] · User Interaction & Design [EC] · SLA [EC] · Pricing [PB high-level only; EC detailed]
How:  Technical Feasibility [PB] · Operational & Business KPIs (Success Metrics) [PB]
When: Timing Dependencies [PB] · Versioning [PB] · Questions [EC] · Not Doing [EC]

MoSCoW priorities used in all requirement tables:
- P1 MUST have: critical to this release and synonymous with MVP. Missing any P1 means delivery failed and the product can't launch. A P1 can be downgraded only with agreement from all relevant stakeholders.
- P2 SHOULD have: important for market success. Without P2s, adoption, usage, and financial targets won't be met. Can be held for a future release if not time-critical.
- P3 COULD have: desirable and differentiating, low cost. Included if time and resources permit.
- WON'T have (this time): explicitly not doing now. May come in a future release. These go in "Not Doing".
-->

# Why

## Customer Problem
*[PB] What are the business and technical problems that our target customers are facing?*

## External Solution Concept
*[PB] How would we pitch the solution to a prospect, an analyst or the press? Can be written in the form of a press release.*

## Value Proposition
*[PB] What is the customer benefit of this item? What is the Akamai benefit of this item?*

## Strategic Rationale
*[PB] Why is this an important problem to solve? Quantify the value as a business case, churn reduction, risk mitigation etc. Which customers have asked for this product, feature or capability? Why are you doing this? How does this relate to your overall product strategy?*

## Market & Competitive Analysis
*[PB] Are others solving this problem already and if so, what's their approach? How do we estimate the TAM for this feature? How many customers do we estimate will adopt this feature after 12/24/36 months? How much usage (in whatever the relevant UOM is) do we estimate a typical customer will drive? How much will a typical customer pay for this feature? What % of a typical customer's delivery spend will this feature represent?*

# Who

## Use Cases
*[PB] What are the set of customer use cases that this product will address? What is the customer trying to do with this product? How does the product help the customer solve a problem? Make sure to capture use cases that span business lines or divisions (e.g., Ion and WAF, AMD and Obj Storage).*

| Description | Importance |
|---|---|
| **Use Case #1: <Title>**<br><br>**Summary:** <customer context and goal><br>**Persona:** <role "Name"><br>**Preconditions:** <products on contract, prerequisites><br>**Description:**<br>• <step><br>• <step><br>• <outcome, with measurable result if known><br><br>< Add screenshots or wireframes as needed > | High / Medium / Low |
| **Use Case #2:** | |

<!-- Template example (do not copy): Use Case #1: Zero-Rated Billing. Banco Bradesco wants users to access banking apps without data charges. Persona: CDN Engineer "Matteo". Preconditions: EIPB ordered; Ion + KSD on contract. Steps: create delivery config → self-service provision EIPB in Control Center → share IPs with carriers → 40% app usage increase. Importance: High. -->

## Customer Feedback (aka the Pilot)
*[PB] Where are we going to start getting real customer feedback? What pilot will we provide and who are the personas and use cases? Why will they pilot? (See https://danikahil.com/2021/01/envisioning-to-delivery-poc-prototypes.html)*

## Ideal Customer Profiles
*[PB] Who is going to buy this product (industry, company size, revenue, other products they use)? Add one or more profiles to support the business case.*

## Target User Persona
*[PB] Describe the characteristics of the person for who we are building. Are they a developer, devops, netops etc.? Are they familiar with Akamai already, what tools/environment will they integrate Akamai into?*

# What

## Ideal Customer Experience
*[EC] How will a customer use this product? Describe the interfaces (UI and API) and any developer tooling.*

## Buying Criteria
*[EC] What are the criteria that this product must meet (e.g. compliance)? What are the criteria that will be used to evaluate this product vs competitors?*

## Buyer's Journey
*[EC] How will a customer adopt and purchase this solution? Direct from Akamai or via Partner? Will the product be sold via PLG or SLG? How will we raise awareness and guide customers through the see/try/buy/use/grow journey?*

## Services & Support
*[EC] How will Global Services interact with the product for troubleshooting, monitoring and integration? How do customers expect to be supported and serviced?*

| # | Title | Req Definition | Priority | Notes |
|---|---|---|---|---|
| TS1 | <Short identifier for the story> | <Describe the user and what they are trying to achieve> | P1/P2/P3 | <Additional considerations or noteworthy references (links, issues)> |
| TS2 | | | | |

## Internal Visibility
*[EC] How will internal teams understand the health, performance, usage and cost? How should a product manager view adoption and usage of this feature/system? How should a product manager understand COGS impact of this feature/system? How should a product manager understand direct and indirect revenue driven by this feature/system?*

| # | Title | Req Definition | Priority | Notes |
|---|---|---|---|---|
| IV1 | | | P1/P2/P3 | |
| IV2 | | | | |

## External Visibility
*[EC] How will customers understand health, performance, usage and cost? How should a customer confirm the item is working as expected? How should a customer understand the benefit of the item? How should a customer know how much of the item they are using (and will be charged for)?*

| # | Title | Req Definition | Priority | Notes |
|---|---|---|---|---|
| EV1 | | | P1/P2/P3 | |
| EV2 | | | | |

## Interoperability
*[EC] What Akamai or 3rd party products need to be compatible? How should the compatible products behave/work together? What use cases need to be tested for compatibility?*

| # | Title | Req Definition | Priority | Notes |
|---|---|---|---|---|
| IO1 | | | P1/P2/P3 | |
| IO2 | | | | |

## Product Requirements
*[PB] Provide the functional requirements for what the product does. Initial/known requirements for Product Brief with full list for EC.*

| # | Title | Req Definition | Priority | Notes |
|---|---|---|---|---|
| PR1 | | | P1/P2/P3 | |
| PR2 | | | | |

## Compliance Requirements
*[PB] Define the compliance requirements necessary to unlock specific markets, industries, or geographies. Compliance is critical to enter specific markets so there is business impact on including or excluding certain compliance requirements. This section dictates the product scope regarding what is a "barrier to entry" (must have) versus a "market expander" (nice-to-have).*
*Which specific target markets and industries (e.g., US Gov, Finance, Healthcare) or geographies (e.g., EU, APAC, MENA) are we targeting with this release? Which frameworks (e.g., FedRAMP High, DoD IL5, SOC 2, GDPR, etc.) are strict blockers for initial launch (must-have), and which are anticipated for future expansion (nice-to-have)? Do these requirements dictate specific architectural decisions now (e.g., strict data residency, specific encryption standards, air-gapped capabilities)?*

| # | Title | Req Definition | Priority | Notes |
|---|---|---|---|---|
| CR1 | <Short identifier> | <Describe the framework and what they are trying to achieve> | P1/P2/P3 | |
| CR2 | | | | |

<!-- Template examples (do not copy): CR2 FedRAMP High Auth | Must support FIPS 140-2 encryption at rest and in transit | P1 | Necessary to sell to US Federal agencies. CR3 GDPR Compliance | Mechanism for "Right to be Forgotten" workflows | P2 | Necessary for EU expansion in Q3. -->

## User Interaction & Design
*[EC] Include any mockups, diagrams or visual designs relating to these requirements. What is the user journey? What are the entry/exit points? What steps are prerequisites/dependencies of each other? How does the user know where to go next?*

## SLA
*[EC] What promises will we make to customers?*

| # | Title | Req Definition | Priority | Notes |
|---|---|---|---|---|
| SLA1 | | | P1/P2/P3 | |
| SLA2 | | | | |

## Pricing
*[PB high-level only; EC detailed] What is the pricing strategy and architecture? Can we charge for the product, feature or capability? What is the customer value? Are there cost targets that we must meet in order to achieve a target margin? How do competitors charge for an equivalent capability?*

# How

## Technical Feasibility
*[PB] Why do we think this is a solvable problem? What technology will this build upon?*

## Operational & Business KPIs (Success Metrics)
*[PB] What are the KPIs that the product team will monitor to identify if the product is healthy and successful? Initial/known requirements for Product Brief with full list for EC.*

# When

## Timing Dependencies
*[PB] When do we need to launch MVP? Are there customer commitments or compelling events? What will we add after this release?*

## Versioning
*[PB] A versioning table to track changes and any associated agreements/signoff to changes.*

| Version | Date | Description |
|---|---|---|
| 1 | DD MMM YYYY | • |

## Questions
*[EC] Below is a list of questions to be addressed as a result of this requirements document:*

| Question | Outcome |
|---|---|
| | |

## Not Doing
*[EC] List the features discussed which are out of scope or might be revisited in a later release.*
