# Ghost-Native Hyperscale DDoS Mitigation - Scope/Product Req Document

| Field | Value |
|---|---|
| **Target Release Date** | Q4'2027 |
| **Aha Epic(s) Link** | |
| **Document Status** | Draft |
| **Document Stage** | Product Brief |
| **Document Owner** | Santosh Rao |
| **Product Manager** | Santanu Pathak [PM] |
| **Product Architect** | Santosh Rao Gururajan [PM] |
| **Engineering Manager** | |
| **Program Manager** | |

> ⚠️ **Needs PM input:** HDR-1.2, HDR-1.8, HDR-1.9 (see reports/DDoS_Mitigation_Outcome_scope_status.html)

# Why

## Customer Problem
DDoS attacks and cybersecurity breaches hurt customers far beyond the technical compromise. They cause widespread operational disruption, extended downtime and extensive system rebuilds. Organizations face rising extortion demands, with a median initial demand of $1.5 million and median payments of $500,000, along with reputational strain and direct harassment from threat actors. Stolen data gives attackers continuing leverage. Attacks move fast: the fastest 25% of intrusions reached exfiltration in 72 minutes, and 22% did so in under an hour. That leaves downstream customers in an information vacuum and forces large-scale triage to assess exposure [PM]. The PM has not yet given a source for these figures. They describe extortion and intrusion incidents, so how they apply to DDoS still needs to be confirmed (context §5 Q14).

On the Akamai platform, the technical problem is that Ghosts still self-suspend or roll under L7 floods. Today's mitigations (CRP H2/deprioritize, anonymous-proxy H2 disable, SpreadLimiter, quarantine) are either insufficient or disruptive [S5]. Attacks against customers have exposed the remaining L7 gaps on FF/ESSL [S2]. When a Ghost rolls, its load shifts to other Ghosts in the region, which risks congestive collapse [S1][S6]. The gap is growing: Akamai's L7 attack capacity is 75M RPS, while the industry L7 peak reached 350M RPS in 2025 Q4 [S5].

The external threat explains the pressure. Attacks now exceed 30 Tbps, 14 Bpps and 300M RPS, and attacks of 15.7–31.4 Tbps have hit single targets [W2][W8][W9]. Packet-rate and state-exhaustion floods take down firewalls, load balancers and router line cards before links saturate, which also hurts customers who were not the target [M8][W3]. 96% of attacks end in under 10 minutes, and record attacks last about 35 seconds. Any defense that waits for a human arrives after the attack is over, so defense has to be autonomous [W1][M1][W6]. In financial services, the median L3/4 attack duration is up 738% since 2024 [W4]. A sponsored survey puts downtime at $7,530 per minute, with incidents taking 2.8 hours on average to resolve [W16]. Vendor sources (Weak evidence) also report that protected organizations still go down because of misconfiguration and drift, and that 86% of FS security leaders test once a year or less [W12][W13].

## External Solution Concept
Ghost-Native Hyperscale DDoS Mitigation lets the Akamai edge identify and discard L7 attack traffic inside the Ghost. Ghosts no longer need to roll, and Akamai no longer needs to rely on disruptive break-glass actions. The capability is product-agnostic and platform-centric. Until it is productized, customers get it as an "off the grid" feature [PM].

The proposed scope covers dynamic IP/CIDR filtering and throttling, sensors that identify offending IPs and CIDRs, SQA attack testing, and control of connection-opening attacks [S2]. The near-term FF/ESSL work adds SNId-based mitigations, an "attack mode" that turns off costly features, and a platform IP reputation feed, with manual triggers in phase 1 [S5]. Defense works in layers: coarse network-level signatures first, then region and data-center transport controls, then fine-grained protocol and service filtering [S5].

