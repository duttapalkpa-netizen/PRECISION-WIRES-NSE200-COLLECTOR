# GCR Continuation 474 — Research Verification 87, Part 2
Date: 2026-12-08
Scope: Trade → Commodity → Indian Listed Company → Stock Market Impact; synchronized event-window preflight and first observable session for the BPCL Russian-crude sourcing event.

## Continuity
- Read the current Master Continuity Ledger (blob a2faa07a09cd479ae34d63428abfcd516859f77b) and C474 Research Verification 87 Part 1.
- Reused the C472/C473/C474 crude HS8 and issuer evidence; no repeated trade/commodity retrieval, no new country cohort, no production change.

## Event selected and timestamp
- Business Standard's Reuters-syndicated BPCL report says BPCL expected lower Russian crude purchases in November because West Asian grades were more commercially viable; BPCL's CFO made the statement after quarterly earnings.
- Last updated 26-Oct-2026 2:33 PM IST. This is the first verifiable publication timestamp used for this event. The underlying CFO statement time and exact NSE filing timestamp were not independently captured.
- The event is relevant to BPCL (NSE: BPCL) directly; other refiners are comparison peers only.

## Market data actually available in the Library
Materialized and inspected file 8_file_000000001b7c8211aeb3ebf120d803f4.dat (workbook title: NSE MASTER FILE 4).
- NSE DATA CENTRE sheet: 52,858 rows, 15 unique trading dates from 05-Oct-2026 through 26-Oct-2026. 20-Oct is absent; workbook Contents says its file was a duplicate copy of 19-Oct.
- Workbook SHA-256: 851c01e3b0ee961475ff690bdb4539e2b07ace41295c9c412ce9d701ca8092b9.
- The event date 26-Oct exists, but the workbook ends on that date; no H+1 to H+5 sessions are present. It is a Library-held NSE-format workbook; the source download receipt/official archive checksum was not included in this materialization, so do not overstate independent source provenance.

## 26-Oct-2026 H+0 descriptive close-to-previous-close results
| NSE symbol | Previous close (₹) | Close (₹) | H+0 raw return | Traded quantity | Delivery % |
|---|---:|---:|---:|---:|---:|
| BPCL | 281.95 | 290.40 | +2.9970% | 7,563,944 | 47.69 |
| HINDPETRO | 338.30 | 343.45 | +1.5223% | 4,503,884 | 44.94 |
| IOC | 129.09 | 130.85 | +1.3634% | 4,414,727 | 40.14 |
| MRPL | 162.25 | 182.61 | +12.5485% | 113,992,434 | 8.79 |

BPCL exceeded the simple median return of the three listed comparison refiners by about 1.475 percentage points. This is a descriptive same-day peer comparison only. MRPL's unusually large return and volume are retained as observed, not removed or attributed to crude sourcing.

## Commodity/FX/index controls
- EIA official daily Brent spot table shows 26-Oct-2026 at USD128.12/bbl; 27-Oct 123.10; 28-Oct 119.20; 29-Oct 115.28; 30-Oct 120.15. 23-Oct was USD128.30/bbl. This is a market control series, not a Dubai/Oman differential or BPCL's landed crude price.
- NSE official All Reports confirms the current UDiFF Common Bhavcopy Final ZIP format and says the former CM Bhavcopy CSV was discontinued from 08-Jul-2024. NSE's historical archive page provides Security-wise Price Volume Archives and Historical Index Data routes.
- NSE Indices' official historical-data portal supports date-range queries for index OHLC; the relevant Nifty Energy and Nifty 50 payloads were not downloaded here.
- RBI's official Reference Rate Archive supports USD/date filtering and Excel download; no 26-Oct USD/INR payload was retrieved in this part.
- Therefore Nifty Energy/Nifty 50 and USD/INR controls are MISSING for this event-window audit.

## Interpretation boundary
- BPCL +2.997% is the observed 26-Oct full-session close-to-previous-close return; because the news timestamp is 2:33 PM IST and only daily OHLC is available, the daily return includes pre-publication trading and cannot isolate a post-publication reaction.
- No market-model/market-adjusted abnormal return can be calculated without synchronized Nifty Energy/Nifty 50 series.
- H+0 is descriptive only; H+1/H+3/H+5 are NOT_TESTED because the available Library bhavcopy ends on 26-Oct.
- Event-caused stock impact remains UNKNOWN. No causal conclusion, company procurement share attribution, or trade signal is authorized.

## Acceptance
- Dated BPCL event + publication timestamp: VERIFIED (secondary syndicated report).
- 26-Oct raw close/volume/delivery rows for BPCL, HINDPETRO, IOC and MRPL: CAPTURED in Library workbook.
- H+0 raw close-to-previous-close returns: CALCULATED.
- Brent daily control for H+0: VERIFIED from EIA.
- Official NSE archive route/format: VERIFIED; post-event payload not captured.
- Nifty Energy/Nifty 50 controls: NOT_CAPTURED.
- USD/INR control: NOT_CAPTURED.
- H+1/H+3/H+5: NOT_TESTED.
- C474 Part 2 result: PARTIAL; no event attribution PASS.

## Next single action
Acquire the official NSE UDiFF daily bhavcopies and Nifty Energy/Nifty 50 historical index payloads for 27-Oct through 03-Nov-2026, plus RBI USD/INR reference-rate observations for 26-Oct through 03-Nov; validate trading-session continuity and SHA-256, then calculate H+1/H+3/H+5 and market-adjusted abnormal returns. Do not re-download already-held 05–26 Oct data.

## Constraints
₹0; free official sources only; no paid API/subscription, no external contact, no synthetic data, no fabricated timestamps. UNKNOWN neither PASS nor FAIL. Fixed 63-country cohort and all V11.3 production invariants unchanged. No production integration or PR merge.