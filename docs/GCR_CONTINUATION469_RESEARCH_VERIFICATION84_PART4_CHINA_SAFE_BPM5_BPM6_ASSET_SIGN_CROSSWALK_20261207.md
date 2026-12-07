# Research Verification 84 — Part 4 / GCR Continuation 469
Date: 2026-12-07 (Asia/Kolkata)
Country: China (CHN) | Fixed cohort: 63 | Period: 2026-Q2 | Research-only | Spend: ₹0
Status: SAFE BPM5 FINANCIAL-ACCOUNT SIGN CONVENTION VERIFIED; CHN ASSET AND LIABILITY ROUNDED COMPARISONS PASS; SAME-VINTAGE PENDING; FULL_PASS NOT AUTHORIZED
Selection: Peru remains paused by explicit user instruction. CHN is Tier 0 under the India Trade Exposure overlay and the highest-priority eligible unfinished Tier-0 country within the immutable cohort. This is a bounded sign-crosswalk audit, not a new IMF retrieval or workbook retry.

## 1. Mandatory continuity and duplicate-prevention preflight
- Re-read current main-branch Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry, fixed-63 cohort/status matrices, Master Historical Audit 1–84, Library Mother Archive and prior CHN reports C190/C194/C247/C264.
- Reused existing exact IMF Q2-2026 rows and SAFE Q2 abridged release. No IMF re-query, no cohort rebuild, no repeat of the already exhausted SAFE XLSX endpoint, no IIP stock substitution and no Q3 cumulative back-solving.
- Reused C449 China product/issuer bridge and the fixed-63 inventory; no duplicate trade pair QA or issuer search.
- Existing source status retained: official SAFE detailed time-series XLSX locator is known but raw bytes/content/hash remain NOT_CAPTURED because the browser MIME route and direct byte download were blocked. The same endpoint is closed to repeat attempts unless a genuinely different supported route or new official version appears.

## 2. Official SAFE sign-convention evidence
Official source: SAFE SDDS Metadata for Balance of Payments of China, section 2.4.3 “Grossing/netting procedures”, page 7:
https://www.safe.gov.cn/en/file/file/20250103/c70d7033b716450f93f2991973d1cc2f.pdf?n=SDDS+Metadata+For+Balance+of+Payments+of+China#page=7
The metadata states:
- China compiles BOP within the BPM6 conceptual framework.
- Financial-account transactions are netted to represent net acquisition of financial assets / net incurrence of liabilities.
- China’s financial account does not use the BPM6 sign convention; it uses the BPM5 sign convention.
- Under that convention, net increase in financial assets and net decrease in liabilities are negative; net decrease in financial assets and net increase in liabilities are positive.
This is the official methodological sign crosswalk. It is not inferred from numerical similarity.

SAFE Q2-2026 release:
https://www.safe.gov.cn/en/2026/0929/2458.html
Index 000014453-2026-0068; dispatch 2026-09-29; “Abridged Balance of Payments, Q2 2026”; USD 100 million units:
- Portfolio investment net: -55 (= -USD5,500m).
- Portfolio assets: -488 (= -USD48,800m).
- Portfolio liabilities: +433 (= +USD43,300m).
- Identity: -488 + 433 = -55.
- SAFE identifies the table as BPM6, says credit positive / debit negative, notes rounded values and regular revisions. The detailed financial-account sign exception is provided by the SDDS methodology above.

## 3. Reused IMF exact-key values and dual-leg reconciliation
No new IMF query was made. Reused C190 archived exact-sample receipt:
- Run 44474458684; artifact 14505009889; ZIP SHA-256 588101c0deff3b4310984dae5eabcac64fc8288f4416854b7676b4b6ff6b4cd7.
- A_NFA_T raw CSV SHA-256 8130166c964097628d9e686dd98a4eb281c4b6e00565cd46881e593f620ca7e1; retrieved 2026-11-19T06:45:16.487611Z.
- L_NIL_T raw CSV SHA-256 bdccef2d71d421304fa05f9db86557e896cd6b9db573db3e759d9f5eb8a20cc0; retrieved 2026-11-19T06:45:16.914525Z.
- IMF Q2 raw A_NFA_T +48,794,459,103.55 USD; L_NIL_T +43,286,600,714.23 USD; SCALE=6 (Millions).

