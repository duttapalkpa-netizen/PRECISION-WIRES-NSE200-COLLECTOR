# GCR Continuation C499 — UAE TIA Provenance & Issuer Equity-Cargo Reconciliation
Date: 2026-12-08
Status: BOUNDED_RECONCILIATION_COMPLETE; ACCEPTANCE PARTIAL; GCR NOT ACCEPTED

## Scope and controls
Continue only the UAE crude lane Trade → Commodity → Indian Listed Company → Stock Market Impact. Reopened the current Master Continuity Ledger, GCR Priority Queue and Historical Task Registry through C498. Reused C497/C498, C492 HS8 pair QA, C485/C490 event study and C495 return audit unchanged. No duplicate return calculation, NSE recollection, cohort rebuild, production integration or invariant change. UAE remains outside fixed-63. ₹0; free public sources only.

## New official issuer-level evidence
1. **BPCL via wholly owned subsidiary BPRL — Lower Zakum, Abu Dhabi (UAE):**
   - BPRL's official FY2025-26 operations disclosure states BPRL's equity-oil entitlement from Lower Zakum was **4.30 million barrels** in FY2025-26.
   - BPRL's official page identifies BPRL as BPCL's wholly owned subsidiary and describes its UAE upstream interests through BPRL International Ventures B.V. and the Falcon Oil & Gas B.V. structure.
   - This is a material new issuer-linked UAE-origin equity-oil exposure datum. It is an **equity entitlement**, not evidence that all 4.30m barrels were lifted, imported into India, delivered to a BPCL refinery, or included in the C497 event windows. Do not treat it as procurement share or convert to HS8 import allocation.
   - Official source: https://www.bharatpetroresources.in/Operations/Operations.aspx
   - Cross-check on parent/subsidiary and historic realized access: BPRL FY2024-25 Annual Report says BPRL is BPCL's wholly owned subsidiary; BPCL Group refineries accessed approx. 2.77m barrels (0.3644 MMT) of Das Blend crude as equity-oil share in FY2024-25. This is a different fiscal year and must not be merged with FY2025-26 entitlement.
   - Official source: https://bharatpetroresources.in/images/files/bprl-annual-report-fy-2024-25.pdf
2. **IOC — UAE Onshore Block 1 equity-oil pathway:**
   - BPRL's official FY2025-26 operations disclosure states UAE Onshore Block 1 is held through Urja Bharat Pte. Ltd., a **50:50 JV between wholly owned subsidiaries of BPRL and IOCL**. The Ruwais Production Concession Agreement provides rights to equity oil; development is underway and pilot production was expected to commence shortly.
   - This establishes an IOC-linked UAE upstream equity-oil pathway, but no FY2025-26 produced/lifted IOC-attributable volume is disclosed in the inspected page. Do not assign a volume or assume commercial production.
   - Official source: https://www.bharatpetroresources.in/Operations/Operations.aspx
3. **HPCL:** No new official issuer-filed UAE cargo quantity or annual UAE-origin volume found in this bounded search. Existing C497/C498 limits remain unchanged.

## TIA provenance / Library check
Targeted Library semantic searches for UAE TIA extraction receipt, export manifest, exact filter payload, extraction timestamp/timezone, download receipt and official response manifest returned prior conversation-export records and the existing UAE event-return CSV, not a TIA receipt/manifest. Direct listing attempts for /UAE and /Trade_Data/UAE returned path-not-found. A recursive Library listing warned that traversal reached its folder limit. Therefore the receipt is **NOT LOCATED in this bounded check**, not proof that no such file exists anywhere in Library. Existing four HS8 workbook hashes remain source-file integrity evidence only and do not substitute for TIA provenance.

## Issuer-cargo reconciliation matrix
- BPCL/BPRL: UAE Lower Zakum FY2025-26 equity entitlement 4.30m barrels — PASS_WITH_LIMITS (official issuer-subsidiary source); actual lifting/delivery/refinery receipt by event date UNKNOWN.
- IOC/Urja Bharat: 50:50 JV UAE Onshore Block 1 and Ruwais equity-oil rights — PASS_WITH_LIMITS (official source); attributable production/lifted volume UNKNOWN.
- HPCL: issuer-specific UAE annual quantity — UNKNOWN.
- TIA receipt/filter/timestamp/timezone/download response manifest — NOT_LOCATED / NOT_CAPTURED.
- Issuer × C497 event-date exposure panel — NOT_AVAILABLE.
- C497 H+1/H+3/H+5 results remain descriptive only; causal attribution remains NOT_AUTHORIZED. The 29-Jul-2026 event-time timezone limitation remains unresolved.

## Decision
C499's bounded new-source and issuer-link reconciliation is complete. It improves issuer mapping materially for BPCL and IOC, but **does not satisfy full cargo-to-import reconciliation or TIA provenance**. No pro-rata allocation of national UAE HS27090010 totals; no conversion of equity entitlement to imported cargo; no event-study rerun. GCR status remains **PARTIAL / NOT_ACCEPTED / NOT_100_PERCENT_COMPLETE**.

## Only remaining evidence gates
1. TIA UAE export receipt/original response manifest, exact filter payload, extraction timestamp with timezone, and download receipt.
2. Cargo-level evidence mapping BPRL/IOC equity entitlement or procurement to actual lifting, destination/refinery and dates; HPCL issuer-filed UAE quantity if available.
3. Only after event-date exposure and timestamp are matched, reopen event linkage under the frozen design.

All frozen controls preserved: Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. UNKNOWN is neither PASS nor FAIL. No paid sources, synthetic rows/timestamps, external contact, paid API/feed, or production integration.
