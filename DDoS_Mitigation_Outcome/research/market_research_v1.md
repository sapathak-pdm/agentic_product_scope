# Market Research: Ghost-Native Hyperscale DDoS Mitigation
_Version: v1 · 2026-11-27 · Previous: none · Added: 18 sources (11 fetched, 7 search-snippet only) · Focus: "Hyperscale DDoS mitigation at the edge; outcome-based DDoS protection (mitigation SLAs, time-to-mitigate, posture management); competitors Cloudflare, AWS Shield Advanced, Google Cloud Armor, Imperva, Radware, NETSCOUT/Arbor, Lumen"_

## 1. Executive summary
- **Attack scale now routinely exceeds 1 Tbps, and attacks are short.** Cloudflare counted 935 network-layer attacks above 1 Tbps in H1 2026, with 805 of them in Q2 [M1]. NETSCOUT reports a 1,286% year-over-year rise in attacks above 1 Tbps or 1 Gpps [M8]. Over 90% of attacks end in under 10 minutes, and record attacks last about 35 seconds [M1]. Mitigation that needs a human or a reroute arrives after the attack ends. *Strong* (two independent telemetry sources)
- **Services can fail before links fill up.** High packet-rate and connection floods exhaust firewalls, load balancers and router line cards before bandwidth runs out. NETSCOUT calls for "finer-grained, selective mitigation and increased scrubbing capacity at network edges" [M8]. *Moderate*
- **"Outcome" commitments differ widely and are hard to compare.** Lumen publishes contractual time-to-mitigate (TTM) SLAs with credits: 2 min always-on, 5 min on-demand with auto-mitigation, 10 min on-demand without it [M5]. Imperva advertises 3 seconds for L3/L4 [M4]. Akamai Prolexic advertises a scoped "zero-second" SLA [M6][M14]. I found no published TTM SLA from Cloudflare, AWS or Google. Hyperscalers sell **bill protection plus response-team access** instead [M2][M3]. *Moderate*
- **Hyperscaler pricing anchors at $3,000/month with a 1-year commitment.** AWS Shield Advanced costs $3,000/month plus data-transfer fees [M2]. Google Cloud Armor Enterprise Annual costs $3,000/month per billing account plus $30/month per resource after the first 100 [M3]. Specialist vendors (Imperva, Radware, NETSCOUT, Lumen, Akamai) don't publish prices. *Strong* for the hyperscaler figures (first-party pricing pages)
- **Posture management is becoming a gate for premium outcomes.** Google requires a completed annual DDoS posture review before it gives reactive response support (for subscriptions after Sep 3, 2024) [M3]. Akamai packages runbooks, validation exercises and readiness drills [M6]. *Moderate*