| Leg | IMF raw / 1e6 (USDm) | SAFE published (USDm) | SAFE-to-IMF sign rule | Absolute residual (USDm) | Result |
|---|---:|---:|---|---:|---|
| Portfolio assets | +48,794.459104 | -48,800 | SAFE = -IMF | 5.540896 | PASS at SAFE rounded precision |
| Portfolio liabilities | +43,286.600714 | +43,300 | SAFE = +IMF | 13.399286 | PASS at SAFE rounded precision |

SAFE's display increment is USD100m; half-unit rounding bound is ±USD50m. Both residuals are inside this bound. Asset comparison now passes only after applying the explicitly documented SAFE BPM5 financial-account sign convention to the IMF BPM6 A_NFA_T value. Liability comparison remains same-sign and within rounding. This is a bounded rounded-publication comparison, not an unrounded transaction-data acceptance.

## 4. Q3 / IIP / detailed workbook boundaries
- SAFE 13-Nov-2026 Q3 preliminary BOP release:
https://www.safe.gov.cn/en/2026/1113/2466.html
It publishes Q3 and first-three-quarter aggregates; the inspected Q3 financial-account section does not provide a distinct revised Q2 portfolio A/L pair. No subtraction/back-solving is performed.
- SAFE end-June 2026 IIP is a stock position, not Q2 transaction flows; it is not used to replace either BOP leg.
- SAFE detailed BOP time-series XLSX locator remains known:
https://www.safe.gov.cn/en/file/file/20260929/20c1e5e45d704a77b302ba234211a75b.xlsx
The exact file bytes, workbook sheets/schema, unrounded Q2 observations, response metadata, raw SHA-256 and observation-specific revision metadata remain NOT_CAPTURED. Browser fetch reported unsupported XLSX MIME; direct download attempt failed. Do not claim the workbook has been inspected.
- IMF exact receipt transport retrieval time is known; a matched SAFE Q2 observation-specific revision timestamp is not. Same-vintage alignment remains PENDING / UNKNOWN.

## 5. Acceptance matrix
| Gate | Result |
|---|---|
| CHN fixed-cohort membership / IMF both-leg entries | PASS (existing) |
| SAFE official Q2 BOP release and table identity | PASS (existing) |
| SAFE official financial-account sign methodology | PASS (new) |
| Portfolio asset signed comparison | PASS at rounded publication precision using SAFE BPM5 sign crosswalk |
| Portfolio liability signed comparison | PASS at rounded publication precision |
| Detailed SAFE XLSX raw bytes / hash / unrounded rows | BLOCKED / NOT_CAPTURED |
| Same-vintage / revision alignment | PENDING / UNKNOWN |
| CHN national Q2 dual-leg full acceptance | PARTIAL / NOT_FULL_PASS |
| 63-country aggregate admission | NOT_AUTHORIZED |

Decision: CHN asset sign crosswalk is no longer REVIEW. Both numerical legs pass at the SAFE published rounding precision. CHN does NOT become FULL_PASS because detailed raw workbook provenance and same-vintage alignment remain unresolved. No country composite, normalized GCR rank, market signal or stock signal is authorized.

## 6. Next action
- Keep CHN's two rounded dual-leg comparisons PASS and preserve the separate same-vintage gate as PENDING.
- Reopen the detailed SAFE XLSX only on a genuinely different supported transfer route or new official file/version; do not repeat the same endpoint.
- If no distinct official raw route becomes available, move to the next eligible high-weight fixed-cohort country after fresh ledger/queue/registry/Library preflight.
- Peru remains paused until the user explicitly resumes it.

## 7. Protected invariants
₹0; free official/public sources only; no paid APIs, external contact, confidential data, CAPTCHA bypass, synthetic rows, fabricated timestamps, inferred FX conversion, netting or source mutation. Fixed 63-country cohort unchanged. UNKNOWN is neither PASS nor FAIL. Preserve all prior PASS artifacts, Run IDs, commit SHAs and SHA-256 values. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No workflow dispatch, PR merge or production integration.