The market shows that edge absorption works at this scale. Azure auto-mitigated a 15.72 Tbps attack with no interruption to workloads. Google absorbed 6.3 Tbps at its load-balancer edge. Cloudflare mitigates autonomously [W9][W10][W1]. Vendors are also moving toward proof of protection. Examples include continuous validation and posture management (MazeBolt RADAR for Akamai; AWS network security director, in preview) [W11][W12] and verifiable outcome metrics such as time to detect, alert, divert and mitigate, consistency (<5% leakage) and availability (99.999%) (Weak, older vendor material) [W14][W15]. Another example is time-to-mitigate tiered by mitigation mode: 0 s at the edge, 30 s automatic, 15 min manual (Weak) [W17].

> ⚠️ **Needs PM input:** WHY-2.1 (see reports/DDoS_Mitigation_Outcome_scope_status.html)

## Value Proposition
**Customer benefit:** Customers are protected against DDoS incidents like the ones they have already experienced. The PM cites SI 00024328, https://incidents.akam.ai/incident/ISSTPDEGYKJ3, SI 00024342, SI 00024348, SI 00024344, https://incidents.akam.ai/incident/B2GTLWNNFTAR, SI 00023825, https://incidents.akam.ai/incident/OJDBZT2LPZHF, SI 00022106 and SI 00024320 [PM]. The platform aims to withstand attacks 21x larger without any change to customer configuration [S2]. The baseline and unit behind "21x" are not yet defined (context §5 Q1). Dates and customer impact for each incident are not yet recorded (context §5 Q13).

**Akamai benefit:** Mitigating these severe attacks lets Akamai protect its customers and retain and grow revenue with full-scale DDoS mitigation features. It also positions Akamai as a leader in DDoS mitigation while keeping the platform reliable and performant [PM]. The design target is to discard attack traffic at least 10x more cheaply than serving it [S2].

## Strategic Rationale
DDoS attacks are hitting several customers on the platform at high scale and frequency. Mitigating them at the same scale should protect at least 10% of Multi-CDN traffic from churn. It should also bring in new customers who are not yet on the platform, and it addresses the platform COGS of handling these attacks. The PM's tentative guidance is that about $50-100Mn of existing and new business is addressable. If the capability is productized, it could add about $500Mn of revenue beyond the security business by covering every layer of the attack frame, including the edge servers [PM]. The PM has not yet given a basis for these figures (context §5 Q14).

The PM names all Delivery and Compute customers as the customers asking for this capability [PM]. The internal sources scope the work to FF/ESSL and place Compute-VBU in-DC controls out of scope. The target customer scope, including whether Compute is in, still needs to be confirmed (context §5 Q16).

