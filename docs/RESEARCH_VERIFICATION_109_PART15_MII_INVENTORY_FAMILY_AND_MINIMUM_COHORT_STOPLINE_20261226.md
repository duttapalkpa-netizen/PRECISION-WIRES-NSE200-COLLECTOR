# PRECISION-WIRES V11.3 — Research Verification 109, Part-15
**Date:** 26-Dec-2026 (Asia/Kolkata)
**Priority:** 100/100 — evidence-family reconciliation and smallest-cohort admission stopline

**Decision:** PART15_LEDGER_PREFLIGHT_PASS__MII_INVENTORY_ARITHMETIC_PASS_WITHIN_SCOPE__RAW_SESSION_FAMILY_CROSSWALK_UNKNOWN__PIT_ISIN_G0_BLOCKED__NO_BACKTEST

## 1. Mandatory GitHub preflight and no-repeat control
- Repository: `duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR`; default branch: `main`.
- Latest main commit at preflight: `c48b3ab81c067ce033d8f1fc3ea93dae88d3de1e` (25-Dec-2026 18:15:26Z).
- Master Continuity Acceptance Ledger fetched from main; current blob SHA-1: `2676e3da527b4c8d088d22f8a2ab5125b7ffd5d4`.
- Reused the existing Part-86 MII inventory reconciliation and Part-89 permission adjudication embedded in the current ledger, Part-89 QA, Part-23 permission/source boundary record, Part-34 identity evidence, and Part-27 MII field-semantics boundary. No prior raw-file, schema, hash, crosswalk, PIT or code PASS was rerun.
- PASS tasks excluded. This part is a bounded ledger/source-family reconciliation only.

## 2. Exact inventory-family reconciliation
The current Master Ledger records two different evidence families:
1. **Broader canonical raw-session inventory (Part-23):** 198/200; missing 2026-02-01 and 2026-11-08.
2. **MII-specific 200-session inventory (Part-86):** 52 archive-member dates + 3 prior-direct MII dates + 145 missing dates = 200.

Part-89 QA explicitly records that these may be different artifact families and that no row-level artifact-family × date crosswalk was found in the inspected evidence. The two denominators therefore MUST NOT be combined.

### MII-specific inventory arithmetic
| Component | Dates | Evidence status |
|---|---:|---|
| Archive-member dates | 52 | Archive/CRC PASS reported; MII variant receipt missing |
| Prior-direct MII dates | 3 | SHA values recorded; byte counts/receipts/publication vintage and fresh raw-byte rehash incomplete |
| Missing MII dates | 145 | No bytes, SHA, gzip test or receipt |
| Total | 200 | Arithmetic and register consistency PASS only |

The 145-date register is recorded as 145 unique dates and filenames, matching the MII missing-date set. This is not proof of 145 downloadable files or data acceptance. The 20-Nov-2026 prior-direct SHA is historical evidence only; it is not newly rehashed here. 19-Nov-2026 remains missing in the MII inventory.

### Cross-family disposition
- MII inventory arithmetic: PASS within the MII-specific register only.
- Broader raw-session completeness: UNKNOWN.
- Artifact-family × date crosswalk: NOT FOUND / UNKNOWN.
- Global 200-session source completeness: NOT ACCEPTED.
- No denominator substitution, date relabelling, or silent union is permitted.

## 3. Smallest-cohort gate — evidence boundary
Existing identity anchors are not equivalent to dated PIT membership:
- SHUKRAMED anchor ISIN: `INE551C01044`; exact date-aligned 19/20-Nov MII row not verified.
- BRAHMVIRAT anchor ISIN: `INE467D01017`; exact date-aligned 19/20-Nov MII row and historical series continuity not verified.
- 20-Nov identity snapshot: 48,153 × 120 prior-accepted dimensions; reused, not rehashed.
- Accepted PIT active/eligible rows: 0.
- Accepted historical per-session ISIN continuity: 0.
- Complete PIT Decision Ledger: NOT BUILT / BLOCKED.
- MII PrtdToTrad generic values and DelFlg semantics remain UNKNOWN except the narrowly documented BSE-exclusive value-2 boundary; no status inference is made.

## 4. Permission and execution boundary
The prior record does not establish a project-specific lawful basis for downstream use of the relevant NSE data. This part does not pursue an institutional application, external contact, or a permission request as a prerequisite. No NSE download, restricted access, endpoint probing, raw MII processing, simulation, workflow dispatch or backtest was performed. Without independently established admissibility for the retained source and intended use, data-dependent acceptance remains BLOCKED.

## 5. Acceptance register
| Check | Result |
|---|---|
| Current main Ledger read-back | PASS |
| Latest main commit identification | PASS |
| Part-86 MII arithmetic (55 + 145 = 200) | PASS — MII scope only |
| Part-89 family non-conflation guard | PASS — preserve separation |
| Global raw-session completeness | UNKNOWN |
| 145 missing MII raw payloads / receipts / hashes | BLOCKED |
| MII variant identity for 52 archive members | UNKNOWN |
| 19-Nov-2026 raw MII | BLOCKED / NOT LOCATED |
| 20-Nov raw-byte rehash and receipt | NOT_DONE |
| SHUKRAMED/BRAHMVIRAT date-aligned PIT rows | UNKNOWN |
| PIT accepted rows | 0 |
| Historical per-session ISIN accepted | 0 |
| G0/data-use admissibility | BLOCKED / NOT ESTABLISHED |
| Fixed Rolling Backtest | NOT_RUN |
| Matured H+1/H+3/H+5 and 2%–20% capture | NOT_VALIDATED |

## 6. Invariants
₹0. No paid APIs, no external contact, no institutional-permission route, no synthetic data, no guessed mapping, no fabricated timestamps, no forward-fill, no look-ahead, no unsupported source promotion. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and GCR unchanged. UNKNOWN is neither PASS nor FAIL.

**Final decision:** This part closes the inventory-family interpretation only. It does not accept new raw NSE data, PIT membership, ISIN continuity, backtest results or performance metrics.


### Part-16 correction addendum — 19-Nov payload existence vs PIT admission (26-Dec-2026)
- The earlier phrase “19-Nov-2026 remains missing” is superseded and must not be read as “no physical bytes exist.”
- Part-91 already records four 19/20-Nov date-by-empirical-variant MII payloads with prior GZIP, 120-column schema, composite-key and identity QA PASS. Part-98 establishes that the exact NSE All Reports population label for each retained file is UNKNOWN because original per-file receipts/response metadata were not retained.
- Correct 19-Nov disposition: raw payloads FOUND; integrity/schema QA PASS (reused); official population provenance UNKNOWN; date-by-population PIT admission BLOCKED.
- Accordingly, the 145-date MII register should be described as 145 unresolved/unaccepted register dates. The evidence does not support the claim that all 145 are physically absent; 19-Nov is a confirmed counterexample.
- Do not change the 52 + 3 + 145 register arithmetic, promote any PIT row, or assign smaller/larger variants to official report labels from size/row count/status distribution. The family/date/label crosswalk remains UNKNOWN.
- Superseding report: `docs/RESEARCH_VERIFICATION_109_PART16_MII_PAYLOAD_EXISTENCE_VS_ADMISSION_RECONCILIATION_20261226.md`; commit `fdfeea000100d7a55a8b48b2d6018e301294fe25`.
- Superseding QA: `qa/results/part16_mii_payload_existence_vs_admission_reconciliation_20261226.json`; commit `dd9313575fd43d448fe42ea20feab439384e5c2b`.