## 2. Competitor landscape
| Competitor | Offering | Approach | Pricing model | Source |
|---|---|---|---|---|
| Cloudflare | DDoS protection (L3–L7), Magic Transit (network) | Anycast edge, autonomous detection with no human in the loop. Claims 330+ cities and 500 Tbps [M1]. The service-provider page claims 590 Tbps [M7]. Always-on or on-demand [M7] | Pay-as-you-go for Magic Transit [M7]. Prices not public. Migration offer: "pay nothing until your current contract expires" (footnote not visible) [M17] | [M1][M7][M17] |
| AWS Shield Advanced | Managed DDoS protection for EC2, ELB, CloudFront, Global Accelerator, Route 53 | 24/7 Shield Response Team, L7 managed rule group, DDoS cost protection [M2] | $3,000/mo, 1-year auto-renewing commitment, per payer account. Data transfer out billed per GB. Up to 50B WAF requests/month included [M2] | [M2] |
| Google Cloud Armor Enterprise | Paygo and Annual tiers | Adaptive Protection, Google Threat Intelligence, network edge policies. Annual adds bill protection, DDoS response support and posture review [M3] | Paygo: $200/mo per project + $200/mo per resource after 2. Annual: $3,000/mo per billing account + $30/mo per resource after 100 [M3] | [M3] |
| Imperva (Thales) | Website, Network, Individual IP and DNS DDoS protection | 13 Tbps scrubbing. Website protection is an always-on DNS-proxy. Networks protection runs over GRE or cross-connects, always-on or on-demand [M4] | Not public (free trial, demo) [M4] | [M4][M11] |
| Radware | Cloud DDoS Protection Service, ERT | SLA framed on 6 metrics: detect, alert, divert, mitigate, consistency, availability [M15]. Positions always-on vs on-demand by attack frequency [M16] | Not public. Radware says always-on is "noticeably more expensive" than on-demand [M16] | [M15][M16] |
| NETSCOUT / Arbor | Arbor Cloud and on-prem (ATLAS telemetry) | Hybrid, provider-edge filtering. Mitigated a 3.5 Tbps flood with no customer-visible impact (vendor claim, search snippet) | Not public | [M8] |
| Lumen | DDoS Mitigation Service, DDoS Hyper, DDoS Essentials | Carrier-based scrubbing. Always-on or on-demand with or without auto-mitigation. Flow-based monitoring [M5]. Marketing claims detection and mitigation "in as little as 15 seconds" [M18] | Monthly recurring charge (MRC). SLA credits are paid in days of MRC [M5]. Prices not public | [M5][M18] |
| Akamai Prolexic (incumbent baseline, likely own-company product, flagged per source purity) | Cloud, on-prem (Corero), hybrid, Routed GRE, IP Protect | 20+ Tbps dedicated capacity, 32 scrubbing centers, 225+ SOCC responders. Claims 98% of attacks stopped instantly by proactive controls [M6] | Not public | [M6][M14] |

## 3. Market size & adoption signals
- **Market size (one publisher, analyst estimate):** USD 5.80B in 2025, growing to USD 10.39B by 2030 (12.3% CAGR), driven by cloud-based and hybrid solutions [M9]. *Weak to Moderate* (single paid-report publisher)
- **Estimates vary widely:** a second publisher puts 2025 at USD 2.0–6.0B with a 6–15% CAGR [M13]. *Weak*. Treat any single figure with caution.
- **Attack volume as a demand signal:** 23.2M network-layer attacks mitigated by Cloudflare in H1 2026 [M1]. 9.1M attacks observed by NETSCOUT ATLAS in H1 2026, up about 25% YoY [M8]. *Strong*
- **Provider-based mitigation share:** provider mitigation covered 23.12% of attacks, up from 22.35% a year earlier [M8]. *Moderate*. Inference: most attacks still hit networks with no provider scrubbing, so the market has room to grow.
- **Gaps:** no independent data on vendor market share, customer counts, or adoption of always-on vs on-demand. Not invented. See §9.

## 4. Pricing & packaging benchmarks
| Vendor | Base fee | Commitment | Usage / add-ons | Outcome-linked elements |
|---|---|---|---|---|
| AWS Shield Advanced | $3,000/mo [M2] | 1 year, auto-renew [M2] | Data transfer out per GB (examples: $0.025/GB CloudFront, $0.050/GB ALB). WAF requests above 50B cost $0.15/M [M2] | DDoS cost protection, 24/7 SRT. Benefits depend on finishing the 1-year term [M2] |
| Google Cloud Armor Enterprise Annual | $3,000/mo per billing account [M3] | 12 months [M3] | $30/mo per resource after 100 [M3] | Bill protection, response support (gated by posture review and Premium Support), posture review [M3] |
| Google Cloud Armor Enterprise Paygo | $200/mo per project [M3] | None [M3] | $200/mo per resource after 2 [M3] | No bill protection, no response support [M3] |
| Lumen | MRC (not public) | Contract | n/a | TTM credits: 1 day of MRC (10–60 min late), 2 days (1–6 h), 7 days (>6 h). Termination right after 3+ TTM misses in a month. Availability credits: 3 or 5 days of MRC [M5] |
| Cloudflare, Imperva, Radware, NETSCOUT, Akamai | Not public | — | — | Cloudflare: pay-as-you-go [M7]. Imperva: 3-second L3/L4 SLA [M4]. Akamai: 0-second scoped SLA, 100% availability SLA [M6] |

