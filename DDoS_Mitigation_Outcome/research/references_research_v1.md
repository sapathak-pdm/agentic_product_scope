# References Research: Ghost-Native Hyperscale DDoS Mitigation
_Version: v1 · 2026-11-27 · Previous: none · Added: 6 sources (S1–S6) · Focus: n/a (references mode)_

## 1. Executive summary
- **The platform's L7 attack capacity is well below current attack sizes.** An internal strategy deck puts Akamai's current attack capacity at 75M RPS, while industry L7 peaks rose from 46M RPS (2025 Q1) to 350M RPS (2025 Q4). It rates the platform's (PLX) L7 mitigation capability as "Low" [S5]. — *Strong (first-party)*
- **Current mitigations are rated insufficient.** Ghost still self-suspends or rolls under attack. CRP's H2-concurrency and deprioritize actions have unclear benefit, and the break-glass options (disabling H2/H3, forcefield IP blocks, victim quarantine with a 6-hour DNS TTL) disrupt customers [S5].
- **The draft outcome commits to a 21x improvement.** It targets withstanding attacks 21x larger than today for FF/ESSL. Its scope is IP/CIDR filtering, sensors for offending IPs, SQA attack testing, and control of connection-opening attacks. The sources do not show how the 21x baseline was derived [S2].
- **CRP (Overload Manager) is the main existing building block, with known limits.** It protects Ghost against overload, not specifically against DDoS. Deny actions rely on exceptions that take a glibc global lock and may not scale to DDoS volumes. Rule changes ship through baseline, which is too slow for novel attacks. Deny mode has a false-positive rate that blocks broad enablement [S1][S5].
- **Two sources likely belong to other products or programs.** S3 (DDoS Posture Management) is a customer-facing, multi-vendor posture product. S6 (EDGEREQ-1) is a broad edge-reliability risk register. Only parts of each apply here [S3][S6].

## 2. Problem signals
- Attack growth over 2025 Q1 to Q4: bits/sec +700% (5 to 35 Tbps), packets/sec +1500% (1B to 15B PPS), requests/sec +760% (46M to 350M RPS). The deck calls this "significant changes in the last 6 months" [S5]. — *Strong*
- Platform limits: PLX capacity 22 Tbps. Compute-site ingress 1–6 Tbps. Core compute ingress 100–800M PPS. Nameserver ingress 1 Tbps / 50M PPS. Above 1B PPS, PLX suffers telemetry outages [S5]. — *Strong*
- Attacks against customers "have exposed weaknesses in our platform." Earlier fixes came through KTLO, the CRP Outcome, and the Spiky Traffic Outcome. This outcome targets the remaining L7 gaps [S2]. — *Moderate*
- The draft cites external trend data: Akamai's 2025 Apps & API research reports a 94% rise in monthly L7 DDoS volume (early 2023 to late 2024). Cloudflare reports +118% YoY in L7 attacks. HTTP/2 Rapid Reset reached about 398M rps in 2023 and continues to recur in 2025. HTTP/3/QUIC adoption widens the attack surface [S2]. — *Moderate (secondhand citations)*
- Once one Ghost rolls or suspends, its load shifts to others in the region and can cause congestive collapse [S1]. Broad, correlated resource exhaustion from connections, packets, or retained requests can likewise cascade into congestive collapse [S6 risk 12]. — *Strong*
- Defense Edge (FRH/IL5) runs on fewer than 100 Ghost servers and is "particularly vulnerable to large-scale DDoS" [S4]. A later deck says it "currently has no L3/L4/L7 mitigation" and "no viable roadmap to effective L7 mitigations (even with PLX)" [S5]. — *Strong*
- Query telemetry for attacks is "slow, low resolution" and limits real-time response [S5].

