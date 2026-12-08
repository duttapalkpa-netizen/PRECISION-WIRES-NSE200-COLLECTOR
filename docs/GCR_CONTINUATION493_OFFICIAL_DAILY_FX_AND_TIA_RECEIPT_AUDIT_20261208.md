# GCR Continuation 493 — Official Daily FX and TIA Receipt Audit
Date: 2026-12-08 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR
Scope: three existing UAE event anchors only — HPCL 2026-06-11, IOC 2026-07-29, HPCL 2026-08-13. Research-only; no production changes.

## 1. Preflight and reuse
- Reopened Master Continuity Ledger through C492 and C492 report.
- Reused existing C485 event study, C490 H0 timestamp audit, C491 confounder audit and C492 UAE workbook audit unchanged.
- Recovered prior accepted FBIL probe artifact: workflow run 43025977169, artifact 13856618561, artifact SHA-256 c49f51c701215afd3d3783dfd2489a08f71ca19d44d6e09c22fbf6c444c1d4c9. Its date range is 2026-10-17 to 2026-11-04, so it does not contain any of the three UAE event dates. Artifact ZIP downloaded and inspected; its metadata confirms the public endpoint pattern below.

## 2. Official FBIL endpoint route confirmed; target raw payload still not retrieved
Existing accepted artifact metadata gives the exact official endpoint pattern:
`https://www.fbil.org.in/wasdm/refrates/fetchfiltered?fromDate=YYYY-MM-DD&toDate=YYYY-MM-DD&authenticated=false`
Example previously retained request for 2026-10-15 to 2026-10-16 returned HTTP 200 JSON with 14 records; the corresponding raw payload SHA-256 was `aeec99630a30d4b5961755c35e05b1e795dec1c39a373e48d95eca5edd165e27`.
A direct public-browser open attempt for the target-day URL returned inaccessible/internal-error rather than response bytes. No June/July/August target-date raw JSON, response metadata, retrieval timestamp or target-date SHA-256 was acquired in this task. Do not infer a daily value from a monthly average or from a non-FBIL source.

## 3. Daily official publication evidence: RBI Table 223
RBI official publication `PublicationsView.aspx?id=24048`, dated 31-Jul-2026, contains Table 223 “Daily Exchange Rate of the Indian Rupee”; the table states “Data based on RBI Reference Rate” and notes that FBIL commenced dissemination of reference rates from 10-Jul-2018.
- 2026-06-11: INR per USD 95.7205. This is an official RBI-published daily reference-rate observation, attributed to the post-10-Jul-2018 FBIL reference-rate series by the table note. It is a page/table observation, not the original FBIL API raw payload; status is OFFICIAL_DAILY_PAGE_OBSERVATION / RAW_BYTES_NOT_CAPTURED.
- 2026-07-29: not present in the inspected July 31 table excerpt, whose 2026-27 section ends at 2026-06-30. No official daily FBIL raw payload acquired; UNKNOWN.
- 2026-08-13: not present in the inspected July 31 table excerpt. No official daily FBIL raw payload acquired; UNKNOWN.

Source: https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=24048
The RBI page also confirms the semantic boundary: reference rate, not interbank OHLC. RBI's official notice says FBIL took over computation/publication from 10-Jul-2018: https://www.rbi.org.in/scripts/bs_viewcontent.aspx?Id=624

## 4. Similar-looking but excluded government USD-rate series
Mumbai Port Authority (Ministry of Ports, Shipping and Waterways) publishes a separate page titled “Datewise USD Rate Details”. It displays 2026-07-29 = 95.30 and 2026-08-13 = 95.01 (and 2026-06-11 = 95.15). The page does not identify these as FBIL reference rates or provide a methodology/benchmark mapping in the inspected material. These values are therefore recorded as a separate government-published USD-rate series only and EXCLUDED from the FBIL reference-rate control. They must not be substituted into the market FX event study.
Source: https://mumbaiport.gov.in/show_content.php?lang=1&level=2&lid=1130&ls_id=1419

## 5. TIA receipt/provenance recheck
Current official TIA portal shows data coverage January 2016–September 2026 and the Data Extraction dashboard. Official FAQ confirms the extraction sequence: choose year/month/country/import-export/HS level and value/volume, submit and enter CAPTCHA, then download CSV/Excel; it also confirms HS8 granularity and monthly downloads.
- Portal coverage/status is corroborated, but it is not a user-specific extraction receipt.
- No UAE-specific submitted-filter summary, CAPTCHA completion/download receipt, extraction timestamp, exact request payload, export manifest or original download response was available in the Library or GitHub records reviewed.
- The four `DGCIS_DATA` Library files previously identified remain Peru datasets, not UAE receipt files.
- Status remains UAE workbook content PASS at workbook-level; TIA extraction receipt NOT_CAPTURED; original export provenance PARTIAL / NOT_ACCEPTED.
Sources:
- https://trade-analytics.commerce.gov.in/public/indiaTrade
- https://trade-analytics.commerce.gov.in/public/de/quickfiles/FAQs_Final_Public_page.pdf#page=6
- https://trade-analytics.commerce.gov.in/public/de/quickfiles/User_manual_Public_Dashboard.pdf#page=22

## 6. Event-window FX evidence matrix
| Event | Daily FBIL reference-rate evidence | Value | Raw FBIL JSON | Accepted use |
|---|---|---:|---|---|
| HPCL 2026-06-11 | RBI Table 223 daily page observation | 95.7205 INR/USD | NOT_CAPTURED | Official published daily reference observation only; not raw-byte acceptance |
| IOC 2026-07-29 | Not verified | UNKNOWN | NOT_CAPTURED | No daily FX control |
| HPCL 2026-08-13 | Not verified | UNKNOWN | NOT_CAPTURED | No daily FX control |

No FX-adjusted event return was computed. The 1/3 page-observation evidence does not close the daily raw FBIL payload gate, does not resolve IOC's event-time timezone uncertainty, and does not establish causality.

## 7. Acceptance
- Prior FBIL endpoint pattern recovered from accepted raw-artifact metadata: PASS (route identity only).
- Target-date FBIL raw payload for 2026-06-11 / 2026-07-29 / 2026-08-13: NOT_CAPTURED.
- RBI Table 223 2026-06-11 published daily reference observation: PASS (page observation only; raw bytes not captured).
- Daily official FBIL values for 2026-07-29 and 2026-08-13: UNKNOWN.
- Mumbai Port datewise USD rates: EXCLUDED_SEPARATE_SERIES; not FBIL and no verified method mapping.
- TIA portal latest data availability through 2026-09: OFFICIAL_PORTAL_STATUS_PASS.
- UAE-specific TIA receipt/filter snapshot/export manifest: NOT_CAPTURED.
- FX-adjusted returns / matched-control causal study: NOT_TESTED.

Overall GCR remains PARTIAL / NOT_ACCEPTED / NOT_100_PERCENT_COMPLETE.

## 8. Next action
Do not repeat C492 or the existing FBIL October probe. Obtain official FBIL target-date JSON through the previously verified endpoint using an approved public retrieval session and preserve response bytes plus metadata; alternatively obtain the later RBI Table 223 issue covering July/August if it explicitly publishes the daily series. For TIA, the user must provide the portal's normal-session filter summary/download receipt or place the original export and manifest in Library; no CAPTCHA bypass or protected-session automation. Keep Mumbai Port USD rates separate and excluded.

₹0; official/free sources only; no external contact, synthetic rows, fabricated timestamps, proxy substitution, source promotion or production integration. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. UNKNOWN neither PASS nor FAIL.