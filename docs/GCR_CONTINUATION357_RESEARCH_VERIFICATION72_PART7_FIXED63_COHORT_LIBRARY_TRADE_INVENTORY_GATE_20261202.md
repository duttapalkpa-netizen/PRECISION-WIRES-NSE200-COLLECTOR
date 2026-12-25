# GCR Continuation 357 — Research Verification 72 Part-7: fixed-63 cohort and Library trade-inventory gate
Date: 2026-12-02
Scope: Research-only preflight and bounded Library inventory attempt. No production or cohort change.

## 1. Mandatory preflight
Re-fetched current:
- Master Continuity Ledger, blob eb7a0311fb3defbbe25f4450da70f505be95cb25.
- GCR Master Priority Queue, blob a1cdc00c720e514b8bae74a3a92fba57e84a263b.
- C356 Part-6 report, blob a512158c875548f4723e1c24225e00839ab09923.
- Historical 63-country baseline matrix and country overlay priority documents.
Reused existing accepted work and did not repeat any PASS pair QA or country overlay calculations.

## 2. Immutable cohort authority reopened
The authoritative cohort is docs/evidence/imf_bop_emde_20261119/coverage_qa/2026Q2_both_legs_candidate_cohort.csv, blob SHA-1 31f5bfe5adb59f4c1a139b6d8c54b5ad9fb672c8. Reopened its full content: exactly 63 rows, each with A_NFA_T_PRESENT and L_NIL_T_PRESENT. This establishes IMF panel membership only; not trade file completeness, national validation, or aggregate admission.
The 63 members are AGO, ALB, ARG, ARM, AZE, BDI, BGD, BIH, BLR, BLZ, BOL, BRA, CHL, CHN, COL, CPV, CRI, DOM, ECU, GEO, GIN, GMB, HND, HUN, IDN, IND, KAZ, KOS, LAO, LKA, LSO, MAR, MDA, MEX, MKD, MNE, MNG, MYS, NGA, NPL, PAK, PAN, PER, PHL, POL, PRY, ROU, RWA, SAU, SLB, SLV, SRB, THA, TJK, TLS, TUR, TZA, UKR, URY, UZB, VNM, WSM, ZAF.
No country was added or removed. Non-cohort high-priority trade countries remain outside the denominator.

## 3. Library inventory audit
- Recursive Library listing surfaced country-specific IMPORT_HS8/EXPORT_HS8 structures for many countries, but also numerous similarly named roots, legacy aliases, duplicate trade roots and non-cohort countries.
- A full recursive Library inventory/pagination attempt timed out before a complete 63-country manifest could be produced. Therefore no exact count of countries with four valid files is asserted.
- Presence of a country folder or HS8 subfolder is not proof of Value+Quantity pair completeness, correct country/direction, period, strict HS8, source receipt, mapping vintage, unit consistency or raw hashes.
- Existing overlays reused: CHN C323, SAU C324, IDN C325, MYS C326, THA C327, ZAF C328, VNM C331, NPL C343, ISR C344, KAZ C345, PER C338/C350/C352/C353/C355/C356. ISR is an overlay outside the immutable 63 cohort (not an additional cohort member). Overlay depth and periods differ; these cannot be treated as a comparable 63-country panel.

## 4. Queue decision / unfinished work
Per current queue and C356, Peru remains the active in-cohort blocker:
- C355 FY2025-26 mapping workbook hash exists, but FY2026-27 applicability remains UNKNOWN / NOT_ACCEPTED.
- Cross-vintage code presence only: Import 124/126, Export 2,216/2,225; unmatched codes unresolved.
- FY2025-26 March monthly Export and full 12-month monthly Import Value+Quantity remain missing; FY2026-27 capture is Apr-Sep only.
- Next Peru action requires official mapping effective-vintage evidence or FY2026-27 mapping bytes, plus user-supplied official monthly data/filter receipt. No CAPTCHA bypass.
No new official source evidence arrived in this turn, so the queue is not advanced to another country and no blocker is falsely closed.

## 5. 63-country comparison acceptance design
For every cohort member require four distinct files: IMPORT Value, IMPORT Quantity, EXPORT Value, EXPORT Quantity. Validate country/direction, source period, currency, quantity unit, source/filter receipt, mapping vintage, strict 8-digit HS8, pair alignment, duplicates/blanks, and SHA-256. Missing any leg/pair => PARTIAL / NOT_RANKED.
After accepted trade data, compute separate Import/Export product concentration and top HS8 products; do not sum mixed quantity units. Apply research-only 40/25/20/10/5 lens (bilateral scale, strategic input criticality, issuer earnings transmission, geopolitical/policy/logistics shock, provenance/timeliness) only when comparable raw inputs exist.
Commodity-sector channel is hypothesis only. Named issuer exposure requires shipment/counterparty/order/subsidiary filing and materiality. Market confirmation requires synchronized dated NSE, sector, FX, commodity, VIX and final FPI-DII evidence. No 1–5 session edge or stock call from trade data alone.

## 6. Acceptance
Part-7 completed as a verified preflight, fixed-cohort re-open and blocker decision. The all-63 Library manifest and comparable top-product matrix are NOT_COMPUTED / NOT_CERTIFIED. No percentage claimed; no new trade data accepted; no country promoted to FULL_PASS.
₹0; free official sources only; no paid APIs, external contact, CAPTCHA bypass, fabricated data, guessed mapping, HS8 padding, proxy substitution, IMF re-query, cohort rebuild, workflow dispatch or production integration. UNKNOWN is neither PASS nor FAIL.
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56x12), Engines A-E and IPO-PLX V2.0 unchanged.
