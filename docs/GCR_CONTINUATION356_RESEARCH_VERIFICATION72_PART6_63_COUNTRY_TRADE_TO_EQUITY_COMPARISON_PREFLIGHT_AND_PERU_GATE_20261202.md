# GCR Continuation 356 — Research Verification 72 Part-6: 63-country trade-to-equity comparison preflight and Peru gate
Date: 2026-12-02
Scope: Read-only continuity, Library and queue audit; research-only. No cohort, BOP, production, selector, workflow, ranking or trade-rule change.

## 1. Mandatory preflight completed
- Re-fetched current Master Continuity Ledger (blob SHA 07753ebcfb632eff8510ef94b767df23f44e28e4), GCR Master Priority Queue (blob SHA ae255ac15a885f2d58aaad4b5f919005f0e71565), C355 Peru cross-vintage audit (blob SHA d3311fcb0f63e3cdcaf0fb4d5666ac013324482c), the 63-country progress baseline, India Market Transmission priority layer, and India Trade Exposure overlay.
- Ledger/queue/C355 agree: Peru remains the active unfinished in-cohort trade-data gate. Reuse C338 annual Peru pair PASS, C353 FY26-27 Apr-Sep pair PASS, C355 mapping-file raw hash and code-presence audit; do not rerun unchanged pair QA.
- Reused existing country overlays and evidence: China C323, Saudi Arabia C324, Indonesia C325, Malaysia C326, Thailand C327, South Africa C328, Vietnam C331, Nepal C343, Israel C344, Kazakhstan C345, Peru C338/C350/C352/C353/C355. These are not asserted to be equally complete or issuer-validated.
- The official fixed 63-country baseline remains separate from trade overlay eligibility. Historical baseline: 29 DATA_CAPTURED, 14 SOURCE_FOUND, 20 BLOCKED, 0 FULL_PASS; 29/63=46.03% is only national-source capture-stage ratio, not trade-overlay or overall GCR completion. The eight-milestone 62.5% is a historical 5/8 checkpoint, not current total completion.
- Library root contains many country folders and non-cohort folders. Root listing is paginated and contains overlapping/non-cohort names; it is not a validated fixed-63 country IMPORT/EXPORT HS8 inventory. Do not infer 63-country file completeness from folder presence. /Peru recursive listing confirms country-specific IMPORT_HS8, EXPORT_HS8, HS8_MAPPING, QA and MARKET_IMPACT folders and the C355 mapping workbook plus retained FY26-27 six-month pairs.
- A C346 standalone path lookup returned NOT_FOUND; its policy content was independently re-opened in the current India Market Transmission priority layer and the C347/queue handoff. No C346 file is claimed newly read.

## 2. Comparison framework retained
For every fixed-cohort country, the same four-direction data gate is mandatory: country-specific IMPORT_HS8 Value + Quantity and EXPORT_HS8 Value + Quantity, with country, direction, strict HS8, period, currency, unit, source receipt, mapping vintage and raw SHA-256. Pair alignment, duplicate/blank checks, coverage and mixed-unit controls are required. Missing pair/direction means PARTIAL / NOT_RANKED.
Use the research-only 40/25/20/10/5 lens: bilateral trade scale 40%; strategic commodity/input criticality 25%; Indian listed issuer earnings/supply-chain transmission 20%; geopolitical/tariff/policy/logistics shock 10%; source timeliness/provenance 5%. No normalized composite until comparable cohort inputs exist.
Commodity-to-sector mapping remains a hypothesis. Issuer transmission requires named counterparty/order/subsidiary filing evidence and materiality. Market confirmation requires synchronized dated NSE/sector/FX/commodity/VIX/final FPI-DII evidence. No 1–5 session edge or stock rank from trade totals alone.

## 3. Active next task decision — Peru remains selected
- C355 mapping workbook QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx is present with raw SHA-256 0157c5eb4f1660cca18fe30d3f4f550ae2baa24c1c3f5d5ec02f55f20f92d7a8; both tabs are labelled FY2025-26.
- Bounded crosswalk coverage against C353 FY26-27 Apr-Sep strict HS8: Import 124/126; Export 2,216/2,225. This is code-presence only; applicability to FY26-27 remains UNKNOWN / NOT_ACCEPTED. The 2 import and 9 export unmatched codes remain unresolved; no padding/fuzzy mapping.
- FY25-26 monthly Export March and complete 12-month monthly Import Value+Quantity gaps remain. FY26-27 remains Apr-Sep six-month snapshot only. TIA filter/extraction receipt and official effective-vintage evidence are not fully captured.
- Next executable work is only new official evidence: (1) effective mapping vintage applicable to FY26-27 or official FY26-27 mapping bytes; (2) user-supplied ordinary TIA/TRADESTAT FY25-26 March Export and full 12-month Import Value+Quantity with filter receipt, if still obtainable. Do not bypass CAPTCHA or automate restricted downloads.
- After data/mapping acceptance, perform named Indian listed-issuer HS8 shipment/counterparty/order/filing attribution and materiality, then synchronized dated market response. Until then Peru remains PARTIAL / NOT_RANKED and 1–5 session edge UNKNOWN.

## 4. 63-country comparison status
- Full fixed-63 trade overlay inventory: NOT_COMPUTED / NOT_CERTIFIED. No defensible all-country top-product comparison or country ranking can be published from current verified inventory.
- Existing overlays are heterogeneous in scope, period, pair completeness and issuer/market evidence; they must be normalized only after the fixed cohort's own country Library inventory is reconciled.
- Next inventory stage, after Peru's active queue gates are resolved or the queue is explicitly revised: build a country-by-country manifest from the immutable cohort CSV and Library paths; count the four required files per country; validate hashes, source period, mapping vintage and QA; then create comparable top HS8 products by import/export value, keeping units separate; then issuer bridge and market panel. No cohort member substitution and no non-cohort insertion.

## 5. Acceptance and safeguards
- This continuation is a successful preflight and queue-selection decision, not completion of the 63-country comparison.
- No PASS work rerun; no new raw trade pair accepted in this continuation; no country marked FULL_PASS; no progress percentage invented.
- ₹0; free official sources only; no paid APIs, external contact, CAPTCHA bypass, synthetic values, guessed timestamps, HS8 padding, proxy substitution or unsupported mapping.
- UNKNOWN is neither PASS nor FAIL. Fixed 63-country cohort, 40/25/20/10/5 research-only policy, national BOP status separation and all PRECISION-WIRES production invariants retained.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56x12), Engines A-E and IPO-PLX V2.0 unchanged. No workflow dispatch, production integration, factor admission or stock recommendation.
