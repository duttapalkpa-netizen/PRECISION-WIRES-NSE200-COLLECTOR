# GCR Continuation 462 — Research Verification 83 Part 4: Peru remaining non-generic description tariff review
Date: 2026-12-06
Scope: Continue C461's review of the 11 remaining non-generic FY25-26 Peru export description mismatches against official DGFT ITC(HS) tariff schedules. No source mutation, no pair QA rerun. ₹0.

## 1. Preflight / reuse
Re-read current Ledger, Priority Queue, Historical Task Registry, fixed-63 inventory and C461 report. Reused C363 pair QA, C459 product bridge, C460 provenance audit and C461 exception materiality. No repeat annual pair QA.

## 2. Row-by-row official tariff disposition
The following 11 non-generic mismatches were visible in the V3 EXPORT_EXCEPTIONS tab. Source descriptions and USD amounts below are copied from the Library workbook; official tariff descriptions are from DGFT Notification_ITCHS.pdf and associated official schedules.

| HS8 | Source description (short) | USD | Official tariff cross-check | Disposition |
|---|---|---:|---|---|
| 62045919 | Skirts/divided skirts of other fibres | 2,770 | Silk: other | CONFIRMED_SOURCE_DESCRIPTION_CONFLICT |
| 62149049 | Shawls/scarves etc of other textile fibres | 33,667 | Scarves, cotton: other | CONFIRMED_SOURCE_DESCRIPTION_CONFLICT |
| 29336960 | Of gold, studded with pearls | 74,368 | Chapter 29 chemical tariff line; goods specified in Supplementary Note 16 | CONFIRMED_SOURCE_DESCRIPTION_CONFLICT |
| 95030020 | Dolls of metal | 218,665 | Non-electronic toys | BROADLY_COMPATIBLE; not enough evidence to assert error |
| 62043999 | Artificial staple fibres / flame-retardant viscose rayon from bamboo | 1,276 | Other under dresses of other textile materials | REVIEW_REQUIRED; source wording does not establish garment classification |
| 63042000 | Bed nets of warp-knit fabrics per Subheading Note 1 | 188,974 | Bed nets specified in Sub-heading Note 1 | DESCRIPTION_COMPATIBLE |
| 52085230 | Shirting fabrics | 135,685 | Shirting fabrics | DESCRIPTION_COMPATIBLE |
| 52085190 | Other | 64 | Other under 520851 plain-weave cotton fabric | GENERIC_DESCRIPTION_COMPATIBLE |
| 73082019 | Towers for other purposes (O/0 OCR variants) | 2,994 | Tower/towers for other purposes; source and mapping differ only O/0 glyphs | DESCRIPTION_COMPATIBLE_WITH_OCR_VARIANT; preserve original |
| 84439951 | Ink cartridges with print head assembly | 1,398 | Cartridges or toners with print head assembly | DESCRIPTION_COMPATIBLE |
| 72104990 | Other products of iron/non-alloy steel otherwise plated/coated with zinc | 46,858 | Other under otherwise plated/coated with zinc | DESCRIPTION_COMPATIBLE |

## 3. Result
- 3 additional confirmed source-description conflicts: HS 62045919 (USD2,770), 62149049 (USD33,667), 29336960 (USD74,368); combined USD110,805.
- Together with C461's 3 confirmed conflicts (29309014 USD12; 38089349 USD1,747; 95030010 USD8,741), six confirmed code-description conflict rows total USD121,305.
- Of the 11 reviewed rows, 7 are compatible or generic-compatible at the official tariff-description level, 3 are confirmed conflicts, and 1 (62043999, USD1,276) remains REVIEW_REQUIRED.
- Do not alter any source descriptions. Do not reclassify the three new conflicts to a different HS code without original customs-line evidence. Preserve the exact source row and add an exception disposition.
- Generic OTHER/OTHERS rows from C461 remain separately flagged; do not convert generic text to false PASS.
- This review only concerns description compatibility. It does not resolve unit mismatch, HS8 mapping completeness, source vintage, monthly coverage, or issuer attribution.

## 4. Peru gate / next work
Annual FY25-26 Value–Quantity pair QA remains PASS (reused). Mapping QA remains PARTIAL. Parent PER remains BLOCKED / NOT_ACCEPTED because 6 confirmed description conflicts, 1 non-generic review row, generic source descriptions, 28 export and 1 import unit mismatches, 1 unresolved 7-digit source code, 1 missing mapping unit, incomplete monthly coverage, missing historical TIA receipt and issuer-level attribution remain unresolved.
Next exact task: create an immutable row-level exception register with original fields, source SHA, tariff citation, exposure and disposition; then address units and missing monthly source legs. Do not switch country while PER remains top queue priority. No score, ranking, stock signal or full 63-country matrix claim.

## 5. Official references
- DGFT Notification_ITCHS.pdf: https://content.dgft.gov.in/Website/Notification_ITCHS.pdf
  - Page 645: 62045919 = silk, other.
  - Page 652: 62149049 = scarves, cotton, other.
  - Page 659: 63042000 = bed nets specified in Sub-heading Note 1.
  - Page 533: 52085190 = other; 52085230 = shirting fabrics.
  - Page 644: 62043999 = other under dresses.
- DGFT Notification 09: https://content.dgft.gov.in/Website/dgftprod/06446c7d-4804-419e-bf41-88c2a3702776/NOTIFICATION%2009_UPLOAD%20ENG.pdf (29336960: goods specified in Supplementary Note 16).
- DGFT Trade Notice 11: https://content.dgft.gov.in/Website/dgftprod/f6d9d4ad-5eda-411b-be3d-508cd1013618/Trade%20Notice%2011%20-%20ITC%28HS%29%20based%20Export%20Policy.pdf (95030020 non-electronic toys; 72104990 other under zinc-coated flat-rolled products).
- DGFT Annexure to Notification 39: https://content.dgft.gov.in/Website/Annexure%20to%20Notification%20No.%2039.pdf (84439951 cartridges/toners with print head assembly).
- C461 Library source: `PERU_FY2025-26_GCR_HS8_MAPPED_V3_AND_ISSUER_BRIDGE.xlsx`, EXPORT_EXCEPTIONS tab.

## 6. Invariants
₹0; official/free sources only; no paid data, external contact, CAPTCHA bypass, fabricated timestamps, synthetic rows, fuzzy joins, silent code padding, unit conversion or source edits. Fixed 63 unchanged. UNKNOWN neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E and IPO-PLX V2.0 unchanged. No workflow dispatch, PR merge or production integration.
