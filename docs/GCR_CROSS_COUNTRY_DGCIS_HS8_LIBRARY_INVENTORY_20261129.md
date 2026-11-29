# GCR Cross-Country DGCIS HS8 Library Inventory — 29 November 2026

## Scope
Inspected the Library root and `/DGCIS HS8` folder, then opened the raw bytes of the 20 additional CSVs numbered DGCIS_DATA (6) through (25), beyond the Peru-specific DGCIS_DATA (1)–(5) set. These form ten annual value/quantity file pairs. The files were not assumed to represent ten countries: partner-country and trade-direction metadata are absent from their headers.

## Inventory and pairwise checks
| Value / Quantity pair | Data rows in each file | Distinct HS8 codes | Repeated rows beyond first occurrence | All codes eight digits | Value/quantity HS8+description sequence matches |
|---|---:|---:|---:|---|---|
| 6 / 7 | 9,957 | 5,298 | 4,659 | PASS | PASS |
| 8 / 9 | 25,527 | 8,029 | 17,498 | PASS | PASS |
| 10 / 11 | 2,982 | 2,241 | 741 | PASS | PASS |
| 12 / 13 | 18,081 | 7,667 | 10,414 | PASS | PASS |
| 14 / 15 | 11,205 | 8,147 | 3,058 | PASS | PASS |
| 16 / 17 | 24,311 | 7,688 | 16,623 | PASS | PASS |
| 18 / 19 | 10,551 | 5,091 | 5,460 | PASS | PASS |
| 20 / 21 | 22,236 | 6,756 | 15,480 | PASS | PASS |
| 22 / 23 | 6,842 | 6,082 | 760 | PASS | PASS |
| 24 / 25 | 21,005 | 7,224 | 13,781 | PASS | PASS |
| **Total** | **152,697** | — | — | — | **10/10 pairs PASS** |

The row count is the number of non-total data rows in each file. Each value file has HS Code, HS Description, annual INR crore and USD million columns. Each quantity file has HS Code, HS Description, Unit Name and annual quantity. Pairwise HS Code + description row sequences match exactly.

## Critical limitations and QA flags
1. None of DGCIS_DATA (6)–(25) contains a Country Name, trade partner, import/export direction, source filter, or download metadata column. Therefore partner-country identities and whether each pair is India export or India import cannot be assigned from these raw CSVs. Do not infer countries from product mix, values, row count, or sequence number.
2. All HS Code strings in these 20 files are eight characters. However, the HS8 field is not unique within a file: 741 to 17,498 repeated occurrences beyond first appearance per file. The same HS8 and description can recur with different values. This is a material grain/key issue. Do not deduplicate or sum repeated records until the missing grouping dimension and source report grain are established.
3. The exact pairwise match of HS Code + description sequences proves the value and quantity files are aligned row-for-row, but does not prove unique HS8 grain, country identity, or direction.
4. Library contains repeated copies in root and `/DGCIS HS8`, and duplicate-suffixed filenames such as `(1)`. These should be fingerprinted and de-duplicated at the file-object level before treating copies as new acquisitions.
5. The Peru files DGCIS_DATA (1)–(5) remain separately identified as Peru from their Country Name column and are not conflated with this additional batch.

## Required next action
Obtain a source-side mapping for each pair 6/7 through 24/25: selected partner country, trade direction (India export or import), FY/vintage, report type, and extraction timestamp/filter evidence. Prefer a portal screenshot/export metadata or a small companion manifest supplied with the files. Then inspect why duplicate HS8 rows occur and identify the true record grain before any aggregation or issuer mapping.

## Status
- Additional raw files located: 20/20.
- Annual value/quantity pairing and row-sequence alignment: 10/10 PASS.
- HS8 string width: PASS.
- Unique HS8 key / row grain: UNKNOWN / QA HOLD due repeated HS8 rows.
- Country identity: UNKNOWN.
- Import/export direction: UNKNOWN.
- Source vintage/provenance: PARTIAL / UNKNOWN.
- NSE issuer exposure mapping: NOT STARTED.
- No production workflow, BOP cohort, country matrix, CORE-672, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, or IPO-PLX V2.0 changes. Research spend ₹0; free/official sources only.
