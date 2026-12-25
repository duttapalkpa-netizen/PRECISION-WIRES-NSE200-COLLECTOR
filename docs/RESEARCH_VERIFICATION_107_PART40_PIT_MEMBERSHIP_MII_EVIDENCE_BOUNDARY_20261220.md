# PRECISION-WIRES V11.3 — Research Verification 107, Part-40
**Date:** 20-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100 — point-in-time membership and ISIN continuity admission evidence  
**Decision:** `PART40_LIBRARY_MII_COVERAGE_NOT_SUFFICIENT_FOR_DATED_200_SESSION_PIT_MEMBERSHIP__DELFLG_SEMANTICS_UNRESOLVED__NO_ISIN_OR_MEMBERSHIP_PROMOTION__BACKTEST_BLOCKED`

## 1. Mandatory continuity preflight and PASS reuse
- Refreshed the GitHub Master Continuity Ledger through Part-39 and re-read the Part-39 report and QA.
- Reused Part-39's canonical 200-session raw integrity result (200/200 byte-size, SHA-256 and embedded DATE1 PASS); no raw archive, panel, Engine A–E, CORE-672 or 200-session rebuild.
- Reused the prior MII source-discovery checkpoint, Part-40/Part-41 identity-route assessments, Page-24 DelFlg evidence boundary, and Page-25 MII field crosswalk. No repeated four-symbol circular collection or 2,958-pair crosswalk.

## 2. Evidence reviewed
- Existing Library Part-40 folder contains the prior report, four-symbol disposition CSV, QA JSON and SHA-256 manifest; these are historical Part-40 evidence, not a new 107-Part-40 output.
- NSE Circular NSE/MSD/60315 (19-Jan-2024) documents daily website dissemination of the CM MII security file using the date-pattern `NSE_CM_security_ddmmyyyy.csv.gz`, effective 05-Feb-2024.
- NSE circular NSE/MSD/67344 distinguishes two CM MII report categories: NSE Listed securities, and NSE Listed plus BSE Exclusive securities. A matching basename alone does not establish which category a payload represents.
- Existing Page-25 evidence audits only the user-provided 08-Nov and 09-Nov-2026 MII payloads. It verifies the 120-column structure and fields `TckrSymb`, `SctySrs`, `ISIN`, `PrtdToTrad`, `DelFlg`, plus separate market status/eligibility fields.
- The prior source-discovery checkpoint records that the 30-Oct-2026 All Reports snapshot displayed both MII categories under the same basename but different sizes; the exact row-specific downloadable URLs were not exposed. No URL was guessed.
- A recursive Library inventory attempt returned a traversal-limit warning. Therefore this Part does not claim an exhaustive Library-wide absence of MII payloads. Targeted semantic search surfaced the source checkpoint and the two-date Page-25 audit, but did not surface a date-aligned 200-session MII series.

## 3. Field-semantics boundary — no unsafe promotion
- `PrtdToTrad`, market-specific status, market-specific eligibility and `DelFlg` must remain separate fields.
- The official legacy/vendor `security.txt` specification's Delete Flag definition is not proven to be the same schema field as MII CSV `DelFlg`. The previous Page-24 audit explicitly leaves the MII mapping unresolved.
- The identity reconciliation key remains composite: `TckrSymb + SctySrs + ISIN`. Symbol-only joins and inferred ISIN backfills are not accepted.
- Absence from a partial or undated snapshot is not proof of non-membership. Current-list presence is not proof of historical membership.
- No per-session historical ISIN continuity or date-specific active/eligible membership can be accepted from the evidence reviewed in this Part.

## 4. Bounded result
| Admission item | Part-40 status |
|---|---|
| Canonical raw session bytes/hash/DATE1 | Reused PASS 200/200 (Part-39) |
| Official MII daily dissemination schema | PASS (circular-level only) |
| Two MII report-category distinction | PASS (circular-level only) |
| Raw MII payload coverage across 200 sessions | NOT ESTABLISHED |
| Date-specific active/eligible membership | 0 accepted / NOT ACCEPTED |
| Historical per-session ISIN continuity | 0 accepted / NOT ACCEPTED |
| MII `DelFlg` active/deleted semantics | UNKNOWN / UNRESOLVED |
| Applicable NSE simulation/backtest-use permission | UNRESOLVED / BLOCKED |
| Fixed Rolling Backtest | BLOCKED / NOT RUN |

## 5. Decision and next evidence requirement
`PART40_LIBRARY_MII_COVERAGE_NOT_SUFFICIENT_FOR_DATED_200_SESSION_PIT_MEMBERSHIP__DELFLG_SEMANTICS_UNRESOLVED__NO_ISIN_OR_MEMBERSHIP_PROMOTION__BACKTEST_BLOCKED`

The next admissible work is limited to finding exact, already-retained date-aligned official MII payloads or a verifiable free public NSE route that identifies both report variants, then validating the raw payload date, source category, hash, composite identity and explicit market eligibility semantics. If no exact payload/route exists, retain UNKNOWN and stop; do not synthesize a daily universe from the 20-Nov snapshot, infer `DelFlg`, or use the non-public vendor SFTP product as a substitute.

## 6. Invariants
- Engine A–E, CORE-672 (56×12), Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged.
- No guessed symbol/ISIN mapping, synthetic rows, fabricated timestamps, forward-fill, proxy labels or unsupported source promotion.
- UNKNOWN is neither PASS nor FAIL.
- ₹0; free existing Library/GitHub evidence only. No paid API, vendor credentials, external contact, NSE acquisition, production integration or workflow dispatch.
- Fixed Rolling Backtest remains BLOCKED until all PIT membership, ISIN continuity, source-vintage/permission, matured-label and no-lookahead gates pass.
