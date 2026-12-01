# Ghost-Native Hyperscale DDoS Mitigation - Scope/Product Req Document

| Field | Value |
|---|---|
| **Target Release Date** | Q4'2027 |
| **Aha Epic(s) Link** | TBD [PM] |
| **Document Status** | Draft |
| **Document Stage** | Product Brief |
| **Document Owner** | Santosh Rao |
| **Product Manager** | Santanu Pathak [PM] |
| **Product Architect** | Santosh Rao Gururajan [PM] |
| **Engineering Manager** | TBD [PM] |
| **Program Manager** | TBD [PM] |

# Why

## Customer Problem
Under Layer 7 floods, FF/ESSL Ghosts still self-suspend or roll. The mitigations available today (CRP H2/deprioritize, anonymous-proxy H2 disable, SpreadLimiter, quarantine) are either insufficient or disruptive to customers [S5], and attacks against customers have exposed the remaining L7 gaps on FF/ESSL [S2]. A rolling Ghost shifts its load onto the other Ghosts in its region, which risks congestive collapse [S1][S6]. The gap is widening: Akamai's L7 attack capacity is 75M RPS, while the industry L7 peak reached 350M RPS in 2025 Q4 [S5].

The external threat explains the pressure. Attack ceilings now exceed 30 Tbps, 14 Bpps and 300M RPS, and attacks of 15.7–31.4 Tbps have hit single targets [W2][W8][W9]. Packet-rate and state-exhaustion floods take down firewalls, load balancers and router line cards before links saturate, which affects customers who were not targeted [M8][W3]. 96% of attacks end in under 10 minutes, and record attacks last about 35 seconds, so defense that waits for a human arrives after the attack is over [W1][M1][W6]. In financial services, the median L3/4 attack duration is up 738% since 2024 [W4]. A sponsored survey puts downtime at $7,530 per minute, with incidents averaging 2.8 hours to resolve [W16]. Vendor sources also report that protected organizations still go down from misconfiguration and drift, and that 86% of FS security leaders test once a year or less (Weak) [W12][W13].