## 3. Customer/user evidence
- Business driver: the company MCG "Achieve world-class reliability by maintaining zero severe outages." The impact tag is Voice of the Customer (ETG-G-28) [S2]. — *Moderate*
- FRH/government customers face elevated risk from sophisticated and state-level actors. A successful attack could pose an "existential threat" to the FRH business [S4]. — *Moderate*
- Customer example: Appsflyer-like customers with heavy load behind one NS (cloud provider) have overloaded Ghost. The suggested fix is to force such arlids onto a low-priority queue [S1, Chris Joerg comment 5/17/24]. — *Moderate*
- Victim quarantine "significantly impacts customer" [S5]. Platform-level IP blocking carries false-positive risk, so per-SNI protections are preferred [S4].
- No direct customer interviews, pilot data, or customer-named incidents appear in S1–S6. Treat this as a gap (§9).

## 4. Market & competitor notes (internal)
- Industry reference points cited internally: Cloudflare Q1 2025 threat report, Google Cloud's 398M rps mitigation, and KrebsOnSecurity's near-record 6.3 Tbps attack [S2]. Cloudflare mitigated 22.2 Tbps (Sept 2025). A 2025 Q3 report cites a 29.7 Tbps record from the Aisuru botnet. A 100M RPS HTTP/2 Rapid Reset attack is also cited [S3 p28]. — *Weak (secondhand headlines)*
- Competitors and peers named in S3 (vendor-agnostic posture context): AWS Shield, Azure DDoS, GCP Armor, Cloudflare, F5, Radware, Imperva, A10, Fortinet, Citrix [S3]. — *Weak (marketing deck)*
- Misconfiguration incidents at peers: Cloudflare's BYOIP prefix withdrawal (Feb 20, 2026) and Microsoft's DDoS-defense error that amplified an attack on Azure [S3 p30]. — *Weak*
- Related internal programs [S5]: Platform DDoS protections for FF/ESSL (Aha DES-S-6), *proposed but not funded*. DNS Attack Resilience (TC-S-4), *proposed, not funded*. Prolexic Scaling, *in progress*. Linode Attack Resilience, *not yet proposed*. Defense Edge Attack Resilience, *N/A*.

