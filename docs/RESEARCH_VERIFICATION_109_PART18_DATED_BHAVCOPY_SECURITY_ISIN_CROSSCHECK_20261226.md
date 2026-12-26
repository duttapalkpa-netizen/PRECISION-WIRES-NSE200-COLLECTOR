# PRECISION-WIRES V11.3 — Research Verification 109, Part-18
**Date:** 26-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100 — dated NSE Bhavcopy/Security-file cross-check for minimum ISIN cohort

**Decision:** PART18_LEDGER_PREFLIGHT_PASS__FOUR_DATED_NSE_BHAVCOPY_SECURITY_FILES_SHA256_AND_SCHEMA_PASS__SHUKRAMED_ISIN_TWO_SESSION_EQ_CONTINUITY_PASS__BRAHMVIRAT_BE_ONLY_CROSS_SOURCE_CONFLICT_RECORDED__MII_POPULATION_AND_FIELD_SEMANTICS_UNKNOWN__PIT_BLOCKED__NO_BACKTEST

## 1. Mandatory continuity preflight and no-repeat
- Repository: `duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR`; branch: `main`.
- Master Continuity Ledger read-back blob SHA-1 at preflight: `ab75478b2d90e94071c04e3d6a3a9d8f49407842`.
- Latest preflight commit: `b1b368e66764305ee29584057340a894a4a98a4e` (Part-17 ledger append).
- Re-read the current Ledger, Part-17 report and Part-17 QA. Prior MII payload hashes/schema/identity-presence PASS were reused; no duplicate MII payload processing or SHA recomputation was performed.
- Library search rechecked exact dated Bhavcopy/Security-file family, MII original All Reports receipts, and MII field codebook. No original per-payload MII report-label receipt or direct MII field codebook was found in this bounded search. Existing page-25 evidence keeps legacy `security.txt` Delete Flag semantics separate from MII CSV `DelFlg`.

## 2. New raw files and byte integrity
Four Library files were materialized read-only and independently SHA-256 hashed:

| Date | File | Bytes | SHA-256 | Result |
|---|---|---:|---|---|
| 2026-11-19 | `Security_File_2026-11-19.csv` | 401,960 | `b56c51aed13becb823543dafb6aa3d4b2bc7f0f67d7bec9dd38b95bdeb5201b4` | PASS |
| 2026-11-20 | `Security_File_2026-11-20.csv` | 405,548 | `ec8f1f246ad97ec2b4b57fd06a81084257d45c82b51af5072edbf586a9faaaa3` | PASS |
| 2026-11-19 | `Bhavcopy_NSE_CM_2026-11-19.csv.zip` | 207,935 | `d05c39d1e6510cc2539141e57f3e548617b2892354f5cd765258faccffedaa4d` | PASS |
| 2026-11-20 | `Bhavcopy_NSE_CM_2026-11-20.csv.zip` | 209,665 | `627df3757f5c6d1aa5ba8f3ad8db623fb5334f9620d64f1cf1a1533835de2ac3` | PASS |

- Both ZIP CRC/integrity tests passed; each contains one CM Bhavcopy CSV.
- Security files: 19-Nov 3,555 rows × 15 columns; 20-Nov 3,583 × 15. DATE1 is exact to each filename date; EQ row counts 2,762 and 2,760 respectively; duplicate (SYMBOL,SERIES) counts 0.
- Bhavcopy CSVs: 19-Nov 3,719 rows × 34 columns; 20-Nov 3,742 × 34. For both: TradDt and BizDt equal the session date; Sgmt=CM, Src=NSE, FinInstrmTp=STK; blank ISIN=0; duplicate (TckrSymb,SctySrs,ISIN)=0; EQ rows 2,762 and 2,760.
- These are NSE CM Bhavcopy and `sec_bhavdata_full` Security files, not the daily MII Security Master. They do not establish MII population-label provenance or MII field semantics.

## 3. Minimum-cohort date-aligned identity result
The dated Bhavcopy and Security files were joined using the full identity context; symbol-only continuity was not assumed.

