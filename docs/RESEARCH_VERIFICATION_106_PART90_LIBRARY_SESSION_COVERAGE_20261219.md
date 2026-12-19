# Research Verification 106 — Part-90: January 2026 Week-1 Rolling Window Result (19-Dec-2026)

## User-requested result
A provisional historical market-wide target-touch evaluation has now been calculated from the Library workbook `NSE_MASTER_DATA_1.xlsx`. This is NOT the production PRECISION-WIRES selector backtest because the workbook does not establish point-in-time eligible membership or the exact frozen selector candidate list for January 2026.

## Data inspected
- Library file: `NSE_MASTER_DATA_1.xlsx`, 62,676,512 bytes.
- SHA-256: `d98a484dfe32474cf9a31d7a21c95dadaaafa543185d2c0790ab0d794097e676`.
- README says the Bhavcopy sheet contains NSE equity bhavcopy (all series), 01-Dec-2025 to 05-Oct-2026, 666,867 rows; source files were merged from an NSE master workbook, bhavcopy CSV and corporate-action workbook; exact duplicate index records removed.
- Bhavcopy sheet parsed: 666,867 data rows, 208 distinct DATE1 values, date range 2025-12-01 to 2026-10-05. 2,453 distinct EQ symbols observed in the Dec-2025/Jan-2026 extraction.
- Week-1 observed date rows: 2026-01-01 (3,078 all-series rows), 2026-01-02 (3,069), 2026-01-05 (3,102), 2026-01-06 (3,074), 2026-01-07 (3,089). Five cutoff dates evaluated.
- Warm-up: 20 prior observed dates available from 2025-12-03 through 2025-12-31.
- Forward observations available through 2026-01-14, enough for H+1/H+3/H+5 for the five cutoffs.
- Calculation: for each EQ symbol/date, entry = cutoff CLOSE_PRICE; target touch = any subsequent HIGH_PRICE within the next 1/3/5 observed dates >= entry × (1 + target%). This is gross target-touch, not an executable fill or net return. Universe is the set of EQ symbols with required rows for each cutoff/horizon. Candidate-day observations overlap across cutoffs.

## Pooled gross target-touch results
| Horizon | Target | Valid symbol-cutoff observations | Target touches | Hit rate |
|---|---:|---:|---:|---:|
| H+1 | +2% | 11,914 | 3,601 | 30.2249% |
| H+1 | +5% | 11,914 | 653 | 5.4809% |
| H+1 | +10% | 11,914 | 116 | 0.9736% |
| H+1 | +15% | 11,914 | 49 | 0.4113% |
| H+1 | +20% | 11,914 | 2 | 0.0168% |
| H+3 | +2% | 11,891 | 5,259 | 44.2267% |
| H+3 | +5% | 11,891 | 1,516 | 12.7491% |
| H+3 | +10% | 11,891 | 381 | 3.2041% |
| H+3 | +15% | 11,891 | 168 | 1.4128% |
| H+3 | +20% | 11,891 | 70 | 0.5887% |
| H+5 | +2% | 11,873 | 5,724 | 48.2102% |
| H+5 | +5% | 11,873 | 1,949 | 16.4154% |
| H+5 | +10% | 11,873 | 560 | 4.7166% |
| H+5 | +15% | 11,873 | 229 | 1.9287% |
| H+5 | +20% | 11,873 | 95 | 0.8001% |

## Interpretation and limitations
- These figures are the pooled all-EQ-universe baseline for five cutoff dates, not selected-signal precision, recall, or a prediction of future performance.
- The source workbook describes merged source files but does not supply a per-session original NSE URL/retrieval receipt/vintage for this sheet in the workbook itself.
- Point-in-time universe/security-master membership and ISIN continuity at each January cutoff are not established by the workbook; symbol-only matching was used.
- No corporate-action adjustment was applied to these short forward windows; the calculation is gross intraday-high target touch and does not account for fees, slippage, liquidity, circuits, entry timing or stop-loss ordering.
- Therefore the user's requested historical window now has a provisional result, while formal acceptance as a PRECISION-WIRES strategy backtest remains BLOCKED pending PIT universe, frozen selector predictions and source-vintage validation. UNKNOWN is not FAIL.

## Decision
PART90_LIBRARY_WORKBOOK_JAN2026_WEEK1_PROVISIONAL_MARKET_WIDE_TARGET_TOUCH_CALCULATED__NOT_SELECTOR_BACKTEST__FORMAL_ACCEPTANCE_BLOCKED__NO_PRODUCTION_CHANGE.

## Controls
No Engine A–E/CORE-672 rebuild, no selector/ranking change, no workflow dispatch, no merge, no production integration. ₹0 spend.
