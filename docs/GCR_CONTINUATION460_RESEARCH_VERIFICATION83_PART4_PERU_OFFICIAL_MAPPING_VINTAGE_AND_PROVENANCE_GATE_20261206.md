# GCR Continuation 460 — Research Verification 83 Part 4: Peru official mapping vintage and source-provenance gate
Date: 2026-12-06
Scope: Close as much as possible of the Peru FY2025-26 DGCIS source-vintage/provenance blocker without repeating accepted pairing QA, purchasing data, contacting external parties, bypassing CAPTCHA/login, or fabricating receipts. ₹0.

## 1. Mandatory preflight
Re-read the current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry, fixed-63 inventory, C459 report and Peru FY25-26 Library workbook evidence. Reused:
- C363 Peru annual Value–Quantity pair QA (Import 154/154, Export 2,646/2,646).
- C459 Peru product/issuer bridge and CY2025 copper cluster.
- C338 annual raw data SHA-256 and source file fingerprint.
No pair QA or product ranking rerun.

Active priority remains PER (Peru), as recorded in C459 and the current Priority Queue. No country switch.

## 2. New official-source findings
### 2.1 DGCIS mapping version link — VERIFIED at filename/vintage level
The official Department of Commerce TIA Data Extraction page lists separate DGCIS mapping files for 2021-22 through 2025-26 and explicitly states that current live portal data are classified using the latest DGCIS 2026-27 mapping. Its 2025-26 mapping hyperlink resolves to the official filename:
https://www.dgciskol.gov.in/QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx
This exactly matches the Library workbook filename `QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx`, already fingerprinted in C459 with SHA-256:
`0157c5eb4f1660cca18fe30d3f4f550ae2baa24c1c3f5d5ec02f55f20f92d7a8`.
The Library workbook contains distinct IMPORT and EXPORT tabs and is labelled 2025-26. This establishes an official 2025-26 mapping-file reference and matching filename.
**Limit:** direct official binary retrieval was blocked by the site’s JavaScript application response in this session. Therefore binary byte-for-byte equivalence between the official linked file and the Library workbook is NOT_VERIFIED. Do not promote the hash to an official-server hash.

### 2.2 Current mapping warning — VERIFIED
The TIA page says its current data are classified using the latest DGCIS 2026-27 mapping. This is not a reason to apply 2026-27 mappings retrospectively to FY2025-26. Keep the FY2025-26 labelled mapping and FY2026-27 current mapping separate. The 2026-27 effective date/history for the Peru partial-period files is still NOT_CAPTURED.

### 2.3 Official public extraction capability — VERIFIED
The public TIA Data Extraction page exposes filters for Financial Year, Month, Country, Both/Import/Export, HS2/4/6/8, Value/Volume, and currency. It includes PERU in the country list and 2025-26 in the Financial Year selector. The public FAQ states that detailed HS8 extraction is available for CSV/Excel download and data is updated after every 45 days following month-end. It says portal coverage begins in 2016.
This establishes a free public route for a fresh, reproducible user-side extraction, but it does not create a historic query receipt or prove which parameters were used for the Library files.

### 2.4 Data-use boundary — VERIFIED
The TIA Data Disclaimer says TIA is an analytics/visualization platform, not a primary source or raw-data distributor; it says the underlying data come from DGCI&S and that users must not reproduce or redistribute underlying data. It also says data are provisional/revised, exports are FOB, and imports are CIF. Therefore:
- retain user's existing source files privately in Library/repository-controlled evidence; do not republish raw data;
- cite DGCIS publications/mapping and public TIA analytics as source context, not as a substitute for the raw file provenance;
- do not treat import CIF and export FOB totals as perfectly symmetric customs values.

### 2.5 Independent bilateral total corroboration — PASS (rounded official check)
Embassy of India, Lima, current India–Peru commercial relations page states FY2025-26 bilateral trade USD10.02bn, India exports USD1.15bn, imports from Peru USD8.87bn. The user's Library raw annual values total:
- Import USD8,870,464,667 → USD8.87bn rounded.
- Export USD1,149,132,060 → USD1.15bn rounded.
- Combined USD10,019,596,727 → USD10.02bn rounded.
All three rounded figures reconcile to the Embassy's official published values. This is a high-level independent rounded check, not a line-level HS8 or monthly source receipt.

