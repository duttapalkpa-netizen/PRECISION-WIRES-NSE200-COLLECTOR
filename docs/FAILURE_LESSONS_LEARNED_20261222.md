# FAILURE & LESSONS LEARNED — Daily Delta 2026-12-22
Cutoff: 2026-12-22 08:49:12 IST

## Status
No new immutable lesson is created in this run: no new verified failure/root-cause event was established. Existing lessons remain active and are carried forward without duplicate IDs.

## Existing lessons applied
- PW-LSN-20261121-001 — forward-label horizon defect: historical label/capture metrics remain NOT VALIDATED.
- PW-LSN-20261123-001 — 200 date labels vs 188 distinct observed sessions: raw source gate remains blocked; no session-count promotion.
- PW-LSN-20261125-001 — missing full-universe PIT decision ledger: do not claim missed-winner completeness.
- PW-LSN-20261202-001 — PIT identity parity: no candidate qualified without dated membership and historical identity continuity.
- PW-LSN-20261207-001 — early evidence integration for missed movers: only information published by the selection cutoff may support the forecast; post-close news cannot be backdated.

## Today's evidence / outcome state
- 21-Dec selected list from morning run 62afc1c0-b868-8333-8f3b-5149636967a1 was 0 qualified / 5 provisional. Its H+1 outcome matures only after the 22-Dec session; status PENDING.
- NSE All Reports did not expose the 21-Dec full EOD Bhavcopy/Security Deliverable package at this cutoff. Full-universe 21-Dec winners and missed-winner causes remain BLOCKED/UNKNOWN.
- Part-65 raw session integrity remains 198/200; exact original 2026-02-01 and 2026-11-08 payloads missing. Part-67 PIT membership/MII semantics and 43 identity rows unresolved. Part-68 research portal access/terms and exact payload availability unverified.
- Announcements used today: HCLTech Sweden client partnership (21-Dec); BEML ₹284.17cr MoD order (21-Dec after close); Lupin FDA approval filing (21-Dec 15:53:30 IST, after cash close); BLS 22-Dec fundraising board meeting; Travelstack 22-Dec board outcome. No causal predictive claim or production change is made.

## Reproducible next tests
1. Inspect official NSE Raw Data For Research portal terms and whether exact missing dates can be downloaded at ₹0; capture original bytes, source URL, retrieval timestamp/timezone, byte count, SHA-256, DATE1 and schema only if accessible.
2. Keep 21-Dec candidate outcomes PENDING until official session outcomes mature and raw price/high/close data is accepted.
3. Once PIT universe/decision trace is available, run bounded full-universe missed-winner reconciliation and classify causes VERIFIED/SUPPORTED/HYPOTHESIS/UNKNOWN.
4. No selector/filter/threshold/ranking/production change absent repeated leakage-safe OOS evidence and separate user approval.

Acceptance: no new lesson PASS; all above tests NOT_RUN/BLOCKED until prerequisites are satisfied.


## Addendum — Nightly artifact #621 review (22-Dec-2026)
- Reused scheduled Run #621 / ID 51051604098, job 157624869357, artifact #17544614270; artifact ZIP SHA-256 independently matched: 0dbe768cea19d2656e43ddbedc031c9c72b0439fef30d6d5c5dbc5a86a130db0.
- Artifact live 1m status: BLOCKED_SOURCE_ACCESS_403; 0 rows / 0 symbols; one NSE quote request returned HTTP 403. This is a repeated source-access failure, not a market no-signal result. Carried forward under the existing source-access failure family; no duplicate immutable lesson ID created because the prior exact lesson ID could not be verified in this register.
- Final selection remained PROVISIONAL_ONLY_FINAL_SELECTION_BLOCKED; blockers RISK_GEO_NOT_AVAILABLE and LIVE_INTRADAY_1M_FEED_MISSING.
- Panel diagnostics: 200 distinct DATE values, 3,033 coverage symbols; 434 coverage rows have no ISIN and all 3,033 use FIRST_OBSERVED_SESSION_PROXY for LISTING_DATE_SOURCE. Security master has 2,657 symbols. These are unresolved PIT/identity limitations, not accepted membership.
- Walk-forward artifact metrics remain NOT_VALIDATED; no new lesson acceptance PASS. No code, test, selector, ranking, production or GCR change.
- Linkage: docs/NIGHTLY_ROTATION_BACKTEST_RESEARCH_REVIEW_20261222.md; report commit ea731eb7e70f0625336014c6411c29c5128ef351; report blob SHA-1 019287f7896d1c67c11790d88ec812003783d625; report SHA-256 not computed in this runtime. Run 51051604098; job 157624869357; artifact 17544614270; artifact SHA-256 above. Acceptance: PARTIAL / NOT_VALIDATED.
