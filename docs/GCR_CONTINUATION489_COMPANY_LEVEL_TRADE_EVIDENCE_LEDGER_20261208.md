# GCR Continuation 489 — Company-Level Trade Evidence Ledger
Date: 2026-12-08
Part: Research Verification 90, Part 3

## 1. Continuity / preflight
- Reopened Master Continuity Ledger and C488 report before work. Reused C485–C488 outputs; no PASS calculations repeated.
- Re-listed Library `/GCR` and `/GCR Trade Data/United Arab Emirates/`. Four UAE FY2025-26 Import/Export Value/Quantity workbooks remain present. `/GCR/DGCIS_DATA (1)-(4).csv` remain Peru datasets, not UAE TIA receipts.
- Reused C483 UAE import aggregate for HS8 27090010: 27,316,298,328 kg; USD 15,117,320,080; INR 1,332,314,210,054. This is a national total, not an issuer allocation.
- Reused C488 HOEC issuer filing and event-window CSV. No stock calculation or raw NSE archive audit repeated.

## 2. Evidence classes
The companion CSV contains 10 evidence records, kept in distinct classes:
1. **Issuer-primary completed transaction + dispute:** HOEC disclosed approximately 417,000 barrels of domestic/offshore B-80 crude supplied to HPCL in Aug-2025. The 12-Jun-2026 NSE-filed presentation described an organic-chloride dispute after processing. This is NOT UAE-origin.
2. **Secondary trade-source completed UAE-grade purchases:**
   - HPCL: 4m barrels UAE Murban for Aug-2026 delivery, reported 11-Jun-2026; Totsa and Mercuria, supplier split not disclosed.
   - HPCL: 3m barrels Abu Dhabi Murban (2m BP + 1m PetroChina) reported 13-Aug-2026 for early-Oct delivery. The same report separately lists 1m Oman crude from Trafigura; that barrel volume is not UAE.
   - IOC: Abu Dhabi Murban reported from Mercuria for Vadinar and Totsa for Chennai on 29-May-2026; volume not quantified. The wider 5m-barrel basket includes other grades and cannot be allocated wholly to Murban.
   - IOC: 2m barrels Abu Dhabi Upper Zakum purchased through ADNOC's 29-Jul-2026 tender for end-August loading.
   - BPCL: 2m barrels Abu Dhabi Upper Zakum for Dec-2025 loading, reported 03-Nov-2025; one source named ADNOC Trading.
3. **Procurement intent only:** BPCL Murban tender-seeking report in C486 is not a completed cargo; quantity and delivery are UNKNOWN. Exact URL was not retained, so the ledger references C486 rather than inventing a URL.
4. **Issuer-primary regional context only:** IOC's 24% Middle East H1 FY27 sourcing and HPCL's 188-grade multi-region basket are not UAE country-origin proof.
5. **Aggregate country HS8:** FY2025-26 UAE crude import total is not allocated to HPCL, IOC, BPCL or any listed issuer.

## 3. Stock-market impact linkage
- C485 contains descriptive NIFTY50/NIFTY ENERGY-relative calculations for the three UAE cargo-report event windows (HPCL 11-Jun; IOC 29-Jul; HPCL 13-Aug). These are descriptive index-relative returns, not causal effects. The 29-Jul IOC report timestamp timezone remains unresolved.
- C488 separately contains HINDOILEXP raw H+1/H+3/H+5 returns around its 12-Jun-2026 issuer disclosure. The underlying cargo was domestic/offshore B-80 crude, not UAE-origin. Merged-panel provenance is PARTIAL and no index adjustment was performed.
- No new event windows were calculated in C489; prior PASS work was reused.

## 4. Acceptance
| Gate | Status |
|---|---|
| UAE FY2025-26 HS8 27090010 Value + Quantity | PASS (Library QA; national aggregate only) |
| Named seller/buyer/commodity/quantity, issuer-primary | PASS for HOEC→HPCL domestic B-80 only |
| HPCL UAE Murban cargo evidence | PARTIAL (secondary reporting) |
| IOC Abu Dhabi Murban / Upper Zakum evidence | PARTIAL (secondary; Murban quantity UNKNOWN, Upper Zakum 2m barrels reported) |
| BPCL Upper Zakam historical cargo evidence | PARTIAL (secondary) |
| BPCL Murban tender intent | INTENT ONLY; not completed |
| Issuer-primary UAE-specific procurement quantity | UNKNOWN / NOT FOUND in inspected disclosures |
| H+1/H+3/H+5 UAE event response | Existing C485 descriptive calculations; not causal |
| Causal issuer-specific stock impact | UNKNOWN |
| TIA receipt / importer-level allocation | NOT CAPTURED / blocked under published private-user access and ₹0 constraint |

**Overall GCR: PARTIAL / NOT_ACCEPTED / NOT_100_PERCENT_COMPLETE.**

## 5. Next bounded task
Perform a company-by-company event-window reconciliation for the existing C485 UAE events: verify each H0 publication timestamp against exact raw stock/index panel rows, retain source class and maturity, and report only already-supported returns. Do not repeat C487's six raw NSE files or recompute C485 absent a specific discrepancy. Causal impact remains UNKNOWN absent a valid identification design.

## 6. Reproducible outputs
- CSV: `data/gcr/GCR_COMPANY_LEVEL_TRADE_EVIDENCE_LEDGER_20261208.csv`
- 10 records; row-level source and strict-boundary fields included.
- CSV SHA-256: 646be391a071fa27f8714a26f7f7f5db91ca32daaf8b619fd4c067b19dffc639

## 7. Invariants
₹0; free public sources only; no paid access, external contact, fabricated rows/timestamps, HS8 issuer imputation, regional-to-UAE substitution, Oman-to-UAE substitution or unsupported source promotion. UNKNOWN neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and fixed cohort unchanged. No workflow dispatch, PR merge or production integration.