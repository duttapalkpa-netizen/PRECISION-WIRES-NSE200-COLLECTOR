# Research Verification 82 — Part 1 / GCR Continuation 455
Date: 2026-12-05 (Asia/Kolkata)
Country: Bangladesh (BGD) | Fixed cohort: 63 | FY2025-26 | Research-only | Spend: ₹0
Status: CURRENT FOUR-FILE EXACT PAIR QA PASS; STRICT-HS8 PARTIAL; STRONG LISTED ISSUER / CROSS-BORDER PRODUCT CHANNELS VERIFIED; EXACT COMPANY HS8 ALLOCATION UNKNOWN

## 1. Continuity preflight and duplicate prevention
- Re-read current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry, fixed-63 inventory, India Trade Exposure / Equity-Market Country Priority Layer, Library Archive 1–81 and Bangladesh Library folder.
- Bangladesh is a Tier-2 regional trade / supply-chain priority within the fixed 63-country cohort. Prior inventory status was CODESET_MATCH_PRELIM, not accepted PASS; therefore a bounded exact raw-file audit was appropriate.
- Four exact country-labelled files were inspected. No prior Bangladesh issuer-to-HS8 bridge was found in the current task registry search.
- No Nepal work, BOP/IMF route, or unrelated accepted country task was repeated.

## 2. Current Library raw-file identity and integrity
| Direction / layer | File | Data rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import Value | Bangladesh_IMPORT_Value_INR_USD_2025-26.xlsx | 1,077 | 63,213 | 850686b04eb843c24d3623339d9b02f5007ea55850d45c78da86e0a380e40b2a |
| Import Quantity | Bangladesh_IMPORT_Quantity_QTY_2025-26.xlsx | 1,077 | 57,795 | 7b12eb45b6508ce9ec3e6b09491eaf567701549fe6ecc1089f8f395bfecb7ba7 |
| Export Value | Bangladesh_EXPORT_Value_INR_USD_2025-26.xlsx | 5,804 | 320,567 | c15a802245cf80179933c08aa0e58e84ec8e9267282f172196e2300b8460fdae |
| Export Quantity | Bangladesh_EXPORT_Quantity_QTY_2025-26.xlsx | 5,804 | 291,427 | 4d5795d36cbe56d88d23af7e9e5a627451cb95490b96bb8ec0a62917c378a7d1 |

## 3. Exact Value/Quantity pair QA
- Import: 1,077/1,077 exact ordered HS-string join; zero unmatched either direction; zero duplicate HS codes; zero shared-code description mismatches; zero country-label mismatches. Country label BANGLADESH PR in both files.
- Export: 5,804/5,804 exact ordered HS-string join; zero unmatched either direction; zero duplicate HS codes; zero shared-code description mismatches; zero country-label mismatches. Country label BANGLADESH PR in both files.
- Strict numeric HS8: Import 1,063/1,077 (14 non8); Export 5,651/5,804 (153 non8).
- Blank descriptions: Import 0; Export 1 in both paired files. Blank quantity units: Import 1; Export 2. Unit strings are heterogeneous and preserved; no cross-unit aggregation or conversion.
- All non8 strings remain literal; no HS padding, fuzzy mapping, parent-code substitution or description-based correction.

## 4. FY2025-26 bilateral values from current Library
- India imports from Bangladesh: USD1,780,169,583 (USD1.780bn).
- India exports to Bangladesh: USD10,587,377,658 (USD10.587bn).
- Combined: USD12,367,547,241 (USD12.368bn); India trade surplus USD8.807bn.
- Government of India Department of Commerce Annual Report 2025-26 lists FY2024-25 Bangladesh bilateral trade at exports USD11.48bn, imports USD2.00bn, total USD13.48bn. The current Library FY2025-26 value is lower, but no full-year FY25-26 official DGCIS receipt/filter/mapping vintage has been captured. Do not treat prior-year comparison as exact reconciliation.

## 5. Bangladesh imports into India — value leaders
| Rank | HS code | Product | USD value | Share of import value |
|---:|---|---|---:|---:|
| 1 | 62034290 | Other men's/boys' cotton trousers/garments | 117,564,918 | 6.60% |
| 2 | 8028090 | Other areca nuts — 7-digit source string; not padded | 101,550,465 | 5.70% |
| 3 | 63101020 | Cotton rags, new or used | 99,803,947 | 5.61% |
| 4 | 64041990 | Other footwear | 85,356,260 | 4.79% |
| 5 | 62046290 | Other women's/girls' cotton trousers/garments | 48,097,132 | 2.70% |
| 6 | 3027200 | Catfish, fresh or chilled — 7-digit source string; not padded | 46,449,341 | 2.61% |
| 7 | 62052090 | Other men's/boys' cotton shirts | 43,159,283 | 2.42% |
| 8 | 53031010 | Raw or retted jute | 40,096,136 | 2.25% |
| 9 | 72042190 | Other stainless-steel waste and scrap | 37,629,172 | 2.11% |
| 10 | 61091000 | Cotton T-shirts and similar garments | 31,875,905 | 1.79% |

