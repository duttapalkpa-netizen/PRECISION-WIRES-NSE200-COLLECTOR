# GCR Continuation 438 — Peru Official Evidence Gap & Product-Level Recovery Audit
Date: 2026-12-03

## Decision
**C438 SOURCE-RECORD AUDIT COMPLETED; PRODUCT-LEVEL CLASSIFICATION REMAINS BLOCKED.** Four C435 bilateral source workbooks were directly inspected. The 14 affected directional rows are present in the expected paired value and quantity workbooks, but every relevant HS Description cell is blank (0/14 populated). No product identity can be inferred from the tariff label or HS6 prefix.

## Scope
- Import Value and Quantity, FY2026-27 Apr–Sep.
- Export Value and Quantity, FY2026-27 Apr–Sep.
- Five Import exception rows and nine Export exception rows; 12 distinct Indian ITC(HS) HS8 codes.
- No redistribution, imputation, or inference from neighboring HS codes.

## Source-file QA and recalculated amounts
| Direction | Relevant rows | USD total | Quantity handling |
|---|---:|---:|---|
| Import | 5 | 5,541,173 | Native units retained (KGS/NOS) |
| Export | 9 | 1,369,170 | Native units retained (KGS/NOS) |
| Total | 14 | 6,910,343 | Not aggregated across incompatible units |

All 14 relevant source rows have blank HS Description in both the corresponding value and quantity file. Exact code values and quantities are in the attached workbook. These are India-reported bilateral source observations, not company-level exposure or investment signals.

## DGCIS current-version evidence gate
1. The official DGCIS ITC-HS 2022 full PDF is available and states effective from 1 April 2022.
2. The official DGCIS classification page exposes 2003, 2007, 2012, 2017 and 2022 editions.
3. The legacy 8-digit lookup page exposes a year selector and commodity-code search interface.
4. A DGCIS 2024-25 report mentions a 99-chapter “ITCHS Revision 2024” with insertions, deletions and modifications. This is evidence that a 2024 revision exists, but it is not itself the complete line-level directory.
5. A separate downloadable FY2026-27 master 8-digit directory, version ID and effective date were not obtained. DGFT Notifications 24/2026-27 and 26/2026-27 amend specific import/export policy schedules under ITC(HS) 2022; they are not a complete master tariff directory.
6. The 2022 base PDF does not contain searchable text for several affected codes introduced or amended later, including 08119092, 13021921, 84219910 and 29333999. Do not use the old base schedule as proof of their current line-level descriptions.

## SUNAT classification-resolution evidence gate
SUNAT's official tariff-classification guidance says the national subheading is ten digits and classification depends on the actual good's commercial/technical name, identifying characteristics, components, use, graphic information and presentation. SUNAT provides a classification-resolution search by description and instructs users to compare the product characteristics in any found resolution with the product being researched.

The official resolution search endpoint linked by SUNAT could not be queried through the available retrieval path in this audit. Therefore:
- No assertion is made that no matching classification resolution exists.
- No resolution is marked as searched-and-not-found.
- The next search must use actual commercial descriptions and specifications, not merely Indian residual HS labels.

## Product-level search protocol prepared
- Blueberries/Vaccinium; Camu Camu.
- Withania somnifera; Emblica officinalis; other botanical extracts.
- Household RO membrane element; engine-filter element; other filtration parts.
- Exact chemical names/CAS identifiers for 29242999 and 29333999.
- Polymer/type/use/presentation for 39232999.
- Exact AC machine/component/function for 84159090.

For chemical products, exact molecule/CAS, composition, concentration and use are needed. For machinery/parts, actual function and compatibility are required. Generic “Other” labels are not sufficient.

## Acceptance matrix
| Gate | C438 result |
|---|---|
| Four source files inspected | COMPLETED |
| Pair QA / exception row recovery | 14/14 rows recovered |
| Source description completeness | 0/14 populated |
| SUNAT resolution portal identified | COMPLETED |
| SUNAT resolution result-level search | PENDING actual product descriptions |
| DGCIS FY2026-27 full directory/version | NOT VERIFIED |
| Official India–Peru bilateral concordance | NOT LOCATED |
| Certified one-to-one mapping | 0/14 |
| Peru parent | BLOCKED / NOT_ACCEPTED |
| GCR Peru | NOT_COMPLETE / NOT_CERTIFIED |

## Next required action
Obtain item-level commercial invoice descriptions, packing-list descriptions, product specifications, CAS details or equivalent official customs line data for the 14 rows. Then run SUNAT's resolution search by those descriptions and compare characteristics. In parallel, obtain the official DGCIS 2024/2026 8-digit schedule and its version/effective-date evidence. Ask SUNAT only for the irreducible unresolved products after this evidence recovery; no contact was made in C438.

## Controls
₹0 research spend. Fixed 63-country cohort unchanged. PRECISION-WIRES V11.3 production selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. UNKNOWN is neither PASS nor FAIL. No trade value was redistributed; no issuer exposure, country rank or stock signal was generated.

## Official sources
- SUNAT classification guidance: https://www.sunat.gob.pe/customsinformation/tariffclasification/index.html
- SUNAT DESPA-PE.00.09 Version 5: https://www.sunat.gob.pe/legislacion/procedim/despacho/procAsociados/despa-pe.00.09.htm
- DGCIS ITC-HS 2022 PDF: https://old.dgciskol.gov.in/Writereaddata/Downloads/ITC-HS_2022.pdf
- DGCIS ITC-HS editions page: https://old.dgciskol.gov.in/Itchs.aspx
- DGCIS 8-digit lookup: https://old.dgciskol.gov.in/Display8DigitCode.aspx
- DGCIS 2024-25 report: https://www.dgciskol.gov.in/writereaddata/Downloads/20260227120851IT%20REPORT_2024_25_Final.pdf
- DGFT Notification 24/2026-27: https://egazette.gov.in/WriteReadData/2026/274921.pdf
- DGFT Notification 26/2026-27: https://apeda.gov.in/sites/default/files/dgft_notifications/26_2026_27_Notification.pdf
- Department of Commerce TradeStat Help: https://tradestat.commerce.gov.in/meidb/help

## Attached audit workbook
- `PERU_C438_OFFICIAL_EVIDENCE_GAP_AND_PRODUCT_LEVEL_RECOVERY_AUDIT.xlsx` (generated as a conversation attachment; SHA-256 `4fd203bf77ac3765176b23a801ac3a5c324650a0e45a6baa41deddbbdf85975e`).
