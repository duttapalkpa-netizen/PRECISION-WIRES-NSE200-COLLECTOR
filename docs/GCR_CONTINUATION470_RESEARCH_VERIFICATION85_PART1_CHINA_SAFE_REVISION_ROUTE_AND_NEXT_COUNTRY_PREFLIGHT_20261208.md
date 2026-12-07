# Research Verification 85 — Part 1 / GCR Continuation 470
Date: 2026-12-08 (Asia/Kolkata)
Scope: CHN SAFE Q2-2026 same-vintage route boundary and next fixed-63 country priority preflight.
Status: CHN same-vintage PENDING; no new SAFE workbook route/version captured; next country selection remains OPEN pending full remaining-cohort route-history scan.
Spend: ₹0 | Research-only.

## 1. Continuity preflight and preserved evidence
Re-read current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry, fixed-63 cohort manifest, current 63-country national validation matrix, India Trade Exposure Priority Overlay, C467/C468 Indonesia reports and C469 China report. Reused accepted evidence; no IMF re-query, cohort rebuild, repeated pair QA, workflow dispatch or production change.

Controlling artifacts:
- Fixed cohort: docs/evidence/imf_bop_emde_20261119/coverage_qa/2026Q2_both_legs_candidate_cohort.csv; 63 rows; blob SHA-1 31f5bfe5adb59f4c1a139b6d8c54b5ad9fb672c8.
- Current national matrix: docs/evidence/gcr/2026Q2_63_country_national_validation_master_matrix.csv; 63 rows; blob SHA-1 5993139faf25e0e15578ce98a0ebcf601641ce5c.
- India Trade Exposure Priority Overlay blob SHA-1 60022b6a831b604c9802095c9fffee6d22022817.
- C469 report commit 5029339ca88c221e8caa1c0e9c2c0f37eb2b9897; report blob e400a6a6ac68501d570de69c83b894486247d6c1.

## 2. CHN SAFE same-vintage / revision route check
- Reused C469: SAFE BPM5 financial-account sign methodology PASS; SAFE assets -USD48,800m vs IMF +USD48,794.459104m after documented asset sign crosswalk (absolute residual USD5.540896m); liabilities +USD43,300m vs IMF +USD43,286.600714m (residual USD13.399286m); both within SAFE's ±USD50m rounding bound.
- SAFE Data and Statistics index lists “The time-series data of Balance of Payments of China” with dispatch date 2026-09-29. Following that entry resolves to the same already-known XLSX locator https://www.safe.gov.cn/en/file/file/20260929/20c1e5e45d704a77b302ba234211a75b.xlsx. This is not a distinct route. No bytes, workbook contents or SHA-256 were captured.
- SAFE Q3-2026 preliminary release dated 2026-11-13 was inspected. It presents Q3 and first-three-quarter totals; no distinct revised Q2 portfolio asset/liability pair was found. No cumulative back-solving.
- SAFE SDDS metadata §4.1.1 says quarterly revised BOP data are published with the next year's Q4 BOP. This is general revision cadence, not an observation-specific Q2 revision record. For 2026-Q2, the next-year Q4 publication cycle is 2027-Q4; no exact release date is inferred.
- Decision: CHN rounded dual-leg comparisons remain PASS; sign crosswalk remains PASS; same-vintage/revision PENDING/UNKNOWN; detailed XLSX bytes/hash/unrounded rows NOT_CAPTURED; CHN FULL_PASS=NO; 63-country aggregate NOT_AUTHORIZED.
- Duplicate prevention: do not repeat the same SAFE XLSX endpoint, IMF exact-key retrieval, SAFE abridged release extraction, Q3 aggregate check, IIP stock substitution or net/cumulative back-solving. Reopen CHN only on a genuinely different supported transfer route, a new official file/version, or observation-specific revision metadata.

## 3. Next-country priority preflight
- IDN is Tier 1 and is in the immutable 63-country cohort. Existing BI Q3-2026 release (20-Nov-2026) revised Q2 portfolio assets/liabilities to -USD1,466m / +USD11,399m. The archived IMF snapshot was retrieved 19-Nov-2026 and differs beyond BI's ±USD0.5m publication rounding. C193 found no later archived IMF vintage/revision metadata; the national same-vintage route remains NOT_ESTABLISHED. C467/C468 concern separate Indonesia trade-file snapshot QA and do not change the BOP vintage gate. Do not repeat the BI extraction, sign crosswalk or IMF archive search absent new evidence.
- MYS is Tier 2. C299 captured DOSM's general revision policy and Q2 net corroboration; numeric asset/liability comparisons remain PASS, but no observation-specific IMF source-vintage or BNM revision ID was established. Do not repeat the same policy/numeric work absent a new dated observation-level source.
- Out-of-cohort Tier 1 countries remain on a separate watchlist and must not be inserted into the 63-country denominator.
- Other previously reviewed high-exposure candidates (including SAU, BGD, THA, VNM, ZAF, BRA and PHL) retain their recorded source/vintage limitations; no prior PASS or closed-route work is reopened here.
- Result: the checked highest-priority candidates IDN and MYS do not currently have a new distinct official observation-vintage route. This bounded preflight does not claim that all 63 country routes have been exhausted. The next-country selection remains OPEN until the remaining fixed-63 matrix and route-history are scanned for a genuinely new, executable official source route. Do not force a country choice or use out-of-cohort names.

## 4. Protected invariants
₹0; free official/public sources only; no paid APIs, external contact, fabricated timestamps, synthetic rows, proxy substitution, guessed revision IDs, unauthorized conversions or source mutation. Fixed 63-country cohort and denominator unchanged. UNKNOWN is neither PASS nor FAIL. Preserve all prior PASS artifacts, Run IDs, commit SHAs and SHA-256 values. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No workflow dispatch, PR merge or production integration.

## 5. Next exact action
Perform the remaining-cohort matrix/registry/queue route-history scan, select the next highest-priority in-cohort country only when a distinct official Q2-2026 portfolio A/L source route is available, and then run only the bounded source-vintage task. Keep CHN and IDN pending without repeated downloads or IMF queries.