- **Packaging pattern:** hyperscalers bundle financial protection (bill or cost protection) and expert access into an annual tier. Carriers and specialists sell TTM and availability SLAs backed by service credits [M2][M3][M5]. *Moderate*
- Inference: no vendor in this sample prices on outcomes, for example per attack mitigated or a fee at risk tied to measured availability. Credits are capped at a few days of MRC [M5].

## 5. Buying criteria & analyst view
- **Criteria named across buyer guides:** coverage scope (web, API, DNS, network, individual IPs), mitigation speed and attack coverage, always-on vs on-demand, automation, analytics and support model, and **pre-deployment validation** of routing, dashboards, escalation and rollback [M10]. *Moderate* (vendor-authored guide)
- **TTM definitions matter.** Buyers should check when the clock starts and stops, which attack types are covered, whether unknown vectors are included, and whether a managed-services add-on is needed to qualify [M11]. Akamai's own material makes the same point [M14]. *Weak* (vendor blogs; [M11] dates from 2021)
- **SLA dimensions:** time to detect, alert, divert and mitigate, consistency of mitigation, and availability [M15]. Radware argues that a TTM promise without a consistency commitment can be met by passing almost anything off as mitigation [M15]. *Weak*
- **Always-on vs on-demand trade-off:** on-demand leaves a detection and diversion gap that can last minutes. Always-on costs more [M16]. Lumen's SLA tiers make this gap measurable: 2 / 5 / 10 min [M5]. *Moderate*
- **Analyst coverage:** the latest Forrester Wave for DDoS Mitigation found is Q1 2021. It evaluated 11 providers, including Akamai, AWS, Cloudflare, Google, Imperva, Lumen, Microsoft and Neustar [M12]. I found no 2025 or 2026 DDoS Wave or Gartner Market Guide summary. *Weak* (more than 2 years old)

## 6. Positioning white space (Inference)
- **Inference:** hyperscalers sell no published TTM SLA [M2][M3]. Carriers publish minute-level TTM [M5]. Imperva and Akamai publish second-level claims, but only for scoped attack types [M4][M6]. An **outcome SLA measured end to end** (time to mitigate for any vector, plus mitigation consistency and service availability) would stand apart, provided it covers unknown vectors and high packet-rate floods.
- **Inference:** attacks are short and mostly over before a human sees them [M1], and devices can fail before links saturate [M8]. That favors an **edge-native, always-on, autonomous** design over reroute or scrubbing-center diversion.
- **Inference:** posture management is being used as a gate (Google) or offered as a service (Akamai) [M3][M6]. Continuous, automated posture scoring could turn this from an entry requirement into an ongoing outcome metric. I found no competitor offering it as a product in these sources.
- **Inference:** a $3,000/month hyperscaler anchor with bill protection [M2][M3] sets buyer expectations for the entry price and for financial-risk transfer. An outcome offer would need to beat this on multi-cloud coverage and measurable TTM.

## 7. Market risks
- **Price pressure and migration incentives:** Cloudflare's "pay nothing until your contract expires" offer explicitly targets Akamai Prolexic, Radware, Neustar and Imperva customers [M17]. *Weak* (snippet, footnote unseen)
- **Capacity arms race with conflicting claims:** Cloudflare cites 477, 500, 534 and 590 Tbps across pages [M1][M7][M17]. Akamai cites 20+ Tbps dedicated and 1+ Pbps network [M6]. Headline capacity comparisons are easy for competitors to contest.
- **SLA credibility:** zero-second and 3-second claims are scoped by attack type or deployment mode [M4][M11][M14]. Buyers who notice the scoping may discount all speed claims.
- **Bundling by hyperscalers:** DDoS protection is bundled with WAF and cloud billing, which can crowd out standalone purchases for single-cloud workloads [M2][M3].

