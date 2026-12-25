# PRECISION-WIRES Research Verification 106 — Part-63
Date: 18-Dec-2026 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR

## 1. Mandatory continuity preflight and prior-work disposition
- Re-read GitHub Master Continuity Ledger on main; exact current blob before this part: 041eb0e5ea48e50333edd69de059bc518325f407. Its persisted tail ends at Part-58. The claimed Part-59–Part-62 records were not present in this main-branch Ledger read-back.
- Searched the Library for Part-61 (Decimal precision / JSON metric sidecar / newline encoding / 9-of-9 CI) and Part-62 (canonical processed panel / provenance / H+5 boundary / H+1 UNKNOWN) reports. No matching Part-61 or Part-62 report was returned by the Library search. Therefore their claims are NOT independently verified or silently accepted.
- Reused the already accepted Run #553 / workflow run 50098090645 / artifact 17138800063; did not collect NSE data, rebuild the panel, rerun CORE-672 or Engines A–E, or dispatch a workflow.
- Existing Part-57 four-test contract and Part-58 four-test artifact-validator evidence were treated as historical PASS evidence only; neither was mistaken for end-to-end integration.

## 2. Original Run #553 artifact recovery and integrity
- Downloaded the original GitHub Actions artifact #17138800063 for run #50098090645.
- ZIP size: 63,733,200 bytes. Independently recomputed ZIP SHA-256: b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd (matches the recorded GitHub artifact digest).
- Reused original exports: outputs/backtest/walk_forward_universe_probabilities.csv (259,326 rows), walk_forward_predictions.csv (3,000 rows), and walk_forward_metrics.json.
- Universe: 2,931 unique symbols, 100 cutoffs, zero duplicate CUT_OFF+SYMBOL keys. Predictions: 3,000 rows, zero duplicate keys, selected key join 3,000/3,000.
- Input SHA-256: universe CSV 4b7938401e0c0fc53276525f1dcc8e8e862f9dabc33f1131b05d21695d2fc0af; predictions CSV 5866d5ab9357e2b3deb845138b5d3d4fdc725846d681b31469cc8637834e6227; original metrics JSON 51149e9ba05313016394058cf81c6a3675ece739b3c52fcec600f7c570d5bc3a.

## 3. New bounded task: real-input research-only metric sidecar
- Added research/part63_run553_metric_sidecar.py. It reads the exact Run #553 universe/prediction CSVs, parses outcome tokens with Decimal (not float), checks unique composite keys, selected-to-universe key and label equality, explicit valid/censored counts, and TP+FP / TP+FN identities.
- JSON and CSV are serialized from the same in-memory immutable three-target metric rows. The sidecar asserts exact row-count and field parity after round-trip.
- Added qa/test_part63_run553_metric_sidecar.py; 5/5 focused tests PASS locally. These tests use the already audited Run #553 aggregate counts, not fabricated market rows.
- The script was also executed against the recovered original artifact CSVs; it produced corrected CSV, JSON and a machine-readable manifest. Corrected CSV/JSON exact parity = PASS.

## 4. Corrected exact-Decimal metrics
| Target | Universe | Valid | Censored UNKNOWN | Positives | Selected | TP | FP | FN | Precision | Recall | Base rate |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| +5% H+1 | 259,326 | 259,174 | 152 | 23,307 | 3,000 | 693 | 2,307 | 22,614 | 23.10% | 2.9733556% | 8.9928002% |
| +10% H+3 | 259,326 | 259,326 | 0 | 10,209 | 3,000 | 1,265 | 1,735 | 8,944 | 42.1666667% | 12.3910275% | 3.9367437% |
| +20% H+5 | 259,326 | 259,326 | 0 | 2,083 | 3,000 | 563 | 2,437 | 1,520 | 18.7666667% | 27.0283245% | 0.8032361% |

- Exact Decimal boundary retained: values lexically below 20 (including 19.999999999999996) are not rounded up. This confirms Part-58's correction: H+5 positives 2,083 and selected TP 563; earlier 2,187 / 568 counts are superseded.
- H+1's 152 absent-next-session rows remain censored UNKNOWN, not negatives. Valid denominator is 259,174.
- Original Run #553 JSON precision agrees with the recomputed CSV for all three targets. Original JSON recall and base_rate disagree for all three targets because their denominator/population is not the exported eligible universe. This is an observed unresolved defect in the original JSON producer, not a PASS.
- Corrected sidecar CSV/JSON parity is PASS; this does NOT retroactively make the original Run #553 JSON/CSV parity PASS and does not validate V11.4.

## 5. Existing processed-panel identity (no rebuild)
- Reused the processed panel inside the same original artifact: data/processed/nse_eq_200_sessions.csv; 510,916 rows, 21 columns, 200 distinct DATE values; SHA-256 bfe1c0ae7d89c977d3ec32f85af83379ff85394473f2ce5b1ce99e94acfd32dd.
- This establishes byte identity and row/date-label metadata for this artifact only. It does not independently certify 200 valid NSE trading sessions, PIT membership, or historical eligibility; prior holiday/session-semantic limitations remain in force. No canonical 200-session semantic promotion is made.

## 6. GitHub persistence
- Research utility commit: 5bb5fc4a67e4fc6d398f1a518994312acfbdd636; GitHub blob SHA-1 read-back: 214fda2c3d564e925fd7e49dcd6e755469a8cf01.
- Focused tests commit: d65d7f0653d8b2e9a92236ea2048b7965b7ce003; GitHub blob SHA-1 read-back: b2b5f6f4652462477dec48476ab9fec36e4e4373.
- Local 5/5 focused tests PASS. No GitHub Actions workflow was dispatched; therefore CI status for these new tests is NOT RUN, not PASS.
- Sidecar output hashes: CSV 560df1dde6c803d704e507b6c36caf1396357c0935c724177ad1673b3387abdc; JSON 993ae482491bb80323ac5127db7aa4205b255c09075f48b3da661716204d4f61; manifest e4355eeeb920ae97569a31e5865762435d2b9d13474d85e902df6d0177f6c471.
- No production pipeline, selector, ranking, threshold, Engine A–E, CORE-672 or IPO-PLX change. ₹0 spend; no NSE acquisition, external contact, synthetic market rows, fabricated timestamps or production integration.

## 7. Acceptance and next bounded action
- Original artifact ZIP integrity: PASS.
- Original CSV key uniqueness and selected join: PASS (3,000/3,000).
- Exact Decimal outcome parsing and H+5 20% boundary: PASS.
- H+1 152 censored UNKNOWN preserved: PASS.
- New sidecar corrected CSV/JSON same-table exact parity: PASS.
- New local focused tests: 5/5 PASS; GitHub Actions CI: NOT RUN.
- Original JSON recall/base-rate parity: FAIL/OPEN.
- Part-61/62 reports/claims: NOT VERIFIED in current Library / main Ledger.
- Processed panel 200 valid-session semantic acceptance: NOT REASSERTED.
- V11.4: NOT VALIDATED. No candidate ranking or prospective mover claim is produced by this metric-reconciliation task.

Next: keep the new sidecar on the research-only path; review it at the exact Run #553 workflow head, make the original metrics producer consume the same eligible-universe metric table only in a separately isolated non-production validation branch, and run targeted CI there. Do not patch production or rebuild historical data.
