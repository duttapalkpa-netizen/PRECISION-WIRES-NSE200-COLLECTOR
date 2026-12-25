# PRECISION-WIRES Research Verification 106 — Part-77
Date: 19-Dec-2026 (Asia/Kolkata)

## 1. Mandatory continuity preflight
- Re-read current Master Continuity Ledger (blob SHA e20940ec50a24a9fbefcc8f4a788b625990e362d), Part-76 report and Part-76 QA.
- Reused Part-75 18-Dec EQ universe: 2,803 distinct SYMBOL+SERIES keys; no Engine A–E rebuild, CORE-672 rerun, 200-session rebuild, workflow dispatch or production changes.
- Reused Part-34 accepted PIT identity evidence and its expected hashes from the prior ledger/manifest.

## 2. Part-77 bounded identity reconciliation — source integrity gate
- Materialized Library file `NSE_CM_security_20112026.csv.gz` (Library file id `file_0000000063dc82118cabb09ca0c79ba2`, 1,284,571 bytes).
- Actual compressed SHA-256: `1de55f0d611b0aeaa2edb272c65d7ab764fe4a1bfc6fb785379494bd0b78a40d`.
- Accepted Part-34 manifest expected compressed SHA-256: `110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d`; expected decompressed CSV SHA-256: `63ec4c552e1332aebe3792b8c438185dc645c226aaf7bf2191a0acdabd4de0ad`.
- The retrieved Library payload does not match the accepted source bytes. Its decompressed table is 38,495 x 120, not the accepted 48,153 x 120. It is therefore rejected for reconciliation; do not substitute it for the accepted PIT master.
- Exploratory-only join of 2,803 18-Dec EQ keys to this non-matching file returned 2,769 pairs and 34 unmatched, all matched ISINs nonblank. These figures are explicitly NOT accepted evidence and must not be used for production, PIT identity promotion or coverage claims.
- Correct result for the accepted Part-34 master remains NOT YET DETERMINED until the exact accepted archive/member is materialized and both compressed/decompressed hashes verify.

## 3. Fixed Rolling Backtest & Continuous Improvement Rule
- Recorded as a standing research rule: run rolling backtests year-by-year in descending order, beginning with 2026, then 2025, 2024 and earlier years; publish each year's results before proceeding; diagnose data leakage, selection errors, false positives/misses and metric weaknesses; apply only validated corrections and rerun regression checks.
- No rolling-backtest performance result is claimed in Part-77. First requirement is to preserve data/source vintage integrity and identify an eligible, fully matured historical sample. 2026 H+1/H+3/H+5 outcomes must be cutoff-matured and must not use future information.

## 4. Decision and next action
Decision: `PART77_PREFLIGHT_PASS__PIT_LIBRARY_PAYLOAD_HASH_MISMATCH__EXPLORATORY_JOIN_REJECTED__ACCEPTED_20NOV_MASTER_RETRIEVAL_REQUIRED__NO_PRODUCTION_RELEASE`.
Next priority (95/100): retrieve the exact Part-34 accepted archive/member matching both recorded SHA-256 values, verify it byte-for-byte, then repeat exact SYMBOL+SERIES join against the 2,803 Part-75 keys. Preserve unmatched rows and report ISIN completeness/duplicates. No symbol-only mappings.

## 5. Guardrails
Engine A–E and CORE-672 not rebuilt; selector, RANKING_SCORE, +1 PRESSURE_FADE and Production Top-30 unchanged; Rank 31–50 shadow-only. ₹0 spend; no paid APIs, external contact, synthetic data, fabricated timestamps or guessed mappings. UNKNOWN is neither PASS nor FAIL. Candidate release remains fail-closed.
