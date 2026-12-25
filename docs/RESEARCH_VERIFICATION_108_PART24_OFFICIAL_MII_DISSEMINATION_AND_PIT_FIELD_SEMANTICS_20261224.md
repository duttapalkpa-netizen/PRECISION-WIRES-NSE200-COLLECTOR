# Research Verification 108 — Part-24: Public MII Security File Dissemination & PIT Field-Semantics Boundary Audit
**Date:** 24-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100  
**Decision:** PART24_OFFICIAL_MII_DAILY_DISSEMINATION_CONFIRMED__BSE_EXCLUSIVE_VALUE_2_SCOPE_CLARIFIED__GENERIC_PIT_STATUS_SEMANTICS_UNRESOLVED

## 1. Mandatory continuity preflight
- Re-fetched Master Continuity / Acceptance Ledger on main; pre-Part-24 blob SHA: 4eb51f168dfd68ca101790cbde73f69c7f658d5a.
- Re-read Part-23 report and QA; reused Part-23 permission decision, 198/200 session count, zero accepted PIT rows, and existing UDiFF validator evidence.
- No NSE email, application, download, endpoint probe, data processing, simulation or backtest performed.
- This is a documentation and official-source interpretation task only; ₹0 spend.

## 2. Official-source evidence
1. NSE Circular NSE/MSD/60315, dated 19-Jan-2024, states that the CM MII security master file `NSE_CM_security_ddmmyyyy.csv.gz` is disseminated daily on the NSE website at All Reports, effective 05-Feb-2024. Source: https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf
2. NSE Circular NSE/MSD/67344, dated 28-Mar-2025, distinguishes the NSE-only MII security file from the combined NSE-and-BSE-exclusive version. It states that a new value `2 – BSE listed` is introduced in field 17 `PrtdToTrad` of the MII file for BSE-exclusive securities, with the description that these securities are tradeable only upon invocation of the alternative trading venue mechanism. It also identifies the public All Reports location and says members should upload the appropriate security master daily before trading. Source: https://nsearchives.nseindia.com/content/circulars/MSD67344.pdf
3. NSE All Reports currently lists “CM - MII - Security File (.gz) (NSE Listed securities)” among its report options. Source: https://www.nseindia.com/all-reports

## 3. Correct interpretation and explicit limits
- CONFIRMED: NSE publishes a daily CM MII security file through All Reports; the public route and file nomenclature are documented.
- CONFIRMED: `PrtdToTrad=2` has a narrowly documented meaning for BSE-exclusive securities under the alternative-trading-venue mechanism.
- NOT ESTABLISHED: the above circular does not define the complete set of `PrtdToTrad` values, nor establish generic historical active/tradable status semantics for every NSE-listed security.
- NOT ESTABLISHED: `DelFlg` semantics, effective-date intervals, ISIN continuity, symbol/series transition history, or PIT membership admission rules.
- NOT ESTABLISHED: public listing alone grants this individual trading-oriented project permission to download, retain, automate, simulate or backtest the file.
- Therefore no generic mapping such as `PrtdToTrad=1 => active` or `0 => inactive` is accepted from this evidence. No field value is guessed or inferred.

## 4. PIT gate impact
| Gate | Before Part-24 | After Part-24 |
|---|---|---|
| Daily MII public dissemination route | Source route partly known | CONFIRMED by official circular |
| Exact `PrtdToTrad=2` meaning | Unresolved | CONFIRMED only for BSE-exclusive alternate-venue status |
| Generic `PrtdToTrad` semantics | Unresolved | UNKNOWN |
| `DelFlg` semantics | Unresolved | UNKNOWN |
| PIT accepted rows | 0 | 0 |
| Permission to acquire/use for this project | BLOCKED_NOT_ESTABLISHED | BLOCKED_NOT_ESTABLISHED |
| PIT membership gate | BLOCKED | BLOCKED |

No MII file was downloaded or opened. No raw rows were admitted. The public dissemination finding does not change the permission gate.

## 5. Next highest-impact permission-independent actions
- Continue official-document-only field semantics research; seek explicit public NSE circulars/catalogue definitions for every MII field before any mapping is proposed.
- Maintain a strict evidence matrix: exact field, exact documented values, scope, effective date, source URL, confidence, unresolved semantics.
- Preserve the zero-row PIT admission state until original authorized payloads and date-valid membership rules are independently verified.
- Do not repeat the UDiFF 18/18 tests, archive inventory, or already completed permission-gate work.

## 6. Invariants and final decision
- ₹0; no paid APIs/licences; no third-party mirrors; no synthetic data, guessed mappings, fabricated timestamps, forward-fill or look-ahead.
- No NSE email/application; no download, scraping, endpoint probe, raw processing, simulation or backtest.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR unchanged.
- UNKNOWN is neither PASS nor FAIL.

**Final decision:** The official daily MII dissemination route and the narrow `PrtdToTrad=2` BSE-exclusive meaning are documented. Generic PIT status semantics, deletion semantics, ISIN continuity and project-specific data-use permission remain unresolved. PIT accepted rows remain zero; no backtest admission is granted.
