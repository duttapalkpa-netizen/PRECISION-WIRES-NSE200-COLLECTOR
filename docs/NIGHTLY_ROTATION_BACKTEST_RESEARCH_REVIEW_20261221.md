# PRECISION-WIRES V11.3 — Nightly Rotation Backtest & Research Performance Review
Date: 21-Dec-2026 (Asia/Kolkata) | As-of: 21-Dec-2026 21:56 IST
Status: PARTIAL — artifact-level shadow diagnostics reproduced; V11.4 remains NOT VALIDATED; daily EOD/missed-winner audit BLOCKED.

## 1. Ultimate 2% / 5% / 10% / 15% / 20% Stock-Capture Alert

Unique-symbol capture cannot be stated because the archived population is keyed by CUT_OFF+SYMBOL and distinct-symbol deduplication across cutoffs was not supplied. The following exact-decimal eligible-primary signal-row diagnostics come from immutable Run #553; they are NOT VALIDATED V11.4 performance.

| Target / horizon | Eligible signal rows | Mature/valid rows | Captured selected TP rows | Missed eligible positive rows (FN) | Selected FP rows | Row capture / recall | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| +2% / H+1 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | NOT AVAILABLE |
| +5% / H+1 | 259,326 eligible; 259,174 valid | 259,174 | 693 | 22,614 | 2,307 | 2.9734% | NOT VALIDATED |
| +10% / H+3 | 259,326 | 259,326 | 1,265 | 8,944 | 1,735 | 12.3910% | NOT VALIDATED |
| +15% / H+5 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | NOT AVAILABLE |
| +20% / H+5 | 259,326 | 259,326 | 563 | 1,520 | 2,437 | 27.0283% | NOT VALIDATED |

Counts are CUT_OFF+SYMBOL signal rows, not distinct stock names. +5 H+1 has 152 censored/UNKNOWN eligible labels excluded from its valid-label denominator. The future-high label is an intraday high-touch diagnostic; close-to-close and executable trade wins are separate and not established here.

Selected-row metrics (3,000 selected rows; exact-decimal parser):
- +5 H+1: TP 693, FP 2,307, FN 22,614; precision 23.10% (Wilson 95% CI 21.63–24.64%); recall 2.9734% (2.763–3.199%); F1 5.2686%.
- +10 H+3: TP 1,265, FP 1,735, FN 8,944; precision 42.1667% (40.41–43.94%); recall 12.3910% (11.766–13.044%); F1 19.1536%.
- +20 H+5: TP 563, FP 2,437, FN 1,520; precision 18.7667% (17.41–20.20%); recall 27.0283% (25.16–28.98%); F1 22.1523%.
F1 intervals not computed. These intervals describe only this artifact's row proportions and do not resolve PIT/session/source-permission blockers. No unique-symbol rate is inferred.

## 2. Three independent performance tracks

1. V11.4 Historical Behavioural Selector — NOT VALIDATED. Part-64 executed Part-59 on the full immutable Run #553 artifact and reconciled selected ⊂ eligible ⊂ raw, shared outcomes, and 5/5 regressions. However raw session integrity remains 198/200; dated PIT membership and historical ISIN continuity are not accepted; source-use permission and corrected session spine remain open. No V11.4 performance PASS.
2. V11.3 Cost-aware Trade Replay — UNKNOWN / NOT_AUTHORIZED. No user-approved entry/exit/stop/circuit/position-sizing/overlap assumptions or independently reconciled replay.
3. GCR — PAUSED / BLOCKED under the 10-Dec user instruction. No GCR work or production integration performed.
H+3 State calibration remains UNKNOWN unless at least 50 fully matured observations are evidenced.

## 3. Morning alert and maturity review

Morning alert run: 62afc1c0-b868-8333-8f3b-5149636967a1; cutoff 21-Dec-2026 08:45 IST; 0 hard-gate qualified, 5 provisional. The morning report was returned in the automation result, not found as a dated repository file.
Carry-forward research leads only, not newly ranked from today's EOD:
1. Patel Retail — PATELRMART — prior reported reference ₹250.48 (18-Dec; stale/unreconciled).
2. Samhi Hotels — SAMHI — ₹156.10 (18-Dec; stale/unreconciled).
3. Jaykay Enterprises — JAYKAY — ₹222.05 (18-Dec; stale/unreconciled).
4. Kolte-Patil Developers — KOLTEPATIL — ₹473.00 (18-Dec; stale/unreconciled).
5. TARC — TARC — ₹125.25 (18-Dec; stale/unreconciled).
No current official close, timestamped quote, current delivery/RVOL, or calibrated target probability was verified. NSE All Reports showed no 21-Dec EOD package at review time; 18-Dec remained the latest complete EOD package. Therefore today's H+1/H+3/H+5 outcomes, adverse excursion and hit/miss counts are PENDING/UNKNOWN. Next regular equity session is 22-Dec-2026; 25-Dec is listed as an equity holiday.

## 4. Actual change versus prior comparable report

