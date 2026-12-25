# PRECISION-WIRES Research Verification 106 — Part-78
Date: 19-Dec-2026 (Asia/Kolkata)

## 1. Continuity preflight and evidence reuse
- Re-read current Master Continuity Ledger (pre-write blob SHA 5a905b15e6778ac3e61f4cc5bad572a98b3ddb08), Part-76 and Part-77 reports/QA, Part-75 exception list, and Library.
- Reused Part-34 accepted output crosswalk, manifest, and identity QA; no Engine A–E rebuild, CORE-672 rerun, 200-session rebuild, workflow dispatch, or production changes.
- Part-34 accepted output crosswalk SHA-256: `e7eaa97af57314bf11420599ac7b97c8b5f388d4cc6ee1ff0e48013f21bcbb4b`, exactly matches Part-34 SHA manifest. Crosswalk contains 3,001 unique SYMBOL+SERIES keys, zero duplicate keys. Its manifest traces the accepted source compressed SHA `110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d` and decompressed SHA `63ec4c552e1332aebe3792b8c438185dc645c226aaf7bf2191a0acdabd4de0ad`.
- 18-Dec Full Bhavcopy Library bytes SHA-256: `f483a67f0bff49c691be457e2910642993dd1d942a0584563191ac7b1f146ed2`; 3,582 total rows, 2,803 unique EQ SYMBOL+SERIES keys, zero duplicate EQ keys.

## 2. Exact SYMBOL+SERIES reconciliation
- Joined the 2,803 18-Dec EQ keys to the accepted Part-34 20-Nov PIT crosswalk using exact SYMBOL + SERIES only; one-to-one validation passed.
- Matched: **2,767 / 2,803 (98.7157%)**. Every matched row has a nonblank ISIN; 2,767 unique ISINs, zero duplicate ISIN values.
- Unmatched: **36 / 2,803 (1.2843%)**. All 36 retained in `research/results/part78_18dec_eq_unmatched_20nov_pit_crosswalk_20261219.csv`; ISIN status UNKNOWN. No symbol-only inference or substitution.
- Match status for all matched keys: `MATCHED_SYMBOL_SERIES_TO_20NOV_MASTER`; all have `PRESENT_IN_20NOV_MASTER`.
- This resolves the Part-76/77 question for the 18-Dec keys against the accepted PIT crosswalk. It does NOT prove active/tradable status on 18-Dec, nor guarantee continuous identity across dates outside the PIT snapshot.

## 3. Reconciliation of the Part-75 365 blank-ISIN issue
- The 365 blank ISINs in Run #614 security_master were a separate coverage field. The exact accepted PIT crosswalk now supplies ISIN evidence for 2,767 current 18-Dec EQ keys; 36 remain absent from that 20-Nov PIT crosswalk.
- Do not mechanically equate the Run #614 365 blank count with the 36 PIT-unmatched count: they arise from different artifacts and source vintages. Production identity promotion requires a separately approved point-in-time join contract and current official evidence.
- The 36 unmatched are preserved without classifying them as delisted, ineligible, or non-tradable.

## 4. Fixed Rolling Backtest & Continuous Improvement Rule
- Standing order: evaluate year-by-year, starting with 2026, then 2025, 2024 and earlier years; publish each year's complete result before advancing.
- Use only cutoff-matured H+1/H+3/H+5 outcomes, point-in-time universe membership, source-vintage-safe identities and no look-ahead leakage.
- For each annual run, report target-wise 2%, 5%, 10%, 15%, 20% hit rates/precision, recall where definable, false positives, sample size, confidence/limitations, costs and benchmark-relative results where supported.
- Diagnose misses, false positives, data gaps and selection errors; apply only evidence-backed changes in research/shadow mode, then run regression and parity checks. Production selector/ranking invariants remain frozen unless separately authorized.
- Part-78 does not claim a rolling-backtest result; this part completes the identity crosswalk prerequisite only.

## 5. Decision
`PART78_EXACT_PIT_CROSSWALK_JOIN_PASS_2767_OF_2803__36_RETAINED_UNKNOWN__ROLLING_BACKTEST_READYNESS_NOT_YET_CERTIFIED__NO_PRODUCTION_RELEASE`.

## 6. Guardrails
Engine A–E, CORE-672, selector, RANKING_SCORE, +1 PRESSURE_FADE and Production Top-30 unchanged; Rank 31–50 shadow-only. ₹0 spend, official/free-source policy retained, no synthetic rows, fabricated timestamps or guessed mappings. UNKNOWN is neither PASS nor FAIL.
