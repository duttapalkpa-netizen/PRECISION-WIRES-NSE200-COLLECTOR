# GCR Continuation 495 — RBI Daily FX Turnover Event Context
Date: 2026-12-08 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR
Scope: existing UAE-related event anchors only — HPCL 2026-06-11, IOC 2026-07-29, HPCL 2026-08-13. Research-only.

## Preflight and reuse
- Reopened the current Master Continuity Ledger through C494 and the C494 report.
- Reused C485 event study, C490 H0 reconciliation, C491 confounder audit, C492 UAE workbook audit, C493 FX/TIA audit and C494 RBI archive/methodology audit unchanged.
- Reused existing RBI official source discovery records in Library. No raw NSE acquisition, workflow dispatch, paid source, PR merge or production integration.

## New official RBI daily turnover observations
RBI published weekly releases containing daily merchant and inter-bank foreign-exchange transaction tables. The target event dates are present:
- 2026-06-11: release dated 2026-07-13, Press Release 2026-2027/651, covering 08–12 June.
- 2026-07-29: release dated 2026-08-12, Press Release 2026-2027/873, covering 27–31 July.
- 2026-08-13: release dated 2026-09-09, Press Release 2026-2027/1080, covering 10–14 August.
The releases state all figures are USD millions and identify Merchant / Inter Bank, FCY/INR and FCY/FCY, Spot / Forward / Cancellation of Forwards, with separate Purchases and Sales rows. The source pages label the data provisional.

## Event-date spot turnover summary (USD million)
| Event date | Merchant FCY/INR spot purchases | Sales | Purchases minus sales | Inter-bank FCY/INR spot purchases | Sales | Purchases minus sales |
|---|---:|---:|---:|---:|---:|---:|
| 2026-06-11 | 4,741 | 5,909 | -1,168 | 18,314 | 17,205 | +1,109 |
| 2026-07-29 | 7,113 | 6,756 | +357 | 22,230 | 21,579 | +651 |
| 2026-08-13 | 6,826 | 7,817 | -991 | 13,653 | 12,774 | +879 |

The CSV also preserves FCY/FCY spot purchases/sales and their arithmetic difference. Differences are simple purchases-minus-sales arithmetic from the displayed provisional table; they are not labelled as net capital flows, directional USD demand, or INR appreciation/depreciation.

## Interpretation boundary
- This is a new official daily FX-market activity / turnover context variable. It may be retained as a descriptive event-day confounder candidate.
- It is NOT an exchange-rate observation, not the FBIL/RBI reference fixing, not interbank OHLC, not a currency-position series and not a capital-flow direction measure.
- The release dates are after the corresponding event dates; this is retrospective context, not evidence available to a trader at event time. Do not use as a point-in-time predictor.
- Values are provisional as stated by RBI. No claim is made that these values establish causation or explain the stock reaction.
- RBI Reference Rate raw payload remains NOT_CAPTURED for 29-Jul and 13-Aug; 11-Jun retains only the C493 RBI Table 223 page observation. TIA UAE receipt remains NOT_CAPTURED.

## Acceptance
- Official RBI source identity and event-date rows: PASS (published page/table observation).
- Daily turnover values and unit: PASS as published provisional observations; no raw downloadable file bytes or response hash captured.
- Derived purchase-minus-sales columns: arithmetic QA PASS; descriptive only.
- Daily USD/INR reference rate / FBIL raw payload: NOT_CAPTURED for all three dates (11-Jun page observation only from C493).
- FX-adjusted event return / matched-control causal study: NOT_TESTED.
- TIA UAE extraction receipt: NOT_CAPTURED.
- GCR overall: PARTIAL / NOT_ACCEPTED / NOT_100_PERCENT_COMPLETE.

## Sources
- RBI 13-Jul-2026, Foreign Exchange Turnover Data: 08–12 Jun 2026, Press Release 2026-2027/651: https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=63129
- RBI 12-Aug-2026, Foreign Exchange Turnover Data: 27–31 Jul 2026, Press Release 2026-2027/873: https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=63351
- RBI 09-Sep-2026, Foreign Exchange Turnover Data: 10–14 Aug 2026, Press Release 2026-2027/1080: https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=63558

## Next action
Do not reattempt the blocked RBI/FBIL archive or repeat the existing event study. Next independent task: inspect official RBI turnover releases for adjacent event windows only if a defined, pre-specified window is needed for the frozen confounder design; otherwise stop expanding turnover data and wait for the RBI archive raw file or user-provided UAE TIA receipt. Keep turnover separate from FX rates.

₹0; official/free sources only; no fabricated data, timestamps, proxy substitution or production integration. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. UNKNOWN neither PASS nor FAIL.
