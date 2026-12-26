# PRECISION-WIRES V11.3 — Research Verification 109, Part-19
**Date:** 26-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100 — official NSE symbol-change corroboration for the minimum ISIN cohort

**Decision:** PART19_LEDGER_PREFLIGHT_PASS__OFFICIAL_NSE_CIRCULAR_CONFIRMS_SHUKRAPHAR_TO_SHUKRAMED_EFFECTIVE_2026_11_20_AND_VIRAT_TO_BRAHMVIRAT_EFFECTIVE_2026_11_19__SHUKRA_ISIN_INE551C01044_CORROBORATED__BRAHMVIRAT_ISIN_AND_MII_SERIES_BINDING_UNKNOWN__MII_POPULATION_UNKNOWN__PIT_BLOCKED__NO_BACKTEST

## 1. Mandatory preflight and PASS reuse
- Repository: `duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR`, branch `main`.
- Master Continuity Ledger fetched before work; preflight blob SHA-1 `9405a7876e73f5bbf5bab657a5bdb6bd9fde6d8c`.
- Latest preflight commit: `ec36221a6d02f5ea47e8155294ad59f99ada4608`.
- Part-18 report, QA and Ledger tail reviewed. Part-18 dated Bhavcopy/Security-file raw hashes, schema and ISIN row checks are reused; not recomputed.
- New scope is limited to authoritative symbol-change corroboration and the identity/series implications. No MII payload reprocessing.

## 2. Official NSE evidence newly verified
### A. SHUKRAPHAR → SHUKRAMED
- NSE Circular `NSE/CML/77446`, Circular Ref. `2061/2026`, dated 16-Nov-2026, subject “Change in name and symbol of Shukra Pharmaceuticals Limited”; official NSE notice states effective date 20-Nov-2026 and mapping `SHUKRAPHAR → SHUKRAMED`.
- Official NSE archive URL: https://nsearchives.nseindia.com/content/circulars/CML77446.pdf
- Company filing on NSE dated 16-Nov-2026 states ISIN `INE551C01044`, existing symbol `SHUKRAPHAR`, new symbol `SHUKRAMED`, effective 20-Nov-2026, and new company name Shukra Medtech Limited.
- Official NSE archive URL: https://nsearchives.nseindia.com/corporate/SHUKRA_16112026190531_Reg_30_change_of_name_shukra_sw.pdf
- Combined with Part-18's dated Bhavcopy/Security files: 19-Nov `SHUKRAPHAR/EQ/INE551C01044`; 20-Nov `SHUKRAMED/EQ/INE551C01044`. Therefore the two-session symbol transition for this ISIN is now officially corroborated. This is a bounded two-session identity result, not a complete historical PIT chain.

### B. VIRAT → BRAHMVIRAT
- NSE Circular `NSE/CML/77472`, Circular Ref. `2075/2026`, dated 17-Nov-2026, subject “Change in name and symbol of Virat Industries Limited”; official NSE notice states effective date 19-Nov-2026 and mapping `VIRAT → BRAHMVIRAT`.
- The same notice describes the issuer as being under the “Permitted to Trade” category at NSE.
- Official NSE archive URL: https://nsearchives.nseindia.com/content/circulars/CML77472.pdf
- Part-18 dated NSE CM Bhavcopy/Security files show `BRAHMVIRAT/BE` on 19-Nov and 20-Nov, not EQ. The circular corroborates the name/symbol change and the Permitted-to-Trade category; it does NOT state an ISIN or explain the `BE` series code. Thus do not equate the Part-91 MII anchor note `BRAHMVIRAT/EQ` with this dated BE observation and do not promote the ISIN/series mapping. Exact original MII payload variant and row must be independently bound to the official report population first.

## 3. Library symbol-history file integrity (supporting, not primary)
- Materialized Library file `NSE_Symbol_Change_History.csv`, size 70,585 bytes.
- SHA-256: `ddb7e00772fe21b32cdbc8595b85f8b7dcac749b92b45cf3217d2bfaee462a32`.
- Rows found: `SHUKRAPHAR,SHUKRAMED,20-NOV-2026` and `VIRAT,BRAHMVIRAT,19-NOV-2026`.
- Its original retrieval receipt/source URL remains unverified; it is supporting index evidence only. Official NSE circulars independently corroborate the two symbol changes.

## 4. Minimum cohort adjudication
| Identity | New finding | Decision |
|---|---|---|
| INE551C01044 | Official NSE circular + issuer filing bind old/new symbol and effective date; dated Bhavcopy confirms EQ on both sides | PASS — two-session symbol transition corroborated |
| BRAHMVIRAT | Official NSE circular confirms VIRAT→BRAHMVIRAT and Permitted-to-Trade category; dated CM files show BE | Symbol mapping PASS; ISIN/series PIT binding UNKNOWN/BLOCKED |

## 5. Remaining blockers and guardrails
- Exact official All Reports receipt/response for each 19/20-Nov MII payload and population label: UNKNOWN.
- MII `PrtdToTrad=0/1` complete value semantics: UNKNOWN.
- MII `DelFlg=Y/N` semantics: UNKNOWN; do not transfer legacy security.txt Delete Flag semantics.
- BRAHMVIRAT ISIN and MII-vs-Bhavcopy series binding: UNKNOWN; no official ISIN match established in this part.
- Minimum-cohort MII PIT admission: BLOCKED. Full-universe PIT accepted rows: 0. Historical per-session ISIN accepted: 0. Full PIT Decision Ledger: BLOCKED/NOT_BUILT. G0: BLOCKED_NOT_ESTABLISHED.
- No source absence is interpreted as delisting, suspension, or non-tradability.

## 6. Acceptance register
| Work item | Status |
|---|---|
| Ledger preflight | PASS |
| Official NSE SHUKRAPHAR→SHUKRAMED circular | PASS |
| Official issuer filing binds INE551C01044 to SHUKRA symbol transition | PASS |
| Part-18 two-session ISIN continuity for INE551C01044 | PASS_REUSED |
| Official NSE VIRAT→BRAHMVIRAT circular | PASS |
| BRAHMVIRAT exact ISIN and BE/EQ series reconciliation | UNKNOWN / BLOCKED |
| MII exact population provenance | UNKNOWN |
| MII PrtdToTrad / DelFlg semantics | UNKNOWN |
| Minimum cohort PIT admission | BLOCKED |
| Full-universe PIT accepted rows | 0 |
| G0 | BLOCKED_NOT_ESTABLISHED |
| Backtest | NOT RUN |

## 7. Scope and invariants
- ₹0. Only public official NSE archive documents and existing Library evidence; no paid API, external contact, member-extranet, speculative endpoint, synthetic data, fabricated timestamp, forward-fill or look-ahead.
- No backtest, simulation, workflow dispatch, production edit, merge or external submission.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and GCR unchanged.
- UNKNOWN is neither PASS nor FAIL.
