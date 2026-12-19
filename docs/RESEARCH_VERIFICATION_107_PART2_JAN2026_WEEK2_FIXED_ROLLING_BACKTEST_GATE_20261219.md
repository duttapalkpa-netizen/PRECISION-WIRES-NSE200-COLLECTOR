# PRECISION-WIRES V11.3 — Research Verification 107, Part-2
**Date:** 19-Dec-2026 (Asia/Kolkata) | **Priority:** 100/100
**Evaluation:** Fixed Rolling Backtest & Continuous Improvement — January 2026, Week-2
**Decision:** `PART2_JAN2026_WEEK2_WINDOW_AND_SESSION_REQUIREMENTS_FROZEN__OFFICIAL_RAW_SESSION_BYTES_AND_PIT_UNIVERSE_NOT_AVAILABLE__BACKTEST_BLOCKED`

## 1. Mandatory continuity preflight / PASS reuse
- Re-read the main-branch Master Continuity Acceptance Ledger through Part-101; Part-101 report and QA are present. Reused the standing verified-NSE-session acquisition rule and Part-87/88/89 fixed rolling protocol. No PASS work was rebuilt.
- Reused Part-94 raw-session recovery result: canonical archive 198/200 verified, 2 UNKNOWN; archive date coverage begins 2026-02-01, so it cannot supply January 2026 Week-2 sessions or December 2025 warm-up.
- Reused Part-89 January Week-1 finding: January 2026 Week-1 was NOT RUN because the canonical archive did not contain January 2026 or the required December 2025 warm-up. No claim that Part-2 can bypass the same source gate.
- Reused the existing 2025-12-01..2026-10-26 merged Bhavcopy / rolling-proxy research material only as a discovery lead. It is not accepted as the required per-session original official NSE raw payload with retrievable source URL, retrieval receipt, immutable byte hash and point-in-time security identity. Prior A–E-labelled scans are technical proxies, not certified production Engine A–E outputs.

## 2. Freeze the requested Week-2 evaluation window
Interpret “January 2026 second week” as the second calendar week, Monday 05-Jan through Friday 09-Jan-2026. NSE's official 2026 Capital Market holiday circular lists 26-Jan as the January holiday; the 2025 official holiday circular lists 25-Dec as the December holiday. The 05–09 Jan target dates therefore form the requested Monday–Friday target window under the published holiday calendar.
- Target signal cutoffs: 05, 06, 07, 08 and 09-Jan-2026.
- Required 20-session warm-up before the first cutoff: 05-Dec-2025 through 02-Jan-2026, specifically the 20 dates listed in the session manifest.
- Required forward sessions for matured H+1/H+3/H+5 labels for the final 09-Jan cutoff: 12, 13, 14, 15 and 16-Jan-2026.
- Required distinct observed sessions across warm-up, target and forward maturity: 30 (20 + 5 + 5), with each date validated from its own official raw source file. The session list is a frozen requirement, not evidence that any file was acquired.

## 3. Official source route checks
- Official NSE Raw Data For Research portal: https://data.nseindia.com/raw-data. Its indexed official page describes a dataset selector, year selector and “Download now” CSV preparation action. It does not expose the dataset option values or a dataset-specific historical daily Full Bhavcopy/CM-UDiFF export URL in the accessible page representation.
- Official NSE All Reports page: https://www.nseindia.in/all-reports. It exposes date-driven daily report categories; this check did not obtain January 2026 date-selected report links or payload bytes.
- Direct official archive probes were attempted for `sec_bhavdata_full_05012026.csv`, `sec_bhavdata_full_16012026.csv` and `BhavCopy_NSE_CM_0_0_0_20260105_F_0000.csv.zip`. The web retrieval tool returned inaccessible/internal errors for all three; no HTTP status, response body or payload bytes were obtained. This is not a 404 and does not prove the datasets are absent.
- The search index returned non-official technical documentation describing familiar NSE URL patterns. These patterns were not promoted as official evidence, not used to infer a successful download, and not used to create synthetic or relabelled files.
- No external contact, vendor route, paid API or third-party mirror used.

## 4. Data acquisition / QA status
| Gate | Required | Result |
|---|---|---|
| Warm-up raw files | 20 | 0 acquired in this Part |
| Target-week raw files | 5 | 0 acquired in this Part |
| Forward maturity raw files | 5 | 0 acquired in this Part |
| Official source URL + retrieval receipt per file | 30 | NOT VERIFIED |
| Raw byte count + SHA-256 | 30 | NOT RUN |
| Schema / unique DATE1 / session-date match | 30 | NOT RUN |
| Duplicate-key and row-count QA | 30 | NOT RUN |
| Point-in-time universe / ISIN continuity | all cutoffs | NOT ESTABLISHED |
| Matured H+1/H+3/H+5 labels | all target cutoffs | NOT RUN |
| Fixed rolling backtest | 5 cutoffs | BLOCKED / NOT RUN |

The canonical archive's 198/200 status is a separate 2026-02-01..2026-11-20 coverage result; it cannot be reused as evidence for the January window. The 2 remaining UNKNOWN canonical files are also not the January source gap.

## 5. Backtest and performance decision
- No backtest execution was performed because raw-session provenance, 20-session warm-up, point-in-time eligible universe/ISIN continuity and forward maturity are not accepted.
- No +2%, +5%, +10%, +15% or +20% precision, hit-rate, recall, false-positive, sample-size or confidence percentage is reported for this week.
- No gross target-touch or cost-aware replay result is generated. Existing proxy workbook metrics must not be relabelled as V11.3 Engine A–E performance or accepted Week-2 results.
- No evaluation-set tuning, look-ahead, date substitution, forward-fill, guessed symbol/ISIN mapping or synthetic row was used.

## 6. Continuous-improvement learning (append-only)
- High-impact root cause: historical weekly backtest readiness is controlled by acquisition provenance and point-in-time universe, not by availability of a merged workbook or a plausible URL pattern.
- Improvement: maintain a per-session acquisition ledger with explicit `NOT_ATTEMPTED`, `ATTEMPTED_NO_RESPONSE`, `ACQUIRED_UNVERIFIED`, `VERIFIED` states; only `VERIFIED` can enter the frozen session spine.
- Improvement: freeze target, warm-up and forward dates before acquisition; reject a week atomically if any required raw session, identity gate or matured label is missing.
- Next priority 100/100: recover the 30 exact daily official raw files for this window with source receipts and verify each file; then establish PIT eligible membership/ISIN continuity and label maturity. Only after all gates pass may the frozen 5-cutoff evaluation execute.

## 7. Invariants
₹0; official/free NSE sources only. No paid APIs, external contact, synthetic data, fabricated timestamps, guessed mappings, forward-fill, date relabelling, production selector/ranking changes, workflow dispatch, merge or production integration. Engine A–E, CORE-672, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE remain unchanged. UNKNOWN is neither PASS nor FAIL.
