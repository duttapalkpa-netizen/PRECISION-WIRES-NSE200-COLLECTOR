# GCR Continuation 346 — Peru C338 monthly HS8 / DGCIS mapping blocker revalidation

Date: 2026-12-01 (Asia/Kolkata)
Scope: existing Peru (PER) in-cohort trade-to-India-equity task; no BOP re-query, no cohort rebuild.

## 1. Preflight and selection
Fetched current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry, India Market Transmission layer, C338 Peru report and fixed 63-country matrix/cohort. PER is explicitly in the immutable 63-country cohort. The queue explicitly says continue the existing Peru monthly HS8/mapping blocker before selecting another country. Netherlands appears as Tier-1 in the trade-priority overlay but is not in the fixed 63-country cohort CSV; it is therefore excluded from the 63-country task and cannot be substituted into its denominator. No PASS work was repeated.

## 2. Library trade files rechecked
Library search in this turn re-surfaced DGCIS_DATA (1)–(4); DGCIS_DATA (5) was not independently re-surfaced in this search and is retained only as a prior C338 Part-4 byte-audited Library artifact reference:
- DGCIS_DATA (1).csv — India exports to Peru, monthly value Apr-2025 to Feb-2026 only; 2,586 HS8 keys; 621,847 bytes; SHA-256 defe2054901fbc01fc6df80a728f1555bbd0939847fa943838ecab32b83c8a3f.
- DGCIS_DATA (2).csv — India exports to Peru, annual value; 2,646 HS8 keys; 212,144 bytes; SHA-256 c4143db2ca2766985bbd8915ecf525896a3ce39e1f6147eb9c8e4ab2a413b204.
- DGCIS_DATA (3).csv — India imports from Peru, annual value; 154 HS8 keys; 12,355 bytes; SHA-256 6c273db8aec7eebc45635be86b94a794245720710e1b8d540ef64b7b223d5150.
- DGCIS_DATA (4).csv — India imports from Peru, annual quantity; 154 HS8 keys; 12,522 bytes; SHA-256 b395b05a5803e5538a57783d9f38e9a2b9e1aaeddc7fa8492036548e2e7a637d.
- DGCIS_DATA (5).csv — India exports to Peru, annual quantity; 2,646 HS8 keys; 214,257 bytes; SHA-256 1fda99fd9e69bee6aea548e7f4ee3a1191c45797c1ed123afad085dc77909c70.
C338 established annual value/quantity exact HS-code and description pairing in both directions, all HS codes eight digits and no duplicate keys. Annual source totals remain: India exports USD1,149.132m; India imports USD8,870.465m; two-way USD10,019.597m. These are existing C338 accepted annual figures and are not recalculated/promoted here.

## 3. New Library search outcome
No new Peru March-2026 monthly export payload, no monthly import HS8 payload, and no original FY2025-26 DGCIS mapping workbook bytes/hash were located in this Library recheck. The old five-file dataset remains the only evidenced item-level base; no missing month or rows are imputed.

## 4. Fresh official TIA/DGCIS evidence
Current Department of Commerce TIA Data Extraction page states that current data is classified as per the latest DGCIS mapping of 2026-27 and visibly lists mapping-file years 2021-22 through 2025-26. The official 2025-26 mapping link was followed and resolved to the exact workbook URL https://www.dgciskol.gov.in/QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx. A direct download attempt against that exact official URL failed in this session, so original workbook bytes, sheet inventory, code/unit rows, file size and SHA-256 remain NOT_CAPTURED. The URL locator is now SOURCE_FOUND (stronger than the earlier generic locator), but applicability of the 2025-26 workbook to the already captured Peru extracts remains to be checked against the portal's statement that current data uses 2026-27 mapping.
The TIA page exposes Year Type, Import/Export, HS Type, Year, Months, Countries, HS Codes, QE and PC filters. TIA public portal currently reports data updated through September 2026. Official FAQ/user manual state that customized HS8 Value/Volume data can be filtered and downloaded as CSV/Excel after normal submission and CAPTCHA. This verifies the documented extraction path, not successful acquisition of Peru rows. No CAPTCHA bypass, proxy, or alternate mapping used.
Current Department of Commerce TIA Data Extraction page search result states:
- Current data is classified according to the latest DGCIS mapping for 2026-27.
- The mapping-files list visibly includes year links 2021-22 through 2025-26.
- The Data Extraction filters include Year Type, Import/Export, HS Type, Year, Months, Countries, HS Codes, QE and PC.
- TIA portal home reports latest DGCIS data updated through September 2026.
Official TIA FAQ states custom datasets may be extracted at HS8 through the Data Extraction dashboard in CSV/Excel after user filters; the FAQ and C338 record require normal interactive submission/CAPTCHA. The public page itself was reachable through search indexing, but opening the full interactive page timed out; the DGCIS mapping locator https://www.dgciskol.gov.in/QE_PC_HS_M was not accessible through this session. Thus a link/year label is not evidence of mapping workbook bytes, applicable code/unit rows, or hash.

## 5. GCR 40/25/20/10/5 decision
PER remains the active task due its Tier-2 targeted-sector status in the queue, fixed-cohort membership, large bilateral FY26 trade scale (Embassy baseline USD10.02bn, kept distinct from C338 raw DGCIS sum), and gold+copper concentration 97.419% in the existing Peru-to-India HS8 import file. However, no normalized cohort-wide trade scale or issuer-materiality/event response is available, so no numeric composite is calculated. No stock signal.

## 6. Current acceptance
- PER fixed-cohort membership: CONFIRMED.
- Annual import/export HS8 Value/Quantity structural pairing: prior C338 PASS retained; not repeated.
- Monthly export coverage: 11/12 months, March absent; 60 annual HS8 codes missing from monthly file — NOT_PASS.
- Monthly import HS8 payload: NOT_CAPTURED.
- FY2025-26 mapping workbook raw bytes/hash and 2026-27 mapping applicability bridge: NOT_CAPTURED / UNKNOWN.
- Issuer-specific exposure and synchronized NSE/sector/FX/commodity/final FPI-DII event panel: NOT_STARTED / UNKNOWN.
- PER national Q2-2026 BOP: DATA_CAPTURED; liability PASS; full-economy asset NOT_STARTED; vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED. Matrix unchanged.
- Macro-Geo P0 6/8; strict hard gate BLOCKED; candidate_release_allowed=false.
- 1–5 session equity edge UNKNOWN.

## 7. Exact next gate
User/authorized operator must complete normal official TIA interactive export if CAPTCHA is presented: FY2025-26; PERU; monthly; HS8; Value and Volume; Export and Import separately; capture March-2026 and full import months, retain exact Year Type, filter receipt, currency/unit, timestamp, raw bytes and SHA-256. Separately obtain original FY2025-26 mapping workbook bytes/hash and compare its code/unit bridge with the portal's stated current 2026-27 mapping. No CAPTCHA bypass, hidden endpoint, proxy mirror, paid source, or guessed mapping. Only after completeness/mapping gates pass may issuer join and synchronized market panel proceed.

₹0; free official sources only. No BOP/IMF re-query, workflow dispatch, production integration, cohort/matrix change, selector/ranking/weight/trading-rule change. CORE-672, Engines A–E and IPO-PLX V2.0 unchanged.
