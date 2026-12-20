# PRECISION-WIRES V11.3 — Research Verification 107, Part-41
**Date:** 20-Dec-2026 (Asia/Kolkata)
**Priority:** 100/100 — NSE MII source-route evidence and downstream-use permission gate
**Scope:** Continue from Part-40 without rebuilding prior work. Recheck the official All Reports catalogue and current NSE terms. Do not trigger a date-selected download, probe undocumented endpoints, or process NSE website data for simulation while permission remains unresolved.

## Decision
`PART41_OFFICIAL_MII_CATEGORY_AND_ROUTE_CORROBORATED__DATE_SELECTED_RESPONSE_AND_RAW_BYTES_NOT_CAPTURED__TERMS_OF_USE_SIMULATION_AND_AUTOMATED_COLLECTION_GATE_UNRESOLVED__NO_BACKTEST`

## 1. Mandatory continuity preflight / reuse
- Re-read the live main-branch Master Continuity Ledger: `docs/PRECISION_WIRES_V11_3_CONTINUITY_ACCEPTANCE_LEDGER.md`, blob SHA `a1678d0ab40c9c1bacbd81687dda73ade0f6758f`. Its tail contains Parts 38–40.
- Reused Part-40 boundary: 200/200 raw CSV byte-size + SHA-256 + embedded DATE1 PASS; dated active/eligible PIT membership accepted = 0; historical per-session ISIN continuity accepted = 0; NSE simulation/backtest-use permission unresolved; Fixed Rolling Backtest BLOCKED/NOT RUN.
- Reused Part-6 official route discovery and Part-12 terms/use-permission decision, plus Part-101 portal-export limitation. No duplicate archive, MII, identity, Engine A–E, CORE-672 or panel work.

## 2. Fresh official All Reports page evidence
- Current official All Reports page remains accessible as a public catalogue and shows the Historical Reports area, report-category controls, and date input.
- The catalogue lists the exact report category **“CM - MII - Security File (.gz) (NSE Listed securities)”** separately from **“CM - MII - Security File (.gz) (NSE Listed and BSE Exclusive securities)”**. These are distinct variants; the NSE+BSE-exclusive variant is not substituted for the NSE-only target.
- The indexed page content shows a date-wise report listing for 17-Dec-2026, including the NSE-only MII category and displayed filename `NSE_CM_security_17122026.csv.gz` (shown size 1.24 MB). This is catalogue/indexed page evidence only. It is not a captured date-selected browser response, generated download href, HTTP response header/body, or acquired raw payload.
- The official NSE circular NSE/MSD/60315 (19-Jan-2024) confirms the website path `https://www.nseindia.com/all-reports`, display name “CM - MII - Security File (.gz)” and filename family `NSE_CM_security_ddmmyyyy.csv.gz`, effective 05-Feb-2024. This corroborates route and naming convention, not a date-specific file receipt or permission for downstream simulation.

## 3. Permission boundary — controlling blocker
- Current official NSE Terms of Use says content/data may not be used for gaming, virtual trading or simulation activities; it also prohibits systematic or automated data collection (including scraping, mining, extraction and harvesting).
- The fixed historical rolling backtest is a simulation. Part-12 already classified this as a material terms/use conflict requiring authoritative written clarification/permission before using NSE website data for this purpose.
- Existing project constraints prohibit external contact and paid data. No permission request, download, endpoint probing, automated collection, or data processing was undertaken in Part-41.
- Public catalogue visibility and “available for download” presentation do not themselves establish permission for the project's simulation/backtest use.

## 4. Gate register
| Gate | Part-41 result |
|---|---|
| Live Master Ledger read-back through Part-40 | PASS |
| Official All Reports route/category corroboration | PASS (catalogue evidence only) |
| NSE-only MII variant distinguished from NSE+BSE-exclusive | PASS (category distinction) |
| Date-wise indexed listing / displayed filename | OBSERVED for 17-Dec-2026; not a download receipt |
| Exact date-selected response / generated href / HTTP headers and body | NOT CAPTURED |
| Original MII payload bytes / SHA-256 / schema / DATE1 / ISIN QA | NOT ACQUIRED / NOT RUN |
| Dated PIT active/eligible membership | 0 accepted; BLOCKED |
| Historical per-session SYMBOL+SERIES+ISIN continuity | 0 accepted; BLOCKED |
| NSE downstream simulation/backtest-use permission | UNRESOLVED / HARD GATE |
| Fixed Rolling Backtest and 2%–20% performance claims | BLOCKED / NOT RUN |

## 5. Next admissible work
1. Continue permission-safe static evidence review only; do not download or process NSE website data for simulation under the current unresolved terms.
2. Keep the frozen PIT/MII evidence requirements and 30-session January window unchanged; accept no inferred date mapping, filename-derived URL, or current snapshot as historical membership proof.
3. Reassess data acquisition only if the user changes the no-external-contact constraint and authoritative written permission is obtained, or a clearly authorized source/use basis is evidenced.

## 6. Invariants
₹0 spend; free official sources only; no paid APIs, external contact, undocumented endpoints, endpoint probing, scraping/harvesting, synthetic rows, fabricated timestamps, guessed mappings, forward-fill, date relabelling or unsupported source promotion. Engine A–E, CORE-672 (56×12), Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. No workflow dispatch, production integration, merge or backtest. UNKNOWN is neither PASS nor FAIL.

## Sources
- Official NSE All Reports: https://www.nseindia.in/all-reports
- Official NSE Terms of Use: https://betanseapi.nseindia.com/static/nse-terms-of-use
- Official NSE circular NSE/MSD/60315 (19-Jan-2024): https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf
- Prior GitHub evidence: Part-6, Part-12, Part-40 and Part-101.
