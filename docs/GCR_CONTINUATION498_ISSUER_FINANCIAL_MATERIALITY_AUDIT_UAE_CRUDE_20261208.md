# GCR Continuation 498 — Issuer Financial Materiality Audit (UAE Crude)
Date: 2026-12-08 (Asia/Kolkata)
Lane: Trade → Commodity → Indian Listed Company → Stock Market Impact
Scope: HPCL, IOC and BPCL issuer disclosures; bounded materiality and timing audit. Reuses C497 and C485/C490/C495 outputs without recalculating event returns.

## 1. Preflight / duplicate prevention
- Reopened Master Continuity Ledger through C497, GCR Priority Queue, Historical Task Registry and C497 report.
- C497's UAE HS27090010 trade totals, HS8 pair QA, source hashes and 9-row market response are frozen and reused. No repeated HS8 pair QA, event study, RBI turnover audit or raw NSE recollection.
- UAE remains outside the immutable fixed-63 cohort. This is a separate commodity/issuer exposure lane.
- ₹0; official/free sources only; no paid data, external contact, production integration or invariant changes.

## 2. Issuer materiality findings

### HPCL (NSE: HINDPETRO)
Official HPCL Integrated Annual Report FY2025-26:
- Refinery throughput: 26.04 MMT; utilisation 106.3%.
- Gross Refining Margin: USD 8.79/bbl.
- Management reports 10 new crude grades integrated during FY26 and a total portfolio of 188 grades.
- Report describes supply chain disruption, diversified sourcing, flexible contracts and prudent inventory management, but the inspected disclosure does not provide a country-wise UAE-origin crude sourcing share or tonnage.
- Working capital / inventory turnover metrics in the annual report are not crude-origin or crude-stock days; do not relabel them as crude inventory.
C497 already records direct HPCL UAE Murban spot procurement news (4m barrels for August delivery on 11-Jun-2026; additional Murban tender reporting on 13-Aug-2026). This is event-level commercial reporting, not annual issuer disclosure or a company-filed cargo manifest.
Decision: Operational scale and margin PASS; annual UAE share/volume UNKNOWN; event-specific Murban evidence PASS_WITH_LIMITS.

### IOC (NSE: IOC)
Official IOC Q2 FY27 call (31-Oct-2026) and issuer-hosted investor presentation:
- Management's H1 FY27 broad crude mix: Russia about 55%; Middle East 24%; Africa about 10%; Brazil 7%; US 2–5%; Venezuela 3–4%.
- Within the Middle East 24%, management identifies Saudi and Dubai crudes as major sources. The 24% is NOT UAE-only; Dubai as a crude grade/benchmark reference does not itself prove cargo origin in UAE.
- Spot sourcing is about 87%.
- Q2 refinery throughput 18.1 MMT; Q1 19.2 MMT. H1 arithmetic sum 37.3 MMT (derived only from disclosed quarter figures).
- Q2 GRM net of SAED: USD18.52/bbl; investor presentation also reports crude-liability forex loss ₹159 crore in Q2.
Decision: Middle East sourcing mix PASS_WITH_LIMITS; UAE-specific share/tonnage UNKNOWN. No allocation of the 24% aggregate to UAE.

### BPCL (NSE: BPCL)
Management Q2 FY27 call (26-Oct-2026) and issuer-filed Q2 results handout:
- Q2 crude procurement mix disclosed by Director Finance: Abu Dhabi 17%; Saudi Arabia 19%; Russia 37%; Oman 6%; US 9%; other countries smaller shares. Abu Dhabi is a UAE-origin sourcing category.
- Spot crude share about 67%; crude inventory about 22 days at 30-Sep-2026, with sourcing tied up through Dec-2026.
- Q2 refinery throughput 10.41 MMT (issuer handout); GRM USD32.53/bbl before SAED and road/infrastructure cess; management call says about USD14/bbl after SAED.
- Management attributes sequential GRM pressure to higher crude freight and reduced Russian discounts; it says crude inventory gains are not usually material at 22–25 days of average crude inventory.
Decision: Q2 Abu Dhabi-origin procurement mix 17% PASS_WITH_LIMITS as issuer-level UAE-origin exposure share for that quarter. Do not convert to tonnage without the procurement-volume denominator. Do not assume it applies to annual FY26 or to each individual event date.

## 3. Cross-issuer materiality comparison
| Issuer | UAE-origin disclosed share | Operating scale / margin | Result |
|---|---|---|---|
| HPCL | Annual share UNKNOWN; event-level Murban purchases reported | FY26 throughput 26.04 MMT; GRM $8.79/bbl | PASS_WITH_LIMITS |
| IOC | UAE-only share UNKNOWN; Middle East aggregate 24% in H1 FY27 | Q2 throughput 18.1 MMT; GRM $18.52/bbl net SAED | PASS_WITH_LIMITS |
| BPCL | Abu Dhabi 17% of Q2 FY27 crude procurement | Q2 throughput 10.41 MMT; GRM $32.53/bbl pre-SAED | PASS_WITH_LIMITS |

