# GCR Continuation 407 — Pakistan IR (PAK) four-file FY2025-26 HS8 trade, policy and issuer gate
Date: 2026-12-03 (Asia/Kolkata)
Period: FY2025-26
Fixed cohort: 63 countries; denominator unchanged.

## 1. Preflight and duplicate prevention
- Reopened current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry and fixed-63 manifest after C404–C406.
- Moldova path check, North Macedonia audit and Montenegro path check were reused; no repeat.
- Pakistan (PAK) was the next NOT_INVENTORIED country. Four exact country files were found under /Pakistan IR.

## 2. Library files and raw-byte integrity
| Direction | File | Rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import Value | IMPORT_VALUE_2025-26.xlsx | 4 | 6,987 | 7ec9d69c3dbda726c4f97ccf0b28ad368b318ee6421fa7494438becd6fc5618e |
| Import Quantity | IMPORT_QUANTITY_2025-26.xlsx | 4 | 6,977 | 3cd98c03c152783983ef0a21d6d4765fd0c4f02ae7743ba1b74e4735e304add3 |
| Export Value | EXPORT_VALUE_2025-26.xlsx | 460 | 32,060 | 86282dabb2a606ea36d19150983aa3a1143b3ef0a2cbd429338664f0bc3c334d |
| Export Quantity | EXPORT_QUANTITY_2025-26.xlsx | 460 | 29,420 | 7df643e75d3079d3af2f45497ff86b7e19a6f35af8a33a7a3a910304d61e995b |

## 3. Pairing and strict-HS8 QA
- Import value/quantity exact ordered HS-string, description and country sequence: 4/4. Export: 460/460. Zero unmatched, duplicates, blank descriptions or country-label mismatches.
- Strict numeric HS8: Import 4/4 PASS; Export 455/460 PARTIAL. Five non8 export strings retained unchanged; no padding or fuzzy matching.
- Quantity units: Import 4 KGS, no blanks. Export 429 KGS, 25 NOS, 3 MTR, 1 PRS, 2 blank Unit Name values.
- Import data contains four HS8 lines only; no claim that this is a comprehensive full import basket.

## 4. FY2025-26 annual values
| Direction | USD |
|---|---:|
| India imports from Pakistan IR | 68,520 |
| India exports to Pakistan IR | 258,147,631 |
| Combined | 258,216,151 |

Export non8 codes total USD586,653:
- 7129030 dehydrated garlic flakes USD22,927
- 2023000 frozen boneless bovine meat USD91,471
- 5061019 bones / horn-cores treated with acid USD43,992
- 7132090 other chana USD348,924
- 9093129 other cumin seeds USD79,339

These codes are not padded and are excluded from strict-HS8 rankings.

## 5. Largest strict-HS8 exports to Pakistan
| HS8 | Product | USD |
|---|---|---:|
| 30024129 | Other vaccines / biologicals (source description: “OTHER”) | 65,587,567 |
| 30049057 | Other anti-tubercular drugs | 18,322,621 |
| 29420090 | Other organic compounds | 12,392,002 |
| 29333990 | Other pyridine compounds | 10,989,917 |
| 30024111 | Cholera and typhoid vaccines | 10,024,359 |
| 29419090 | Other antibiotics | 7,264,191 |
| 27101953 | Grade MV2 petroleum product | 7,240,144 |
| 30024115 | Tuberculosis vaccines | 6,355,694 |
| 29349990 | Other heterocyclic compounds | 6,216,356 |
| 30043110 | Insulin injection | 6,046,184 |
| 17019990 | Other refined sugar | 5,948,759 |
| 29339990 | Other heterocyclic compounds | 5,859,331 |

The export basket is led by vaccines/biologicals, anti-tubercular medicines, antibiotics, insulin and other pharmaceutical/organic-chemical lines. This aligns with official Government of India trade disclosures for May–October 2025: drug formulations/biologicals INR673.84 crore and bulk drugs/drug intermediates INR148.52 crore; all exports INR1,037.78 crore and imports INR0.57 crore. This is a separate six-month benchmark, not a direct full-year reconciliation. Source: https://www.commerce.gov.in/wp-content/uploads/2026/02/2668.pdf.

## 6. Critical policy / legal gate
- Government of India stated that Pakistan unilaterally suspended bilateral trade in August 2019, with only therapeutic products permitted under Pakistan's September 2019 relaxation. Source: https://sansad.in/getFile/loksabhaquestions/annex/1715/AS61.pdf?source=pqals#page=2.
- On 2 May 2025, DGFT Notification 06/2025-26 prohibited direct or indirect import/transit into India of all goods originating in or exported from Pakistan, effective immediately until further orders. Source: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2126458&lang=2&reg=48.
- Therefore the workbook's FY25-26 import total USD68,520 cannot be interpreted as a permitted post-ban flow. The workbook is annual and does not provide monthly transaction dates; the value could be pre-ban April or reflect a data/provenance issue. Do not infer timing, violation, or exemption without transaction-level dates and legal authorization.

## 7. Listed Indian issuer linkage
- No named exporter, invoice, consignee, importer or shipment counterparty is present in the four workbooks.
- Pharmaceutical and vaccine products dominate the export basket, but the reviewed evidence does not allocate the Pakistan-bound HS8 values to a specific listed Indian pharma issuer. Do not assign Sun Pharma, Cipla, Dr Reddy's, Zydus, Lupin or any other company without exporter-level evidence.
- Exact listed issuer-to-HS8 attribution = NOT_ESTABLISHED. No company revenue, order book, profit, investment or stock signal inferred.

## 8. Provenance / acceptance matrix
| Gate | Result | Reason |
|---|---|---|
| Four Library files found | PASS | Four separate value/quantity files |
| Import pair | PASS | 4/4 exact |
| Export pair | PASS | 460/460 exact |
| Import strict HS8 | PASS | 4/4 |
| Export strict HS8 | PARTIAL | 455/460; five non8 exceptions |
| Blank descriptions / country labels | PASS | Zero |
| Blank quantity units | PARTIAL | 2 export |
| Source receipt/filter/query parameters | UNKNOWN | Not present |
| Extraction timestamp | UNKNOWN | No verifiable export receipt/timestamp in these files |
| Effective HS mapping vintage | UNKNOWN | Not supplied |
| Import legal timing gate | UNKNOWN / OPEN | Annual file lacks monthly transaction dates; May-2025 import ban |
| Listed issuer shipment attribution | NOT_ESTABLISHED | No exporter/consignee identifiers |
| Country FULL_PASS / GCR ranking / stock signal | NOT_AUTHORIZED | Policy, provenance, strict-HS8 and issuer gates remain open |

## 9. Next action
- Obtain month-wise import records/transaction dates to reconcile the USD68,520 annual import value with the 2-May-2025 import prohibition; do not presume post-ban trade.
- Obtain official source filter receipt, extraction timestamp, effective HS vintage and transaction-level exporter/consignee for pharmaceutical exports.
- Continue next fixed-63 NOT_INVENTORIED member after fresh preflight.

## 10. Constraints
₹0 spend; free official sources only; no external contact; no production integration or workflow dispatch. CORE-672, Engines A–E, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. UNKNOWN is neither PASS nor FAIL.