## 3. Monthly coverage gate — still PARTIAL
The Library DGCIS_DATA (1).csv monthly value file inspected through semantic search has month columns for April, May, June, July, August, September, October, November, December, January and February (11 months); March is absent from its visible header. Existing C338 record already states the monthly India→Peru export series was Apr–Feb and March missing (2,586 codes) and that annual files were complete. Do not synthesize March from annual-minus-months, and do not assume this monthly file is the complete monthly Import+Export pair.
Annual FY25-26 value/quantity pairs remain accepted PASS; monthly 12/12 completeness remains PARTIAL. No monthly import/export full dual-direction coverage is claimed.

## 4. Gate result
| Gate | Result | Evidence / limitation |
|---|---|---|
| FY25-26 official mapping filename/link | PASS | TIA official 2025-26 mapping link matches Library filename |
| Official binary hash equivalence | UNKNOWN | official download response is JS app; no official bytes to hash |
| Mapping tab scope | PASS | Library workbook has IMPORT and EXPORT tabs |
| FY26-27 current mapping warning | PASS | TIA explicitly says live current data use 2026-27 mapping |
| Historical FY25-26 TIA query receipt/filter | NOT_CAPTURED | no receipt/screenshot/query export metadata in Library |
| Authenticated extraction timestamp/timezone | NOT_CAPTURED | no evidence in Library |
| FY25-26 monthly full-year 12/12 | PARTIAL | existing export monthly file has Apr–Feb; March absent; complete monthly import set not proven |
| Annual FY25-26 bilateral totals | PASS_ROUNDED | Library values round to Embassy USD8.87bn imports, USD1.15bn exports, USD10.02bn trade |
| HS8 mapping exceptions | PARTIAL | import 17 description mismatches, 1 unit mismatch, 1 missing mapping unit; export 265 description mismatches, 28 unit mismatches, 3 missing mapping units, 1 unresolved 7-digit source row |
| Peru country full acceptance | BLOCKED / NOT_ACCEPTED | source receipt, binary equivalence, monthly completeness, mapping exceptions and issuer materiality unresolved |

## 5. Decision and next exact action
- Peru remains active highest-priority task; do not switch country merely because one evidence gate is not publicly recoverable.
- The only missing evidence that requires user-side session provenance is the actual TIA extraction receipt/export metadata: save the official query filters (FY2025-26, PERU, Import and Export separately, HS8, Value and Volume separately, USD and INR as appropriate), visible query result/date, downloaded filenames, and file creation/download timestamp/timezone. Do not run a CAPTCHA bypass or use any paid DGCIS service.
- Recover the missing March monthly export file and the complete monthly import Value/Quantity set from the public TIA extraction route if available; retain original source bytes and hashes. Do not infer.
- If the public TIA page only exposes current revised values and no historical query receipt, mark vintage NOT_ESTABLISHED and keep annual rounded corroboration only.
- After these gates, resolve mapping exceptions only from the official FY25-26 mapping workbook and preserve literal source HS codes/descriptions. No padding/fuzzy joins.
- Only then complete issuer-level attribution; country-level bilateral trade cannot be used as an issuer's revenue/procurement share.

## 6. Source links
- Official TIA Data Extraction: https://trade-analytics.commerce.gov.in/public/de?pg=de
- Official DGCIS FY2025-26 QE/PC/HS mapping link: https://www.dgciskol.gov.in/QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx
- TIA public FAQ: https://trade-analytics.commerce.gov.in/public/de/quickfiles/FAQs_Final_Public_page.pdf
- TIA Data Disclaimer: https://trade-analytics.commerce.gov.in/public/de/quickfiles/Data_Disclaimer_Public_Page.pdf
- Embassy of India, Lima — India–Peru: https://eoilima.gov.in/page/india-peru/
- DGCIS official FAQ: https://www.dgciskol.gov.in/faq.aspx
- Library: `QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx`; `PERU_FY2025-26_GCR_HS8_MAPPED_V3_AND_ISSUER_BRIDGE.xlsx`; Peru annual raw value/quantity workbooks; `DGCIS_DATA (1).csv`.

## 7. Invariants
₹0. Official/free public sources only. No paid DGCIS data, external contact, CAPTCHA/login bypass, invented timestamp, synthetic March rows, retrospective mapping, silent code padding, or unit aggregation. Fixed 63-country cohort unchanged. UNKNOWN neither PASS nor FAIL. V11.3 Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No workflow dispatch, code change, PR merge, or production integration.
