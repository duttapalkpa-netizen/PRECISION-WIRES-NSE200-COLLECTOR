# GCR Continuation 414 — El Salvador C413 raw-file row-coverage correction
Date: 2026-12-03 (Asia/Kolkata)
Purpose: Correct an undercount in C413 using the exact same Library source bytes; no new country or denominator change.

## Evidence and correction
The original C413 report stated export value 927 rows, export quantity 996 rows and 69 quantity-only rows. A raw-byte re-read of the exact Library files (hashes unchanged from C413) establishes:
- Export Value: 1,087 rows, SHA-256 b2c139f335da30abba58c462856674ad247f69c1e4b40505e32e12af944742a1.
- Export Quantity: 1,087 rows, SHA-256 4e96de572e3ec32de56516290fb2fd008edefb18b9335025a700e1f8a426396d.
- Full ordered HS code, description and country sequence: exact match 1,087/1,087. Zero unmatched rows, duplicates, description mismatches or country-label mismatches. The claimed 69 quantity-only rows do not exist in these exact source bytes.
- Strict numeric HS8: 1,077/1,087 in both value and quantity. Ten seven-digit source strings remain unchanged; no padding or fuzzy mapping.
- Export quantity units: KGS 726, NOS 314, SQM 27, CTM 7, MTR 5, KG 2, PRS 2, TON 1, CRT 1; two blank units at HS99930010 (SAMPLES) and HS99930090 (SPECIAL TRANSACTIONS N.E.S.). No unit inferred.

## Corrected value bridge
- Import monthly USD sum: USD3,899,354 (unchanged).
- Export monthly USD sum across all 1,087 rows: USD184,421,340.
- Strict-HS8 export value: USD183,961,604.
- Ten non8 export rows: USD459,736.
- Combined workbook value: USD188,320,694.
- Embassy of India Guatemala official FY25-26 El Salvador benchmark: export USD164.59m; import USD3.60m; total USD168.19m. Corrected workbook differs by +USD19.831m export and +USD0.299m import; reconciliation remains OPEN.

## Why correction matters
The first 927 export value rows sum USD155,431,987; prior report wrote USD155,431,810 (USD177 lower). Rows 928–1,087 add 160 additional El Salvador-labelled HS rows worth USD28,989,353. These are valid rows in the raw workbook and must not be discarded. The prior claim of 69 quantity-only rows and prior export ranking denominator are superseded.

## Updated full-workbook export leaders
1. HS87112029 motorcycles 75–250cc — USD28,981,994
2. HS30049099 other retail medicines — USD13,907,094
3. HS21011110 instant coffee, flavoured — USD9,479,806
4. HS69072100 ceramic tiles, water absorption ≤0.5% — USD8,944,000
5. HS87032199 passenger cars ≤1,000cc — USD7,274,066
6. HS72106100 flat-rolled steel coated with aluminium-zinc alloys — USD6,024,853
7. HS87032291 passenger cars 1,000–1,500cc — USD5,295,083
8. HS84295900 excavators/shovel loaders — USD4,897,392
9. HS87112019 scooters 75–250cc — USD3,900,116
10. HS30049079 antihypertensive medicines — USD3,175,705

TVS Motor, Bajaj Auto and Balaxi remain country/product-category channel leads from official company disclosures; no company can be assigned any HS row value without exporter/consignee/shipment evidence. The updated product-country research is not a stock signal.

## Acceptance and next gate
- Import pairing: PASS 31/31; strict HS8 PASS 31/31.
- Export pairing: PASS 1,087/1,087; strict HS8 PARTIAL 1,077/1,087; two blank units.
- Source receipt/filter, extraction timestamp and effective HS mapping vintage: UNKNOWN.
- Aggregate official reconciliation: OPEN.
- Issuer exact shipment attribution: NOT_ESTABLISHED.
- SLV remains FILES_FOUND_PAIRING_PASS_COVERAGE_EXCEPTION_OPEN; do not promote FULL_PASS or rank it.
- Next fixed-63 NOT_INVENTORIED country remains TJK Tajikistan after fresh preflight.

No raw source rows were changed. No HS padding, unit conversion or value imputation. ₹0 spend; no production/workflow changes; UNKNOWN is neither PASS nor FAIL.