Other material imports include single jute yarn HS53071010 USD30.140m; twine/cordage HS56079090 USD28.994m; jute sacking bags HS63051040 USD25.409m; primary-form polymers HS39076190 USD24.042m; fresh/chilled carp source string 3027300 USD22.996m.

## 6. India exports to Bangladesh — value leaders
| Rank | HS code | Product | USD value | Share of export value |
|---:|---|---|---:|---:|
| 1 | 27160000 | Electrical energy | 1,277,340,451 | 12.06% |
| 2 | 27101944 | Automotive diesel fuel | 546,718,105 | 5.16% |
| 3 | 10063019 | Other parboiled rice | 527,007,841 | 4.98% |
| 4 | 52052310 | Grey cotton yarn | 452,540,324 | 4.27% |
| 5 | 52010015 | Indian raw cotton, staple 28.5mm to below 34.5mm | 381,604,489 | 3.60% |
| 6 | 52052410 | Grey cotton yarn | 364,068,864 | 3.44% |
| 7 | 87141090 | Motorcycle parts/accessories, excluding saddles | 267,142,193 | 2.52% |
| 8 | 52052210 | Grey cotton yarn | 183,294,136 | 1.73% |
| 9 | 27101949 | High-flash/high-speed diesel | 151,334,495 | 1.43% |
| 10 | 52094200 | Denim fabrics | 119,460,748 | 1.13% |

Other relevant exports: groundnut kernels HS12024210 USD104.584m; sugar HS17019990 USD101.539m; direct-reduced iron HS72031000 USD97.985m; capsicum source string 9042110 USD94.850m (7 digits); heavy goods vehicles HS87042200 USD76.952m; cumin seeds HS09093129 USD69.590m; other antibiotics HS29419090 USD68.844m; motorcycles HS87112029 USD68.808m.

## 7. Listed Indian issuer / product-country evidence bridge
### A. NTPC Limited (NSE: NTPC) through wholly owned NVVN — electricity exports
- NTPC FY2024-25 Annual Report says NVVN is the Government-designated nodal agency for cross-border electricity trade with Bangladesh, Bhutan and Nepal.
- PPAs in place include 300 MW round-the-clock power from DVC to Bangladesh, 250 MW from NTPC stations for 25 years, and a 160 MW arrangement extended to March 2026. Total supply to Bangladesh was 750 MW including 40 MW hydro from Nepal; FY2024-25 supply to BPDB was 4,911 million units.
- This is a direct listed-parent/cross-border electricity channel matching the Library HS27160000 electrical-energy export line USD1.277bn. The national HS8 value is not allocated entirely to NTPC/NVVN; DVC, other generators and market settlements also matter. Status: CHANNEL VERIFIED; COMPANY-SPECIFIC VALUE SHARE UNKNOWN.

### B. Bharat Petroleum (NSE: BPCL) through subsidiary Numaligarh Refinery Limited (NRL) — high-speed diesel
- NRL official site confirms an operating India-Bangladesh Friendship Pipeline (IBFPL) carrying HSD from Siliguri to Bangladesh Petroleum Corporation's Parbatipur terminal; the line has 1.0 MMTPA capacity and is operational since March 2023.
- NRL FY2024-25 Annual Report reports 79 TMT HSD exports to Bangladesh through IBFPL, versus 38 TMT in the previous year. A 15-year Gas Oil supply agreement with BPC is documented in NRL/Parliamentary records.
- NRL is a subsidiary of BPCL. This is a direct product-country logistics and sales channel corresponding to Bangladesh HS27101944 diesel exports USD546.718m, but the full national line cannot be assigned to NRL; the report's 79 TMT is FY24-25, not FY25-26.

### C. Marico Limited (NSE: MARICO) — Bangladesh consumer products business
- Marico Bangladesh Limited is a material subsidiary. Its FY2024-25 subsidiary financial statement reports turnover ₹1,631 crore and PAT ₹591 crore.
- FY2025-26 Marico shareholder/AGM filing reports Bangladesh revenue from foreign customers of ₹1,470 crore, up from ₹1,065 crore in the previous year; it also reports ₹710 crore dividend income from Marico Bangladesh.
- This is a strong direct issuer-country revenue and operating channel. It is local subsidiary sales, not a direct allocation of India-origin bilateral HS8 exports.

### D. Dabur India (NSE: DABUR) — Bangladesh subsidiary channel
- Dabur's FY2025-26 related-party filing identifies Dabur Bangladesh Private Limited as a subsidiary and records sale-of-goods/services transactions with the Bangladesh entity.
- This verifies a company-country commercial channel, but the filing's related-party transaction amount is not the subsidiary's total Bangladesh external revenue or a national HS8 export allocation.