## 8. Conflicts
- **Cloudflare capacity:** 500 Tbps [M1] vs 590 Tbps [M7] vs 477/534 Tbps (comparison page snippet) [M17]. Likely different dates or definitions. Unresolved.
- **Lumen speed:** marketing says detection and mitigation "in as little as 15 seconds" [M18]. The contractual TTM SLA is 2 min always-on and up to 10 min on-demand [M5]. The marketing describes typical speed; the SLA is the guarantee.
- **Imperva SLA scope:** the product page limits the 3-second guarantee to L3/L4 [M4]. Older Imperva material implies it applies to any threat [M11].
- **Market size:** USD 5.80B (2025) [M9] vs a USD 2.0–6.0B range [M13].

## 9. Open questions & gaps
1. **Cloudflare, AWS and Google TTM commitments:** none found. Matters for any "outcome SLA" comparison. Needs contract or service-terms review.
2. **Specialist pricing (Imperva, Radware, NETSCOUT, Lumen, Akamai):** not public. Matters for WHAT-12. Sources would be win/loss data, partner price lists, or the PM.
3. **Current analyst view:** no DDoS Wave or Market Guide newer than 2021 found [M12]. Matters for buying-criteria weighting. Check Forrester and Gartner subscriptions.
4. **Market share and adoption of always-on vs on-demand:** no independent data. Not estimated.
5. **Akamai Prolexic SLA details** (TTM table, clock-start definitions, credits): seen only in search snippets of a July 2025 state contract copy [M14]. Confirm the current terms internally.
6. **Radware Cloud DDoS numeric TTM and NETSCOUT Arbor Cloud SLA:** not found (fetch blocked [M15]).
7. **Q3 2026 Cloudflare report** ("More swarms, fewer giants") could not be fetched. It may change the trend narrative on hyper-volumetric attacks.

