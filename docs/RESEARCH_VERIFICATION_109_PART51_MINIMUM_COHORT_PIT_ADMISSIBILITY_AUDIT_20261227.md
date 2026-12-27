# PRECISION-WIRES V11.3 — Research Verification 109 / Part-51
Date: 2026-12-27 (Asia/Kolkata)
Priority: 100/100 — minimum-cohort PIT gate semantics and source admissibility
Mode: HIGH-IMPACT EVIDENCE-FIRST | ₹0 | retained evidence only | no backtest

## 1. Mandatory continuity preflight
- Master Continuity Ledger fetched first; pre-Part-51 blob: 0b8568a62f3eb7e57d88dffa418123a8ae3d75c6.
- Latest Part-50 ledger commit: f0dce1d22b14ed2bda1b7bdadc306c83d6964640.
- Part-50 report/QA and ledger read-back were confirmed before new work. Part-50 PASS tasks were not repeated.
- Part-50 official per-file MII receipts remain UNKNOWN 4/4; accepted PIT rows 0; G0 BLOCKED.

## 2. New retained-evidence gate audit
Inspected existing Part-34 report, QA, source manifest; Part-25 operational MII field crosswalk; Part-26 three-snapshot manifest; and the MII archive audit:
- Part-34 QA records the 20-Nov-2026 archive SHA-256 `941f5c46fc6d6c9c505a152a747bb025134f789265893cfa86e52ef332f32d59`, embedded gzip SHA-256 `110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d`, decompressed CSV SHA-256 `63ec4c552e1332aebe3792b8c438185dc645c226aaf7bf2191a0acdabd4de0ad`, 48,153 rows × 120 columns, duplicate TckrSymb+SctySrs pairs 0. These are reused accepted integrity/schema/identity-anchor checks; no rehash or rebuild.
- Part-34 explicitly states this 20-Nov master is a security identity/master snapshot, not a dated active/eligible membership snapshot. Presence does not prove active membership.
- The 200-session EQ panel has 502,866 rows and 200 dates, but no ISIN column. Joining its 3,001 symbol+series pairs to the 20-Nov master produced 2,958 exact pairs and 43 unmatched; the join does not establish historical ISIN continuity.
- Part-25 MII field crosswalk says retain PrtdToTrad, market-specific status/eligibility, and DelFlg separately; do not equate eligibility with current tradability; MII DelFlg semantics remain UNKNOWN. Official circular interpretation recorded there: PrtdToTrad=2 denotes BSE-listed and tradeable only after alternative trading venue invocation.
- Part-26's 08/09-Nov MII inputs are expressly described as user-provided payloads. Their recorded hashes are 08-Nov NSE-only `dccdba0c94326ab1f35947143e8f2f4a56097ff51a75967b36711adf82cfa691`, 08-Nov combined `a8b6d5342805bf7a1e9b392eb7e1cf749390d4c50ccfaba850334a9562dc15db`, 09-Nov NSE-only `99cd4f092d1f14a749ba3cb7a98c1bedb5d9d4c74b9bd71bc3b3a0c1baf75c28`. Byte counts and contemporaneous per-file NSE response receipts are not retained in the located audit. These records cannot independently upgrade official provenance.
- The 20-Nov accepted integrity record does not resolve the Part-49/50 exact variant receipt/population/cutoff gap. It must not be generalized to the 19-Nov or combined variant payloads.

## 3. Minimum cohort decision
- Smallest candidate under review remains SHUKRAMED / INE551C01044 / EQ (one symbol).
- Existing Part-49 content evidence: both MII variants on 19/20-Nov contain EQ with this ISIN; 20-Nov CM daily Security_File has EQ; 19-Nov CM daily trading file absence is not evidence of delisting.
- This establishes content-level symbol/series/ISIN concordance only. It does not establish a dated PIT eligible-universe membership row, validated historical ISIN continuity, or the original NSE report variant/cutoff for the four snapshots.
- BRAHMVIRAT / INE467D01017 is BE in the CM daily file and MII BE row; it is not interchangeable with EQ and is excluded from this minimum EQ candidate.
- INTERARCH, SPAL, VGL remain content-level MII-to-PART34 matches, but authoritative adjudication remains blocked by derived-source provenance and official per-file receipts.
- New PASS: PIT gate semantics and admissibility boundary clarified from retained QA/specification evidence; one-symbol cohort selection is scoped without making unsupported membership claims.
- No new PASS for PIT membership, active eligibility, historical continuity, or official per-file variant receipt.
- Accepted PIT rows: 0. G0: BLOCKED.

## 4. Exact status ledger
| Gate | Result |
|---|---|
| 20-Nov master archive/gzip/decompressed integrity | PASS_REUSED_PRIOR_QA |
| 20-Nov master schema and pair uniqueness | PASS_REUSED_PRIOR_QA |
| 20-Nov master as dated active/eligible PIT membership | NOT_PROVEN / BLOCKED |
| 200-session EQ panel structure | PASS_REUSED_PRIOR_QA |
| Historical per-session ISIN continuity | UNKNOWN |
| 19/20-Nov four MII official variant receipts | UNKNOWN 4/4 |
| SHUKRAMED one-symbol content concordance | PASS_CONTENT_LEVEL_REUSED |
| SHUKRAMED PIT membership | BLOCKED |
| Accepted PIT rows | 0 |
| G0 | BLOCKED |
| Backtest | NOT RUN — no authorization |

## 5. Controls
- No new NSE/BSE download, endpoint probing, scraping, institutional contact/application, paid route, workflow dispatch, simulation, backtest, or production modification.
- ₹0.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56 Steps × 12 Filters), IPO-PLX V2 and separate GCR unchanged.
- UNKNOWN is neither PASS nor FAIL.

## 6. Next high-impact action
Only a legitimately retained, date-specific official NSE source that binds the precise report variant and the required dated membership semantics can move the PIT gate. Do not infer active membership from a security-master snapshot, symbol presence, or a hash-only user-provided file. No institutional permission/contact route is part of this plan.

## Decision
PART51_MINIMUM_EQ_COHORT_SHUKRAMED_ONLY_CONTENT_LEVEL__20NOV_SECURITY_MASTER_IDENTITY_ANCHOR_NOT_DATED_ACTIVE_PIT_MEMBERSHIP__HISTORICAL_ISIN_CONTINUITY_UNKNOWN__OFFICIAL_MII_RECEIPTS_UNKNOWN_4_OF_4__ACCEPTED_PIT_0__G0_BLOCKED__NO_BACKTEST.
