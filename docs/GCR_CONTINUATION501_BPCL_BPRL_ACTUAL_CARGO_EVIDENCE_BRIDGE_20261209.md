# GCR Continuation C501 — BPCL/BPRL Actual Cargo Evidence Bridge
Date: 2026-12-09
Status: BOUNDED_EVIDENCE_AUDIT_COMPLETE; ACCEPTANCE PARTIAL; GCR NOT ACCEPTED

## Scope and controls
Trade → Commodity → Indian Listed Company → Actual Cargo → Stock Market Impact.
C501 reopens only the BPCL/BPRL actual cargo evidence gap identified by C500. C500 report/dataset, C497/C498 issuer disclosures, C499 equity-rights reconciliation, C492 HS8 QA, C485/C490 event study and C495 event-return panel are reused unchanged. No event-study rerun, no NSE recollection, no synthetic rows, no pro-rata allocation, no production integration. ₹0; free sources only; UAE outside fixed-63; all frozen V11.3 invariants unchanged.

## New evidence and exact interpretation

### A. FY2025-26 Lower Zakum production / entitlement cross-check
- Current BPRL Operations page states BPRL FY2025-26 equity-oil entitlement from Lower Zakum = 4.30 million barrels. Source: https://www.bharatpetroresources.in/operations/operations.aspx
- FY2025-26 BPRL annual-report disclosure surfaced in the FY26 management discussion states Lower Zakum concession production = 18.79 MMT and BPRL share = 0.56 MMT. Source: https://www.indiainfoline.com/company/bharat-petroleum-corporation-ltd/management-discussions
- These are broadly consistent as rounded quantity descriptions (0.56 MMT vs 4.30m barrels), but the public text does not provide a conversion basis or cargo-level allocation. Retain both source-native units; do not manufacture a more precise conversion.
- Important: equity entitlement/share of production is not proof that BPCL Group lifted, imported, shipped to India, or received that volume in a specific FY26 cargo/refinery.

### B. BPCL Group historical realized lift — FY2021-22
- BPRL Annual Report FY2021-22 states BPCL Group refineries lifted approximately 4.3 million barrels (0.56 MMT) of Das Blend crude as equity oil from Lower Zakum during that year. Source: https://bharatpetroresources.in/images/files/BPRL%20Annual%20Report%2021_22%281%29.pdf#page=31
- This proves the historical operating route from Lower Zakum equity oil to BPCL Group refinery lifting, but it is FY2021-22, not FY2025-26. It cannot fill the FY26 actual cargo gap.

### C. BPCL spot procurement — Upper Zakum, November 2025
- Reuters report dated 2025-11-03 states BPCL purchased 2 million barrels of Upper Zakum crude for December 2025 loading in a spot tender; ADNOC Trading was identified by a source as supplier. Source: https://www.reuters.com/world/india/indias-bpcl-buys-upper-zakum-crude-december-replace-russian-oil-sources-say-2025-11-03/
- This is a specific BPCL procurement/purchase and planned loading record, distinct from BPRL Lower Zakum equity oil.
- It does not independently establish completed loading, bill of lading, vessel/voyage, India discharge, named refinery receipt, or realized delivery date. Do not classify it as actual delivered cargo.

## C501 reconciliation matrix
- Lower Zakum FY26 BPRL entitlement: 4.30m barrels — PASS_WITH_LIMITS.
- FY26 BPRL share in concession production: 0.56 MMT — PASS_WITH_LIMITS; rounded/source-native, no cargo detail.
- BPCL Group Lower Zakum equity crude lifted: FY2021-22 ~4.3m barrels / 0.56 MMT — PASS historical only.
- BPCL Upper Zakum spot purchase: 2m barrels, Dec-2025 loading planned — PASS_WITH_LIMITS for purchase/plan; actual loading/delivery UNKNOWN.
- BPCL/BPRL FY2025-26 actual Lower Zakum cargo lift, shipment, India destination and refinery receipt: UNKNOWN / NOT_SOURCE_BACKED.
- Issuer × event-date cargo exposure: NOT_AVAILABLE. Existing C495 return panel remains DESCRIPTIVE_ONLY; causal attribution NOT_AUTHORIZED.

## Conclusion
C501 adds a defensible evidence bridge: current entitlement/production share, a historical BPCL Group realized-lift precedent, and a distinct 2025 BPCL Upper Zakum spot purchase. It does not establish FY2025-26 actual Lower Zakum cargo delivery. No promotion of UNKNOWN to PASS.

## Next evidence trigger
Resume only on an official FY25-26 cargo/lifting statement, bill of lading, vessel/loading record, Indian customs/port record, refinery receipt, or issuer disclosure that matches cargo grade, quantity, lifting date, destination/refinery and reporting period. TIA provenance remains NOT_CAPTURED unless the original receipt/manifest/exact filter/timestamp/timezone is supplied or found.

Frozen controls: Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. UNKNOWN is neither PASS nor FAIL. No paid sources, paid APIs/feeds, synthetic rows/timestamps, proxy allocation, CAPTCHA bypass, external contact or production integration.
