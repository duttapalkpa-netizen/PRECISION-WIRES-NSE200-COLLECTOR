# GCR Continuation 464 — Research Verification 84 Part 1: Peru unit mismatch triage
Date: 2026-12-06 (Asia/Kolkata)
Scope: Offline row-level triage of the 28 Export and 1 Import unit mismatches in the already audited V3 workbook. No new unit is asserted as correct; no conversion or source mutation. ₹0.

## 1. Source and integrity
- Source workbook: `PERU_FY2025-26_GCR_HS8_MAPPED_V3_AND_ISSUER_BRIDGE.xlsx`.
- Source workbook SHA-256: `c1ea952c0e064d28b4e0994e20aac7cab4ba40b4ac3a099a2ef775850ad5d86d`.
- Reused the existing `EXPORT_EXCEPTIONS` and `IMPORT_EXCEPTIONS` tabs; no annual pair QA rerun.
- Unit triage CSV: `PERU_FY2025-26_UNIT_MISMATCH_TRIAGE_C463_20261206.csv`.
- CSV SHA-256: `bf74873354615a85f054a674f682d8a9a09e58f0b9a307ce8a61b5024ae1df31`.

## 2. Unit mismatches, ranked by value

| Direction | HS8 | Source unit | Mapping unit | USD |
|---|---|---|---|---:|
| EXPORT | 73082011 | KGS | NOS | 5,400,719 |
| EXPORT | 73239390 | KGS | NOS | 1,101,415 |
| EXPORT | 85353090 | KGS | NOS | 522,378 |
| EXPORT | 94049000 | KG | KGS | 458,608 |
| EXPORT | 84329090 | KGS | NOS | 60,086 |
| EXPORT | 90319000 | KGS | NOS | 51,339 |
| EXPORT | 82055930 | KGS | NOS | 43,205 |
| EXPORT | 73089010 | KGS | NOS | 37,267 |
| EXPORT | 90049090 | KGS | NOS | 29,086 |
| EXPORT | 82089090 | KGS | NOS | 28,760 |
| EXPORT | 85381090 | NOS | KGS | 25,390 |
| EXPORT | 84839000 | KGS | NOS | 20,270 |
| EXPORT | 73239990 | KGS | NOS | 18,195 |
| EXPORT | 82052000 | KGS | NOS | 4,305 |
| EXPORT | 83017000 | KGS | NOS | 3,863 |
| EXPORT | 82053000 | KGS | NOS | 3,322 |
| EXPORT | 82051000 | KGS | NOS | 2,854 |
| EXPORT | 82055920 | KGS | NOS | 2,590 |
| EXPORT | 84186100 | KGS | NOS | 949 |
| EXPORT | 85372000 | NOS | KGS | 582 |
| EXPORT | 90311000 | KGS | NOS | 462 |
| EXPORT | 83014010 | KGS | NOS | 350 |
| EXPORT | 83014090 | KGS | NOS | 265 |
| EXPORT | 82054000 | KGS | NOS | 233 |
| EXPORT | 73239190 | KGS | NOS | 100 |
| IMPORT | 90319000 | KGS | NOS | 72 |
| EXPORT | 85321000 | KGS | NOS | 42 |
| EXPORT | 85189000 | KGS | NOS | 20 |
| EXPORT | 83011000 | KGS | NOS | 14 |

- Export: 28 rows / USD7,816,669.
- Import: 1 row / USD72.
- Combined mismatch exposure: USD7,816,741.
- HS73082011 alone accounts for USD5,400,719; source says KGS, mapping says NOS. This is a priority for official source adjudication, not a resolved unit.

## 3. Separate blockers — not included in the 29 unit mismatches
- Export original code 3049900: USD303,465; unresolved 7-digit source code; do not pad to 8 digits.
- Export HS90278930: USD563; mapping unit missing; do not impute.
- These two rows are not counted as UNIT_MISMATCH rows.

## 4. Status and Devil's Advocate
- The 29 rows are a verified inventory of disagreement between source Unit Name and FY25-26 mapping ITCHS Unit, not proof that either side is correct.
- KG and KGS may be equivalent labels in some contexts, but no normalization is admitted without a source/version rule. KGS and NOS are not interchangeable.
- HS73082011 tower/towers description has OCR O/0 variants; that does not settle the unit.
- The original source unit and mapping unit must remain separate fields. No quantity conversion, aggregation or corrected unit is authorized.
- Bounded status: inventory/triage PASS; official unit adjudication UNKNOWN / NOT_DONE. Peru mapping remains PARTIAL; parent PER remains BLOCKED / NOT_ACCEPTED.

## 5. Next exact work
1. Obtain the official FY25-26 DGCIS source data / product-unit metadata and matching QE/PC mapping vintage with source URL, date, version and raw hash.
2. Compare the unit for HS73082011 first, then the next highest-value rows; require code-specific evidence rather than assumptions from product names.
3. Resolve KG vs KGS label semantics separately from true mass-vs-count mismatches.
4. Keep the 7-digit 3049900 and missing-unit HS90278930 as separate exception classes.
5. Do not rerun pair QA or change the annual values.

## 6. Invariants
₹0; official/free sources only; no paid APIs, external contact, synthetic data, guessed conversions, source edits or fabricated timestamps. Fixed 63 unchanged. UNKNOWN neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E and IPO-PLX V2.0 unchanged. No PR merge or production integration.