Do not rank issuers by GRM across different reporting periods or tax/SAED bases. The HPCL FY26 GRM and IOC/BPCL Q2 FY27 GRMs are not same-period or same-basis comparable.

## 4. Exposure-to-event matching gate
- C497 event anchors: 11-Jun-2026 HPCL UAE Murban; 29-Jul-2026 IOC Upper Zakum; 13-Aug-2026 HPCL Murban tender.
- BPCL's 17% Abu Dhabi mix is Q2 FY27 aggregate disclosure, not a specific BPCL purchase on any C497 event date. BPCL is therefore not assigned event-specific exposure for those anchors.
- IOC's 24% Middle East H1 mix spans a broader period and is not UAE-specific. It cannot be paired as a UAE treatment variable for the 29-Jul event.
- HPCL's 13-Aug Murban tender is event-level reported procurement, but no disclosed quantity-to-total quarterly procurement share or realized cost/margin is supplied.
- Thus there is no matched issuer × event-date UAE exposure panel. C497's H+1/H+3/H+5 returns remain descriptive only. No exposure coefficient, event attribution or causal stock-impact estimate is authorized.
- The 29-Jul C497 event timestamp remains DATE_ONLY_TIMEZONE_UNRESOLVED; do not invent event-time precision.

## 5. Cost / inventory / crack transmission channels
Supported management disclosures:
- BPCL: higher crude freight and absence of Russian discounts pressured Q2 GRM; crude inventory is typically 22–25 days and management says crude inventory gains are not generally large. Its Q2 GRM pre/post SAED distinction must be retained.
- HPCL: annual GRM $8.79/bbl; annual report notes diversified sourcing, new crude grades and flexible inventory/contracts. No crude-origin-specific realized margin disclosed.
- IOC: Q2 GRM net of SAED $18.52/bbl and ₹159 crore crude-liability forex loss; its call describes global crude, freight and war-risk volatility. No UAE-only realized cost or crack sensitivity disclosed.
These disclosures support operating-materiality channels but do not isolate UAE cargo-specific realized costs, inventory gains/losses or product crack contribution.

## 6. C498 acceptance matrix
- HPCL operating throughput / GRM / crude-grade diversification: PASS (official annual report).
- HPCL annual UAE sourcing share/tonnage: UNKNOWN / NOT_DISCLOSED_IN_INSPECTED_REPORT.
- IOC H1 Middle East share 24% and 87% spot sourcing: PASS_WITH_LIMITS (issuer-hosted management call); UAE-only share UNKNOWN.
- BPCL Q2 Abu Dhabi share 17%: PASS_WITH_LIMITS (management call; Abu Dhabi-origin Q2 procurement share, no tonnage denominator in the cited disclosure).
- BPCL Q2 throughput / GRM / inventory and cost explanation: PASS_WITH_LIMITS; management transcript and issuer handout.
- Issuer-specific annual UAE HS27090010 allocation: UNKNOWN.
- Matched issuer-event exposure panel: NOT_AVAILABLE.
- C497 H+1/H+3/H+5 causal attribution: NOT_AUTHORIZED / NOT_ESTABLISHED.
- C498 bounded disclosure audit: COMPLETE; GCR overall remains PARTIAL / NOT_ACCEPTED / NOT_100_PERCENT_COMPLETE.

## 7. Next work (only genuinely unfinished dependencies)
1. Obtain an official issuer disclosure with cargo/grade-specific UAE volume and matched reporting dates (HPCL/IOC/BPCL); otherwise keep issuer allocation UNKNOWN.
2. TIA extraction receipt remains a separate user-held provenance dependency: exact UAE filter payload, extraction timestamp/timezone, download receipt and official response manifest are NOT_CAPTURED. Existing Library workbooks and SHA-256 hashes are not a substitute.
3. Only if new matched issuer-date exposure and event-time evidence arrive, reopen event linkage under a frozen design. Do not rerun C497 returns or invent an exposure panel.

## Sources
- HPCL Integrated Annual Report 2025-26: https://www.hindustanpetroleum.com/documents/pdf/HPCL_IR%202026_C2C%20Design_v19_30.07.2026_Single_24%20MB.pdf
- HPCL official refinery performance: https://www.hindustanpetroleum.com/hp-refineries
- IOC Q2 FY27 results call (issuer-hosted): https://www.iocl.com/admin/uploads/IOCL_Transcript_Q2_26-27_061126.pdf
- IOC Q2 FY27 investor presentation (issuer-hosted): https://www.iocl.com/admin/uploads/IOCL_Investor_Presentation_FY26-27Q2.pdf
- BPCL Q2 FY27 investor handout (company disclosure mirrored from company filing): https://bazaarwatch.com/announcement/239589/bharat-petroleum-corporation-ltd-investor-handout-for-unaudited-financial-results
- BPCL Q2 FY27 management call transcript (third-party transcript host): https://stockanalysis.com/quote/nse/BPCL/transcripts/708085-q2-26-27/
- HPCL landed crude / freight basis management commentary, Reuters (23-Oct-2026): https://www.reuters.com/business/energy/freight-discounts-prompt-indias-hpcl-buy-oil-delivered-basis-2026-10-23/