| ISIN | 2026-11-19 | 2026-11-20 | Two-session result |
|---|---|---|---|
| INE551C01044 | `SHUKRAPHAR / EQ` | `SHUKRAMED / EQ` | PASS — same ISIN, NSE CM EQ row on both dates; symbol rename/alias is visible in source data |
| INE467D01017 | `BRAHMVIRAT / BE` | `BRAHMVIRAT / BE` | PASS — BE identity presence only; EQ rows 0 on both dates |

- The 19-Nov source has no `SHUKRAMED` symbol row; the same ISIN is present as `SHUKRAPHAR`. On 20-Nov the same ISIN is `SHUKRAMED`. This is an evidenced two-session ISIN continuity/renamed-symbol result, not proof of a wider PIT history.
- `BRAHMVIRAT` / `INE467D01017` is BE in both dated CM Bhavcopy and Security files. Do not coerce BE to EQ. This is a cross-source series discrepancy against the earlier Part-91 MII anchor note that described an EQ identity row; MII payload-population/series binding must be re-adjudicated from original MII bytes and report receipts before any EQ admission. The Bhavcopy evidence does not silently overwrite the MII record.
- No security master eligibility or permission conclusion is inferred from a traded Bhavcopy row alone.

## 4. Acceptance register
| Work item | Status | Boundary |
|---|---|---|
| GitHub Master Ledger preflight | PASS | Current main blob read-back |
| Four dated file SHA-256 and ZIP integrity | PASS | Raw bytes rehashed in this part |
| Security-file date/schema and duplicate key QA | PASS | Two dates |
| Bhavcopy NSE/CM/STK/date/ISIN/duplicate QA | PASS | Two dates |
| INE551C01044 two-session NSE CM EQ identity continuity | PASS | SHUKRAPHAR→SHUKRAMED alias, two dates only |
| INE467D01017 two-session BE identity presence | PASS | BE only; not EQ |
| BRAHMVIRAT MII-vs-Bhavcopy series reconciliation | UNKNOWN / BLOCKED | Original MII row/report variant not independently bound to official report receipt |
| Exact MII population for four 19/20-Nov payloads | UNKNOWN | Dual official report labels share date-based basename; per-file receipt missing |
| MII `PrtdToTrad=0/1` semantics | UNKNOWN | No complete official MII field-value crosswalk retained |
| MII `DelFlg=Y/N` semantics | UNKNOWN | Legacy security.txt definition is not transferable |
| Minimum-cohort MII PIT admission | BLOCKED | Bhavcopy evidence does not satisfy unresolved MII provenance/eligibility gates |
| Full-universe PIT accepted rows | 0 | No promotion |
| Historical per-session ISIN continuity accepted | 0 | This two-date result is a bounded test, not a full historical ledger |
| Full PIT Decision Ledger | BLOCKED / NOT BUILT | Mandatory source and field gates remain |
| G0 / data-use admissibility | BLOCKED_NOT_ESTABLISHED | No new permission evidence |
| Fixed Rolling Backtest | NOT RUN | No user approval; PIT/G0 gates unresolved |

## 5. Evidence needed next
- Obtain or locate contemporaneous official All Reports receipt/response metadata that binds each retained 19/20-Nov MII file to one of the two exact official population labels.
- Obtain the official MII-specific value definitions/crosswalk for unresolved `PrtdToTrad` values and `DelFlg`. Do not transfer legacy security.txt semantics or infer from distributions.
- Reconcile the `BRAHMVIRAT` MII series note against the dated NSE CM Bhavcopy and source population; preserve BE separately.
- Extend date-aligned ISIN continuity only when original dated source files and their provenance are independently accepted. No extrapolation from two sessions.

## 6. Scope, cost and invariants
- ₹0. No paid API, external contact, institutional application, member-extranet access, guessed endpoint, synthetic data, fabricated timestamp, forward-fill or look-ahead.
- No backtest, simulation, workflow dispatch, production edit, merge or external submission.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and GCR unchanged.
- UNKNOWN is neither PASS nor FAIL.
