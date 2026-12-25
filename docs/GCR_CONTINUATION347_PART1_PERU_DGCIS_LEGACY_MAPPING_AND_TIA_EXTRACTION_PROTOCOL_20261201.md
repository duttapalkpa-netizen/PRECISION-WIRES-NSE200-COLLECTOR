# GCR Continuation 347 — Peru official DGCIS legacy mapping route and TIA extraction protocol

Date: 2026-12-01 (Asia/Kolkata)
Scope: continue existing PER C338/C346 monthly HS8 and mapping gate; no new country selection, BOP retry or cohort rebuild.

## 1. Preflight and duplicate gate
Re-fetched current Master Continuity Ledger, Priority Queue, Historical Task Registry, India Market Transmission layer and C346 report. Queue still directs completing Peru's monthly HS8/mapping blocker before selecting another country. Re-searched Library for Peru March-2026 monthly export, FY26 monthly import, and mapping workbook; no new raw files were surfaced. Existing annual import/export Value+Quantity PASS from C338 remains accepted and was not repeated.

## 2. New official route discovery
The new DGCI&S URL https://www.dgciskol.gov.in/QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx opens a New Website Coming Soon page, which links to the legacy DGCI&S site. Following the official legacy-site link reaches https://old.dgciskol.gov.in/Home.aspx. Its homepage contains the official Commodity Composition of QE Groups and PC Groups year links, including 2025-26. Clicking the 2025-26 mapping link resolves to https://old.dgciskol.gov.in/QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx, but the web retrieval layer rejects the XLSX MIME type (unsupported content-type) and the container download attempt also failed. Therefore mapping workbook raw bytes, SHA-256, sheet inventory and mapping rows remain NOT_CAPTURED. Do not treat the locator or failed fetch as a mapping PASS.
Official legacy homepage says latest finalised export/import data through August 2026 and is last updated 20-Nov-2026. The newer TIA dashboard currently says data updated through September 2026 and classification uses latest DGCIS 2026-27 mapping. Preserve this vintage distinction; do not assume the two dashboards are synchronized.

## 3. TIA extraction protocol verified from official sources
Official TIA Data Extraction page currently exposes FY2025-26, all 12 month selectors, country, Import/Export/Both, HS2/4/6/8, HS selection, Value/Volume and currency controls. Official FAQ states the user selects Year Type, months, country, direction, HS level, Value/Volume and currency, submits and enters CAPTCHA, then downloads CSV or Excel; monthly extracts are supported. FAQ also states all-country × all-commodity HS8 bulk downloads are restricted above 10,000 rows. This does not prevent country-specific PERU extraction but confirms that normal interactive CAPTCHA/download is the approved route. No CAPTCHA bypass or hidden API was attempted.

## 4. Current Library evidence and gate state
The only Peru annual files remain the five C338 DGCIS_DATA CSVs:
- Export annual value: 2,646 HS8; Export annual quantity: 2,646 HS8; exact HS key/description pairing PASS.
- Import annual value: 154 HS8; Import annual quantity: 154 HS8; exact HS key/description pairing PASS.
- Annual totals from source TOTAL rows: India exports USD1,149.132m; India imports USD8,870.465m; two-way USD10,019.597m. Retained as C338 accepted source totals.
- Monthly export file remains Apr-2025–Feb-2026 only, 11/12 months, 2,586 codes; 60 annual export HS8 codes are absent.
- Monthly import HS8 file remains NOT_CAPTURED.
- FY25-26 mapping raw bytes/hash remain NOT_CAPTURED; FY25-26 vs current 2026-27 mapping applicability UNKNOWN.

## 5. GCR decision
Peru remains the active in-cohort country trade overlay. No fresh market/issuer evidence was added. GCR 40/25/20/10/5 remains qualitative only; no normalized score. Issuer transmission and synchronized NSE/sector/FX/VIX/final FPI-DII panel NOT_STARTED; 1–5 session edge UNKNOWN. PER BOP matrix unchanged: liability PASS, full-economy asset NOT_STARTED, vintage PENDING, FULL_PASS NO, aggregate NOT_AUTHORIZED. Macro-Geo P0 6/8; strict hard gate BLOCKED; candidate_release_allowed=false.

## 6. Next gate
Use normal user-side official TIA dashboard interaction: FY2025-26, PERU, monthly, HS8, Value and Volume; Export and Import separately; all 12 months. Capture filter receipt, selected Year Type, currency/unit, export timestamp, original CSV/XLSX bytes and SHA-256. Download FY2025-26 mapping workbook through the official legacy site using a normal browser session; retain bytes/hash and inspect code/unit changes. If download is blocked, user may upload the downloaded official workbook and CSVs here. Only after these gates pass proceed to commodity issuer mapping and synchronized NSE event panel.

₹0; free official sources only. No BOP/IMF re-query, workflow dispatch, cohort/matrix change, production integration, selector/ranking/weight/trading-rule change. CORE-672, Engines A–E and IPO-PLX V2.0 unchanged.