The proposal aligns with the Edge Servers strategy (https://docs.google.com/document/d/1ZhjWt2dccKwHhZXdkN3J0lSl5ZfA6xJkvqVtjyPilgA/edit?tab=t.0#heading=h.qdyatsbdk8ov). That strategy calls for stronger DDoS protection in the edge server layer against threats such as botnet attacks. The goal is to keep hardening the network as the entry point for intelligent applications, since every request will need deeper inspection and security enforcement. The PM targets a 10% reduction in RISKTRACK [PM], with the basis for that figure pending (context §5 Q14). The work also supports the MCG goal of zero severe outages and carries the Voice of the Customer impact tag (ETG-G-28) [S2]. The related FF/ESSL initiative (DES-S-6) is proposed but not funded, and Prolexic scaling is already in progress [S5]. Defense Edge has no viable L7 mitigation roadmap, which puts the FRH business at risk. Whether Defense Edge is in this scope is still unconfirmed [S4][S5].

The threat keeps growing. There were 9.1M attacks in H1 2026 (about +25% YoY), and web DDoS rose 110.6%. Attacks above 1 Tbps are now routine: Cloudflare saw 935 in H1 2026, and NETSCOUT reports +1,286% YoY for attacks above 1 Tbps / 1 Gpps. NETSCOUT calls for more scrubbing capacity at the edge and for selective mitigation [M1][M8][W3][W6]. The March 2026 Aisuru/Kimwolf takedown removed more than 3M devices. Attacks above 1 Tbps then fell from 805 in Q2 to 251 in Q3, but total volume stayed high at 18.2M network-layer attacks in Q3, and Kimwolf variants are still active [W1][W7][W8][W19].

Competitive signals point the same way. Posture and outcome assurance are becoming differentiators: AWS is building posture findings into Shield, and third parties are building validation around Akamai (inference) [W11][W12]. Competitors own the threat narrative through frequent reports (Cloudflare quarterly; NETSCOUT and Radware semiannual) [W1][W3][W6]. Akamai's role in the botnet takedown gives it threat-intel credibility to back outcome claims [W8]. Analysts size the DDoS market at USD 5.80B in 2025, growing to USD 10.39B by 2030 at a 12.3% CAGR. Other estimates put it at USD 2–6B. Regulation (DORA, NIS2) pushes buyers to ask for evidence of protection (Weak) [M9][M13][W13].

## Market & Competitive Analysis
Competitors take three broad approaches. Hyperscalers (AWS, Google) compete on bundled bill protection and access to response teams. No published time-to-mitigate (TTM) SLA was found for them [M2][M3]. Carriers and specialists compete on contractual TTM and availability: Lumen offers 2/5/10-minute TTM with credits, Imperva 3 s for L3/L4, and Akamai Prolexic a scoped 0 s [M4][M5][M6][M14]. Cloudflare leads on claimed edge capacity (500–590 Tbps across 330+ cities; the figures conflict), autonomous mitigation and quarterly reports. It also runs a contract-buyout offer aimed at Prolexic, Radware, Neustar and Imperva customers (Weak, vendor) [M1][M7][M17][W1][W2]. Other capacity claims are 13 Tbps for Imperva and 20+ Tbps dedicated / 1+ Pbps network for Akamai Prolexic (Weak, vendor) [M4][M6].

Among other players, Azure and Google Cloud Armor/Project Shield show hyperscale auto-mitigation. AWS Shield adds posture findings (in preview). Radware leads on web DDoS and hacktivist intelligence, and NETSCOUT on ATLAS visibility and service-provider mitigation. Lumen has moved to an annual Threatscape report [W3][W6][W9][W10][W11][W18]. Industry records cited internally include 398M RPS (Google, 2023), 22.2 Tbps (Cloudflare, 2025) and 29.7 Tbps (Aisuru), with L7 attacks up 118% YoY. This is Weak evidence: S3 is an adjacent product deck used only as market context [S2][S3]. The most recent Forrester DDoS Wave found dates from Q1 2021 and covered 11 vendors [M12].

The commercial sizing questions do not apply at this stage. A TAM estimate does not apply for now. Usage per customer does not apply until the features are prioritized. What a typical customer would pay does not apply at this time [PM]. The PM expects adoption by numerous customers, at least 10 [PM]. The PM sets the share of delivery spend at 100% of Akamai Delivery & Compute [PM], subject to the customer-scope confirmation in context §5 Q16.

> ⚠️ **Needs PM input:** WHY-5.3 (12/24/36-month adoption breakdown) (see reports/DDoS_Mitigation_Outcome_scope_status.html)

# Who

## Use Cases

| Description | Importance |
|---|---|
| **Use Case #1: Survive connection-opening floods**<br><br>**Summary:** Mitigate HTTP/2 Rapid Reset and other connection-opening floods without Ghost rolls [S2]. | Not set |
| **Use Case #2: Shed top attackers under resource pressure**<br><br>**Summary:** Shed or deny the top-N attacking ARLids when a Ghost is under CPU, memory or queue-latency pressure [S1]. | Not set |
| **Use Case #3: Protect an isolated Defense Edge slice** (only if Defense Edge is in scope)<br><br>**Summary:** Protect a small isolated slice (Defense Edge, fewer than 100 servers) against 100M RPS L7 attacks [S4]. | Not set |

These use cases come from the internal design sources and describe platform behavior. Defense Edge scope is unconfirmed (context §5 Q5).

> ⚠️ **Needs PM input:** WHO-1.1, WHO-1.2, WHO-1.3, WHO-1.4 (see reports/DDoS_Mitigation_Outcome_scope_status.html)

## Customer Feedback (aka the Pilot)
> ⚠️ **Needs PM input:** WHO-2.1, WHO-2.2, WHO-2.3 (see reports/DDoS_Mitigation_Outcome_scope_status.html)

## Ideal Customer Profiles
The PM defines the buyer as all Akamai Delivery & Compute customers, and Delivery customers as the profile that supports the business case [PM]. The internal sources narrow this to FF/ESSL delivery customers and note that ESSL customers are more exposed to CPU-based attacks [S1][S2]. FRH/IL5 government customers on Defense Edge form a further profile if Defense Edge is in scope [S4]. Whether Compute is in scope still needs to be confirmed (context §5 Q16).

## Target User Persona
Inside Akamai, the people who operate this capability are SREs, the SOCC/NOCC teams that handle manual triggers and blocklists, and Ghost Engineering and Architecture [S1][S4][S5].

The market evidence describes external personas as context. Security leaders own AI, API and application security in financial services and healthcare [W16]. FS security leaders rarely test their protection (86% once a year or less) and face regulatory pressure (Weak, vendor survey) [W12][W13]. Service-provider network operators mitigate 23.12% of attacks and suffer collateral damage from Bpps attacks [W3].

> ⚠️ **Needs PM input:** WHO-4.1, WHO-4.2, WHO-4.3 (see reports/DDoS_Mitigation_Outcome_scope_status.html)

# What

## Ideal Customer Experience
_Not required at Product Brief stage._

> ⚠️ **Needs PM input:** WHAT-1.1, WHAT-1.2 (see reports/DDoS_Mitigation_Outcome_scope_status.html)

## Buying Criteria
_Not required at Product Brief stage._

Must-meet criteria and competitive evaluation criteria do not apply until Akamai decides to productize the capability [PM].

For market context only, buyers in the DDoS market look at coverage scope (web, API, DNS, network, IP), mitigation speed, always-on vs on-demand, automation, analytics, support and pre-deployment validation [M10]. They also look for precise TTM definitions (clock start and stop, attack types, unknown vectors, prerequisites) and SLA metrics for detection, alerting, diversion, mitigation, consistency and availability (Weak) [M11][M14][M15]. Hyperscalers use bill and cost protection during attacks as a buying lever [M2][M3].

## Buyer's Journey
_Not required at Product Brief stage._

The adoption and purchase path, direct vs partner sales, PLG vs SLG, and the see/try/buy/use/grow motion do not apply until Akamai decides to productize the capability [PM].

For market context only, hyperscaler premium tiers require a 1-year commitment [M2][M3]. For subscriptions after Sep 3, 2024, Google requires a completed annual posture review plus Premium Support before it provides reactive DDoS response [M3]. Trials and validation are standard. Imperva offers a free trial. Buyer guides recommend testing routing, dashboards and escalation. Lumen SLAs start only after Service Validation [M4][M5][M10]. Competitive displacement offers target the contract-renewal moment (Weak) [M17].

## Services & Support
_Not required at Product Brief stage._

Global Services interaction (troubleshooting, monitoring, integration) and customer support expectations do not apply at this stage [PM].

## Internal Visibility
_Not required at Product Brief stage._

Internal teams can already see overload activity through the CRP query tables (ghost_crp_overload_detail/summary, updated every 2 minutes), a Grafana dashboard, r-line "crp" log codes and a cache-manager page [S1]. There are known gaps. Security Ghost/CSI cannot see denied DDoS traffic, Tower/Ump does not show CRP actions, and attack telemetry is slow and low-resolution [S1][S5]. Real-time, service-level attack telemetry through Data Streaming / Data Warehouse is planned [S5].

> ⚠️ **Needs PM input:** WHAT-5.1, WHAT-5.2, WHAT-5.3, WHAT-5.4 (see reports/DDoS_Mitigation_Outcome_scope_status.html)

## External Visibility
_Not required at Product Brief stage._

> ⚠️ **Needs PM input:** WHAT-6.1, WHAT-6.2, WHAT-6.3, WHAT-6.4 (see reports/DDoS_Mitigation_Outcome_scope_status.html)

## Interoperability
_Not required at Product Brief stage._

The feature is product-agnostic and platform-centric, so it must be compatible with all products [PM]. Specifically, it must work with Mapper/DNSP/RA (reject flits through the Ghostmon API), SNId (fast feedback), SpreadLimiter, GFI (EPG/CPG), EdgeWorkers subrequests and Prolexic [S1][S5].

## Product Requirements
These are the requirements known at Product Brief. The priorities are proposed from the S2 outcome success criteria and need PM confirmation.

| # | Title | Req Definition | Priority | Notes |
|---|---|---|---|---|
| PR1 | No Ghost roll from connection floods | A Ghost needs to mitigate flagrant connection-opening attacks, including HTTP/2 Rapid Reset, without rolling, so that attack load does not shift onto other Ghosts in the region | P1 (proposed) | S2 success criterion [S2] |
| PR2 | No customer configuration change | Customers need to be protected at the platform level without changing their configuration, so that protection applies by default | P1 (proposed) | S2 success criterion [S2] |
| PR3 | Low-cost discard path | The platform needs to discard attack traffic at least 10x more cheaply than it serves traffic, so that absorbing attacks stays economical | P1 (proposed) | S2 success criterion [S2] |
| PR4 | Fast-update channel for attack lists | Operators need to update attack IP/ARL lists outside the baseline rollout, so that they can block novel attacks in time | P2 (proposed) | [S1]; channel and owner open (context §5 Q4) |
| PR5 | Defense Edge capacity and isolation | If Defense Edge is in scope, the slice needs 2–5 Tbps L3/L4 and 100M RPS L7 mitigation with per-customer blast-radius isolation | Not set | [S4]; Defense Edge scope unconfirmed (context §5 Q5) |

> ⚠️ **Needs PM input:** WHAT-8.1, WHAT-8.2 (see reports/DDoS_Mitigation_Outcome_scope_status.html)

## Compliance Requirements
The only compliance evidence concerns Defense Edge. Defense Edge Ghosts sit inside the FRH/IL5 boundary. Whether MuSIC is inside that boundary is unresolved, and three scenarios are under consideration [S4]. This applies only if Defense Edge is part of this outcome (context §5 Q5).

| # | Title | Req Definition | Priority | Notes |
|---|---|---|---|---|
| CR1 | FRH/IL5 boundary (Defense Edge) | Defense Edge Ghosts need to operate inside the FRH/IL5 boundary, and MuSIC's position relative to that boundary needs to be resolved | Not set | [S4]; three MuSIC boundary scenarios; Defense Edge scope unconfirmed (context §5 Q5) |

> ⚠️ **Needs PM input:** WHAT-9.1, WHAT-9.2, WHAT-9.3, WHAT-9.4, WHAT-9.5, WHAT-9.6 (see reports/DDoS_Mitigation_Outcome_scope_status.html)

## User Interaction & Design
_Not required at Product Brief stage._

Mockups, the user journey, entry and exit points, prerequisites and navigation do not apply at this stage. Until the capability is productized, customers get it as an off-the-grid feature [PM].

## SLA
_Not required at Product Brief stage._

The product has no customer SLA. The competitor commitments below are market benchmarks only. Lumen contracts a TTM of 2 minutes for always-on, 5 minutes for on-demand with auto-mitigation and 10 minutes without it. It uses a 60-second outage threshold, pays credits in days of MRC and grants termination rights for chronic misses [M5]. Lumen's marketing claims "as little as 15 seconds" [M5][M18]. Imperva guarantees 3 s for L3/L4 (about 1 s typical), with no numeric L7 SLA and 99.999% uptime. Older Imperva material implies 3 s for any threat, which conflicts (Weak) [M4][M11][W15]. Akamai Prolexic offers a "zero-second" SLA for preconfigured controls and UDP/ICMP floods, plus a 100% availability SLA (Weak) [M6][M14]. Vercara tiers TTM by mode: 0 s at the edge, 30 s automatic, 15 min manual (Weak) [W17]. A credible TTM commitment has to define when the clock starts and include a consistency/leakage commitment (Weak) [W14][W15].

> ⚠️ **Needs PM input:** WHAT-11.1 (see reports/DDoS_Mitigation_Outcome_scope_status.html)

## Pricing
Pricing does not apply at this stage. The pricing strategy and architecture, chargeability, customer value and cost or margin targets are all deferred, because customers get the capability as an off-the-grid feature until it is productized [PM].

For reference, competitors charge as follows. AWS Shield Advanced costs $3,000/month on a 1-year term, plus data transfer out per GB, and includes 50B WAF requests/month [M2]. Google Cloud Armor Enterprise Paygo costs $200/month per project (+$200 per resource after 2). The Annual plan costs $3,000/month per billing account (+$30 per resource after 100) [M3]. Cloudflare Magic Transit is pay-as-you-go with no public rate. Imperva, Radware, NETSCOUT, Lumen and Akamai do not publish their pricing [M7]. Radware notes that always-on costs noticeably more than on-demand (Weak) [M16].

# How

## Technical Feasibility
The capability builds on CRP (Overload Manager) deny and on mapper integration, and several technical risks gate it. A glibc global lock on exceptions may prevent deny at DDoS scale until the gcc 13.1 upgrade lands [S1]. CRP deny is deployed in testing, but false positives block broad enablement [S5]. The sources disagree on CRP status (context §5). Moving-average triggers oscillate; decay factors, minimum-usage filters and tarpit reduce this [S1]. ARLid tracking is COGS-heavy when triggered, and no COGS target is defined [S1]. Automating mitigation needs mapper support to avoid traffic oscillation [S5].

> ⚠️ **Needs PM input:** HOW-1.1 (see reports/DDoS_Mitigation_Outcome_scope_status.html)

## Operational & Business KPIs (Success Metrics)
**Operational:** The source metrics are the attack size withstood (21x target; baseline and unit undefined, context §5 Q1), Ghost rolls under connection floods (target: zero) and the discard-to-serve cost ratio (target: at least 10x) [S2]. The long-term goal is detection "in seconds, not minutes" [S5]. The market uses outcome metrics such as TTM, time to detect, alert and divert, mitigation consistency (leakage <5%), availability and time to notify (Lumen: 15 min) [M5][M15][W14].

**Business:** Downtime minutes avoided can be valued at about $7.5K per minute, based on a market survey [W16].

> ⚠️ **Needs PM input:** HOW-2.1, HOW-2.2 (see reports/DDoS_Mitigation_Outcome_scope_status.html)

# When

## Timing Dependencies
The MVP launches in Q4'2027 [PM]. There are no customer commitments, and commitments are not relevant yet: Akamai has not decided to productize the capability and is focusing on solving the real customer problem [PM]. According to the PM, nothing is planned after this release ("Not applicable") [PM]. The technical strategy does describe medium- and long-term phases (automated mitigations, traffic quarantine), so it needs to be confirmed whether those phases belong to this release (context §5 conflicts).

Delivery depends on GHOSTMON-977 (reject flits), followed by DNSP/RA consumption. It also depends on the gcc 13.1/glibc upgrade, GREL-3797 and mthread-prioritization tuning [S1]. Further dependencies are the DES-S-6 funding decision, Prolexic scaling (in progress) and the Smartwall IXN pilot (warn mode) [S5].

## Versioning
The technical strategy phases the work [S5]. Phase 1 (near term) covers manual-trigger service mitigations, the telemetry pipeline and the Smartwall pilot. The medium and long term cover automated mitigations, traffic quarantine (SNId in-region isolation, GFI multi-CPG) and CRP/Fast-Feedback false-positive fixes.

| Version | Date | Description |
|---|---|---|
| Draft (context v3) | 27 Nov 2026 | • Product Brief draft generated from context v3, with PM answers from the scope editor folded in; no sign-off recorded |

> ⚠️ **Needs PM input:** WHEN-2.1 (see reports/DDoS_Mitigation_Outcome_scope_status.html)

## Questions
_Not required at Product Brief stage._

| Question | Outcome |
|---|---|
| What are the baseline and unit for "21x larger" (RPS, connections/sec or Ghost-roll threshold)? [S2][S5] | Open |
| Is CRP deny production-ready, and what are its false-positive rates and SRE warn-mode results? [S1][S5] | Open |
| Has the glibc global-lock issue been resolved through the gcc 13.1 upgrade? [S1] | Open |
| Which channel updates attack IP/ARL lists outside baseline, and which team (STG/CSI) owns the platform IP reputation feed? [S1][S5] | Open |
| Is Defense Edge in this outcome or a separate program? If it is in, how is MuSIC's FedRAMP boundary resolved? [S4][S5] | Open |
| What are the funding status (DES-S-6), LoE and FTE per quarter, and who are the Engineering Manager and Program Manager? Is Document owner "Santosh Rao" the same person as the Product Architect? [S2][S5][PM] | Open |
| When, and on what criteria, will the productization decision be made? [PM] | Open |
| What is the target customer scope: FF/ESSL (sources) or all Delivery & Compute customers (PM)? Is Compute in? [PM][S1][S2][S5] | Open |
| What is the source or basis for the PM figures in WHY-1.1, WHY-4.2 and WHY-4.5, and how do the extortion and intrusion figures apply to DDoS? [PM] | Open |
| Are the S5 medium- and long-term phases (automated mitigations, traffic quarantine) part of this release, given that the PM marks post-release additions "Not applicable"? [PM][S5] | Open |
| Confirm the One-line problem, Target customer/persona and Known constraints for the Snapshot [S1][S2][S4][S5] | Open |
| Confirm that S3 is market context only and that only risks 12 and 19 of S6 apply [S3][S6] | Open |
| Confirm the current Akamai Prolexic SLA terms (TTM table, clock start, credits) internally [M14] | Open |

## Not Doing
_Not required at Product Brief stage._

- Productization is deferred. That covers pricing, buying criteria, the buyer's journey, Global Services support and customer-facing UI design. Until it is productized, customers get the capability as an off-the-grid feature [PM].
- DNS-host and delivery-host network controls, and Compute-VBU in-DC controls, are outside the hyperscale DDoS scope [S5].
- Keepalive-TTL reduction, timeout reduction and loop detection were removed from CRP [S1].

---
## Drafting notes (remove before sharing)
- Context used: v3 · Stage: Product Brief · Generated: 2026-11-27
- Answered 30 · Partial 17 · Unanswered 10 (required-for-stage counts, 57 questions)
- Overall (all 86 questions): Answered 48 · Partial 18 · Unanswered 20
- 25 PM placeholders ("TBD"/"To be updated") are not counted as answers. Where source evidence partly covers those questions, they are marked partial; otherwise they are unanswered.
- PM figures with no stated basis (WHY-1.1, WHY-4.2, WHY-4.5) are shown with a caveat (context §5 Q14). The customer-scope conflict (Q16) and the WHEN-1.3 conflict are flagged in the text.
- Source flags respected: S3 is used as market context only; S6 is used only for risks 12 and 19; S4 (Defense Edge) content is marked conditional.
