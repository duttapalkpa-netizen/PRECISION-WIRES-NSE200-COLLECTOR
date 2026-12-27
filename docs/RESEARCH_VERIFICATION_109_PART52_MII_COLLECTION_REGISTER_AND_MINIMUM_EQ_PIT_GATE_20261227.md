# PRECISION-WIRES V11.3 — Research Verification 109 / Part-52
Date: 2026-12-27 (Asia/Kolkata)
Priority: 100/100 — MII receipt/provenance blocker and minimum EQ PIT cohort
Mode: HIGH-IMPACT EVIDENCE-FIRST | ₹0 | retained evidence only | no backtest

## 1. Mandatory ledger preflight
- Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR; branch: main; public/readable.
- Master Continuity Ledger fetched first. Pre-Part-52 blob: 8e2ea42a72247741b80aacc1f74abc44e8c42c82.
- Latest prior ledger commit: fcca973ebf54a7f7fd4961a7a1350f9611ba24c9 (Part-51).
- Part-51 report blob: 15aa78477e3accffcf13d326946f7e60f87ff674; QA blob: 8fad2aaa90b18ac5989ea864931cda0e9ae8f752. Both fetched and read back.
- Prior accepted byte-integrity/schema checks and identity concordance were reused; no repeat hashing or schema rerun.

## 2. New retained-evidence inventory result
A bounded Library search located:
- MISSING_MII_COLLECTION_REGISTER_145_20261225.csv
- MII_145_COLLECTION_PERMISSION_GATE_DECISION_20261225.json
- NSE_MII_source_discovery_checkpoint_2026-11-06.md
- NSE_Circular_03-2024_MII_Master_File_Dissemination.pdf
- NSE_MII_18_symbol_dual_variant_audit_page23.csv

The 145-date register QA records 145/145 rows as BLOCKED_PERMISSION_NOT_ESTABLISHED. Its 2026-11-19 row explicitly records:
- expected filename NSE_CM_security_19112026.csv.gz; required variant NSE_LISTED_ONLY_PRIMARY;
- archive search NOT_FOUND_IN_INSPECTED_ARCHIVES;
- raw bytes NOT_DOWNLOADED; SHA-256 NOT_GENERATED; gzip NOT_TESTED;
- variant receipt NOT_VERIFIED; receipt NOT_RETAINED;
- no download attempted because project-specific permission was not established.
Absence from inspected archives is not evidence that NSE did not publish the file.

The retained source-discovery checkpoint and official NSE circular evidence distinguish two report labels:
1. CM - MII - Security File (.gz) (NSE Listed securities)
2. CM - MII - Security File (.gz) (NSE Listed and BSE Exclusive securities)
The date-based basename is shared; basename alone cannot bind a payload to a variant. The circular/source page evidence does not provide a per-payload 19/20-Nov receipt or population/cutoff proof.

New PASS (limited scope): retained collection-register/permission-gate cross-check completed; 19-Nov missing-file row and 145/145 blocked collection state were located and reconciled as governance evidence. This is not a raw NSE data, SHA-256, variant-receipt, active-membership, PIT, or ISIN-continuity PASS.

## 3. Minimum EQ cohort and identity
- Minimum EQ candidate remains SHUKRAMED / INE551C01044 / EQ.
- Reused Part-49/51 content-level evidence: both retained MII variants on 19/20-Nov contain the SHUKRAMED EQ identity; 20-Nov CM daily Security_File content has EQ. The 19-Nov CM daily trading-file row absence is not evidence of delisting.
- Reused MII archive integrity: 20-Nov archive SHA-256 941f5c46fc6d6c9c505a152a747bb025134f789265893cfa86e52ef332f32d59; embedded gzip SHA-256 110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d; decompressed CSV SHA-256 63ec4c552e1332aebe3792b8c438185dc645c226aaf7bf2191a0acdabd4de0ad. These are prior accepted values, not recomputed in Part-52.
- The 20-Nov master is an identity/security-master snapshot, not dated active/eligible membership. Historical panel has no ISIN field; historical per-session ISIN continuity remains UNKNOWN.
- Official per-file variant/population/cutoff receipts for the four retained 19/20-Nov MII payloads remain UNKNOWN 4/4. User-provided payloads or hash-only records cannot be promoted to official receipts.
- BRAHMVIRAT / INE467D01017 is BE and is not an EQ cohort substitute.
- INTERARCH, SPAL and VGL content-level MII consistency does not settle authoritative ISIN adjudication while the derived 18-Dec source provenance and original per-file receipts remain unresolved.

## 4. Exact acceptance states
| Gate | Part-52 result |
|---|---|
| Ledger preflight and Part-51 report/QA read-back | PASS |
| Retained 145-date register located and 19-Nov row cross-checked | PASS — governance inventory only |
| Official NSE MII report-type definitions | PASS_REUSED — category definitions only |
| Four 19/20-Nov payload-specific official variant receipts | UNKNOWN 4/4 |
| Four payload-specific official population/cutoff proofs | UNKNOWN 4/4 |
| 19-Nov missing-file collection | BLOCKED_PERMISSION_NOT_ESTABLISHED |
| 20-Nov MII archive/gzip/decompressed integrity | PASS_REUSED_PRIOR_QA |
| SHUKRAMED EQ content-level identity concordance | PASS_CONTENT_LEVEL_REUSED |
| SHUKRAMED dated active/eligible PIT membership | BLOCKED |
| Historical per-session ISIN continuity | UNKNOWN |
| Accepted PIT rows | 0 |
| G0 | BLOCKED |
| Backtest | NOT RUN — no authorization |

## 5. Controls and decision
- No NSE/BSE download, endpoint probing, scraping, institutional contact/application, paid route, workflow dispatch, simulation, backtest, or production modification.
- ₹0. No permission/contact route is proposed.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56 Steps × 12 Filters), IPO-PLX V2 and separate GCR unchanged.
- UNKNOWN is neither PASS nor FAIL.

Decision:
PART52_RETAINED_145_DATE_REGISTER_CROSSCHECK_PASS_GOVERNANCE_ONLY__19NOV_COLLECTION_BLOCKED_PERMISSION_NOT_ESTABLISHED__OFFICIAL_VARIANT_RECEIPTS_UNKNOWN_4_OF_4__SHUKRAMED_CONTENT_ONLY_NOT_PIT_ACCEPTED__HISTORICAL_ISIN_CONTINUITY_UNKNOWN__ACCEPTED_PIT_0__G0_BLOCKED__NO_BACKTEST.