Framing caveat: the [S#] evidence describes a platform problem on FF/ESSL. The [M#]/[W#] evidence describes the external, mostly network-layer DDoS service market. It applies to customer pain only if this becomes a customer-facing offer (context §5 Q7, unresolved). No FF/ESSL incident list with dates and customer impact is available yet.

**PM input:**
- **WHY-1.1** *What are the business and technical problems that our target customers are facing?* DDoS attacks and Cybersecurity breaches drive severe, generalized customer impacts that extend far beyond technical compromise, causing widespread operational disruption, extended downtime, and extensive system rebuilds. Organizations face acute financial pressures through rising extortion demands—with median initial demands reaching $1.5 million and median payments rising to $500,000—compounded by reputational strain and direct harassment from threat actors. Additionally, stolen data exposure provides attackers with continuous leverage, while rapid attack velocities (where the fastest 25% of intrusions reached exfiltration in just 72 minutes and 22% occurred in under an hour) leave downstream customers trapped in information vacuums requiring massive triage to assess exposure. [PM]

## External Solution Concept
Ghost-Native Hyperscale DDoS Mitigation would let the FF/ESSL edge identify and discard L7 attack traffic inside the Ghost, instead of rolling or relying on disruptive break-glass actions. The proposed scope covers dynamic IP/CIDR filtering and throttling, sensors that identify offending IPs and CIDRs, SQA attack testing, and control of connection-opening attacks [S2]. The near-term FF/ESSL work adds SNId-based mitigations, an "attack mode" that disables costly features, and a platform IP reputation feed, with manual triggers in phase 1 [S5]. Defense is layered: coarse network-level signatures first, then region and data-center transport controls, then fine-grained protocol and service filtering [S5].

The market shows that edge absorption works at this scale. Azure auto-mitigated a 15.72 Tbps attack with no workload interruption, Google absorbed 6.3 Tbps at its load-balancer edge, and Cloudflare mitigates autonomously [W9][W10][W1]. Vendors are also moving toward proof of protection: continuous validation and posture management (MazeBolt RADAR for Akamai; AWS network security director, in preview) [W11][W12], verifiable outcome metrics such as time to detect, alert, divert and mitigate, consistency (<5% leakage) and availability (99.999%) (Weak, older vendor material) [W14][W15], and tiered time-to-mitigate by mitigation mode (0 s edge, 30 s auto, 15 min manual) (Weak) [W17].

Whether this is pitched externally at all depends on the unresolved framing question (context §5 Q7). No cited customer quote exists.

> ⚠️ **Needs PM input:** WHY-2.1 (see reports/DDoS_Mitigation_Outcome_scope_status.html)

## Value Proposition
**Customer benefit:** Withstand attacks 21x larger without any customer configuration change [S2]. The baseline and unit behind "21x" are not defined yet (context §5 Q1).

**Akamai benefit:** Discard attack traffic at a cost at least 10x lower than serving it [S2].

**PM input:**
- **WHY-3.1** *What is the customer benefit of this item?* Address several DDoS incidents like [PM]
  SI 00024328, https://incidents.akam.ai/incident/ISSTPDEGYKJ3 , SI 00024342, SI 00024348, SI 00024344, https://incidents.akam.ai/incident/B2GTLWNNFTAR, SI 00023825, https://incidents.akam.ai/incident/OJDBZT2LPZHF , SI 00022106, SI 00024320
- **WHY-3.2** *What is the Akamai benefit of this item?* Addressing these severe DDoS attacks, will enable Akamai to protect its customers, retain and grow revenue with the proposed full-scale DDoS mitigation features. This will enable Akamai to position itself in front of customers as a leader in DDoS mitigation while ensuring platform reliability and performance at the same time. [PM]

## Strategic Rationale
The work supports the MCG goal of zero severe outages and carries the Voice of the Customer impact tag (ETG-G-28) [S2]. The related FF/ESSL initiative (DES-S-6) is proposed but not funded, while Prolexic scaling is already in progress [S5]. Defense Edge has no viable L7 mitigation roadmap, which is a risk to the FRH business; whether Defense Edge is in this scope is still unconfirmed [S4][S5].

The threat keeps growing. NETSCOUT counted 9.1M attacks in H1 2026 (about +25% YoY), and Radware reports web DDoS up 110.6% [W3][W6]. Attacks above 1 Tbps are routine: Cloudflare saw 935 in H1 2026, and NETSCOUT reports +1,286% YoY for attacks above 1 Tbps / 1 Gpps [M1][M8][W3]. After the March 2026 Aisuru/Kimwolf takedown (>3M devices), attacks above 1 Tbps fell from 805 in Q2 to 251 in Q3, but total volume stayed high at 18.2M network-layer attacks in Q3, and Kimwolf variants remain active [W1][W7][W8][W19]. NETSCOUT calls for more scrubbing capacity at network edges and for selective mitigation [M8].

Competitive signals point the same way. Posture and outcome assurance are becoming differentiators, as AWS builds posture findings into Shield and third parties build validation around Akamai (inference) [W11][W12]. Competitors own the threat narrative with frequent reports (Cloudflare quarterly; NETSCOUT and Radware semiannual) [W1][W3][W6], while Akamai's role in the botnet takedown gives it threat-intel credibility to anchor outcome claims [W8]. Analysts size the DDoS market at USD 5.80B (2025) growing to USD 10.39B (2030) at 12.3% CAGR, with other estimates at USD 2–6B, and regulation (DORA, NIS2) pushes buyers toward evidence of protection (Weak) [M9][M13][W13].

No quantified business case and no named requesting customers are in the context yet. How this fits the product-line strategy depends on whether it is an internal platform capability or a customer-facing offer (context §5 Q7).

**PM input:**
- **WHY-4.2** *Quantify the value as a business case, churn reduction, risk mitigation etc.* The scale and frequency at which the DDoS attacks are happening with several customers on the platform, mitigating them at the same scale will ensure Akamai in protecting traffic churn from Multi-CDN customers by atleast 10% and ensure engaging new customers who are not on the platform yet, but willing to get the benefit. This will also help Akamai to address the cost of the platform - COGS of addressing these attacks. A tentative guidance is that approximately $50-100Mn of existing and new business can be addressed through this. Additionally, if productized, this poses a potential of $500Mn revenue in addition to the security business, just by addressing all the layers of attack frame including the edge servers. [PM]
- **WHY-4.3** *Which customers have asked for this product, feature or capability?* All Delivery and Compute customers [PM]
- **WHY-4.5** *How does this relate to your overall product strategy?* The overall proposal aligns with the Edge Servers strategy (https://docs.google.com/document/d/1ZhjWt2dccKwHhZXdkN3J0lSl5ZfA6xJkvqVtjyPilgA/edit?tab=t.0#heading=h.qdyatsbdk8ov to address implement stronger DDoS protections within the edge server layer to mitigate threats including BotNet attacks and thereby, continue to harden the network as the entry point for intelligent applications, anticipating that every request will increasingly require deeper inspection and security enforcement. RISKTRACK reduction by 10%. [PM]

## Market & Competitive Analysis
Competitors take three broad approaches. Hyperscalers (AWS, Google) compete on bundled bill protection and access to response teams; no published time-to-mitigate (TTM) SLA was found for them [M2][M3]. Carriers and specialists compete on contractual TTM and availability: Lumen offers 2/5/10-minute TTM with credits, Imperva 3 s for L3/L4, and Akamai Prolexic a scoped 0 s [M4][M5][M6][M14]. Cloudflare leads on claimed edge capacity (500–590 Tbps across 330+ cities; figures conflict), autonomous mitigation and quarterly reports, and runs a contract-buyout offer aimed at Prolexic, Radware, Neustar and Imperva customers (Weak, vendor) [M1][M7][M17][W1][W2]. Other capacity claims are Imperva at 13 Tbps and Akamai Prolexic at 20+ Tbps dedicated / 1+ Pbps network (Weak, vendor) [M4][M6].

Among other players, Azure and Google Cloud Armor/Project Shield show hyperscale auto-mitigation, AWS Shield adds posture findings (preview), Radware leads on web DDoS and hacktivist intelligence, NETSCOUT on ATLAS visibility and service-provider mitigation, and Lumen has moved to an annual Threatscape report [W3][W6][W9][W10][W11][W18]. Industry records cited internally include 398M RPS (Google, 2023), 22.2 Tbps (Cloudflare, 2025) and 29.7 Tbps (Aisuru), with L7 attacks up 118% YoY (Weak; S3 is an adjacent product deck used as market context only) [S2][S3]. The latest Forrester DDoS Wave found is from Q1 2021 (11 vendors) [M12].

Most of this evidence describes the external network-layer DDoS service market. It applies directly only if this becomes a customer-facing offer (context §5 Q7). There is no TAM method, adoption forecast, usage estimate, willingness-to-pay or share-of-delivery-spend estimate for this capability.

**PM input:**
- **WHY-5.2** *How do we estimate the TAM for this feature?* No applicable for now [PM]
- **WHY-5.3** *How many customers do we estimate will adopt this feature after 12/24/36 months?* Numerous customers in the range of 10+ at the least [PM]
- **WHY-5.4** *How much usage (in whatever the relevant UOM is) do we estimate a typical customer will drive?* Not applicable as of now until the features are decided to be prioritized. [PM]
- **WHY-5.5** *How much will a typical customer pay for this feature?* Not applicable as of now [PM]
- **WHY-5.6** *What % of a typical customer's delivery spend will this feature represent?* 100% of Akamai Delivery & Compute [PM]

# Who

## Use Cases

| Description | Importance |
|---|---|
| **Use Case #1: Survive connection-opening floods**<br><br>**Summary:** Mitigate HTTP/2 Rapid Reset and other connection-opening floods on FF/ESSL without Ghost rolls [S2]. | |
| **Use Case #2: Shed top attackers under resource pressure**<br><br>**Summary:** Shed or deny the top-N attacking ARLids when a Ghost is under CPU, memory or queue-latency pressure [S1]. | |
| **Use Case #3: Protect an isolated Defense Edge slice** (only if Defense Edge is in scope)<br><br>**Summary:** Protect a small isolated slice (Defense Edge, fewer than 100 servers) against 100M RPS L7 attacks [S4]. | |

These are platform-level use cases from the internal design sources. Customer-facing use cases, personas, preconditions, step-by-step flows, importance ratings and cross-product use cases depend on the framing decision (context §5 Q7) and the Defense Edge scope decision (context §5 Q5).

**PM input:**
- **WHO-1.1** *What are the set of customer use cases that this product will address?* To be updated [PM]
- **WHO-1.2** *What is the customer trying to do with this product?* To be updated [PM]
- **WHO-1.4** *Make sure to capture use cases that span business lines or divisions (e.g., Ion and WAF, AMD and Obj Storage).* To be updated [PM]

## Customer Feedback (aka the Pilot)

**PM input:**
- **WHO-2.1** *Where are we going to start getting real customer feedback?* To be updated [PM]
- **WHO-2.2** *What pilot will we provide and who are the personas and use cases?* To be updated [PM]
- **WHO-2.3** *Why will they pilot?* To be updated [PM]

## Ideal Customer Profiles
The primary profile is FF/ESSL delivery customers. ESSL customers are more exposed to CPU-based attacks [S1][S2]. A second profile, FRH/IL5 government customers on Defense Edge, applies only if Defense Edge is in scope [S4]. Industry, company size, revenue and other products in use are not documented. Who "buys" also depends on whether this is an internal capability or a customer-facing offer (context §5 Q7).

**PM input:**
- **WHO-3.1** *Who is going to buy this product (industry, company size, revenue, other products they use)?* All Akamai Delivery & Compute customers [PM]
- **WHO-3.2** *Add one or more profiles to support the business case.* Delivery Customers [PM]

## Target User Persona
Inside Akamai, the people operating this capability are SREs, the SOCC/NOCC teams that handle manual triggers and blocklists, and Ghost Engineering and Architecture [S1][S4][S5].

If this becomes a customer-facing offer (context §5 Q7), the market evidence points to different personas. One is security leaders who own AI, API and application security in financial services and healthcare [W16]. FS security leaders test their protection rarely (86% once a year or less) and face regulatory pressure (Weak, vendor survey) [W12][W13]. Another is service-provider network operators, who mitigate 23.12% of attacks and suffer collateral damage from Bpps attacks [W3]. The tools and environments these users would integrate with are not documented.

**PM input:**
- **WHO-4.1** *Describe the characteristics of the person for who we are building.* To be updated [PM]
- **WHO-4.2** *Are they a developer, devops, netops etc.?* To be updated [PM]
- **WHO-4.3** *Are they familiar with Akamai already, what tools/environment will they integrate Akamai into?* To be updated [PM]

# What

## Ideal Customer Experience
_Not required at Product Brief stage._

**PM input:**
- **WHAT-1.1** *How will a customer use this product?* To be updated [PM]
- **WHAT-1.2** *Describe the interfaces (UI and API) and any developer tooling.* To be updated [PM]

## Buying Criteria
_Not required at Product Brief stage._

Market evidence (applies if this becomes a customer-facing offer, context §5 Q7) lists these buyer criteria: coverage scope (web, API, DNS, network, IP), mitigation speed, always-on vs on-demand, automation, analytics, support, and pre-deployment validation [M10]. Buyers also look for precise TTM definitions (clock start and stop, attack types, unknown vectors, prerequisites) and SLA metrics for detect, alert, divert, mitigate, consistency and availability (Weak) [M11][M14][M15]. Hyperscalers use bill and cost protection during attacks as a buying lever [M2][M3].

**PM input:**
- **WHAT-2.1** *What are the criteria that this product must meet (e.g. compliance)?* Not applicable as of now until decided to be productized [PM]
- **WHAT-2.2** *What are the criteria that will be used to evaluate this product vs competitors?* Not applicable as of now until decided to be productized [PM]

## Buyer's Journey
_Not required at Product Brief stage._

Market patterns (apply only if customer-facing, context §5 Q7): hyperscaler premium tiers require a 1-year commitment [M2][M3]. Google gates reactive DDoS response on a completed annual posture review plus Premium Support for subscriptions after Sep 3, 2024 [M3]. Trials and validation are standard: Imperva offers a free trial, buyer guides recommend testing routing, dashboards and escalation, and Lumen SLAs start only after Service Validation [M4][M5][M10]. Competitive displacement offers target the contract-renewal moment (Weak) [M17].

**PM input:**
- **WHAT-3.1** *How will a customer adopt and purchase this solution?* Not applicable as of now until decided to be productized [PM]
- **WHAT-3.2** *Direct from Akamai or via Partner?* Not applicable as of now until decided to be productized [PM]
- **WHAT-3.3** *Will the product be sold via PLG or SLG?* Not applicable as of now until decided to be productized [PM]
- **WHAT-3.4** *How will we raise awareness and guide customers through the see/try/buy/use/grow journey?* Not applicable as of now until decided to be productized [PM]

## Services & Support
_Not required at Product Brief stage._

**PM input:**
- **WHAT-4.1** *How will Global Services interact with the product for troubleshooting, monitoring and integration?* Not applicable as of now [PM]
- **WHAT-4.2** *How do customers expect to be supported and serviced?* Not applicable as of now [PM]

## Internal Visibility
_Not required at Product Brief stage._

Internal teams can already see overload activity through CRP query tables (ghost_crp_overload_detail/summary, every 2 minutes), a Grafana dashboard, r-line "crp" log codes and a cache-manager page [S1]. There are known gaps. Denied DDoS traffic is not visible to Security Ghost/CSI, CRP actions are hidden from Tower/Ump, and attack telemetry is slow and low-resolution [S1][S5]. Real-time, service-level attack telemetry through Data Streaming / Data Warehouse is planned [S5].

> ⚠️ **Needs PM input:** WHAT-5.1, WHAT-5.2, WHAT-5.3, WHAT-5.4 (see reports/DDoS_Mitigation_Outcome_scope_status.html)

## External Visibility
_Not required at Product Brief stage._

## Interoperability
_Not required at Product Brief stage._

The capability must work with Mapper/DNSP/RA (reject flits via the Ghostmon API), SNId (fast feedback), SpreadLimiter, GFI (EPG/CPG), EdgeWorkers subrequests and Prolexic [S1][S5].

**PM input:**
- **WHAT-7.2** *How should the compatible products behave/work together?* Needs compatibility with all products. The feature is product agnostic and platform centric. [PM]
- **WHAT-7.3** *What use cases need to be tested for compatibility?* Needs compatibility with all products. The feature is product agnostic and platform centric. [PM]

## Product Requirements
These are the initial requirements known at Product Brief. Priorities are proposed from the S2 outcome success criteria and need PM confirmation.

| # | Title | Req Definition | Priority | Notes |
|---|---|---|---|---|
| PR1 | No Ghost roll from connection floods | An FF/ESSL Ghost needs to mitigate flagrant connection-opening attacks, including HTTP/2 Rapid Reset, without rolling, so that attack load is not shifted onto other Ghosts in the region | P1 (proposed) | S2 success criterion [S2]; regional shift risk [S1] |
| PR2 | No customer configuration change | Customers need to be protected at the platform level without changing their configuration, so that protection applies by default | P1 (proposed) | S2 success criterion [S2] |
| PR3 | Low-cost discard path | The platform needs to discard attack traffic at a cost at least 10x lower than serving it, so that absorbing attacks stays economical | P1 (proposed) | S2 success criterion [S2]; no COGS target defined for ARLid tracking [S1] |
| PR4 | Fast-update channel for attack lists | Operators need to update attack IP/ARL lists outside the baseline rollout, so that novel attacks can be blocked in time | P2 (proposed) | Baseline rollout too slow [S1]; channel and owner open (context §5 Q4) |
| PR5 | Defense Edge capacity and isolation | If Defense Edge is in scope, the slice needs 2–5 Tbps L3/L4 and 100M RPS L7 mitigation with per-customer blast-radius isolation | Pending scope decision | [S4]; Defense Edge scope unconfirmed (context §5 Q5) |

**PM input:**
- **WHAT-8.1** *Provide the functional requirements for what the product does.* To be updated [PM]

## Compliance Requirements
The only compliance evidence relates to Defense Edge. Defense Edge Ghosts sit inside the FRH/IL5 boundary, and MuSIC's boundary status is unresolved, with three scenarios under consideration [S4]. This applies only if Defense Edge is part of this outcome (context §5 Q5). Other target markets, industries and geographies, and the split between barrier-to-entry and market-expander frameworks, are not documented.

| # | Title | Req Definition | Priority | Notes |
|---|---|---|---|---|
| CR1 | FRH/IL5 boundary (Defense Edge) | Defense Edge Ghosts operate inside the FRH/IL5 boundary; MuSIC's place relative to that boundary must be resolved | Pending scope decision | [S4]; three MuSIC boundary scenarios; Defense Edge scope unconfirmed (context §5 Q5) |

**PM input:**
- **WHAT-9.1** *Define the compliance requirements necessary to unlock specific markets, industries, or geographies.* To be updated [PM]
- **WHAT-9.2** *Compliance is critical to enter specific markets so there is business impact on including or excluding certain compliance requirements.* To be updated [PM]
- **WHAT-9.3** *This section dictates the product scope regarding what is a "barrier to entry" (must have) versus a "market expander" (nice-to-have).* To be updated [PM]
- **WHAT-9.4** *Which specific target markets and industries (e.g., US Gov, Finance, Healthcare) or geographies (e.g., EU, APAC, MENA) are we targeting with this release?* To be updated [PM]
- **WHAT-9.5** *Which frameworks (e.g., FedRAMP High, DoD IL5, SOC 2, GDPR, etc.) are strict blockers for initial launch (must-have), and which are anticipated for future expansion (nice-to-have)?* To be updated [PM]
- **WHAT-9.6** *Do these requirements dictate specific architectural decisions now (e.g., strict data residency, specific encryption standards, air-gapped capabilities)?* To be updated [PM]

## User Interaction & Design
_Not required at Product Brief stage._

**PM input:**
- **WHAT-10.1** *Include any mockups, diagrams or visual designs relating to these requirements.* Not applicable. Available to customers as an off the grid feature until productized. [PM]
- **WHAT-10.2** *What is the user journey?* Not applicable. Available to customers as an off the grid feature until productized. [PM]
- **WHAT-10.3** *What are the entry/exit points?* Not applicable. Available to customers as an off the grid feature until productized. [PM]
- **WHAT-10.4** *What steps are prerequisites/dependencies of each other?* Not applicable. Available to customers as an off the grid feature until productized. [PM]
- **WHAT-10.5** *How does the user know where to go next?* Not applicable. Available to customers as an off the grid feature until productized. [PM]

## SLA
_Not required at Product Brief stage._

No SLA is defined for this product. Competitor commitments are recorded as market benchmarks; they apply only if this becomes a customer-facing offer (context §5 Q7). Lumen contracts TTM of 2 minutes (always-on), 5 minutes (on-demand with auto-mitigation) and 10 minutes (without), with a 60-second outage threshold, credits in days of MRC and termination rights for chronic misses [M5]. Its marketing says "as little as 15 seconds" [M5][M18]. Imperva guarantees 3 s for L3/L4 (about 1 s typical), with no numeric L7 SLA and 99.999% uptime; older material implies 3 s for any threat (conflict; Weak) [M4][M11][W15]. Akamai Prolexic offers a "zero-second" SLA for preconfigured controls and UDP/ICMP floods and a 100% availability SLA (Weak) [M6][M14]. Vercara tiers TTM by mode: 0 s edge, 30 s auto, 15 min manual (Weak) [W17]. A credible TTM commitment must define when the clock starts and include a consistency/leakage commitment (Weak) [W14][W15].

**PM input:**
- **WHAT-11.1** *What promises will we make to customers?* To be updated [PM]

## Pricing
Whether this capability is chargeable depends on the unresolved framing question (context §5 Q7). Competitors charge as follows. AWS Shield Advanced costs $3,000/month on a 1-year term, plus data transfer out per GB, with 50B WAF requests/month included [M2]. Google Cloud Armor Enterprise Paygo costs $200/month per project (+$200 per resource after 2), and Annual costs $3,000/month per billing account (+$30 per resource after 100) [M3]. Cloudflare Magic Transit is pay-as-you-go with no public rate, and Imperva, Radware, NETSCOUT, Lumen and Akamai pricing is not public [M7]. Radware notes that always-on costs noticeably more than on-demand (Weak) [M16].

**PM input:**
- **WHAT-12.1** *What is the pricing strategy and architecture?* Not applicable. Available to customers as an off the grid feature until productized. [PM]
- **WHAT-12.2** *Can we charge for the product, feature or capability?* Not applicable. Available to customers as an off the grid feature until productized. [PM]
- **WHAT-12.3** *What is the customer value?* Not applicable. Available to customers as an off the grid feature until productized. [PM]
- **WHAT-12.4** *Are there cost targets that we must meet in order to achieve a target margin?* Not applicable. Available to customers as an off the grid feature until productized. [PM]

# How

## Technical Feasibility
The capability builds on CRP (Overload Manager) deny and on mapper integration. Several technical risks gate it. A glibc global lock on exceptions may prevent deny at DDoS scale until the gcc 13.1 upgrade lands [S1]. CRP deny is deployed in testing, but false positives block broad enablement [S5]; sources conflict on CRP status (context §5). Moving-average triggers oscillate, which is mitigated by decay factors, minimum-usage filters and tarpit [S1]. ARLid tracking is COGS-heavy when triggered, and no COGS target is defined [S1]. Mitigation automation needs mapper support to avoid traffic oscillation [S5]. The context does not yet make an explicit case for why the problem is solvable at the target scale.

**PM input:**
- **HOW-1.1** *Why do we think this is a solvable problem?* To be updated [PM]

## Operational & Business KPIs (Success Metrics)
**Operational:** attack size withstood (21x target; baseline and unit undefined, context §5 Q1), Ghost rolls under connection floods (target: zero), and the discard-to-serve cost ratio (target: at least 10x) [S2]. The long-term goal is detection "in seconds, not minutes" [S5]. If this becomes a customer-facing offer (context §5 Q7), the market uses outcome metrics such as TTM, time to detect, alert and divert, mitigation consistency (leakage <5%), availability and time to notify (Lumen: 15 min) [M5][M15][W14].

**Business:** downtime minutes avoided, valued at about $7.5K per minute (market survey) [W16]. No adoption, revenue or retention KPIs and no baselines are defined.

**PM input:**
- **HOW-2.1** *What are the KPIs that the product team will monitor to identify if the product is healthy and successful?* To be updated [PM]

# When

## Timing Dependencies
The header records a target release of Q4'2027. The MVP date is not confirmed, and the funding decision on DES-S-6 is still open [S5]. Delivery depends on GHOSTMON-977 (reject flits), followed by DNSP/RA consumption; the gcc 13.1/glibc upgrade; GREL-3797; and mthread-prioritization tuning [S1]. It also depends on the DES-S-6 funding decision, Prolexic scaling (in progress) and the Smartwall IXN pilot (warn mode) [S5]. No customer commitments or compelling events are documented.

**PM input:**
- **WHEN-1.1** *When do we need to launch MVP?* Q4'2027 [PM]
- **WHEN-1.2** *Are there customer commitments or compelling events?* No customer commitments as of now. Also customer commitments is not relevant as of now, given that Akamai is not deciding to productize it yet. It is focusing on solving the real customer problem. [PM]
- **WHEN-1.3** *What will we add after this release?* Not applicable [PM]

## Versioning
The source strategy phases the work [S5]. Phase 1 (near term) covers manual-trigger service mitigations, the telemetry pipeline and the Smartwall pilot. The medium and long term cover automated mitigations, traffic quarantine (SNId in-region isolation, GFI multi-CPG) and CRP/Fast-Feedback false-positive fixes.

| Version | Date | Description |
|---|---|---|
| 1 | 27 Nov 2026 | • Initial Product Brief draft generated from context v2; no sign-off recorded |

**PM input:**
- **WHEN-2.1** *A versioning table to track changes and any associated agreements/signoff to changes.* Update this table accordingly [PM]

## Questions
_Not required at Product Brief stage._

| Question | Outcome |
|---|---|
| What are the baseline and unit for "21x larger" (RPS, connections/sec or Ghost-roll threshold)? [S2][S5] | Open |
| Is CRP deny production-ready, and what are its false-positive rates and SRE warn-mode results? [S1][S5] | Open |
| Has the glibc global-lock issue been resolved through the gcc 13.1 upgrade? [S1] | Open |
| Which channel updates attack IP/ARL lists outside baseline, and which team (STG/CSI) owns the platform IP reputation feed? [S1][S5] | Open |
| Is Defense Edge in this outcome or a separate program? If in, how is MuSIC's FedRAMP boundary resolved? [S4][S5] | Open |
| What are the funding status (DES-S-6), LoE and FTE per quarter, and who are the PM, Architect, EM and PgM? [S2][S5] | Open |
| Is this an internal platform capability for FF/ESSL, or a customer-facing outcome offer with SLA and pricing? [S2][S5] | Open |
| Confirm S3 is market context only and that only risks 12 and 19 of S6 apply [S3][S6] | Open |
| Confirm current Akamai Prolexic SLA terms (TTM table, clock start, credits) internally [M14] | Open |

## Not Doing
_Not required at Product Brief stage._

- DNS-host and delivery-host network controls, and Compute-VBU in-DC controls, are outside hyperscale DDoS scope [S5].
- Keepalive-TTL reduction, timeout reduction and loop detection were removed from CRP [S1].

---
## Drafting notes (remove before sharing)
- Context used: v2 · Stage: Product Brief · Generated: 2026-11-27
- Answered 12 · Partial 24 · Unanswered 21 (required-for-stage counts)
- Overall (all 86 questions): Answered 15 · Partial 30 · Unanswered 41
- Framing caveat: context §5 Q7 (internal capability vs customer-facing offer) is unresolved; [M#]/[W#] evidence is presented as market context throughout.
- Source flags respected: S3 market context only; S6 used only for risks 12/19; S4 (Defense Edge) content marked conditional.
