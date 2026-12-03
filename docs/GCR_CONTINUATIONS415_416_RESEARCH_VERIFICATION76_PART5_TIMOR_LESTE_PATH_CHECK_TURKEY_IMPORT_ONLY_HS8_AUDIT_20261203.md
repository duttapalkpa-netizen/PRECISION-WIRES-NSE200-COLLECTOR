# Research Verification 76 Part 5 — C415 Timor-Leste path check and C416 Türkiye import-only HS8 audit
Date: 2026-12-03 (Asia/Kolkata)
Fixed cohort: 63 countries; denominator unchanged.

## 1. Preflight and queue
- Reopened current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry and fixed-63 manifest.
- C414 Tajikistan is recorded; no repeat of its pair QA or C240 BOP route.
- Next cohort members were TLS Timor-Leste and TUR Türkiye. Exact-name/semantic searches for Timor-Leste returned generic workbooks whose actual Country Name values were UK and Bahrain, not Timor-Leste; no Timor-Leste country file set or folder was identified in the inspected trade roots. TLS is recorded PATH_CHECKED only, not as no-trade.
- Türkiye had a country-labelled Import Value/Quantity pair; no Türkiye export value or quantity workbook was surfaced by exact title searches. The available import pair was audited without inventing the missing export leg.

## 2. C415 — Timor-Leste (TLS) bounded path check
- Country-specific title/semantic searches across Library did not identify a Timor-Leste import/export HS8 workbook set.
- Broad search hits were inspected and rejected where actual Country Name values were UK or Bahrain. No proxy rows were used.
- Status PATH_CHECKED only. This is not proof that no Timor-Leste trade exists or that no file could exist elsewhere in Library. Reopen only if a country-labelled file/folder or distinct source receipt appears.

## 3. C416 — Türkiye (TUR) import pair raw inventory
| Direction / layer | File | Rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import value | TURKEY_IMPORT_HS8_VALUE_INR_USD_2025-26_2026-12-02.xlsx | 3,111 | 619,859 | 9971762ed8bacf0d2023bbd6f5d19a75ff090f313a0138418c80b37a072aa21c |
| Import quantity | TURKEY_IMPORT_HS8_QUANTITY_2025-26_2026-12-02.xlsx | 3,111 | 351,378 | e78c295741ed19a8decbefe2dbfff52d0fba8d11223cb76db97f85ca6674e9da |

## 4. Türkiye import pair QA and FY25-26 coverage
- Both files contain 3,111 rows; all Country Name values are TURKEY.
- Exact HS-code source-cell matching: 3,111/3,111; zero unmatched, duplicate codes or nonblank description mismatches; zero country-label mismatches.
- Strict numeric HS8: 3,055/3,111; 56 source code values are non-eight-digit and retained unchanged. Eighteen descriptions are blank in both files. Four quantity Unit Name cells are blank/whitespace; other units are heterogeneous and not aggregated.
- Import value workbook contains all twelve FY2025-26 monthly USD columns (it also includes FY2026-27 columns, which were excluded). FY2025-26 workbook sum = USD2,342,298,363.
- Embassy of India Ankara / Department of Commerce reports FY2025-26 imports from Türkiye USD2,342.78m. The workbook is USD0.482m below the rounded official figure, a close aggregate reconciliation but not proof of source filter/vintage. Embassy's official principal import categories include crude petroleum, electric machinery/equipment, granite/natural stone, inorganic chemicals and industrial machinery for dairy.

## 5. Leading Türkiye import HS8 lines
| HS8 | Description | USD |
|---|---|---:|
| 27090010 | Crude petroleum | 351,104,320 |
| 84111200 | Turbo-jets, thrust >25 kN | 292,610,713 |
| 25151210 | Blocks of marble and travertine | 184,193,697 |
| 71081290 | Other unwrought gold | 84,575,424 |
| 27101971 | Base oil | 79,726,836 |
| 72042190 | Other stainless-steel waste and scrap | 66,769,576 |
| 28401900 | Other disodium tetraborates | 50,203,257 |
| 28362010 | Dense disodium carbonate | 45,861,617 |
| 84221100 | Household dishwashing machines | 41,710,412 |
| 31053000 | Diammonium hydrogenorthophosphate (DAP) | 33,486,452 |

The import-only dataset is relevant to energy, aerospace/aviation, natural stone, precious metals, stainless scrap and chemicals. No named Indian importer, refinery, airline, aircraft operator or manufacturer is included in the two files. These are sector exposure leads only; no listed issuer is assigned to a shipment or HS8 line.

## 6. Missing gates / acceptance matrix
| Gate | TLS | Türkiye |
|---|---|---|
| Country file discovery | PATH_CHECKED; no country files surfaced | Import pair found |
| Import value/quantity pairing | NOT_TESTED | PASS 3,111/3,111 |
| Export value/quantity pairing | NOT_TESTED | NOT_FOUND / NOT_TESTED |
| Strict HS8 | UNKNOWN | PARTIAL 3,055/3,111 |
| Description/unit quality | UNKNOWN | PARTIAL; 18 blank descriptions, 4 blank/whitespace units |
| Official aggregate cross-check | NOT_TESTED | Import total close to Embassy FY25-26 USD2,342.78m |
| Source filter/query receipt | UNKNOWN | UNKNOWN |
| Extraction timestamp | UNKNOWN | UNKNOWN |
| Effective HS mapping vintage | UNKNOWN | UNKNOWN |
| Listed issuer exact-HS8 attribution | NOT_ESTABLISHED | NOT_ESTABLISHED |
| Country FULL_PASS / GCR rank | NOT_AUTHORIZED | NOT_AUTHORIZED |

## 7. Next actions
1. TLS: reopen only on new country-labelled Library files/folder or a distinct official source receipt.
2. Türkiye: locate the missing export value and quantity files; obtain official filter receipt, extraction timestamp and HS mapping vintage; resolve 56 non8 codes, 18 blank descriptions and four blank units only with source evidence.
3. Continue fixed-63 queue with Tanzania (TZA), whose Library search surfaced import/export quantity files but no value pair yet; audit only exact source-supported layers and keep value gates UNKNOWN until matching value files are found.

## 8. Integrity and constraints
- Raw SHA-256 values computed from exact Library workbook bytes. No rows edited, codes padded or values imputed.
- FY2026-27 columns excluded from FY2025-26 sums.
- ₹0 spend; no paid APIs; no external contact; no workflow dispatch; no production integration.
- Fixed 63-country cohort unchanged. UNKNOWN is neither PASS nor FAIL.
