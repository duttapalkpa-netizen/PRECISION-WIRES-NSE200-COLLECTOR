# Research Verification 75 — Part 6 / GCR Continuation 379
Date: 2026-12-03
Scope: Hungary (HUN), fixed-63 bilateral HS8 product inventory, FY2025-26.

## Mandatory preflight and duplicate prevention
- Reopened latest Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry, fixed-63 manifest and RV75 Part-1 through Part-5 reports.
- Reused completed PASS/exception work; did not rerun Peru, Uruguay, Serbia, Nigeria, Malaysia, Poland, Argentina, Mexico, Kazakhstan or C373 exception audits.
- Hungary remained NOT_INVENTORIED. Library semantic search located all four FY2025-26 Value/Quantity workbooks; selected Hungary as the next executable country task.

## Four Library workbooks and raw SHA-256
| Direction / measure | File | Rows | SHA-256 |
|---|---|---:|---|
| Import Value | Hungary_IMPORT_HS8_VALUE_INR_USD_2025-26.xlsx | 972 | 89004b289780c29c7d71dc457cd1e4b026862fe8290310225a9a0de5b9819629 |
| Import Quantity | Hungary_IMPORT_HS8_QUANTITY_2025-26.xlsx | 972 | 28197f7c0650721965406437e2a5eb817757f3b1ed298bc7f53a20858e0fb05e |
| Export Value | Hungary_EXPORT_HS8_VALUE_INR_USD_2025-26.xlsx | 1,614 | a60437ef9c5dfdbeff1cbf88a2c277962da47498509353b090d79b51fdb85a47 |
| Export Quantity | Hungary_EXPORT_HS8_QUANTITY_2025-26.xlsx | 1,614 | bdb089c20ffb8d9b521dab040f4701f483a103e37f1ee704e775638c0355a5c9 |

All four files have a Data sheet. All nonblank country labels are HUNGARY.

## Pairing / strict-HS8 QA
- Import Value and Quantity each: 972 rows, 972 unique nonblank HS codes; exact intersection 972; Value-only 0; Quantity-only 0; duplicate codes 0; blank HS codes 0; shared-code description mismatches 0; country-label mismatches 0.
- Export Value and Quantity each: 1,614 rows, 1,614 unique nonblank HS codes; exact intersection 1,614; Value-only 0; Quantity-only 0; duplicate codes 0; blank HS codes 0; shared-code description mismatches 0; country-label mismatches 0.
- Strict numeric 8-digit: Import 967/972 (5 non-8-digit); Export 1,597/1,614 (17 non-8-digit). Original source strings retained; no padding, fuzzy match, parent-code substitution or unit conversion.
- One Import Quantity row has blank HS Description; no blank Unit Name values in either Quantity file.
- Decision: Import pair PASS; Export pair PASS; strict-HS8 PARTIAL. Source-vintage and country FULL_PASS not established.

## FY2025-26 strict-HS8 annual USD product leaders
Annual USD = sum of the twelve monthly USD columns. Only exact 8-digit numeric HS codes included. Descriptive bilateral trade values only.

### India imports from Hungary
| HS code | Description as supplied | Annual USD |
|---|---|---:|
| 84715000 | Digital processing units | 1,267,484,544 |
| 29391900 | Other alkaloids of opium and their derivatives, salts | 41,333,380 |
| 86072100 | Air brakes and parts thereof | 39,427,241 |
| 69099000 | Ceramic troughs, tubs, pots and jars | 21,871,838 |
| 29339990 | Other | 20,181,711 |
| 69091990 | Others | 15,763,233 |
| 68151100 | Carbon fibres | 15,252,763 |
| 39095000 | Polyurethanes | 15,136,076 |
| 85030090 | Parts of other rotating electric plants | 14,133,575 |
| 90329000 | Parts/accessories of instruments of heading 9032 | 10,824,700 |

### India exports to Hungary
| HS code | Description as supplied | Annual USD |
|---|---|---:|
| 84734090 | Parts of other office machines of heading 8472 | 47,333,142 |
| 30049099 | Other medicines put up for retail sale | 43,633,540 |
| 85269190 | Others | 29,257,466 |
| 87089900 | Other motor-vehicle parts and accessories | 23,603,471 |
| 88073010 | Parts of aeroplanes/helicopters | 19,670,711 |
| 30049079 | Other antihypertensive drugs | 18,711,781 |
| 87084000 | Gear boxes | 11,341,321 |
| 29420090 | Other organic compounds (description retained as source) | 8,906,675 |
| 29335990 | Other compounds containing pyrimidine/piperazine ring | 8,807,704 |
| 85176290 | Other data transmission/reception apparatus | 8,338,395 |

## Evidence boundaries and acceptance
- Source-side TIA filter/export receipts, extraction timestamp, mapping revision/effective date and source-vintage proof were not captured: UNKNOWN / NOT_CAPTURED.
- Bilateral product totals do not identify Indian listed-company counterparties, executed shipment/contracts, revenue/cost exposure, margin impact, substitution risk or equity materiality. Issuer link NOT_ESTABLISHED.
- No synchronized FX/commodity/sector/NSE/VIX/FPI-DII panel was captured. No country score/rank, composite or stock signal is produced.
- Fixed-63 manifest Hungary row updated to pair PASS both directions; strict-HS8 PARTIAL; source vintage UNKNOWN; issuer link NOT_ESTABLISHED.
- Full 63-country comparable matrix remains PARTIAL / NOT_CERTIFIED.

## Next unfinished work
1. Continue the next NOT_INVENTORIED country with four-file Library evidence.
2. Separately obtain official source/filter receipts and mapping-vintage evidence.
3. Map country-product exposures to Indian listed issuers only using official annual reports, exchange filings, named supplier/customer disclosures, executed contracts or shipment evidence.
4. Keep country ranking and synchronized market composite blocked until all upstream gates pass.

## Invariants
₹0 spend; free official sources only; no paid APIs, external contact, CAPTCHA bypass, fabricated timestamps, guessed HS8, fuzzy joins, code padding, unit conversion or forced rankings. Fixed 63-country cohort immutable. UNKNOWN is neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No production integration or trade trigger.
