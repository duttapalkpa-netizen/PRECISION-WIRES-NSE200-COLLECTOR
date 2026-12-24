# Research Verification 108 — Part-26: Date-Aligned NSE Security Master & PIT/ISIN Evidence Audit
**Date:** 24-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100  
**Repository:** duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR  
**Preflight:** Master Continuity Ledger main HEAD before Part-26 = 7fe9bbd96f982b26e7f5fa180a9ab2a4b61a902c; ledger blob SHA-1 = eb660d72ec75b24723f54ef58a98969766a3ba68.  
**Decision:** PART26_DATE_ALIGNED_MII_SOURCE_SCOPE_CONFIRMED__EXISTING_SNAPSHOT_EVIDENCE_REUSED__PIT_AND_HISTORICAL_ISIN_CONTINUITY_REMAIN_BLOCKED

## 1. Scope and safety boundary
Continue only the unfinished date-aligned NSE CM Security Master / MII / PIT membership / historical ISIN continuity work. Reuse accepted prior outputs; do not repeat the legacy Page-26 18-symbol reconciliation or Part-24 official circular review. No NSE email/application, no NSE download, endpoint probing, automated acquisition, or raw-data processing was performed. The Part-22/23/24 permission decision remains controlling: project-specific written NSE data-use permission is not established. Public dissemination is not treated as project permission. ₹0 spend.

## 2. Reused evidence — not rerun
### 2.1 Legacy PRECISION-WIRES Page-26 (11-Nov-2026)
- Existing three-snapshot reconciliation used supplied MII payloads:
  - 08-Nov NSE-only: 38,397 rows × 120 columns.
  - 08-Nov NSE + BSE-exclusive: 48,038 rows × 120 columns.
  - 09-Nov NSE-only: 38,415 rows × 120 columns.
- Result: 14/18 previously unresolved symbols were present in all three snapshots with ISIN consistent with Page-23; four remained absent from all three: SETFGOLD, SETFNIF50, SETFNIFBK, SETFNN50.
- All 18 rows retained. Absence was not interpreted as delisting, suspension or non-tradability.
- Existing input SHA-256 values:
  - 08-Nov NSE-only: dccdba0c94326ab1f35947143e8f2f4a56097ff51a75967b36711adf82cfa691
  - 08-Nov NSE+BSE-exclusive: a8b6d5342805bf7a1e9b392eb7e1cf749390d4c50ccfaba850334a9562dc15db
  - 09-Nov NSE-only: 99cd4f092d1f14a749ba3cb7a98c1bedb5d9d4c74b9bd71bc3b3a0c1baf75c28
- Existing output SHA-256 values:
  - three-snapshot reconciliation: 6427814a5597860e50a1eac66c5dd5ad9ceb91bb41ca215b00a41d6a0e62902b
  - summary: b44d1ccc0776afad744663f149be6454954d2335a3872de33aa72423c6cdc4fc
- These are reused evidence, not newly revalidated raw payloads.

### 2.2 Existing 20-Nov-2026 PIT identity anchor / Part-34
- Existing corrected PIT CM Security Master: 48,153 rows × 120 columns; 48,153 unique TckrSymb+SctySrs pairs; zero duplicate pairs.
- Existing historical panel: 502,866 rows, 200 date labels, 3,001 distinct EQ symbols; panel does not contain per-session ISIN.
- Exact composite TckrSymb+SctySrs join: 2,958/3,001 matches (98.57%); all 2,958 matched ISINs nonblank; 43 unmatched pairs preserved separately.
- This is a single 20-Nov identity anchor, not a daily historical PIT membership series and not proof of ISIN continuity on earlier dates.
- Existing raw fields PrtdToTrad, SctyStsNrmlMkt, ElgbltyNrmlMkt, DelFlg and SctyTpFlg were preserved without translating them into active/tradable PASS/FAIL.

### 2.3 Latest raw-session recovery context
Part-108 raw gap recovery records 200/200 byte/hash/DATE1 integrity after the two missing Security Bhavcopy CSVs were supplied. Those two Bhavcopy CSVs contain no ISIN and are not Security Master files; their recovery does not satisfy PIT membership or ISIN continuity.

## 3. Official-source evidence established
1. NSE/MSD/60315 (19-Jan-2024) confirms daily website dissemination of NSE_CM_security_ddmmyyyy.csv.gz through All Reports, effective 05-Feb-2024.
2. NSE/MSD/67344 (28-Mar-2025) explicitly distinguishes two MII report scopes sharing the same dated basename:
   - CM - MII - Security File (.gz) (NSE Listed securities)
   - CM - MII - Security File (.gz) (NSE Listed and BSE Exclusive securities)