## 10. Source index
| Tag | Title | Type | Location (path/URL) | Date | Notes |
|---|---|---|---|---|---|
| M1 | Cloudflare DDoS Threat Report H1 2026 | Vendor telemetry report | https://blog.cloudflare.com/ddos-threat-report-2026-h1/ | 2026-08-11 | Fetched. First-party data; capacity figure is a vendor claim |
| M2 | AWS Shield pricing | Pricing page | https://aws.amazon.com/shield/pricing | Undated (© 2026) | Fetched. Primary pricing |
| M3 | Google Cloud Armor Enterprise overview | Product docs / pricing | https://docs.cloud.google.com/armor/docs/armor-enterprise-overview | Undated (accessed 2026-11-27) | Fetched. Primary pricing and eligibility |
| M4 | Imperva DDoS Protection Services | Vendor product page | https://www.imperva.com/products/ddos-protection-services/ | Undated (© 2026) | Fetched. Vendor claims |
| M5 | Lumen DDoS Mitigation Service Schedule | Contract / SLA schedule | https://www.lumen.com/en-us/about/legal/ddos-mitigation-schedule.html | 2026-03-18 | Fetched. Contractual terms; TTM table partly garbled |
| M6 | Akamai Prolexic Solutions | Vendor product page | https://www.akamai.com/products/prolexic-solutions | Undated (© 2026) | Fetched. Likely own-company product (incumbent baseline) |
| M7 | Cloudflare Magic Transit for Service Providers | Vendor product page | https://www.cloudflare.com/magic-transit/service-providers/ | Undated | Fetched. Currency unclear |
| M8 | Help Net Security: DDoS attacks can knock services offline before links reach capacity (NETSCOUT 1H 2026) | Press coverage of vendor report | https://www.helpnetsecurity.com/2026/10/16/netscout-ddos-attack-growth-report/ | 2026-10-16 | Fetched |
| M9 | MarketsandMarkets: DDoS Protection & Mitigation Market emerging trends | Analyst summary | https://www.marketsandmarkets.com/ResearchInsight/emerging-trends-in-ddos-protection-mitigation-market.amp | 2026-08 | Fetched. Single-publisher estimate |
| M10 | Thales: Practical Guide to Buying DDoS Protection | Vendor buyer guide (summary page) | https://cpl.thalesgroup.com/resources/application-security/practical-guide-buying-ddos-protection-white-paper | Undated | Fetched. The PDF itself was unreadable |
| M11 | Imperva blog: With SLAs for DDoS Mitigation, the devil is in the details | Vendor blog | https://imperva.com/blog/?p=15291 | 2021-11-10 | Fetched. More than 2 years old: Weak |
| M12 | Forrester Wave: DDoS Mitigation Solutions, Q1 2021 | Analyst report (public summary) | https://www.forrester.com/report/The-Forrester-Wave-DDoS-Mitigation-Solutions-Q1-2021/RES159092 | 2021 Q1 | Search snippet only. Old |
| M13 | MarketResearch.com: DDoS Protection Mitigation Security Global | Analyst listing | https://www.marketresearch.com/Prof-Research-v4036/DDoS-Protection-Mitigation-Security-Global-42908918 | Undated | Search snippet only |
| M14 | Akamai Prolexic SLA (state contract copy, Carahsoft) and Akamai "Can DDoS attacks be stopped in zero seconds" infographic | Contract doc / vendor infographic | https://www.carahsoft.com/buy/slg-contracts/txdir/5687-sla/docFileDownload/449140/e201bade-2910-43ea-bb5c-ebbe2e0d1973 ; https://www.akamai.com/site/en/documents/infographic/2021/can-ddos-attacks-be-stopped-in-zero-seconds.pdf | 2025-07 (PDF metadata) / 2021 | Search snippet only. PDF unreadable via fetch |
| M15 | Radware: 6 Must-Have Metrics in Your SLA | Vendor blog | https://www.radware.com/blog/security/6-must-have-sla-metrics/ | Undated | Search snippet only (fetch blocked) |
| M16 | Radware: Choosing the Right DDoS Solution, Parts II–III (on-demand / always-on) | Vendor blog | https://www.radware.com/blog/security/choosing-ddos-solution-always-on-cloud-service/ | Undated | Search snippet only |
| M17 | Cloudflare: Superior DDoS mitigation at a better price | Vendor competitive landing page | https://www.cloudflare.com/lp/better/ | Undated | Search snippet only (fetch 403) |
| M18 | Lumen DDoS Hyper product page | Vendor product page | https://lumen.com/en-us/services/ddos-hyper | Undated | Search snippet only |

## 11. Findings by scope section
### WHY-4 Strategic Rationale
- Attacks above 1 Tbps are now routine: 935 in H1 2026 at Cloudflare, with Q2 more than six times Q1 [M1]. NETSCOUT reports +1,286% YoY for attacks above 1 Tbps or 1 Gpps [M8] — *Strong* [M1][M8]
- Over 90% of network-layer attacks end in under 10 minutes, and record attacks last about 35 s. Manual response arrives after the attack ends [M1] — *Moderate* [M1]
- Attacks exhaust stateful devices and router line cards before links saturate. NETSCOUT calls for more scrubbing capacity at network edges and selective mitigation [M8] — *Moderate* [M8]
- Market estimated at USD 5.80B (2025), growing to USD 10.39B (2030) at 12.3% CAGR; other estimates range from USD 2–6B [M9][M13] — *Weak* [M9][M13]

