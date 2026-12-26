# PRECISION-WIRES V11.3 — Research Verification 109 / Part-29
Date: 2026-12-26 | Priority: 100/100 | ₹0

## Decision
PART29_OFFICIAL_NSE_POPULATION_RULE_CROSSCHECKED__FOUR_PAYLOAD_VARIANT_IDENTITY_STRUCTURALLY_PASS_4_OF_4__VARIANT02_BSE_EXCLUSIVE_DELTA_100_PERCENT_RULE_MATCH_19315_ROWS__PER_FILE_NSE_RECEIPT_UNKNOWN__MII_PRtdToTrad_0_1_AND_DelFlg_SEMANTICS_UNKNOWN__COHORT_CROSS_FAMILY_CONFLICTS_EXPLICITLY_RETAINED__PIT_BLOCKED__NO_BACKTEST

## 1. GitHub preflight
- Repository duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR; PUBLIC/main.
- Latest pre-Part-29 commit: 35c5151a028faf2730f9e88245d613d5e205c066.
- Master Ledger blob SHA-1: e924af30c9fd24f447c7e8d7808926b64ae45258; Part-28 confirmed.
- Part-28 direct payload SHA-256/GZIP/schema QA was reused, not repeated.

## 2. Official NSE population rule
- NSE Circular NSE/MSD/67344 dated 2025-03-28: for MII CSV field 17 PrtdToTrad, value 2 identifies BSE-listed securities; the circular states these are tradeable only upon invocation of the alternative trading venue mechanism.
- The same circular says BSE-exclusive securities have a '$' suffix in the symbol and differentiates the two All Reports display labels: '(NSE Listed securities)' versus '(NSE Listed and BSE Exclusive securities)'.
- NSE All Reports currently displays both distinct MII report variants for the same date under separate labels. This is corroborative of the official report taxonomy, not a historical receipt for 19/20-Nov-2026.

## 3. Direct byte-level population-signature comparison
Using the four Part-28-verified original gzip payloads, compared the composite key (TckrSymb,SctySrs,ISIN) across Variant-01 and Variant-02 for each date.

| Date | Variant-01 keys | Variant-02 keys | Added keys | Variant-01 missing from Variant-02 | Added rows all PrtdToTrad=2 and '$' suffix |
|---|---:|---:|---:|---:|---|
| 2026-11-19 | 38,487 | 48,144 | 9,657 | 0 | PASS 9,657/9,657 |
| 2026-11-20 | 38,495 | 48,153 | 9,658 | 0 | PASS 9,658/9,658 |

- Variant-01 is an exact subset of Variant-02 on the composite identity key for both dates.
- Every additional Variant-02 record has PrtdToTrad=2 and a '$'-suffixed symbol; no additional record violates either official circular signature.
- Variant-01 contains no PrtdToTrad=2 records; it contains values 0 and 1 only. Variant-02 contains the same baseline 0/1 records plus the added 2 rows.
- Result: structural population classification PASS for both dates: Variant-01 = NSE-listed-only population signature; Variant-02 = NSE-listed + BSE-exclusive population signature. This is direct payload-vs-official-rule evidence, not an NSE receipt.

## 4. Receipt and field-semantic boundary
- Exact contemporaneous NSE All Reports receipt/response for each date+variant was not found in retained evidence. Per-file official receipt remains UNKNOWN; do not conflate it with the structural classification PASS.
- Circular 67344 documents MII PrtdToTrad=2 specifically. It does not, in the inspected text, define MII PrtdToTrad=0 or =1. Legacy security.txt 0/1 meanings cannot be imported into the 120-column MII CSV without an explicit schema mapping. MII 0/1 semantics remain UNKNOWN.
- NSE Masters Data v1.5 documents security.txt Delete Flag N=Active, Y=Deleted; that source is a different file format. No direct MII CSV DelFlg crosswalk was found. MII DelFlg Y/N remains UNKNOWN.

## 5. Smallest cohort: cross-family reconciliation
| ISIN anchor | MII observations | Daily CM Security_File observations | Decision |
|---|---|---|---|
| SHUKRAMED / INE551C01044 | EQ row under SHUKRAMED in both variants on 19/20-Nov | 19-Nov CM file: SHUKRAPHAR EQ; 20-Nov CM file: SHUKRAMED EQ | 19-Nov symbol disagreement is directly observed; cause/effective symbol-change evidence UNKNOWN; 20-Nov symbol string aligns. No complete PIT crosswalk PASS. |
| BRAHMVIRAT / INE467D01017 | EQ row in both variants on 19/20-Nov | 19-Nov and 20-Nov CM files: BRAHMVIRAT BE | Persistent EQ-vs-BE series disagreement. No official series mapping/equivalence evidence; unresolved. |

Daily CM Security_File direct byte hashes:
- 2026-11-19 Security_File_2026-11-19.csv: 401,960 bytes; SHA-256 b56c51aed13becb823543dafb6aa3d4b2bc7f0f67d7bec9dd38b95bdeb5201b4; 3,555 rows × 15 columns.
- 2026-11-20 Security_File_2026-11-20.csv: 405,548 bytes; SHA-256 ec8f1f246ad97ec2b4b57fd06a81084257d45c82b51af5072edbf586a9faaaa3; 3,583 rows × 15 columns.
- These files have symbol/series/date but no ISIN column. They can show cross-family symbol/series disagreement but cannot independently prove an ISIN join.

## 6. Gates
- PASS: Official circular report taxonomy and population signature match on all four retained MII payloads.
- PASS: 19/20-Nov Variant-02 added rows all match official BSE-exclusive '$' + PrtdToTrad=2 signature (19,315/19,315 combined).
- UNKNOWN: contemporaneous per-file NSE receipt/response; MII PrtdToTrad 0/1 meanings; MII DelFlg Y/N meanings; SHUKRAMED symbol transition cause/effective date; BRAHMVIRAT EQ-vs-BE equivalence.
- BLOCKED: minimum cohort PIT admission. Full-universe PIT accepted rows 0; historical per-session ISIN continuity accepted 0; G0 BLOCKED_NOT_ESTABLISHED.
- Backtest NOT_RUN.

## 7. Controls
No new NSE download, scraping, endpoint probing, external contact, institutional application, simulation, backtest, workflow dispatch, production edit, merge or spend. Existing Library MII payloads and dated Security_File objects were read/materialized and analyzed; no source files altered. ₹0.
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and separate GCR unchanged. UNKNOWN is neither PASS nor FAIL.

## 8. Next admissible action
Keep the structural population PASS but keep per-file receipt UNKNOWN. Seek only already-retained official report-card/download response evidence for historical 19/20-Nov variants. For PIT, require an official symbol-change notice/corporate action for SHUKRAMED and an authoritative explanation of BRAHMVIRAT series divergence; do not infer identity from symbol alone. Preserve MII PrtdToTrad 0/1 and DelFlg raw values without semantic conversion.