3. NSE/MSD/67344 defines the narrow PrtdToTrad=2 meaning for BSE-exclusive securities: tradeable at NSE only upon invocation of the alternative trading venue mechanism. It does not define generic values for all securities.
4. The official All Reports catalogue exposes both report labels. A filename-only URL is insufficient to distinguish the two same-basename report variants.

Official sources:
- https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf
- https://nsearchives.nseindia.com/content/circulars/MSD67344.pdf
- https://www.nseindia.com/all-reports

## 4. Date-aligned evidence inventory and gaps
| Evidence requirement | Existing evidence | Acceptance |
|---|---|---|
| 08-Nov NSE-only MII | Supplied raw snapshot + prior audit | Reused; not daily-series coverage |
| 08-Nov NSE+BSE-exclusive MII | Supplied raw snapshot + prior audit | Reused; not daily-series coverage |
| 09-Nov NSE-only MII | Supplied raw snapshot + prior audit | Reused; not daily-series coverage |
| 20-Nov CM Security Master | 48,153×120 corrected snapshot / Part-34 | Identity anchor only |
| All 200 sessions' NSE-only MII | No 200-date original payload set evidenced | NOT ESTABLISHED |
| All 200 sessions' NSE+BSE-exclusive MII | No 200-date original payload set evidenced | NOT ESTABLISHED |
| Date-specific membership/effective-date rule | No complete MII field/value crosswalk | UNKNOWN |
| MII DelFlg definition | No MII-specific official crosswalk found | UNKNOWN |
| Historical per-session ISIN continuity | Panel has no ISIN; 20-Nov anchor only | 0 accepted |
| Full PIT decision ledger | Not built; genuine date-aligned membership source and canonical rules absent | BLOCKED |

## 5. Gate results
- Official daily MII dissemination and the two report scopes: CONFIRMED.
- PrtdToTrad=2 BSE-exclusive/alternative-venue meaning: CONFIRMED — narrow scope only.
- Generic PrtdToTrad semantics: UNKNOWN.
- MII DelFlg semantics: UNKNOWN; legacy security.txt Delete Flag semantics are not transferred.
- Date-aligned full-universe MII source coverage: NOT ESTABLISHED.
- PIT accepted rows: 0.
- Historical per-session ISIN continuity accepted: 0.
- 43 unmatched symbol+series pairs: UNKNOWN, no inferred delisting or guessed mapping.
- Full PIT decision ledger: BLOCKED_NOT_BUILT.
- NSE data-use permission G0: BLOCKED_NOT_ESTABLISHED.
- NSE-dependent simulation/backtest: BLOCKED.

## 6. Exact next admissible work
1. Continue public official-document research only for the MII ISO-tag field dictionary and field-specific value semantics, including the referenced NSE/MSD/55276 and NSE/MSD/56654 instruments. Do not infer from legacy formats.
2. Maintain a per-field evidence matrix with exact file scope, field number/name, documented values, effective date, source, and unresolved cases.
3. Preserve the current 20-Nov anchor and 08/09-Nov snapshots as limited snapshots; do not represent them as a daily series.
4. Only after project-specific written permission is independently established, and the user separately authorizes acquisition, obtain the exact date-specific NSE-only and NSE+BSE-exclusive MII files from the official report cards; preserve both same-basename variants separately with receipt, report label, publication/retrieval time, original bytes, size and SHA-256.
5. Build a PIT decision ledger only after official MII field/value semantics and date-specific evidence support a defensible membership rule. Join using date + exact symbol + series, with ISIN as a cross-check; do not join on symbol alone. Keep unmatched rows explicit.
6. Do not start Fixed Rolling Backtest until all PIT/session-spine, permission and matured-label gates independently pass.

## 7. Invariants
₹0; official/free sources only; no paid APIs; no synthetic data, forward-fill, guessed mappings, fabricated timestamps, date substitution, look-ahead or unsupported proxy. No NSE email/application/download/probe/raw processing in this part. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR unchanged. No workflow dispatch, no PR merge, no production integration.

**Final decision:** This part narrows the official MII source/report scope and preserves the existing identity evidence, but it does not establish a full date-aligned MII series, PIT membership, or historical ISIN continuity. Those gates remain BLOCKED/UNKNOWN; no PASS is manufactured.
