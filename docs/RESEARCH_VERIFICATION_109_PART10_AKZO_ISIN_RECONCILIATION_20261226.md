# Research Verification 109 — Part-10: AKZOINDIA/JSWDULUX Retained ISIN Conflict Reconciliation
Date: 2026-12-26 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR
Branch: research/part109-3-explicit-session-spine-fix-20261226

## Preflight / reuse
- Re-read Part-109/9 Master Continuity & Acceptance Ledger (blob SHA-1 7931d71cd0dfcdf5b7864b6aa1f6414cf81171b9), Part-109/9 report/crosswalk/QA and retained Part-35/36 evidence.
- Reused existing evidence; no raw NSE acquisition, repeated 200/200 Bhavcopy hash, MII re-download, full panel rebuild, or 2,958-row identity rematch.

## AKZO evidence reconciliation
1. Direct event evidence: NSE/CML/73652 notice dated 2026-04-08, effective 2026-04-15, maps AKZOINDIA to JSWDULUX. This is an event-level symbol mapping.
2. Part-36 official symbol-change evidence records the post-change ISIN anchor as INE133A01029.
3. Part-35 43-symbol audit row 1 records both 20-Nov MII EQ and 22-Nov Equity-L anchors for JSWDULUX as INE133A01029; its own decision remains candidate-only and explicitly says new-symbol anchor presence does not prove old-symbol continuity or dated active membership.
4. Part-35 records PASS_SAME_ISIN_20NOV_MII_AND_22NOV_EQUITY_L for the two post-change anchors. This is a scoped cross-anchor agreement only; it does not validate MII variant identity/receipt or PIT on every date.
5. Retained historical exception-resolution v2 row 21 shows AKZOINDIA EQ on 2026-04-14 (close 2986.80), effective change 2026-04-15, and 147 post-effective JSWDULUX EQ observations from 2026-04-15 through 2026-11-05. The historical row itself has no ISIN field. This is a symbol/date transition check, not proof of old-side ISIN continuity.
6. Retained official security-master exception v1 row 21 (snapshot 2026-11-05) resolves JSWDULUX to NSE_EQUITY with ISIN INE133A01029.
7. The previously asserted conflicting ISIN INE133A01011 could not be traced to a supporting record in the retained Part-35/36 crosswalks or the inspected historical exception row. It is therefore an unsubstantiated/untraced prior assertion, not evidence of a second ISIN. Because its original provenance is missing, it is not silently deleted or declared disproven; provenance discrepancy remains UNKNOWN.

## Part-10 decision
- AKZOINDIA to JSWDULUX event mapping: PASS (direct circular; event scope only).
- Post-change JSWDULUX identity anchor INE133A01029: CONSISTENT across retained Part-35 20-Nov MII EQ / 22-Nov Equity-L anchors, Part-36 crosswalk, and 2026-11-05 official-master snapshot.
- Retained historical symbol/date transition: PRESENT (old symbol observed through 2026-04-14; new symbol from 2026-04-15; 147 post-effective rows), but not independently raw-byte/source-receipt revalidated in Part-10.
- Old-side ISIN on 2026-04-14: UNKNOWN (historical row has no ISIN).
- INE133A01011 provenance: UNKNOWN / UNTRACED; do not treat as accepted ISIN and do not claim conclusively false.
- Full historical session-wise ISIN continuity: NOT_ESTABLISHED / BLOCKED.
- Date-specific PIT active/eligible membership: BLOCKED / 0 accepted rows.
- MII 20-Nov source variant/receipt: UNKNOWN; 52 archive variants remain unresolved.
- Rolling Backtest: NOT_READY/BLOCKED; not run.
- Matured H+1/H+3/H+5: NOT_VALIDATED.
- 2%-20% capture: NOT_VALIDATED; no picks released.
- Final Acceptance: BLOCKED.

## Artifacts
- Crosswalk: data/research/PART109_10_AKZO_ISIN_RECONCILIATION_CROSSWALK_20261226.csv
- QA: qa/results/PART109_10_AKZO_ISIN_RECONCILIATION_QA_20261226.json
- Report: docs/RESEARCH_VERIFICATION_109_PART10_AKZO_ISIN_RECONCILIATION_20261226.md

## Next highest-impact action
Use the same retained historical exception and symbol-change cohort to reconcile only those rows with complete date-stamped ISIN evidence on both sides of an effective date. Do not promote a symbol mapping to historical ISIN continuity unless the old-side ISIN and effective-date transition are independently proven. If no authorized date-wise PIT/MII source exists, keep PIT blocked and do not run the rolling backtest.

₹0. No new NSE acquisition, external contact, institutional application, paid API, scraping, endpoint probe, synthetic data, fabricated timestamps, forward-fill, merge or production edit. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and separate GCR unchanged. UNKNOWN is neither PASS nor FAIL.
