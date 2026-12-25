# GCR Continuation 432 — Research Verification 78 Part 5: Peru Import HS8 Value provisional receipt gate
Date: 2026-12-03 (Asia/Kolkata)
Scope: Fixed-63 Peru HS8 × Indian listed-issuer comparison. ₹0; official/free evidence only.

## Decision
A user-supplied metadata record was received for `peru_import_hs8_value_fy25_26_raw.csv`. It is recorded as a PROVISIONAL RECEIPT DESCRIPTION ONLY. The actual CSV is not present in the current conversation attachments or Library search results; the SHA-256 field is a placeholder, not a digest. No bytes, rows, totals, or hash are admitted. Peru parent gate remains BLOCKED / NOT_ACCEPTED.

## 1. Supplied metadata (verbatim meaning, not independently verified)
- Dataset: Peru Import — HS8 Value.
- Extraction timestamp: 2026-12-03T11:31:00Z.
- Stated source: SUNAT Peru / UN Comtrade (the precise originating endpoint and dataset identifier are not distinguished).
- Reporter: Peru (PER / 604); flow: Import; monthly; FY2025-26 (Apr-2025–Mar-2026); HS8 aggregated from 10-digit NANDINA; partner World / All Partners.
- Currency: USD; valuation: CIF (and FOB if available); volume unit: net weight KG.
- Claimed filename: `peru_import_hs8_value_fy25_26_raw.csv`; claimed byte size 1,048,576.
- SHA-256 supplied: literal placeholder `<exact_sha256_hash_of_original_bytes>`; this is not a valid checksum.

## 2. Library and continuity checks
- Searched current conversation and Library for the exact filename and metadata; no matching CSV was returned.
- Existing Peru V3 workbook and its source inventory are pre-existing separate artifacts. The prior source inventory names Import Value raw as `Peru_IMPORT_HS8_2025-26_Value_INR_USD.xlsx`, not this CSV. Do not merge, overwrite, or classify the new CSV as the same source.
- Re-fetched the current Master Continuity Ledger, GCR Priority Queue and Historical Task Registry. C431 remains the latest completed bounded audit; PER remains active highest-priority task. No country switch authorized.

## 3. Scope and comparability boundary
- Reporter Peru + Import + Partner World measures Peru's imports from the world. It is not India's imports from Peru and does not by itself establish exposure of Indian listed issuers.
- For India-facing Peru sourcing exposure, obtain a separate reporter-India import/partner-Peru extract, or reporter-Peru export/partner-India extract, with matching HS nomenclature and period.
- “SUNAT Peru / UN Comtrade” must be resolved to the exact originating portal/API, dataset/table, retrieval endpoint and source revision. If HS8 is derived from 10-digit NANDINA, preserve the original 10-digit records and an explicit documented aggregation crosswalk; do not silently assume code equivalence.
- CIF and FOB must remain separate measures. Net-weight KG is distinct from supplementary quantities and must not be summed with other units.
- A claimed byte size of exactly 1,048,576 does not prove completeness; validate the actual byte count, file structure, row coverage, all 12 months, partner/country filters, duplicate keys, encoding and numeric parse after upload.

## 4. Acceptance gates
1. Upload the original CSV bytes with the exact original filename.
2. Provide the actual 64-character SHA-256 calculated from those exact bytes; replace the placeholder.
3. Provide precise source provenance (SUNAT or UN Comtrade, exact URL/API/table/dataset ID, retrieval method, source revision/vintage).
4. Confirm whether values are CIF, FOB or both, and provide exact column/field definitions and USD units.
5. Preserve original 10-digit NANDINA codes and provide the official HS8 aggregation crosswalk/version.
6. Validate Apr-2025 through Mar-2026 coverage, partner World, duplicate HS8-month keys, missing values and reconciliation against official totals.
7. Separately capture India↔Peru bilateral trade evidence before assigning any Indian issuer exposure.

## 5. Status
- Metadata received: YES (user-supplied; not independently verified).
- Raw file in Library/current attachments: NOT_FOUND.
- Byte count and SHA-256: NOT_VERIFIED.
- Data parsing/12-month coverage: NOT_DONE.
- Source vintage/mapping: NOT_ESTABLISHED.
- India bilateral exposure from this file: NOT_SUPPORTED by its stated reporter/flow/partner filters.
- Peru parent task: BLOCKED / NOT_ACCEPTED.
- Fixed-63 comparable matrix, normalized 40/25/20/10/5 composite, issuer materiality and synchronized market response: NOT_COMPUTED / NOT_CERTIFIED.
- GCR: NOT_COMPLETE; no country rank or stock signal.

## 6. Invariants
₹0; free official sources only; no inferred hash, synthetic data, silent CIF/FOB blending, silent NANDINA→HS8 mapping, unit mixing, unsupported issuer attribution or duplicate overwrite. Fixed 63-country cohort unchanged. UNKNOWN is neither PASS nor FAIL. CORE-672 (56×12), Engines A–E, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE and IPO-PLX V2.0 unchanged. No workflow dispatch or production integration.