## 5. Technical constraints & dependencies
**CRP / Overload Manager (COREPERF-E-33) [S1]**
- Scope: protects Ghost from overload of memory, CPU, file descriptors, connections, requests, queue latency, mthread stacks, flits, and the port-443 accept queue. It is distinct from FRP (upstream protection) and KRP (TLS key signing). It runs a 200ms control loop with resource → trigger → action → rule logic.
- Actions: 503 deny, connection reject at SNI, H1 429 abort, H2/H3 RST_STREAM, H1/H2 tarpit, H2 stream-concurrency reduction, deprioritize, and notify SNId. Targeting uses the top-N arlid/ehnid by CPU, memory, or new requests.
- Status as of May 7, 2025: implemented in *warn mode only*. Deployed to GBRM phase 1 on ESSL/FF with 9 candidate rules for an SRE study (Feb–Jun 2025). Still open at that time: GhostArch review, flit reporting, deprioritize tuning, and the SNId action. A deny/throttle production study would decide whether deny is used.
- **Scaling limit:** abort, deny, and tarpit actions throw exceptions. The glibc unwinder takes a global lock and can trigger stalled-thread detection. Per the doc, this "might not" work for DDoS-scale denial until Ghost moves from gcc 9.4 to gcc 13.1. — *Strong*
- **Operational agility:** GhostArch says DDoS response needs faster reaction than the baseline rollout process allows. A proposed fix is a baseline rule that references an ARL list updated through a faster channel. — *Strong*
- Deny flits need a new Ghostmon API (GHOSTMON-977, from Q4'24), and then DNSP/RA work to consume them. SureRoute and Velvet Rope will not consume them.
- Other dependencies: the H2 concurrency action depends on `network:http2.active-requests.max`, whose CPU-pegging bug is fixed in GREL-3797. Deprioritize depends on `config:mthread-prioritization`, whose trigger ratio needs tuning from 2.0 to 5.0.
- Risks raised at GhostArch: loss of visibility for Security Ghost/CSI teams. CRP may mask problems from Tower/Ump. Tarpitting child/parent Ghost requests can exhaust ports, so `edge-only` is on by default. EdgeWorker subrequest failures can *increase* load (one parent plus up to 5 subrequests retried). ARLid tracking is COGS-heavy when triggered, with no COGS target set. The feature is "not set-and-forget." Deny rules should be used only during incidents.
- GFI will split Ghost into EPG, CPG, and OCG. CRP targets CPG only, and connections should ideally be dropped earlier, in EPG [S1]. A GFI quarantine mode and multi-CPG on-host quarantine are proposed [S5].
- MuSIC (an L3/L4 ingress controller) was proposed for Defense Edge. It would filter and tarpit by IP list, rate-limit connections, and take load feedback from Ghost. It does no TLS termination. Its FedRAMP boundary status is unresolved, with three scenarios [S4].
- Mapper: mitigation automation "likely requires mapper arch/eng support to avoid traffic oscillation." Drop-rate reporting to mapper is needed [S5].
- SNId kernel-verdict handoff is a single choke point. Hung verdicts stall TLS (risk score 30, High; mitigated by a watchdog) [S6 risk 19].

## 6. Metrics & data points
| Metric | Value | Source | Strength |
|---|---|---|---|
| Industry peak L7 RPS, 2025 Q1 → Q4 | 46M → 350M RPS (+760%) | [S5] | Strong |
| Industry peak bandwidth, 2025 Q1 → Q4 | 5 → 35 Tbps (+700%) | [S5] | Strong |
| Industry peak PPS, 2025 Q1 → Q4 | 1B → 15B PPS (+1500%) | [S5] | Strong |
| Current Akamai attack capacity (L7) | 75M RPS | [S5] | Strong |
| PLX platform capacity | 22 Tbps; >1B PPS causes telemetry outages | [S5] | Strong |
| Compute site / core compute ingress | 1–6 Tbps / 100–800M PPS | [S5] | Strong |
| Outcome target | withstand attacks 21x larger than today | [S2] | Moderate |
| Discard-cost target | discard path ≥10x less resource-intensive than serving | [S2] | Moderate |
| Defense Edge requirement | 2–5 Tbps L3/L4; 100M RPS L7; <100 Ghost servers | [S4] | Moderate |
| L7 DDoS growth (Akamai research) | +94% monthly volume, early 2023 → late 2024 | [S2] | Moderate |
| L7 DDoS growth (Cloudflare) | +118% YoY | [S2] | Weak |
| CRP control loop | 200ms refresh, 10% jitter | [S1] | Strong |
| CRP warn-mode study | 9 candidate rules, Feb–Jun 2025, ESSL/FF | [S1] | Strong |
| SNId spread thresholds | starts at 50% CPU; heavy spreading at 95% | [S1] | Moderate |
| Victim quarantine | 6-hour DNS TTL | [S5] | Strong |
| EDGEREQ-1 resource-exhaustion risk | score 26.75 (Medium), control strength M2 (minimal) | [S6] | Moderate |

## 7. Decisions & non-goals
- Decided in S1: CRP's goal moved from DDoS defense (v1–v2) to general overload protection (v3, Jan 2024) [S1 A.1]. Keepalive-TTL reduction, timeout reduction, and loop detection were removed for resource reasons (Mar 21, 2025) [S1].
- Decided in S1: `edge-only` is on by default. Rules roll out in warn mode before deny. ESSL goes first because it has more CPU-intensive traffic [S1].
- Success criteria in S2: flagrant connection-opening, including HTTP/2 Rapid Reset, no longer rolls Ghost. Protections apply at platform level without changing customer configurations. A discard path costs at least 10x less than serving [S2].
- Hyperscale scope exclusions: DNS-host, delivery-host, and Compute-VBU controls are "not within hyperscale DDoS scope." Delivery-VBU on-host network controls and CRP protocol improvements are in scope [S5].
- Phase 1 (near term) relies on *manual triggers*. Automated mitigations are medium/long-term and "under consideration" [S5].
- Out of scope for the EDGEREQ-1 scenario: failures where traffic cannot reach the mapped edge at all [S6].

## 8. Conflicts
- **CRP status.** S2 calls the "Client Robustness Protection Outcome (complete)." S1 (as of May 2025) shows warn-mode only, with deny still to be studied. S5 lists "CRP Deny (Deployed, testing)," where the false-positive rate makes broad enablement difficult. *Inference:* the outcome may be closed while deny capability remains unproven. PM to confirm.
- **Size of the gap.** S2 targets 21x current capacity. S5 implies about 4.7x to match the 2025 Q4 peak (350M vs 75M RPS). *Inference:* 21x of 75M RPS would be about 1.6B RPS. The baseline and metric (RPS, connections, or rolls) for "21x" are undefined.
- **Defense Edge readiness.** S4 (Feb 2024) planned MuSIC plus Ghost enhancements. S5 (2025) says Defense Edge has no L3/L4/L7 mitigation and no viable L7 roadmap.
- **Funding.** S2 lists build teams (Mapper, Ghost Eng, Ghost Arch) but leaves LoE and FTE blank. S5 lists the FF/ESSL initiative (DES-S-6) as "proposed but not yet funded."

## 9. Open questions & gaps
1. What is the baseline and unit for "21x larger" (RPS, connections/sec, or Ghost-roll threshold)? Without it, success cannot be measured [S2][S5].
2. Is CRP deny mode production-ready? What are the current false-positive rates and SRE warn-mode results? (The linked assessment reports were not provided.) [S1][S5]
3. Has the glibc global-lock issue been resolved (gcc 13.1 upgrade)? It gates any deny-based DDoS mitigation in Ghost [S1].
4. What is the fast-update channel for attack IP/ARL lists outside baseline? Which team owns the "platform IP reputation" feed (STG/CSI)? [S1][S5]
5. Is Defense Edge in scope for this outcome or a separate program? If in scope, how is MuSIC's FedRAMP boundary question resolved? [S4][S5]
6. What are the funding status, LoE, and FTE per quarter? Who are the PM, Architect, EM, and PgM? [S2][S5]
7. Which target personas and ICPs apply? The sources describe an internal platform capability; no customer segment is defined for a Ghost-native offering.
8. Gaps: no pricing or packaging data, no SLA definitions, no customer pilot data, no competitor capacity benchmarks (needs market research), and no incident list with dates or impact for FF/ESSL attacks.

## 10. Source index
| Tag | Title | Type | Location (path/URL) | Date | Notes |
|---|---|---|---|---|---|
| S1 | Client Robustness Protection – Overload Manager | Design doc (43 pp) | references/Client Robustness Protection - Overload Manager.pdf | Feb 7, 2024; updated Mar 21, 2025 (GhostArch note 5/1/26) | Core technical baseline; epic COREPERF-E-33 |
| S2 | DDOS mitigation Outcome Draft ("Platform DDOS protections for FF/ESSL") | Outcome proposal (2 pp) | references/DDOS mitigation Outcome Draft.pdf | Undated (cites 2025 sources) | Primary scope/success-criteria source; owner, LoE blank |
| S3 | DDoS Posture Management (DDoSPM) Overview | Sales/strategy deck (52 slides) | references/DDoS Posture Management Overview.pptx.pdf | 2026 | **FLAG:** separate customer-facing product (Prolexic DDoSPM); adjacent only |
| S4 | DDoS Protection for Defense Edge – One pager | Solution one-pager (5 pp) | references/DDoS Protection for Defense Edge.pdf | Feb 2024 | FRH/IL5 slice; MuSIC concept; may be a separate program |
| S5 | Hyperscale DDoS Mitigation – Technical Strategy Proposal | Strategy deck (14 slides) | references/Hyperscale DDoS Mitigation.pdf | 2025 | Capacity data, current/future mitigations, phased priorities |
| S6 | EDGEREQ-1 Stakeholder Review: "Edge broadly unable to process mapped requests" | Risk register (49 pp) | references/edgereq-1-stakeholder-review-final.docx.pdf | Sep 1, 2026 | **FLAG:** broad edge-reliability review; mostly non-DDoS; risks 12, 19 relevant |

## 11. Findings by scope section
### WHY-1 Customer Problem
- Under L7 floods, Ghost self-suspends or rolls; existing mitigations (CRP H2/deprioritize, anonymous-proxy H2 disable, SpreadLimiter, quarantine) are insufficient or disruptive — *Strong* [S5]
- Attacks against customers have exposed platform weaknesses; the outcome targets remaining L7 gaps on FF/ESSL — *Moderate* [S2]
- A rolling Ghost shifts load to others in its region, risking congestive collapse — *Strong* [S1][S6]
- Industry L7 peaks (350M RPS) far exceed current Akamai attack capacity (75M RPS) — *Strong* [S5]

### WHY-2 External Solution Concept
- Proposed scope: dynamic IP/CIDR filtering and throttling, sensors to identify offending IPs/CIDRs, SQA attack testing, and control of connection-opening attacks — *Moderate* [S2]
- Near-term FF/ESSL work: SNId-based mitigations, an "attack mode" that disables costly features, and a platform IP reputation feed; manual triggers in phase 1 — *Strong* [S5]
- Layered model: coarse network-level signatures, then region/DC transport controls, then fine-grained protocol/service filtering — *Moderate* [S5]

### WHY-3 Value Proposition
- Withstand attacks 21x larger without changing customer configurations; discard traffic at ≥10x lower cost than serving — *Moderate* [S2]

### WHY-4 Strategic Rationale
- Supports the MCG "zero severe outages"; impact tag Voice of the Customer (ETG-G-28) — *Moderate* [S2]
- The related FF/ESSL initiative (DES-S-6) is proposed but not funded; Prolexic scaling is in progress — *Strong* [S5]
- Defense Edge has no viable L7 mitigation roadmap, a risk to the FRH business — *Moderate* [S4][S5]

### WHY-5 Market & Competitive Analysis
- Internal citations of industry records: 398M rps (Google, 2023), 22.2 Tbps (Cloudflare, 2025), 29.7 Tbps (Aisuru); L7 attacks +118% YoY (Cloudflare) — *Weak* [S2][S3]

### WHO-1 Use Cases
- Mitigate HTTP/2 Rapid Reset and connection-opening floods without Ghost rolls — *Moderate* [S2]
- Shed or deny top-N attacking arlids under CPU, memory, or queue-latency pressure — *Strong* [S1]
- Protect a small isolated slice (Defense Edge, <100 servers) against 100M RPS L7 attacks — *Moderate* [S4]

### WHO-3 Ideal Customer Profiles
- FF/ESSL delivery customers; ESSL is more exposed to CPU-based attacks — *Moderate* [S1][S2]
- FRH/IL5 government customers (Defense Edge), if in scope — *Moderate* [S4]

### WHO-4 Target User Persona
- Internal operators: SRE, SOCC/NOCC (manual triggers, blocklists), and Ghost Eng/Arch — *Moderate* [S1][S4][S5]

### WHAT-5 Internal Visibility
- CRP query tables (ghost_crp_overload_detail/summary every 2m), a Grafana dashboard, r-line "crp" log codes, and a cache-manager page — *Strong* [S1]
- Gaps: denied DDoS traffic is not visible to Security Ghost/CSI, CRP actions are hidden from Tower/Ump, and attack telemetry is slow and low-resolution — *Strong* [S1][S5]
- Planned: real-time service-level attack telemetry (Data Streaming / Data Warehouse) — *Moderate* [S5]

### WHAT-7 Interoperability
- Must interoperate with Mapper/DNSP/RA (reject flits via the Ghostmon API), SNId (fast feedback), SpreadLimiter, GFI (EPG/CPG), EdgeWorkers subrequests, and Prolexic — *Strong* [S1][S5]

### WHAT-8 Product Requirements
- No Ghost roll from flagrant connection opening (Rapid Reset mitigated) — *Moderate* [S2]
- Platform-level mitigation without customer configuration changes — *Moderate* [S2]
- Discard path ≥10x cheaper than serving — *Moderate* [S2]
- Fast-update channel for attack IP/ARL lists outside baseline rollout — *Strong* [S1]
- Defense Edge: 2–5 Tbps L3/L4, 100M RPS L7, and per-customer blast-radius isolation — *Moderate* [S4]

### WHAT-9 Compliance Requirements
- Defense Edge Ghosts sit inside the FRH/IL5 boundary; MuSIC's boundary status is unresolved (three scenarios) — *Moderate* [S4]

### HOW-1 Technical Feasibility
- The glibc global lock on exceptions may prevent DDoS-scale deny until the gcc 13.1 upgrade — *Strong* [S1]
- CRP deny is deployed in testing; false positives block broad enablement — *Strong* [S5]
- Moving-average triggers oscillate; mitigated by decay factors, minimum-usage filters, and tarpit — *Strong* [S1]
- ARLid tracking is COGS-heavy when triggered, with no COGS target defined — *Moderate* [S1]
- Mitigation automation needs mapper support to avoid traffic oscillation — *Moderate* [S5]

### HOW-2 Operational & Business KPIs (Success Metrics)
- Attack size withstood (21x target), Ghost rolls under connection floods (target: zero), and discard-to-serve cost ratio (≥10x) — *Moderate* [S2]
- Detection measured "in seconds, not minutes" (long-term goal) — *Moderate* [S5]

### WHEN-1 Timing Dependencies
- GHOSTMON-977 (reject flits), then DNSP/RA consumption; gcc 13.1/glibc upgrade; GREL-3797; mthread-prioritization tuning — *Strong* [S1]
- DES-S-6 funding decision; Prolexic scaling (in progress); Smartwall IXN pilot (warn mode) — *Strong* [S5]

### WHEN-2 Versioning
- Phase 1 (near term): manual-trigger service mitigations, telemetry pipeline, Smartwall pilot. Medium/long term: automated mitigations, traffic quarantine (SNId in-region isolation, GFI multi-CPG), CRP/Fast-Feedback false-positive fixes — *Moderate* [S5]

### WHEN-3 Questions
- Baseline for 21x; CRP deny readiness; Defense Edge inclusion; funding and LoE; IP reputation feed ownership — [S2][S4][S5] (see §9)

### WHEN-4 Not Doing
- DNS-host, delivery-host network controls, and Compute-VBU in-DC controls are outside hyperscale DDoS scope — *Moderate* [S5]
- Keepalive-TTL reduction, timeout reduction, and loop detection were removed from CRP — *Strong* [S1]

### Snapshot proposals
- One-line problem: FF/ESSL Ghosts roll or self-suspend under modern L7 floods because L7 attack capacity (75M RPS) trails industry peaks (350M RPS) and current mitigations are insufficient or disruptive [S5][S2] (proposal)
- Target customer / persona: FF/ESSL delivery customers (platform-level protection), operated by SRE/SOCC and Ghost Eng; FRH/Defense Edge pending a scope decision [S2][S4][S5] (proposal)
- Known constraints: glibc exception lock limits deny scale; baseline rollout too slow for novel attacks; initiative not yet funded [S1][S5] (proposal)