### WHY-5 Market & Competitive Analysis
- Hyperscalers (AWS, Google) compete on bundled financial protection and response-team access, with no published TTM SLA found [M2][M3] — *Moderate* [M2][M3]
- Carriers and specialists compete on contractual TTM and availability: Lumen 2/5/10 min with credits [M5], Imperva 3 s L3/L4 [M4], Akamai Prolexic 0 s scoped [M6][M14] — *Moderate* (vendor claims, except Lumen contract)
- Cloudflare leads on claimed edge capacity (500–590 Tbps, 330+ cities) and autonomous mitigation. It runs a contract-buyout-style migration offer aimed at Prolexic, Radware, Neustar and Imperva customers [M1][M7][M17] — *Weak* (vendor claims, conflicting figures)
- Capacity claims: Imperva 13 Tbps [M4]; Akamai Prolexic 20+ Tbps dedicated / 1+ Pbps network [M6] — *Weak* (vendor claims)
- Latest Forrester DDoS Wave found is Q1 2021, with 11 vendors evaluated [M12] — *Weak*

### WHAT-2 Buying Criteria
- Coverage scope (web, API, DNS, network, IP), mitigation speed, always-on vs on-demand, automation, analytics, support, and pre-deployment validation [M10] — *Moderate* [M10]
- Precise TTM definitions (clock start and stop, attack types covered, unknown vectors, prerequisites) [M11][M14]; SLA metrics for detect, alert, divert, mitigate, consistency and availability [M15] — *Weak* [M11][M14][M15]
- Bill and cost protection during attacks is a hyperscaler buying lever [M2][M3] — *Strong* [M2][M3]

### WHAT-3 Buyer's Journey
- Hyperscaler premium tiers require a 1-year commitment, and benefits depend on completing it [M2][M3] — *Strong* [M2][M3]
- Google gates reactive DDoS response on a completed annual posture review plus Premium Support [M3] — *Strong* [M3]
- Trials and validation are standard steps: Imperva offers a free trial [M4]; buyer guides recommend testing routing, dashboards and escalation before relying on a service [M10]. Lumen SLAs start only after Service Validation; DDoS Hyper starts 5 days after the clean return path is provisioned [M5] — *Moderate*
- Competitive displacement offers aim at the contract-renewal moment [M17] — *Weak*

### WHAT-11 SLA
- Lumen: TTM 2 min (always-on), 5 min (on-demand with auto-mitigation), 10 min (on-demand without); availability outage threshold of 60 s; credits in days of MRC; chronic-miss termination rights [M5] — *Strong* (contract)
- Imperva: guaranteed 3 s for L3/L4, typically about 1 s for the largest attacks; no numeric L7 SLA [M4] — *Weak* (vendor)
- Akamai Prolexic: "zero-second" SLA for preconfigured controls and UDP/ICMP floods; 100% availability SLA [M6][M14] — *Weak* (vendor / snippet)

### WHAT-12 Pricing
- AWS Shield Advanced: $3,000/mo, 1-year, plus data transfer out per GB; 50B WAF requests/mo included [M2] — *Strong* [M2]
- Google Cloud Armor Enterprise: Paygo $200/mo per project (+$200 per resource after 2); Annual $3,000/mo per billing account (+$30 per resource after 100) [M3] — *Strong* [M3]
- Cloudflare Magic Transit is pay-as-you-go, with no public rate [M7]. Imperva, Radware, NETSCOUT, Lumen and Akamai pricing is not public (gap) — *Moderate*
- Radware: always-on costs noticeably more than on-demand [M16] — *Weak*

### HOW-2 Operational & Business KPIs (Success Metrics)
- Candidate outcome metrics used in the market: TTM, time to detect, alert and divert, mitigation consistency, service availability, and time to notify (Lumen: 15 min) [M5][M15] — *Moderate*

### Snapshot proposals
- One-line problem: Hyper-volumetric, short-duration DDoS attacks (routinely above 1 Tbps, mostly under 10 minutes) overwhelm networks and stateful devices faster than reroute or manual mitigation can respond, and today's SLAs don't guarantee outcomes across all vectors [M1][M5][M8] (proposal)
- Target customer / persona: enterprises and service providers running internet-facing networks and applications that need always-on edge mitigation with measurable TTM (CISO / network security lead) [M5][M8][M10] (proposal, Inference)
