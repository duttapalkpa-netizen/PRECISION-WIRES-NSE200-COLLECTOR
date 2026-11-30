# GCR Continuation 341 — Morocco Q2-2026 MAD/USD transaction-flow conversion method gate
Date: 2026-11-30 (Asia/Kolkata)
Country: MAR — Morocco (fixed 63-country cohort)
Status: OFFICIAL BAM REFERENCE-RATE METHODOLOGY VERIFIED; TRANSACTION-FLOW FX CONVERSION CONVENTION NOT_ESTABLISHED; MAR REMAINS PARTIAL / NOT PASS.

## 1. Continuity and duplicate prevention
- Re-fetched current Master Continuity Ledger, GCR Master Priority Queue and Historical Task Registry; reviewed MAR controlling report C87 and fixed 63-country matrix.
- Reused C87 accepted Office des Changes Q2-2026 portfolio asset/liability flow values, native MAD million, and exact archived IMF Q2 rows. No repeat of C87 dual-leg extraction, component arithmetic, IMF artifact download, or IMF query.
- Existing national figures retained: assets +4,848 MDH; liabilities +36,933 MDH; portfolio balance -32,085 MDH; exact identity 4,848 - 36,933 = -32,085. IMF rows remain A_NFA_T +523,948,820.8007525 USD and L_NIL_T +3,991,543,275.295832 USD, ACTION=R, SCALE=6.
- No matrix, cohort, or national acceptance state changed.

## 2. New official Bank Al-Maghrib reference-rate methodology evidence
- Bank Al-Maghrib official 2024 methodology document: https://www.bkam.ma/content/download/797654/8820941/M%C3%A9thodologie%20de%20calcul%20des%20cours%20de%20change%20de%20r%C3%A9f%C3%A9rence%20du%20Dirham_2024.pdf
- Official press release dated 25-Dec-2023 says the new method applies from 02-Jan-2024 and moves the daily reference rate calculation to interbank transactions carried out by market makers on the electronic platform between 08:30 and 15:30, with publication at 16:15.
- The same official press release explicitly says reference rates are mainly for revaluation of foreign-currency assets and liabilities and are not intended to be used, directly or indirectly, as a reference when conducting FX transactions.
- Official methodology explains that when liquidity conditions are not met, USD/MAD is computed from five-minute firm bid/ask observations between 08:30 and 15:30; each observation uses the mean of median bid and median ask; the daily reference is the average of those intraday midpoints. Other currencies use cross-rates against USD.
- This confirms what the BAM daily reference rate represents. It does NOT establish that Office des Changes used that rate to translate Q2 portfolio transactions into MAD, nor does it supply a quarter-average transaction conversion convention.

## 3. Office des Changes BPM6 methodology boundary
- Official Office des Changes 2024 annual BOP/PEF report: https://www.oc.gov.ma/sites/default/files/2025-09/Rapport%20Annuel%20de%20la%20Balance%20de%20Paiements%20et%20de%20la%20Position%20Ext%C3%A9rieure%20Globale%20-%20Ann%C3%A9e%202024_0.pdf
- It states that financial-account operations are recorded as net acquisition of assets and net incurrence of liabilities; bank settlement reports are the principal data source for financial-account items.
- The report's methodology sections reviewed for this task do not specify the exact USD-to-MAD conversion rule, the transaction-date rate source, or whether quarterly-average reference rates are used for portfolio-flow aggregation.
- Office des Changes official BOP metadata classifies the BOP under BPM6 and describes source inputs as bank data, foreign-trade data and supplementary data. Metadata route: https://services.oc.gov.ma/DataBase/MetaDonnees/Front/details/56
- An older Office des Changes methodology for the separate balance-of-settlements statistic discusses converting settlements at the rate applied on execution date. That statistic is not the BOP transaction-flow series and cannot be silently transferred as the portfolio-flow conversion rule.

## 4. Rejected conversion shortcuts
- Do not divide MAD legs by a quarterly average or quarter-end USD/MAD rate merely because the series is official.
- Do not use non-official monthly averages or commercial aggregators as a conversion bridge.
- Do not assume the BAM daily reference rate is the Office des Changes transaction conversion rate; BAM says its reference rates are primarily for revaluation and not FX transaction pricing.
- Do not infer same-vintage from IMF ACTION=R or the Office des Changes preliminary flag.
- Do not net the two legs or modify raw IMF values/SCALE.

## 5. Acceptance
| Gate | Status |
|---|---|
| MAR fixed-cohort membership | PASS (reused C87) |
| National Q2-2026 separate portfolio A/L source values | PASS (reused C87) |
| National component arithmetic / net identity | PASS (reused C87) |
| Exact archived IMF Q2 rows | PASS (reused C87) |
| Official BAM reference-rate method | PASS — method only |
| BAM reference rate as BOP transaction conversion rule | NOT_ESTABLISHED |
| Office des Changes portfolio-flow currency conversion rule | NOT_CAPTURED |
| Q2 daily/quarterly average transaction conversion series | NOT_CAPTURED |
| Numeric MAD↔USD dual-leg comparison | NOT_DONE |
| Same-vintage / revision cut-off | NOT_ESTABLISHED |
| MAR full national validation | PARTIAL / NOT PASS |
| Aggregate admission | NOT_AUTHORIZED |

## 6. Exact next action
- Seek an Office des Changes / Bank Al-Maghrib BPM6 source note or national metadata explicitly naming the transaction-date conversion source and rule for portfolio flows, or an official Q2 2026 currency-by-currency transaction-conversion export.
- If the official rule is confirmed to use BAM daily reference rates, obtain the original official daily USD/MAD values for each relevant transaction date or the officially specified quarterly aggregation; capture raw bytes, request metadata, date coverage and SHA-256 before conversion.
- If the Office des Changes cannot document the conversion rule or transaction-level currency mix is unavailable, retain MAR PARTIAL / NOT PASS and proceed to another unfinished in-cohort task.
- Do not repeat C87 source extraction, arithmetic, IMF retrieval or the generic BAM methodology lookup unless new evidence is published.

## 7. Invariants
₹0; official/free sources only; no synthetic values, guessed FX, fabricated timestamps, unsupported sign/scale conversion, netting, forward-fill or paid source. Fixed 63-country cohort unchanged. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. UNKNOWN is neither PASS nor FAIL. No production integration or workflow dispatch.
