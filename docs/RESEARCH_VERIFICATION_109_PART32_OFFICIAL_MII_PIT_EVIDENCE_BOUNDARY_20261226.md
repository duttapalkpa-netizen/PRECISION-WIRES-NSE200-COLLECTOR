# PRECISION-WIRES V11.3 — Research Verification 109, Part-32
**Date:** 26-Dec-2026 (Asia/Kolkata)
**Priority:** 100/100 — official-source evidence boundary for four retained MII payloads and two-symbol PIT cohort
**Scope:** Read-only research against existing retained payload QA, prior reports, and publicly accessible official NSE circular/disclosure pages. No new NSE file download, scraping, endpoint probing, raw payload processing, rehash, external contact, institutional application, backtest, workflow dispatch, production edit, merge, or spend.

## 1. Mandatory continuity preflight
- Repository: `duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR`; branch `main`.
- Pre-Part-32 HEAD: `f81e06753ae0472079a8696a9fe9a45eb8ea2f8c`.
- Master Ledger blob SHA-1 read-back: `28e965d48491af23ef2a2adc7685315643040722`.
- Part-31 PASS work reused: official daily MII distribution route; four retained payload byte/hash/gzip/schema/composite-key/ISIN QA; structural population signature 4/4; symbol effective-date facts.
- No prior PASS work repeated.

## 2. Four MII payload receipt and population label
Existing retained payloads remain:
- 19-Nov-2026 V01: 1,284,829 bytes; SHA-256 `75fecd1c851bbfc6a742b0df8578ca80d5055588614338d064629a16ab5d5136`.
- 19-Nov-2026 V02: 1,563,770 bytes; SHA-256 `d2506ad45a6026b854e44c6b934e3d7838082efcbcecd70b9119326c7c895def`.
- 20-Nov-2026 V01: 1,284,571 bytes; SHA-256 `1de55f0d611b0aeaa2edb272c65d7ab764fe4a1bfc6fb785379494bd0b78a40d`.
- 20-Nov-2026 V02: 1,564,844 bytes; SHA-256 `110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d`.

Official NSE/MSD/60315 confirms daily website dissemination of MII security files and canonical filename/display name, effective 05-Feb-2024: https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf
The current official All Reports page exposes two separate CM MII report labels: “NSE Listed securities” and “NSE Listed and BSE Exclusive securities”: https://www.nseindia.in/all-reports/
The Part-29 structural population signature remains PASS 4/4 based on the official BSE-exclusive rule and retained payload comparison. However, neither source supplies a contemporaneous historical receipt, download timestamp/response metadata, or date-specific population label for each retained 19/20-Nov-2026 object.
**Decision:** payload byte integrity and structural variant identity PASS_REUSED; per-file historical NSE receipt and date-specific population-label provenance UNKNOWN for all four. No promotion from structural signature to historical receipt.

## 3. BRAHMVIRAT EQ versus BE crosswalk
Official NSE Circular NSE/CML/77472 (Circular 2075/2026, 17-Nov-2026) confirms VIRAT -> BRAHMVIRAT effective 19-Nov-2026 and states the company was in “Permitted to Trade” category at NSE: https://nsearchives.nseindia.com/content/circulars/CML77472.pdf
Existing retained data shows MII BRAHMVIRAT EQ while CM Security_File has BRAHMVIRAT BE on 19/20-Nov. The circular confirms symbol change/category but does not define EQ/BE equivalence, series migration, or an ISIN-bound cross-family series crosswalk.
**Decision:** symbol/effective-date mapping PASS_REUSED; EQ-vs-BE equivalence UNKNOWN; no series coercion and no PIT join on symbol alone.

## 4. SHUKRAMED snapshot cutoff / availability
Official NSE Circular NSE/CML/77446 (Circular 2061/2026, 16-Nov-2026) confirms SHUKRAPHAR -> SHUKRAMED effective 20-Nov-2026: https://nsearchives.nseindia.com/content/circulars/CML77446.pdf
Issuer disclosure also states NSE master-record effectiveness from 20-Nov-2026 and identifies ISIN INE551C01044: https://nsearchives.nseindia.com/corporate/SHUKRA_16112026190531_Reg_30_change_of_name_shukra_sw.pdf
Existing retained 19-Nov MII payload contains SHUKRAMED before the official effective date; that observation cannot establish when the MII snapshot was cut, when it became available, or whether it reflects a future-effective master update.
**Decision:** symbol change/effective date PASS_REUSED; MII snapshot cutoff, publication/availability timestamp, and 19-Nov PIT admissibility UNKNOWN/BLOCKED.

## 5. MII-specific PrtdToTrad and DelFlg semantics
Official NSE material located during this bounded review explains the MII BSE-exclusive PrtdToTrad=2 marker. It does not provide a verified MII CSV codebook for PrtdToTrad=0/1 or DelFlg=Y/N. Legacy security.txt definitions are not imported into the MII CSV.
**Decision:** PrtdToTrad=2 BSE-exclusive rule PASS_REUSED; MII PrtdToTrad=0/1 semantics UNKNOWN; MII DelFlg Y/N semantics UNKNOWN. No legacy-field proxy mapping.

## 6. Acceptance and next gate
- Four raw payload integrity/schema QA: PASS_REUSED (no rehash).
- Four structural population signatures: PASS_REUSED.
- Historical per-file NSE receipt/population label: UNKNOWN.
- BRAHMVIRAT EQ/BE series equivalence: UNKNOWN.
- SHUKRAMED MII snapshot cutoff/availability: UNKNOWN.
- MII PrtdToTrad 0/1 and DelFlg Y/N semantics: UNKNOWN.
- Minimum-cohort PIT: BLOCKED; full-universe PIT accepted rows: 0; historical per-session ISIN continuity accepted: 0; G0: BLOCKED_NOT_ESTABLISHED; backtest: NOT_RUN.
- No change to Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2, or separate GCR.

**Decision:** PART32_OFFICIAL_DAILY_ROUTE_AND_SYMBOL_EFFECTIVE_DATES_REUSED_PASS__FOUR_MII_STRUCTURAL_POPULATION_SIGNATURES_REUSED_PASS__HISTORICAL_PER_FILE_RECEIPTS_UNKNOWN__BRAHMVIRAT_EQ_BE_CROSSWALK_UNKNOWN__SHUKRAMED_MII_CUTOFF_UNKNOWN__MII_FIELD_0_1_AND_DELFLG_SEMANTICS_UNKNOWN__PIT_BLOCKED__NO_BACKTEST.

