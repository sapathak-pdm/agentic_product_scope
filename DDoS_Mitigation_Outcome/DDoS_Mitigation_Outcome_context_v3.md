# PROJECT CONTEXT: DDoS_Mitigation_Outcome
_Version: v3 · Created: 2026-11-27 by /project-scope DDoS_Mitigation_Outcome (PM answers from scope editor) · Based on: v2 · Research used: references v1, market v1, internet v1_
<!--
The project's single source of truth. /project-scope writes the scope ONLY from this file.
Versioned: never edit an older version. Each update is saved as the next file (DDoS_Mitigation_Outcome_context_v<N+1>.md).
Built by the context-curator agent (auto-update after research), or by /project-init (v1).
Every fact carries a source tag: [S#] references · [M#] market · [W#] internet · [PM] PM decision.
-->

## 1. Snapshot
| Field | Value |
|---|---|
| Project folder | DDoS_Mitigation_Outcome |
| Product / Program name | Ghost-Native Hyperscale DDoS Mitigation |
| One-line problem | |
| Target customer / persona | |
| Document stage | Product Brief |
| Document status | Draft |
| Target release | Q4'2027 |
| Aha epic(s) | |
| Document owner | Santosh Rao |
| Product Manager | Santanu Pathak [PM] |
| Product Architect | Santosh Rao Gururajan [PM] |
| Engineering Manager | |
| Program Manager | |
| Known constraints | |

<!-- One-line problem, persona and known constraints are left blank on purpose. Research proposals are listed in §5 (Q8) for the PM to accept or reject. Aha epic, Engineering Manager and Program Manager were saved as placeholders ("TBD") by the PM on 2026-11-27 and stay open (§5 Q15). -->

## 2. Key facts (top 10, cited)
- Akamai's current L7 attack capacity is 75M RPS, while industry L7 peaks rose from 46M RPS (2025 Q1) to 350M RPS (2025 Q4). The deck rates PLX L7 mitigation capability "Low" — *Strong* [S5]
- Under L7 floods, Ghost still self-suspends or rolls. Current mitigations are insufficient, and the break-glass options (disable H2/H3, forcefield IP blocks, quarantine with 6-hour DNS TTL) disrupt customers — *Strong* [S5]
- PM framing for this stage: not productized for now; available to customers as an "off the grid" feature until productized; product-agnostic and platform-centric; MVP launch Q4'2027; no customer commitments — *PM decision* [PM]
- The draft outcome targets withstanding attacks 21x larger for FF/ESSL, without customer configuration changes, with discard ≥10x cheaper than serving. The 21x baseline and unit are undefined — *Moderate* [S2]
- CRP (Overload Manager) is the main building block but protects against overload, not DDoS specifically. Deny relies on exceptions behind a glibc global lock; rule changes ship via baseline (too slow); deny false positives block broad enablement — *Strong* [S1][S5]
- The FF/ESSL initiative (DES-S-6) is proposed but not funded; the outcome draft leaves LoE and FTE blank — *Strong* [S2][S5]
- PM business case (unsourced, see §5 Q14): protect Multi-CDN traffic churn by at least 10%; about $50-100Mn of existing and new business addressable; $500Mn potential if productized — *PM estimate* [PM]
- 96% of network-layer attacks end in under 10 minutes (record attacks last about 35 s), so mitigation that waits for a human or a reroute arrives after the attack ends — *Strong* [W1][M1]
- Record attacks reached 31.4 Tbps; Aisuru/Kimwolf attacks exceeded 30 Tbps, 14 Bpps and 300M RPS — *Strong* [W2][W8][W9]
- Packet-rate and connection floods exhaust firewalls, load balancers and line cards before links saturate — *Moderate* [M8][W3]

## 3. PM decisions & clarifications
<!-- [PM] YYYY-MM-DD: decision. These override conflicting sources. -->
- [PM] 2026-11-27: Santanu Pathak (answers HDR-1.6)
- [PM] 2026-11-27: Santosh Rao Gururajan (answers HDR-1.7)
- [PM] 2026-11-27: DDoS attacks and Cybersecurity breaches drive severe, generalized customer impacts that extend far beyond technical compromise, causing widespread operational disruption, extended downtime, and extensive system rebuilds. Organizations face acute financial pressures through rising extortion demands—with median initial demands reaching $1.5 million and median payments rising to $500,000—compounded by reputational strain and direct harassment from threat actors. Additionally, stolen data exposure provides attackers with continuous leverage, while rapid attack velocities (where the fastest 25% of intrusions reached exfiltration in just 72 minutes and 22% occurred in under an hour) leave downstream customers trapped in information vacuums requiring massive triage to assess exposure. (answers WHY-1.1) — figures unsourced, see §5 Q14
- [PM] 2026-11-27: Address several DDoS incidents like SI 00024328, https://incidents.akam.ai/incident/ISSTPDEGYKJ3 , SI 00024342, SI 00024348, SI 00024344, https://incidents.akam.ai/incident/B2GTLWNNFTAR, SI 00023825, https://incidents.akam.ai/incident/OJDBZT2LPZHF , SI 00022106, SI 00024320 (answers WHY-3.1)
- [PM] 2026-11-27: Addressing these severe DDoS attacks, will enable Akamai to protect its customers, retain and grow revenue with the proposed full-scale DDoS mitigation features. This will enable Akamai to position itself in front of customers as a leader in DDoS mitigation while ensuring platform reliability and performance at the same time. (answers WHY-3.2)
- [PM] 2026-11-27: The scale and frequency at which the DDoS attacks are happening with several customers on the platform, mitigating them at the same scale will ensure Akamai in protecting traffic churn from Multi-CDN customers by atleast 10% and ensure engaging new customers who are not on the platform yet, but willing to get the benefit. This will also help Akamai to address the cost of the platform - COGS of addressing these attacks. A tentative guidance is that approximately $50-100Mn of existing and new business can be addressed through this. Additionally, if productized, this poses a potential of $500Mn revenue in addition to the security business, just by addressing all the layers of attack frame including the edge servers. (answers WHY-4.2) — figures unsourced, see §5 Q14
- [PM] 2026-11-27: All Delivery and Compute customers (answers WHY-4.3) — conflicts with FF/ESSL scope in [S1][S2], see §5 Q16
- [PM] 2026-11-27: The overall proposal aligns with the Edge Servers strategy (https://docs.google.com/document/d/1ZhjWt2dccKwHhZXdkN3J0lSl5ZfA6xJkvqVtjyPilgA/edit?tab=t.0#heading=h.qdyatsbdk8ov to address implement stronger DDoS protections within the edge server layer to mitigate threats including BotNet attacks and thereby, continue to harden the network as the entry point for intelligent applications, anticipating that every request will increasingly require deeper inspection and security enforcement. RISKTRACK reduction by 10%. (answers WHY-4.5) — 10% figure unsourced, see §5 Q14
- [PM] 2026-11-27: No applicable for now (answers WHY-5.2)
- [PM] 2026-11-27: Numerous customers in the range of 10+ at the least (answers WHY-5.3)
- [PM] 2026-11-27: Not applicable as of now until the features are decided to be prioritized. (answers WHY-5.4)
- [PM] 2026-11-27: Not applicable as of now (answers WHY-5.5)
- [PM] 2026-11-27: 100% of Akamai Delivery & Compute (answers WHY-5.6)
- [PM] 2026-11-27: All Akamai Delivery & Compute customers (answers WHO-3.1)
- [PM] 2026-11-27: Delivery Customers (answers WHO-3.2)
- [PM] 2026-11-27: Not applicable as of now until decided to be productized (answers WHAT-2.1, WHAT-2.2, WHAT-3.1, WHAT-3.2, WHAT-3.3, WHAT-3.4)
- [PM] 2026-11-27: Not applicable as of now (answers WHAT-4.1, WHAT-4.2)
- [PM] 2026-11-27: Needs compatibility with all products. The feature is product agnostic and platform centric. (answers WHAT-7.2, WHAT-7.3)
- [PM] 2026-11-27: Not applicable. Available to customers as an off the grid feature until productized. (answers WHAT-10.1, WHAT-10.2, WHAT-10.3, WHAT-10.4, WHAT-10.5)
- [PM] 2026-11-27: Not applicable. Available to customers as an off the grid feature until productized. (answers WHAT-12.1, WHAT-12.2, WHAT-12.3, WHAT-12.4)
- [PM] 2026-11-27: Q4'2027 (answers WHEN-1.1) — agrees with Snapshot Target release (Q4'2027)
- [PM] 2026-11-27: No customer commitments as of now. Also customer commitments is not relevant as of now, given that Akamai is not deciding to productize it yet. It is focusing on solving the real customer problem. (answers WHEN-1.2)
- [PM] 2026-11-27: Not applicable (answers WHEN-1.3) — S5 describes medium/long-term phases, see §5 conflicts
- [PM] 2026-11-27: Product framing for the current stage: the PM's answers indicate the capability is not productized for now and is available as an off-the-grid feature; the productization decision is deferred. This answers §5 Q7 for the current stage (derived from answers to WHAT-2.1–WHAT-3.4, WHAT-10.x, WHAT-12.x, WHEN-1.2).
- [PM] 2026-11-27: Acknowledged as open, answer to follow (placeholders "TBD"/"To be updated" saved in the scope editor): HDR-1.2, HDR-1.8, HDR-1.9, WHO-1.1, WHO-1.2, WHO-1.4, WHO-2.1, WHO-2.2, WHO-2.3, WHO-4.1, WHO-4.2, WHO-4.3, WHAT-1.1, WHAT-1.2, WHAT-8.1, WHAT-9.1, WHAT-9.2, WHAT-9.3, WHAT-9.4, WHAT-9.5, WHAT-9.6, WHAT-11.1, HOW-1.1, HOW-2.1, WHEN-2.1

## 4. Scope evidence (by template section)
<!-- One block per template section (IDs match the scope question index). Facts only, cited, with strength (Strong/Moderate/Weak).
     Write "- No evidence yet." when nothing is known. The scope writer may only use what is written here.
     Framing note: [S#] sources describe an internal, Ghost-native L7 platform capability for FF/ESSL. [M#]/[W#] sources describe the external, mostly network-layer DDoS service market.
     PM decision (2026-11-27): not productized for now; available as an off-the-grid feature; productization deferred. Treat [M#]/[W#] SLA, pricing and buyer evidence as market context only (see §5 Q7). -->

### WHY-1 · Why › Customer Problem [PB]
- [PM] DDoS attacks and cybersecurity breaches cause operational disruption, extended downtime and system rebuilds; extortion demands rising (median initial demand $1.5 million, median payment $500,000); reputational strain and harassment; stolen data gives attackers leverage; fastest 25% of intrusions reached exfiltration in 72 minutes and 22% in under an hour, leaving downstream customers in information vacuums (see §3 for verbatim) — *PM statement, figures unsourced* [PM] (answers WHY-1.1; §5 Q14)
- Under L7 floods Ghost self-suspends or rolls; existing mitigations (CRP H2/deprioritize, anonymous-proxy H2 disable, SpreadLimiter, quarantine) are insufficient or disruptive — *Strong* [S5]
- Attacks against customers have exposed platform weaknesses; the outcome targets the remaining L7 gaps on FF/ESSL — *Moderate* [S2]
- A rolling Ghost shifts load to others in its region, risking congestive collapse — *Strong* [S1][S6] (S6: only risks 12 and 19 relevant)
- Akamai L7 attack capacity (75M RPS) trails the industry L7 peak (350M RPS, 2025 Q4) — *Strong* [S5]
- Attack ceilings now exceed 30 Tbps, 14 Bpps and 300M RPS; 15.7–31.4 Tbps attacks have hit single targets — *Strong* [W2][W8][W9]
- Bpps and state-exhaustion floods take down firewalls, load balancers and router line cards before links saturate, affecting untargeted customers — *Moderate* [M8][W3]
- 96% of attacks end in under 10 minutes (records about 35 s), faster than human response; defense must be autonomous — *Strong* [W1][M1][W6]
- Protected organizations still go down from misconfiguration and drift; 86% of FS security leaders test once a year or less — *Weak (vendor)* [W12][W13]
- Downtime costs $7,530 per minute; incidents average 2.8 hours to resolve — *Moderate* [W16]
- FS median L3/4 attack duration is up 738% since 2024 — *Moderate (Akamai first-party)* [W4]

### WHY-2 · Why › External Solution Concept [PB]
- Proposed scope: dynamic IP/CIDR filtering and throttling, sensors to identify offending IPs/CIDRs, SQA attack testing, and control of connection-opening attacks — *Moderate* [S2]
- Near-term FF/ESSL work: SNId-based mitigations, an "attack mode" that disables costly features, a platform IP reputation feed; manual triggers in phase 1 — *Strong* [S5]
- Layered model: coarse network-level signatures, then region/DC transport controls, then fine-grained protocol/service filtering — *Moderate* [S5]
- Market proof that edge absorption works: Azure auto-mitigated 15.72 Tbps with no workload interruption; Google absorbed 6.3 Tbps at its LB edge; Cloudflare mitigates autonomously — *Strong* [W9][W10][W1]
- Continuous validation and posture management close the gap between protection deployed and protection proven (MazeBolt RADAR for Akamai; AWS network security director, preview) — *Moderate* [W11][W12]
- Verifiable outcome metrics: time to detect, alert, divert and mitigate; consistency (<5% leakage); availability (99.999%) — *Weak (old vendor)* [W14][W15]
- Tiered TTM by mitigation mode is one packaging pattern: 0 s edge, 30 s auto, 15 min manual — *Weak* [W17]

### WHY-3 · Why › Value Proposition [PB]
- [PM] Customer benefit: address several DDoS incidents like SI 00024328, https://incidents.akam.ai/incident/ISSTPDEGYKJ3 , SI 00024342, SI 00024348, SI 00024344, https://incidents.akam.ai/incident/B2GTLWNNFTAR, SI 00023825, https://incidents.akam.ai/incident/OJDBZT2LPZHF , SI 00022106, SI 00024320 — *PM decision* [PM] (answers WHY-3.1)
- [PM] Akamai benefit: protect customers, retain and grow revenue with full-scale DDoS mitigation features; position Akamai as a leader in DDoS mitigation while ensuring platform reliability and performance — *PM decision* [PM] (answers WHY-3.2)
- Withstand attacks 21x larger without customer configuration changes; discard traffic at ≥10x lower cost than serving — *Moderate* [S2] (21x baseline undefined; see §5 Q1)

### WHY-4 · Why › Strategic Rationale [PB]
- [PM] Business case: mitigating attacks at scale protects traffic churn from Multi-CDN customers by at least 10%, engages new customers not yet on the platform, and addresses the COGS of handling attacks; tentative guidance about $50-100Mn of existing and new business; if productized, a potential $500Mn revenue in addition to the security business by addressing all attack layers including edge servers (see §3 for verbatim) — *PM estimate, unsourced* [PM] (answers WHY-4.2; §5 Q14)
- [PM] Requested by: All Delivery and Compute customers — *PM decision* [PM] (answers WHY-4.3; scope conflict, §5 Q16)
- [PM] Aligns with the Edge Servers strategy (https://docs.google.com/document/d/1ZhjWt2dccKwHhZXdkN3J0lSl5ZfA6xJkvqVtjyPilgA/edit?tab=t.0#heading=h.qdyatsbdk8ov): stronger DDoS protection in the edge server layer against threats including BotNet attacks, hardening the network as the entry point for intelligent applications where every request will need deeper inspection; RISKTRACK reduction by 10% — *PM decision, figure unsourced* [PM] (answers WHY-4.5; §5 Q14)
- Supports the MCG "zero severe outages" goal; impact tag Voice of the Customer (ETG-G-28) — *Moderate* [S2]
- The related FF/ESSL initiative (DES-S-6) is proposed but not funded; Prolexic scaling is in progress — *Strong* [S5]
- Defense Edge has no viable L7 mitigation roadmap, a risk to the FRH business — *Moderate* [S4][S5] (Defense Edge scope unconfirmed)
- The threat keeps growing: 9.1M attacks in H1 2026 (about +25% YoY); web DDoS up 110.6%; attacks above 1 Tbps are routine (935 in H1 2026 at Cloudflare; NETSCOUT +1,286% YoY for >1 Tbps/1 Gpps); NETSCOUT calls for more edge scrubbing capacity and selective mitigation — *Strong* [M1][M8][W3][W6]
- After the March 2026 Aisuru/Kimwolf takedown (>3M devices), >1 Tbps attacks fell from 805 (Q2) to 251 (Q3), but total volume stayed high (18.2M network-layer attacks in Q3); Kimwolf variants remain active — *Strong* [W1][W7][W8][W19]
- Inference: posture and outcome assurance are becoming differentiators, as AWS builds posture findings into Shield and third parties build validation around Akamai — *Moderate* [W11][W12]
- Akamai's role in the botnet takedown gives it threat-intel credibility to anchor outcome claims — *Moderate (first-party)* [W8]
- Competitors own the narrative with frequent threat reports (Cloudflare quarterly, NETSCOUT and Radware semiannual) — *Strong* [W1][W3][W6]
- Market size USD 5.80B (2025) to USD 10.39B (2030) at 12.3% CAGR; other estimates USD 2–6B. Regulatory drivers (DORA, NIS2) push buyers toward evidence of protection — *Weak* [M9][M13][W13]

### WHY-5 · Why › Market & Competitive Analysis [PB]
- [PM] TAM, usage per customer and price per customer are not applicable at this stage: "No applicable for now" (WHY-5.2); "Not applicable as of now until the features are decided to be prioritized." (WHY-5.4); "Not applicable as of now" (WHY-5.5) — *PM decision* [PM] (answers WHY-5.2, WHY-5.4, WHY-5.5)
- [PM] Adoption: numerous customers in the range of 10+ at the least — *PM estimate* [PM] (answers WHY-5.3)
- [PM] Share of delivery spend: 100% of Akamai Delivery & Compute — *PM decision* [PM] (answers WHY-5.6)
- Industry records cited internally: 398M rps (Google, 2023), 22.2 Tbps (Cloudflare, 2025), 29.7 Tbps (Aisuru); L7 attacks +118% YoY — *Weak* [S2][S3] (S3 is an adjacent product deck; market context only)
- Hyperscalers (AWS, Google) compete on bundled bill protection and response-team access, with no published TTM SLA found — *Moderate* [M2][M3]
- Carriers and specialists compete on contractual TTM and availability: Lumen 2/5/10 min with credits, Imperva 3 s L3/L4, Akamai Prolexic 0 s scoped — *Moderate* [M4][M5][M6][M14]
- Cloudflare leads on claimed edge capacity (500–590 Tbps, 330+ cities; figures conflict), autonomous mitigation and quarterly reports, and runs a contract-buyout offer aimed at Prolexic, Radware, Neustar and Imperva customers — *Weak (vendor)* [M1][M7][M17][W1][W2]
- Capacity claims: Imperva 13 Tbps; Akamai Prolexic 20+ Tbps dedicated / 1+ Pbps network — *Weak (vendor)* [M4][M6]
- Others: Azure and Google Cloud Armor/Project Shield show hyperscale auto-mitigation; AWS Shield adds posture findings (preview); Radware leads on web DDoS and hacktivist intel; NETSCOUT on ATLAS visibility and SP mitigation; Lumen moved to an annual Threatscape — *Moderate* [W3][W6][W9][W10][W11][W18]
- Latest Forrester DDoS Wave found is Q1 2021 (11 vendors) — *Weak* [M12]

### WHO-1 · Who › Use Cases [PB]
- Mitigate HTTP/2 Rapid Reset and connection-opening floods without Ghost rolls — *Moderate* [S2]
- Shed or deny top-N attacking arlids under CPU, memory or queue-latency pressure — *Strong* [S1]
- Protect a small isolated slice (Defense Edge, <100 servers) against 100M RPS L7 attacks — *Moderate* [S4] (Defense Edge scope unconfirmed)

### WHO-2 · Who › Customer Feedback (aka the Pilot) [PB]
- No evidence yet.

### WHO-3 · Who › Ideal Customer Profiles [PB]
- [PM] Buyer: All Akamai Delivery & Compute customers — *PM decision* [PM] (answers WHO-3.1; scope conflict, §5 Q16)
- [PM] Profile supporting the business case: Delivery Customers — *PM decision* [PM] (answers WHO-3.2)
- FF/ESSL delivery customers; ESSL is more exposed to CPU-based attacks — *Moderate* [S1][S2]
- FRH/IL5 government customers (Defense Edge), if in scope — *Moderate* [S4]

### WHO-4 · Who › Target User Persona [PB]
- Internal operators: SRE, SOCC/NOCC (manual triggers, blocklists), and Ghost Eng/Arch — *Moderate* [S1][S4][S5]
- External market context: security leaders owning AI, API and application security in financial services and healthcare (survey respondents) — *Moderate* [W16]
- FS security leaders test rarely (86% annually or less) and face regulatory pressure — *Weak (vendor survey)* [W12][W13]
- Service-provider network operators mitigate 23.12% of attacks and suffer collateral damage from Bpps attacks — *Moderate* [W3]

### WHAT-1 · What › Ideal Customer Experience [EC]
- No evidence yet.

### WHAT-2 · What › Buying Criteria [EC]
- [PM] Must-meet criteria and competitive evaluation criteria: "Not applicable as of now until decided to be productized" — *PM decision* [PM] (answers WHAT-2.1, WHAT-2.2)
- Coverage scope (web, API, DNS, network, IP), mitigation speed, always-on vs on-demand, automation, analytics, support, pre-deployment validation — *Moderate* [M10] (market context)
- Precise TTM definitions (clock start/stop, attack types, unknown vectors, prerequisites); SLA metrics for detect, alert, divert, mitigate, consistency and availability — *Weak* [M11][M14][M15]
- Bill and cost protection during attacks is a hyperscaler buying lever — *Strong* [M2][M3]

### WHAT-3 · What › Buyer's Journey [EC]
- [PM] Adoption and purchase path, direct vs partner, PLG vs SLG, and see/try/buy/use/grow awareness: "Not applicable as of now until decided to be productized" — *PM decision* [PM] (answers WHAT-3.1, WHAT-3.2, WHAT-3.3, WHAT-3.4)
- Hyperscaler premium tiers require a 1-year commitment — *Strong* [M2][M3] (market context)
- Google gates reactive DDoS response on a completed annual posture review plus Premium Support (subscriptions after Sep 3, 2024) — *Strong* [M3]
- Trials and validation are standard: Imperva free trial; buyer guides recommend testing routing, dashboards and escalation; Lumen SLAs start only after Service Validation — *Moderate* [M4][M5][M10]
- Competitive displacement offers target the contract-renewal moment — *Weak* [M17]

### WHAT-4 · What › Services & Support [EC]
- [PM] Global Services interaction and customer support expectations: "Not applicable as of now" — *PM decision* [PM] (answers WHAT-4.1, WHAT-4.2)

### WHAT-5 · What › Internal Visibility [EC]
- CRP query tables (ghost_crp_overload_detail/summary every 2m), a Grafana dashboard, r-line "crp" log codes and a cache-manager page — *Strong* [S1]
- Gaps: denied DDoS traffic is not visible to Security Ghost/CSI; CRP actions are hidden from Tower/Ump; attack telemetry is slow and low-resolution — *Strong* [S1][S5]
- Planned: real-time service-level attack telemetry (Data Streaming / Data Warehouse) — *Moderate* [S5]

### WHAT-6 · What › External Visibility [EC]
- No evidence yet.

### WHAT-7 · What › Interoperability [EC]
- [PM] Needs compatibility with all products. The feature is product agnostic and platform centric. — *PM decision* [PM] (answers WHAT-7.2, WHAT-7.3)
- Must interoperate with Mapper/DNSP/RA (reject flits via the Ghostmon API), SNId (fast feedback), SpreadLimiter, GFI (EPG/CPG), EdgeWorkers subrequests and Prolexic — *Strong* [S1][S5]

### WHAT-8 · What › Product Requirements [PB]
- No Ghost roll from flagrant connection opening (Rapid Reset mitigated) — *Moderate* [S2]
- Platform-level mitigation without customer configuration changes — *Moderate* [S2]
- Discard path ≥10x cheaper than serving — *Moderate* [S2]
- Fast-update channel for attack IP/ARL lists outside baseline rollout — *Strong* [S1]
- Defense Edge (if in scope): 2–5 Tbps L3/L4, 100M RPS L7, per-customer blast-radius isolation — *Moderate* [S4]

### WHAT-9 · What › Compliance Requirements [PB]
- Defense Edge Ghosts sit inside the FRH/IL5 boundary; MuSIC's boundary status is unresolved (three scenarios) — *Moderate* [S4]

### WHAT-10 · What › User Interaction & Design [EC]
- [PM] Mockups, user journey, entry/exit points, prerequisites and navigation: "Not applicable. Available to customers as an off the grid feature until productized." — *PM decision* [PM] (answers WHAT-10.1, WHAT-10.2, WHAT-10.3, WHAT-10.4, WHAT-10.5)

### WHAT-11 · What › SLA [EC]
- Lumen: TTM 2 min always-on, 5 min on-demand with auto-mitigation, 10 min without; 60 s outage threshold; credits in days of MRC; chronic-miss termination rights — *Strong (contract)* [M5]
- Lumen marketing says "as little as 15 seconds"; the contract guarantees 2–10 min — *Moderate* [M5][M18]
- Imperva: 3 s guaranteed for L3/L4 (about 1 s typical), no numeric L7 SLA, 99.999% uptime; older material implies 3 s for any threat (conflict) — *Weak (vendor)* [M4][M11][W15]
- Akamai Prolexic: "zero-second" SLA for preconfigured controls and UDP/ICMP floods; 100% availability SLA — *Weak (vendor/snippet)* [M6][M14]
- Vercara tiers TTM by mode: 0 s edge, 30 s auto, 15 min manual — *Weak* [W17]
- A credible TTM must define when the clock starts and include a consistency/leakage commitment — *Weak (vendor, old)* [W14][W15]

### WHAT-12 · What › Pricing [PB]
- [PM] Pricing strategy, chargeability, customer value and cost targets: "Not applicable. Available to customers as an off the grid feature until productized." — *PM decision* [PM] (answers WHAT-12.1, WHAT-12.2, WHAT-12.3, WHAT-12.4)
- AWS Shield Advanced: $3,000/mo, 1-year term, plus data transfer out per GB; 50B WAF requests/mo included — *Strong* [M2] (market context)
- Google Cloud Armor Enterprise: Paygo $200/mo per project (+$200 per resource after 2); Annual $3,000/mo per billing account (+$30 per resource after 100) — *Strong* [M3]
- Cloudflare Magic Transit is pay-as-you-go with no public rate; Imperva, Radware, NETSCOUT, Lumen and Akamai pricing is not public — *Moderate* [M7]
- Radware: always-on costs noticeably more than on-demand — *Weak* [M16]

### HOW-1 · How › Technical Feasibility [PB]
- The glibc global lock on exceptions may prevent DDoS-scale deny until the gcc 13.1 upgrade — *Strong* [S1]
- CRP deny is deployed in testing; false positives block broad enablement — *Strong* [S5] (CRP status conflict, see §5)
- Moving-average triggers oscillate; mitigated by decay factors, minimum-usage filters and tarpit — *Strong* [S1]
- ARLid tracking is COGS-heavy when triggered, with no COGS target defined — *Moderate* [S1]
- Mitigation automation needs mapper support to avoid traffic oscillation — *Moderate* [S5]

### HOW-2 · How › Operational & Business KPIs (Success Metrics) [PB]
- Attack size withstood (21x target), Ghost rolls under connection floods (target: zero), discard-to-serve cost ratio (≥10x) — *Moderate* [S2]
- Detection "in seconds, not minutes" (long-term goal) — *Moderate* [S5]
- Market outcome metrics: TTM, time to detect, alert and divert, mitigation consistency (leakage <5%), availability, time to notify (Lumen: 15 min) — *Moderate* [M5][M15][W14]
- Downtime minutes avoided, valued at about $7.5K per minute — *Moderate* [W16]

### WHEN-1 · When › Timing Dependencies [PB]
- [PM] MVP launch: Q4'2027 (matches Snapshot Target release) — *PM decision* [PM] (answers WHEN-1.1)
- [PM] No customer commitments as of now; commitments are not relevant yet because Akamai is not deciding to productize it; the focus is solving the real customer problem — *PM decision* [PM] (answers WHEN-1.2)
- [PM] What comes after this release: Not applicable — *PM decision* [PM] (answers WHEN-1.3; S5 phasing differs, see §5 conflicts)
- GHOSTMON-977 (reject flits), then DNSP/RA consumption; gcc 13.1/glibc upgrade; GREL-3797; mthread-prioritization tuning — *Strong* [S1]
- DES-S-6 funding decision; Prolexic scaling (in progress); Smartwall IXN pilot (warn mode) — *Strong* [S5]

### WHEN-2 · When › Versioning [PB]
- Phase 1 (near term): manual-trigger service mitigations, telemetry pipeline, Smartwall pilot. Medium/long term: automated mitigations, traffic quarantine (SNId in-region isolation, GFI multi-CPG), CRP/Fast-Feedback false-positive fixes — *Moderate* [S5]

### WHEN-3 · When › Questions [EC]
- Open: baseline for 21x, CRP deny readiness, Defense Edge inclusion, funding and LoE, IP reputation feed ownership [S2][S4][S5] (see §5)

### WHEN-4 · When › Not Doing [EC]
- DNS-host, delivery-host network controls and Compute-VBU in-DC controls are outside hyperscale DDoS scope — *Moderate* [S5]
- Keepalive-TTL reduction, timeout reduction and loop detection were removed from CRP — *Strong* [S1]

## 5. Open questions & gaps
1. **21x baseline:** What is the baseline and unit for "21x larger" (RPS, connections/sec, or Ghost-roll threshold)? S5 implies about 4.7x to match the 2025 Q4 peak (350M vs 75M RPS); 21x of 75M RPS would be about 1.6B RPS (Inference). Success can't be measured until this is set [S2][S5].
2. **CRP deny readiness:** Is CRP deny production-ready? What are the current false-positive rates and SRE warn-mode results (assessment reports not provided)? Real-world overblocking rates are undocumented in the market too [S1][S5][W14].
3. **glibc lock:** Has the global-lock issue been resolved via the gcc 13.1 upgrade? It gates any deny-based mitigation [S1].
4. **Fast-update channel and IP reputation:** What channel updates attack IP/ARL lists outside baseline? Which team (STG/CSI) owns the platform IP reputation feed? [S1][S5]
5. **Defense Edge scope:** Is Defense Edge in this outcome or a separate program? If in, how is MuSIC's FedRAMP boundary resolved? [S4][S5]
6. **Funding and team (partly resolved):** PM (Santanu Pathak) and Architect (Santosh Rao Gururajan) are now set [PM]. Still open: funding status (DES-S-6), LoE and FTE per quarter; Engineering Manager, Program Manager and Aha epic (HDR-1.8, HDR-1.9, HDR-1.2 saved as placeholders). Confirm whether Document owner "Santosh Rao" is the same person as the Product Architect [S2][S5][PM].
7. **Product framing (answered for the current stage):** PM: not productized for now; available to customers as an off-the-grid feature; productization decision deferred [PM]. Market SLA, pricing and buyer-journey evidence ([M#]/[W#]) stays context only. Still open: when and on what criteria the productization decision will be made [S2][S5][M5][W16][PM].
8. **Snapshot fields pending PM:** One-line problem, Target customer/persona, Known constraints and Aha epic are blank. Research proposals for PM review: problem — FF/ESSL Ghosts roll or self-suspend under L7 floods because L7 capacity (75M RPS) trails industry peaks (350M RPS) and current mitigations are insufficient [S2][S5]; persona — FF/ESSL delivery customers, operated by SRE/SOCC and Ghost Eng (Defense Edge pending) [S2][S4][S5]; constraints — glibc exception lock limits deny scale, baseline rollout too slow for novel attacks, initiative not yet funded [S1][S5]. Note the PM now names "All Delivery & Compute customers" as the buyer (see Q16) [PM].
9. **Source relevance:** Confirm S3 (DDoS Posture Management) is an adjacent product used as market context only, and that only risks 12 and 19 of S6 (EDGEREQ-1) apply [S3][S6].
10. **Competitor SLAs:** No published TTM commitments found for Cloudflare, AWS or Google; Radware and NETSCOUT Arbor Cloud SLAs not found. No independent TTM benchmark exists; all SLA evidence is vendor-authored [M2][M3][M15][W14][W15].
11. **Akamai Prolexic SLA terms:** TTM table, clock-start definitions and credits seen only in a 2025 contract-copy snippet. Confirm current terms internally [M14].
12. **Pricing and analyst view:** Specialist pricing (Imperva, Radware, NETSCOUT, Lumen, Akamai) is not public; no DDoS analyst evaluation newer than Forrester Q1 2021; no data on always-on vs on-demand share. Lower priority while pricing is not applicable (WHAT-12, [PM]) [M12][M16].
13. **Evidence gaps:** No customer pilot data (WHO-2); PM supplied incident IDs (WHY-3.1) but no dates or customer impact per incident; no evidence yet for WHAT-1 or WHAT-6. WHAT-4, WHAT-10 and WHAT-12 now carry PM "not applicable until productized" decisions [PM].
14. **Basis for PM figures (new):** Provide the source or basis for: WHY-1.1 median initial extortion demand $1.5 million, median payment $500,000, fastest 25% of intrusions to exfiltration in 72 minutes, 22% under an hour; WHY-4.2 at least 10% Multi-CDN churn protection, $50-100Mn addressable business, $500Mn potential if productized; WHY-4.5 10% RISKTRACK reduction. Inference: the WHY-1.1 figures describe extortion and intrusion incidents; confirm how they apply to DDoS [PM].
15. **Placeholders saved as open (new):** The PM saved "TBD"/"To be updated" for these questions; answers to follow [PM]:
    - Header: HDR-1.2 (Aha epic), HDR-1.8 (Engineering Manager), HDR-1.9 (Program Manager)
    - Use cases: WHO-1.1, WHO-1.2, WHO-1.4
    - Customer feedback / pilot: WHO-2.1, WHO-2.2, WHO-2.3
    - Target user persona: WHO-4.1, WHO-4.2, WHO-4.3
    - Ideal customer experience: WHAT-1.1, WHAT-1.2
    - Product requirements: WHAT-8.1
    - Compliance requirements: WHAT-9.1, WHAT-9.2, WHAT-9.3, WHAT-9.4, WHAT-9.5, WHAT-9.6
    - SLA: WHAT-11.1
    - Technical feasibility: HOW-1.1
    - KPIs / success metrics: HOW-2.1
    - Versioning: WHEN-2.1
16. **Customer scope (new):** The PM names "All Delivery and Compute customers" (WHY-4.3, WHO-3.1) and "100% of Akamai Delivery & Compute" (WHY-5.6), with "Delivery Customers" as the profile (WHO-3.2) and "10+" adopters (WHY-5.3). Sources scope the work to FF/ESSL (S1, S2) and put Compute-VBU in-DC controls out of scope (S5). Confirm the target scope and whether Compute is in [PM][S1][S2][S5].

**Conflicts carried from research and PM input**
- CRP status: S2 says the CRP outcome is "complete"; S1 (May 2025) shows warn mode only; S5 lists "CRP Deny (Deployed, testing)" with false positives blocking broad use. Inference: the outcome may be closed while deny remains unproven [S1][S2][S5].
- "21x" vs ~4.7x gap size (see Q1) [S2][S5].
- Defense Edge readiness: S4 (Feb 2024) planned MuSIC plus Ghost enhancements; S5 (2025) says Defense Edge has no L3/L4/L7 mitigation and no viable L7 roadmap [S4][S5].
- Funding: S2 lists build teams but no LoE/FTE; S5 says DES-S-6 is not yet funded [S2][S5].
- Very-large-attack trend: NETSCOUT +1,286% YoY (H1 2026) vs Cloudflare −69% Q2→Q3 2026; different periods, post-takedown, both can hold (Inference) [W1][W3].
- Cloudflare capacity: 500 vs 590 vs 477/534 Tbps [M1][M7][M17]. Market size: USD 5.80B vs USD 2–6B [M9][M13]. Imperva 3 s scope: L3/L4 only vs any threat [M4][M11]. Akamai L7 +104% window: two vs three years [W5].
- Customer scope: PM "All Delivery & Compute customers" vs FF/ESSL scope and Compute-VBU out of scope (see Q16). PM input prevails per §3, pending confirmation [PM][S1][S2][S5].
- Post-release roadmap: PM says what follows this release is "Not applicable" (WHEN-1.3); S5 describes medium/long-term phases (automated mitigations, traffic quarantine). PM input prevails; confirm whether S5 phases are in this release [PM][S5].

_Resolved this version:_ Q7 answered for the current stage (not productized; off-the-grid feature; productization deferred) [PM]; Q6 partly resolved (Product Manager and Product Architect set) [PM]; WHAT-4 and WHAT-10 gaps closed by PM "not applicable" decisions [PM]; WHEN-1.1 MVP date confirmed as Q4'2027, matching the Snapshot [PM].

## 6. Source inventory
| Tag | Source | Type | One-line summary |
|---|---|---|---|
| S1 | Client Robustness Protection – Overload Manager (references/) | Design doc, 2024–2025 | CRP design, triggers, deny limits (glibc lock), telemetry, dependencies; epic COREPERF-E-33 |
| S2 | DDOS mitigation Outcome Draft (references/) | Outcome proposal, undated | 21x target, scope, success criteria for FF/ESSL; owner and LoE blank |
| S3 | DDoS Posture Management Overview (references/) | Sales/strategy deck, 2026 | **FLAG:** separate Prolexic DDoSPM product; adjacent, market context only |
| S4 | DDoS Protection for Defense Edge – One pager (references/) | Solution one-pager, Feb 2024 | FRH/IL5 slice, MuSIC concept; Defense Edge scope unconfirmed |
| S5 | Hyperscale DDoS Mitigation – Technical Strategy Proposal (references/) | Strategy deck, 2025 | Capacity gap (75M vs 350M RPS), current/future mitigations, phases |
| S6 | EDGEREQ-1 Stakeholder Review (references/) | Risk register, Sep 2026 | **FLAG:** broad edge-reliability review; only risks 12 and 19 relevant |
| M1 | Cloudflare DDoS Threat Report H1 2026 | Vendor telemetry report, 2026-08 | 935 attacks >1 Tbps; >90% under 10 min; capacity claim |
| M2 | AWS Shield pricing | Pricing page, 2026 | Shield Advanced $3,000/mo, 1-yr, plus data transfer |
| M3 | Google Cloud Armor Enterprise overview | Product docs/pricing, 2026 | Paygo/Annual pricing; posture review gates response support |
| M4 | Imperva DDoS Protection Services | Vendor product page, 2026 | 3 s L3/L4 SLA; 13 Tbps claim; free trial |
| M5 | Lumen DDoS Mitigation Service Schedule | Contract/SLA, 2026-03 | 2/5/10-min TTM, availability, credits, validation prerequisite |
| M6 | Akamai Prolexic Solutions | Vendor page (own company), 2026 | 0 s scoped SLA; 20+ Tbps / 1+ Pbps; readiness services |
| M7 | Cloudflare Magic Transit for Service Providers | Vendor page, undated | Capacity claim; pay-as-you-go |
| M8 | Help Net Security on NETSCOUT 1H 2026 (same article as W3) | Press coverage, 2026-10 | +1,286% >1 Tbps/Gpps; devices fail before links saturate |
| M9 | MarketsandMarkets DDoS market trends | Analyst summary, 2026-08 | USD 5.80B (2025) to 10.39B (2030) |
| M10 | Thales: Practical Guide to Buying DDoS Protection | Vendor buyer guide | Buying criteria and validation steps |
| M11 | Imperva blog: SLAs for DDoS mitigation (same as W15) | Vendor blog, 2021 | TTM definition pitfalls; old (Weak) |
| M12 | Forrester Wave: DDoS Mitigation Q1 2021 | Analyst report (snippet) | Latest Wave found; 11 vendors |
| M13 | MarketResearch.com DDoS protection market | Analyst listing (snippet) | USD 2–6B range |
| M14 | Akamai Prolexic SLA (contract copy) and zero-second infographic | Contract doc / infographic (snippet) | Zero-second scope; 100% availability |
| M15 | Radware: 6 Must-Have SLA Metrics | Vendor blog (snippet) | Detect/alert/divert/mitigate/consistency/availability |
| M16 | Radware: Choosing the Right DDoS Solution | Vendor blog (snippet) | Always-on costs more than on-demand |
| M17 | Cloudflare: Superior DDoS mitigation at a better price | Competitive landing page (snippet) | Migration offer; conflicting capacity figures |
| M18 | Lumen DDoS Hyper product page | Vendor page (snippet) | "As little as 15 seconds" marketing claim |
| W1 | Cloudflare DDoS Threat Report 2026 Q3 | Vendor trend report, 2026-10 | >1 Tbps attacks down to 251; 18.2M attacks; 96% under 10 min |
| W2 | Cloudflare 2025 Q4 DDoS threat report | Vendor trend report, 2026-02 | Record 31.4 Tbps attack |
| W3 | Help Net Security on NETSCOUT 1H 2026 (same as M8) | News, 2026-10 | 9.1M attacks; SP collateral impact |
| W4 | Akamai SOTI: Financial services at risk | Akamai press release, 2026-05 | FS L3/4 attack duration +738% |
| W5 | Akamai SOTI: APIs primary attack surface | Akamai press release, 2026-03 | L7 attacks +104% (window disputed) |
| W6 | Radware H1 2026 Global Threat Report | Vendor press release, 2026-09 | Web DDoS up 110.6% |
| W7 | SecurityWeek: Aisuru and Kimwolf disrupted | News, 2026-03 | International botnet takedown |
| W8 | Akamai helps disrupt world's largest IoT botnets | Akamai research blog, 2026-03 | >30 Tbps, 14 Bpps, 300M RPS attacks |
| W9 | The Register: largest cloud DDoS on Azure | News, 2025-11 | 15.72 Tbps / 3.64 Bpps auto-mitigated |
| W10 | Google Cloud: Project Shield blocked massive attack | Vendor blog, 2025-06 | 6.3 Tbps absorbed at LB edge |
| W11 | AWS Shield network security director findings | Vendor announcement, 2026-03 | Posture findings (preview) |
| W12 | SiliconANGLE: MazeBolt RADAR for Akamai | News, 2026-11 | Native validation for Akamai customers |
| W13 | Security Boulevard: Dark Side of DDoS (MazeBolt CEO) | Vendor op-ed, 2026-03 | Misconfiguration drives downtime; unsourced figures |
| W14 | Cisco: 6 Key DDoS Protection SLA Metrics | Vendor white paper, 2024 | SLA metric framework; >2 years old (Weak) |
| W15 | Imperva: SLAs for DDoS mitigation (same as M11) | Vendor blog, 2021 | 3 s TTM, 99.999%; old (Weak) |
| W16 | Radware 2026 Cyber Survey (Osterman) | Sponsored survey, 2026-07 | $7,530/min downtime; 2.8 h resolution |
| W17 | Vercara/DigiCert: DDoS SLAs | Vendor blog (summary), n/d | 0 s / 30 s / 15 min TTM tiers |
| W18 | Lumen 2026 Defender Threatscape Report | Vendor report (summary), 2026-04 | Kimwolf ~30 Tbps; quarterly DDoS series stopped |
| W19 | Unit 42: Kimwolf v7 botnet malware | Threat research (summary), 2026 | Kimwolf variants still active |
| W20 | Cloudflare 2025 Q3 DDoS threat report | Vendor trend report (summary), 2025-12 | Aisuru 29.7 Tbps |

## 7. Change log
- v1 (2026-11-26): Project initialized; Snapshot set by PM (name, stage, status, release, owner). 6 reference files present, none read yet. Migrated to versioned format on 2026-11-27.
- v2 (2026-11-27, /project-research DDoS_Mitigation_Outcome --all): 87 facts added across 22 sections; Snapshot fields filled: none (proposals for one-line problem, persona and known constraints held for PM review in §5 Q8); questions resolved: none by PM (no PM input); 2 research gaps closed cross-mode (Cloudflare Q3 2026 report; Imperva/NETSCOUT/Lumen coverage). Sources added: S1–S6, M1–M18, W1–W20 (S3 and S6 flagged partial relevance; M8=W3 and M11=W15 duplicate articles).
- v3 (2026-11-27, /project-scope DDoS_Mitigation_Outcome (PM answers from scope editor)): 20 facts added across 12 sections (35 PM answers to §4, 2 header answers to Snapshot; 25 placeholders acknowledged as open, not added); Snapshot fields filled: Product Manager, Product Architect (PM-set); questions resolved: Q7 answered for the current stage (productization deferred), Q6 partly (PM and Architect set), WHAT-4/WHAT-10 gaps closed by PM decisions; new open items Q14 (basis of PM figures), Q15 (placeholders), Q16 (customer scope conflict). No new sources. WHY-4 block compacted (3 trend bullets merged).
