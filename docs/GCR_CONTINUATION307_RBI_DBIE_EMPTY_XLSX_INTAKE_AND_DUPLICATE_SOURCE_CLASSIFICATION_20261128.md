# GCR Continuation 307 — RBI DBIE empty XLSX intake / source classification
Date: 28-Nov-2026 (Asia/Kolkata)

## Preflight / duplicate prevention
- Re-read current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry, immutable 63-country Q2-2026 matrix, Library Mother File Continuations 1–53 and C306/C289.
- Exact Library item Daily Interbank Forex Rates (USD vis-a-vis INR)(1).xlsx, file id file_00000000bb648211b164e248f8375c0d, 5,302 bytes, was materialized read-only. No Library mutation or duplicate upload.
- Existing RBI TXT file id file_00000000f4b4821193a69ca2c222f1bc was used only as the already audited comparison identity; no re-scan or modification.

## Exact XLSX inspection
- Workbook has one sheet: Forex Rates; dimensions 11 rows × 5 columns.
- Visible content contains RBI source label, Forex Rates (United States Dollars), Data available from August 2000, Figures in Rs., and a Date heading.
- No date observations or numeric rate records exist in the workbook; the only row after Date is a dash marker.
- SHA-256: 7d730c669776fdabb6ca63a1b6ce299a9da80bd0ef7599649e9445bb658741ad.
- No rate rows, date range, coverage or daily values can be claimed from this XLSX.

## Comparison with existing TXT (metadata only)
- Separate Library TXT is the substantive file audited in C289: 348,819 bytes; 6,330 dates; 08-Aug-2000 to 31-Jul-2026; SHA-256 ac8cbec57bc8c87b2c4cacd5a02f68620e44672f488bd711fd0f81565ca6bf1c.
- C289 data-quality findings remain unchanged: High < Low in 6,017/6,124 complete OHLC rows; 140 Open/Close out-of-range rows; anomalous 21-Mar-2016 Open 3,355.7300; 206 rows with dashes/missing rates; latest date 31-Jul-2026.
- Empty XLSX is not a second independent history file or a refreshed export and adds no coverage.

## Decision
- XLSX: INTAKE_METADATA_ONLY / NO_OBSERVATIONS / NOT_DATASET.
- TXT: prior RAW_INTEGRITY_PASS; quality and current-tail gates remain BLOCKED/PARTIAL as per C289.
- No merge, dedup, repair, date inference, OHLC creation, current-data claim or GCR ingestion.
- Do not re-upload the empty XLSX. Retain only as provenance/failed-export evidence; removal only on explicit user request.
- No country matrix edit: source-intake artefact classification only.

## Next admissible action
- A fresh RBI DBIE export must be manually downloaded through the official portal and verified to contain actual rows and a date tail newer than 31-Jul-2026 before hashing/auditing.
- Do not automate DBIE acquisition without explicit official permission; do not treat the empty XLSX as an updated dataset.

## Invariants
₹0 spend; free official sources only; no external contact; no duplicate Library upload; no CCIL scraping; no unapproved RBI automation; no synthetic rows or silent corrections. UNKNOWN is neither PASS nor FAIL. CORE-672 (56×12), Engines A–E, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, IPO-PLX V2.0 and production logic unchanged.

## Sources
- Library XLSX file id: file_00000000bb648211b164e248f8375c0d.
- Library TXT file id: file_00000000f4b4821193a69ca2c222f1bc.
- Official DBIE context: https://dbieold.rbi.org.in/DBIE/doc/Frequently%20Asked%20Questions%20-%20DBIE.pdf and https://dbieold.rbi.org.in/DBIE/doc/Brochure%20on%20DBIE%20-2022%20English.pdf.