- Part-64 completed the previously unexecuted Part-59 full-artifact task: reused workflow Run #553 (ID 50098090645), artifact #17138800063, 63,733,200 bytes, SHA-256 b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd. Job 154462049784 SUCCESS. Populations: raw 265,522 CUT_OFF+SYMBOL keys; eligible 259,326; selected 3,000; raw outside eligible 6,196. Subset/outcome reconciliation passed; precision parity 3/3; regressions 5/5 PASS.
- Part-62/63 resolved T20 parser drift: 104 eligible rows and 5 selected rows stored as 19.999999999999996; exact-decimal positives 2,083 and selected TP 563, not default-parser 2,187/568. T5/T10 classifications unchanged.
- Part-65 found no additional original bytes: canonical raw integrity remains 198/200; exact 2026-02-01 and 2026-11-08 payloads remain missing.
- No fresh full-NSE EOD mover scan or selector decision trace was available for 21-Dec; no new winner/missed-winner causal claims.

## 5. Best 3 Stocks per Target

Historical winners: +2, +5, +10, +15, +20 all UNKNOWN/BLOCKED for independently accepted unique-symbol ranking. Prospective candidates: no target-specific Best-3 validated. The five morning names remain low-evidence provisional carry-forward only; no historical result is used as prospective proof.

## 6. Selection Failure & Missed-Winner Root-Cause Audit

21-Dec full NSE EQ daily mover register: BLOCKED because official EOD Bhavcopy/full delivery rows were not available in the retrieved NSE report page at review time. Missing fields: complete EQ series/symbol/ISIN, OHLC, traded quantity/value, delivery, corporate-action path, price-band/surveillance joins and retrieval receipts. Same-cutoff PIT eligible universe and selector decision trace are also unavailable. False positives: PENDING. Missed winners: UNKNOWN, not zero. Root cause UNKNOWN; no filter/engine blame.

## 7. Prior lessons applied

- Part-58/59 denominator separation: applied in Part-64; raw date-only diagnostic kept separate from eligible-primary denominator.
- Part-62/63 decimal boundary lesson: exact-decimal threshold used; 19.999999999999996 is below 20%; parser-only false positives excluded.
- Part-33/65 fail-closed raw integrity: 198/200 only; two missing originals remain BLOCKED.
- Part-34/39 identity continuity: 3,001 symbol+series anchor pairs had 2,958 matches / 43 unmatched, but historical per-session ISIN and dated active/eligible membership remain unaccepted.
No new causal or predictive lesson is justified from today's immature alert.

## 8. Next bounded research actions

1. Recover exact original payloads sec_bhavdata_full_01022026.csv and sec_bhavdata_full_08112026.csv or their original source bundles. Acceptance: CRC, exact bytes, SHA-256 and embedded DATE1 match. Artifact: raw-source recovery QA/manifest. Blocker: not found in Library or Run #398 inventory.
2. Resolve dated active/eligible membership and per-session MII/ISIN continuity using already-held permitted official evidence. Acceptance: complete date×symbol×series identity joins and explicit unmatched/excluded counts. Artifact: PIT membership/ISIN reconciliation. Blocker: Part-39 accepted count remains zero; 43 anchor pairs unmatched.
3. After official 21-Dec EOD files become available through permitted NSE report route, verify source receipt and row QA before full-universe mover reconciliation. Artifact: universe_missed_winner_reconciliation.json. Blocker: no 21-Dec EOD package visible and NSE source-use permission gate remains open.
No new 120-minute workflow was run. No synthetic data, forward-fill, guessed mappings, fabricated timestamps or look-ahead used.

## 9. Daily Lessons-Learned & Research Integration Loop

New lesson: none; today's alert outcomes are immature and EOD universe unavailable. Existing lessons carried forward: Part-59 denominator separation, Part-62/63 decimal precision, Part-33/65 raw fail-closed status. No duplicate IDs and no new predictive research note. Next verification: raw-source recovery, PIT membership/ISIN continuity, then dated EOD mover/outcome reconciliation.

## 10. Preservation / invariants

₹0 spend. No new workflow dispatch, NSE acquisition, external contact, production integration, selector/ranking/threshold change, Engine A–E rebuild, CORE-672 rebuild or IPO-PLX change. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. Observation-only; UNKNOWN is neither PASS nor FAIL.

## Evidence references

- Run #553: workflow run 50098090645; job 154462049784; artifact 17138800063; head commit bb9ff16e40ad2d2df855bad48f2e0d8d2567c5dd.
- Part-64 report SHA-256 a4de572eaadde080aca3a5d2579305c4bec56c34b4521adae9d7ea2bf640a78f; QA SHA-256 949aea504f787b9d6b08d5de3b35e11afc49cf57bc548ce621bd8abfd97ed1a8.
- Part-63 report SHA-256 275145feaf9b1acba39149ca304c458d85aca0f219f36a52a607b01440afe644; QA SHA-256 a44cd2894588eabec47a783157229caa13e37980ff07209ec5ba5df67a52858b.
- Part-65 report blob SHA-1 7da0160083626bc9d464a76af36030c1bc29eb59; QA blob SHA-1 9010c0599de4305bf8b59596aef6199c1e719834; Part-65 commit SHA not independently surfaced.
- NSE official reports: https://www.nseindia.in/all-reports/ ; NSE 2026 equity holiday list: https://www.nseindia.in/resources/exchange-communication-holidays
