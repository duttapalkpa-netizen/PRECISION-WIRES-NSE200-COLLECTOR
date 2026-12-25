# GCR Continuation C500 — UAE Cargo Provenance & Actual-Delivery Reconciliation
Date: 2026-12-09
Status: BOUNDED_CHECK_COMPLETE; ACCEPTANCE PARTIAL; GCR NOT ACCEPTED

## Scope and controls
Trade → Commodity → Indian Listed Company → Actual Cargo → Stock Market Impact.
C500 resumes after C499 from the Master Continuity Ledger, GCR Priority Queue and Historical Task Registry. Reused C497/C498 issuer disclosure bridge, C499 BPCL/IOC equity-rights reconciliation, C492 UAE HS8 value-quantity QA, C485/C490 event study and C495/C497 event-return panel unchanged. No duplicate pair QA, event-study rerun, NSE recollection, synthetic data, pro-rata allocation, production integration or invariant change. UAE remains outside fixed-63. ₹0; free official sources only.

## 1. TIA provenance recovery — NOT_CAPTURED
- Inspected Library path `/GCR Trade Data/United Arab Emirates` recursively. It contains Import and Export folders and exactly four FY2025-26 workbooks:
  - `United_Arab_Emirates_Import_Value_INR_USD_FY2025-26.xlsx`
  - `United_Arab_Emirates_Import_Quantity_FY2025-26.xlsx`
  - `United_Arab_Emirates_Export_Value_INR_USD_FY2025-26.xlsx`
  - `United_Arab_Emirates_Export_Quantity_FY2025-26.xlsx`
- No separate TIA extraction receipt, original response manifest, exact filter payload, extraction timestamp/timezone, or download receipt was present in this inspected UAE trade-data folder.
- The four workbooks are retained as data files; their existence does not establish TIA provenance or a server-side extraction receipt. C499's prior bounded search result remains NOT_LOCATED, not proof of global absence.
- TIA gate: NOT_CAPTURED / BLOCKED. Do not claim PASS.

## 2. BPCL–BPRL Lower Zakum — entitlement PASS_WITH_LIMITS; actual cargo UNKNOWN
- Current official BPRL Operations page continues to report FY2025-26 BPRL equity-oil entitlement of 4.30 million barrels from Lower Zakum, Abu Dhabi.
- This is entitlement from asset production, not a cargo bill of lading, lifting notice, Indian import entry, refinery receipt or event-date delivery record. It cannot be equated with the 4.30m barrels physically lifted by BPCL or allocated to an event window.
- The separate BPRL FY2024-25 Annual Report observation that BPCL Group refineries accessed about 2.77m barrels of Das Blend remains a prior-fiscal-year realized-access observation and is not merged with FY26 entitlement.
- Actual FY26 lifting, shipment, destination refinery and delivery dates: UNKNOWN / NOT_SOURCE_BACKED in this bounded check.

## 3. IOC–Urja Bharat — JV rights/discoveries PASS_WITH_LIMITS; production/cargo UNKNOWN
- Official BPRL Operations page states Urja Bharat Pte. Ltd. is a 50:50 JV between wholly owned subsidiaries of BPRL and IOCL; Ruwais PCA provides equity-oil rights; development is underway and pilot production is expected shortly.
- IndianOil FY2025-26 Annual Report describes two Abu Dhabi Onshore Block 1 discoveries through UBPL: unconventional Shilaif and conventional Habshan.
- The inspected official disclosures establish the JV/concession/discovery pathway, not commercial production, IOC-attributable production volume, lifted cargo, shipment to India or refinery delivery. Those quantities/dates remain UNKNOWN.

## 4. HPCL UAE exposure — annual volume UNKNOWN
- Official HPCL refining page reports FY2025-26 crude throughput of 26.04 MMT (Visakh 16.04 MMT; Mumbai 10.00 MMT). This is operational scale context only.
- No UAE-specific annual sourcing share, UAE-origin annual tonnage or cargo-level delivery evidence was disclosed in the inspected source. Do not infer UAE share from throughput or national HS8 trade totals.
- Existing C497/C498 event-level procurement and financial disclosures remain unchanged; annual UAE quantity remains UNKNOWN.

## 5. Event-date matching and market impact — NOT_AVAILABLE / DESCRIPTIVE_ONLY
- Reused the existing 9-row C495 event-return panel (3 event anchors × BPCL/IOC/HINDPETRO). No recalculation or new event rows.
- 11-Jun-2026 HPCL Murban event source time is recorded as BEFORE_MARKET_CLOSE (14:43 HKT = 12:13 IST); 29-Jul-2026 IOC Upper Zakum event remains DATE_ONLY_TIMEZONE_UNRESOLVED; 13-Aug-2026 HPCL tender event is recorded BEFORE_MARKET_CLOSE (09:50:58 IST).
- No issuer × event-date cargo panel links actual lifting, destination refinery and issuer exposure to the event timestamp. Therefore the return panel remains descriptive and causal attribution remains NOT_AUTHORIZED.
- No causal coefficient, issuer ranking or production signal may be inferred from the descriptive returns.

## 6. GitHub continuity and acceptance
- C500 report and dataset are recorded in the repository. Prior C499 PASS artifacts and commit SHAs are preserved unchanged.
- C500 bounded checks: Library folder inventory PASS; official BPRL entitlement source recheck PASS_WITH_LIMITS; IOC discovery/production distinction PASS_WITH_LIMITS; HPCL throughput context PASS; TIA receipt NOT_CAPTURED; BPCL actual lift/delivery UNKNOWN; IOC attributable production/cargo UNKNOWN; HPCL UAE annual quantity UNKNOWN; event-date cargo match NOT_AVAILABLE; causal attribution NOT_AUTHORIZED.
- Overall C500 acceptance: PARTIAL. GCR remains PARTIAL / NOT_ACCEPTED / NOT_100_PERCENT_COMPLETE.

## Next evidence trigger
Resume only on a new TIA receipt/export manifest with exact filters and timestamp/timezone, or official issuer/cargo evidence giving lifting date, cargo/grade/quantity, destination/refinery and reporting period. Reopen event linkage only after issuer exposure is matched to event time. Do not repeat C497/C498/C499 completed audits or C492/C485/C490/C495 PASS work without a new source/version.

Frozen controls: Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. UNKNOWN is neither PASS nor FAIL. No paid sources, paid APIs/feeds, synthetic rows/timestamps, proxy allocation, CAPTCHA bypass, external contact or production integration.