### E. Other Bangladesh trade lines
- Cotton yarn, raw cotton, denim, rice and motorcycle parts are major India export lines. No reviewed official filing in this bounded pass assigns the national HS8 values to Vardhman, KPR, Trident, Bajaj Auto, TVS or another listed issuer.
- Bangladesh-origin garments, footwear, jute, areca nuts, fish and steel scrap are material import lines. No specific listed Indian importer/retailer or jute mill is assigned without importer/consignee evidence.

## 8. GCR commercial interpretation — no stock signal
1. Cross-border electricity is the largest export line and has a clear NTPC/NVVN institutional supply channel; settlement and generator-level value attribution remain separate.
2. Diesel is a major export line and NRL/BPCL has a direct HSD pipeline contract and FY24-25 shipment evidence.
3. Marico has substantial Bangladesh operating revenue and a material subsidiary, making Bangladesh a meaningful consumer-market earnings channel.
4. Cotton yarn/raw cotton/textiles and motorcycle parts are major bilateral export sectors, but exact issuer attribution is not established.
5. Garments, footwear, jute and fish are important Bangladesh-origin imports; company-specific sourcing/competition impacts remain unknown.

- Bangladesh pair QA is now PASS, but strict HS8 remains partial and source-vintage/provenance is open.
- Research-only 40/25/20/10/5 score NOT_COMPUTED; no normalized 63-country rank, GCR composite, market event panel, H+1/H+3/H+5 predictive edge or stock signal.
- No production or trade alert changes.

## 9. Bangladesh acceptance matrix
| Gate | Result |
|---|---|
| Four current Library files located | PASS |
| Import Value/Quantity pair | PASS 1,077/1,077 |
| Export Value/Quantity pair | PASS 5,804/5,804 |
| Duplicate/unmatched/description/country mismatch | ZERO |
| Strict numeric HS8 | PARTIAL: 1,063/1,077 Import; 5,651/5,804 Export |
| Blank descriptions / units | Import descriptions 0; Export descriptions 1; blank units Import 1 / Export 2 |
| FY2025-26 aggregate vs prior official FY24-25 | Context only; not same-year reconciliation |
| DGCIS query/filter receipt | UNKNOWN |
| Authenticated extraction timestamp/timezone | UNKNOWN |
| Effective FY2025-26 mapping vintage | UNKNOWN |
| Listed issuer-country channels | VERIFIED: NTPC/NVVN electricity; BPCL/NRL HSD; Marico Bangladesh revenue; Dabur subsidiary channel |
| Exact issuer-to-HS8 shipment/value allocation | UNKNOWN except documented channels/volumes |
| Bangladesh FULL_PASS / normalized GCR score | NOT_AUTHORIZED |
| Synchronized market panel / stock signal | NOT_PRODUCED |

## 10. Next priority
- Preserve Bangladesh pair PASS and raw hashes; do not repeat unchanged pairing QA.
- Next country must be selected by fresh inventory and priority overlay preflight; reuse any existing Nepal, Philippines, Brazil, Malaysia and other country issuer reports. Do not select alphabetically or repeat PASS work.
- Reopen Bangladesh only on new official DGCIS receipt/vintage, new company filing or shipment/counterparty evidence.

## 11. Sources
- Government of India Department of Commerce Annual Report 2025-26, South Asia bilateral trade table: https://www.commerce.gov.in/files/2026-04/Annual_0.pdf
- Department of Commerce Lok Sabha answer on India-Bangladesh trade and top products: https://www.commerce.gov.in/wp-content/uploads/2024/12/LS-USQ-No.1233-dated.-03.12.2024.pdf
- NTPC FY2024-25 Annual Report, cross-border power trade: https://nsearchives.nseindia.com/annual_reports/AR_27336_NTPC_2024_2025_A_07082025183440.pdf
- NRL International Trade / IBFPL: https://portaldev.nrl.co.in/en/international-trade
- NRL FY2024-25 Annual Report: https://www.nrl.co.in/upload/nrlAnnual-Report-2024-25.pdf
- NRL Parliamentary reply on Bangladesh HSD export contract: https://www.nrl.co.in/UPLOAD/Parliamentary-Question-2024-25/nrlReply-to-Parliament-Question-6634-on-EXPORTS.pdf
- Marico FY2024-25 Annual Report: https://nsearchives.nseindia.com/annual_reports/AR_26859_MARICO_2024_2025_A_11072025185557.pdf
- Marico FY2025-26 AGM / shareholder Q&A: https://nsearchives.nseindia.com/corporate/marico_25082026200922_Seint.pdf
- Dabur FY2025-26 related-party filing: https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_156027_07052026173830_iXBRL_WEB.html

## 12. Protected invariants
₹0; official/free sources only; no paid APIs, external contact, confidential customs data, access-control bypass, fabricated values, timestamps, HS mappings or issuer allocation. Fixed 63-country cohort unchanged. UNKNOWN neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No workflow dispatch, PR merge or production integration.
