# GCR Continuation 463 — Research Verification 84 Part 1: Peru immutable description exception register
Date: 2026-12-06 (Asia/Kolkata)
Scope: Preserve the six confirmed FY2025-26 Peru source-description conflicts and the one REVIEW_REQUIRED row identified by C461/C462. Reuse C363 pair QA and C461/C462 tariff review; no repeated pair QA, no source-row edits, no silent recoding. ₹0.

## 1. Preflight and source integrity
- Re-read GitHub Master Continuity & Acceptance Ledger (last reconciled 2026-12-05), GCR priority queue, C461 and C462 reports, and Library Peru V3 workbook.
- Reused accepted FY2025-26 annual Value–Quantity sequence QA: Import 154/154; Export 2,646/2,646. No rerun.
- Source workbook: `PERU_FY2025-26_GCR_HS8_MAPPED_V3_AND_ISSUER_BRIDGE.xlsx`.
- Source workbook SHA-256: `c1ea952c0e064d28b4e0994e20aac7cab4ba40b4ac3a099a2ef775850ad5d86d`.
- Register preserves original code, source description/unit, mapped description/unit, row position, row-level SHA-256, value and official reference. Source mutation: NONE.
- Register CSV: `PERU_FY2025-26_IMMUTABLE_DESCRIPTION_EXCEPTION_REGISTER_C463_20261206.csv`.
- Register CSV SHA-256: `a1430dc8f1698047d57f14a2eaf27eb4574efa465e95fb04c9026a46623c16ad`.

## 2. Immutable row-level dispositions

| HS8 | Source description (verbatim) | Source unit | Mapping description (verbatim) | Mapping unit | USD | Disposition |
|---|---|---|---|---|---:|---|
| 29309014 | OTHERS-OF-HERBICIDES, ANTI-SPROUTING PRODUCTS AND PLANT-GROWTH REGULATED: | KGS | L-CYSTINE (ALPHA-AMINO BETA-THIO PROPIONICACID)-SULPHUR CONTAINING AMINO ACID | KGS | 12 | CONFIRMED_SOURCE_DESCRIPTION_CONFLICT |
| 38089349 | WITH AT LEAST ONE OUTER PLY OF TROPICAL WOOD,LAMINATED VENEERED LUMBER (LVL) | KGS | OTHERS-OF-HERBICIDES, ANTI-SPROUTING PRODUCTS AND PLANT-GROWTH REGULATED: | KGS | 1,747 | CONFIRMED_SOURCE_DESCRIPTION_CONFLICT |
| 95030010 | DOLLS OF WOOD | NOS | ELECTRONIC TOYS ETC. | NOS | 8,741 | CONFIRMED_SOURCE_DESCRIPTION_CONFLICT |
| 62045919 | *SKIRTS AND DIVIDED SKIRTS OF OTHER FIBRES | NOS | SKRTS AND DVDED SKRTS OF SILK - OTHER | NOS | 2,770 | CONFIRMED_SOURCE_DESCRIPTION_CONFLICT |
| 62149049 | *SHAWLS,SCARVES,ETC OF OTHR TXTL FIBRES | NOS | SCARVES COTTON-OTHER | NOS | 33,667 | CONFIRMED_SOURCE_DESCRIPTION_CONFLICT |
| 29336960 | Of gold, Studded with pearls | KGS | AMTRYN,ATRZIN,CARFNTRZN ETHL,CYPROCNZL,DFNOCNZL,FLUSILZL,HXACNZL,HXAZNON,INDZFLM,IODSLFRN MTHL NA,MFNTRIFLUCNZOL ETC. | KGS | 74,368 | CONFIRMED_SOURCE_DESCRIPTION_CONFLICT |
| 62043999 | ARTIFICIAL STAPLE FIBRES NT CRD/COMBD OF FLAME RETARADANT VISCOSE RAYON OBTD FRM BAMBOO | NOS | JACKETS OF ALL OTHR FIBRES-OTHER | NOS | 1,276 | REVIEW_REQUIRED |

Six confirmed conflicts total USD121,305. The separate HS62043999 row remains REVIEW_REQUIRED; it is not included in the confirmed-conflict total.

## 3. HS62043999 Devil's Advocate review
- The exact V3 workbook mapping description is `JACKETS OF ALL OTHR FIBRES-OTHER`.
- C462's cited DGFT tariff review describes 62043999 as “other” under dresses of other textile materials (Notification_ITCHS.pdf, p.644).
- The source description instead describes artificial staple fibres / flame-retardant viscose rayon obtained from bamboo, not an identified garment.
- The difference between the V3 mapping text and the C462 tariff wording is itself a source-vintage/description reconciliation issue. The evidence does not identify the actual garment or composition.
- Disposition stays REVIEW_REQUIRED. No inference, correction, recoding or value reassignment.

## 4. Aggregate and gate
- Confirmed description conflicts: 6 rows / USD121,305.
- Review-required: 1 row / USD1,276.
- Original source descriptions and units remain untouched.
- This is a bounded PASS for creating the immutable register only. Peru mapping acceptance is NOT granted.
- Parent PER remains BLOCKED / NOT_ACCEPTED. Annual pair QA PASS is reused, not expanded into mapping PASS.

## 5. Official evidence references
- DGFT Notification_ITCHS: https://content.dgft.gov.in/Website/Notification_ITCHS.pdf
- DGFT Appendix 4RE: https://content.dgft.gov.in/Website/dgftprod/13be3318-2140-49c1-acfd-6fbd1f3f8b28/Appendix%204RE%20%281%29.pdf
- DGFT Appendix 4R: https://content.dgft.gov.in/Website/dgftprod/0f9aa468-8345-4b09-a8d0-9b7c8be5920f/Appendix%204R%20%281%29.pdf
- DGFT Notification 09: https://content.dgft.gov.in/Website/dgftprod/06446c7d-4804-419e-bf41-88c2a3702776/NOTIFICATION%2009_UPLOAD%20ENG.pdf
- DGFT Trade Notice 11: https://content.dgft.gov.in/Website/dgftprod/f6d9d4ad-5eda-411b-be3d-508cd1013618/Trade%20Notice%2011%20-%20ITC%28HS%29%20based%20Export%20Policy.pdf
- Prior task reports: C461 commit `7f2bfc26b438b069ed8e2578c175058d6b7ea495`; C462 commit `79f487b9e2af1a18a41125d510173276e6a124d7`.

## 6. Next exact work — keep Peru active
1. Resolve the 28 Export + 1 Import unit mismatches only with official unit evidence; no KGS/NOS/KG conversion or substitution.
2. Recover March 2026 Export data and the missing monthly Import Value–Quantity pairs through the official DGCIS/TradeStat/TIA public workflow; capture raw file, query parameters, source URL, date, unit, row counts and SHA-256. A portal coverage statement is not proof that the Peru extract has been acquired.
3. Obtain TIA extraction receipt, extraction timestamp, filters, mapping vintage and source file hashes; keep FY2025-26 mapping separate from live FY2026-27 mapping.
4. Verify Indian listed issuer ↔ HS8 linkage with company disclosure and trade evidence; distinguish sector/channel relevance from actual company shipment attribution.
5. Keep generic OTHER/OTHERS rows, unresolved original 7-digit code 3049900, missing mapping unit HS90278930, and all remaining exceptions separate. No fuzzy matching, silent padding or false PASS.

## 7. Invariants
₹0; free official sources only; no paid APIs/licenses, external contact, CAPTCHA bypass, synthetic data, fabricated timestamps, fuzzy joins, unit conversion or source edits. Fixed 63-country cohort unchanged. UNKNOWN neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No PR merge or production integration.
