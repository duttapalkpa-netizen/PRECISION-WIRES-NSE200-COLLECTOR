# PRECISION-WIRES V11.3 — Research 109 / Part-64
Date: 2026-12-27 (Asia/Kolkata)
Priority: 100/100 — smallest-cohort dated Bhavcopy/PIT/ISIN evidence gate
Scope: GitHub continuity preflight; reuse Part-63 schema and accepted MII integrity evidence; search retained Library/conversation sources for a provenance-valid dated CM UDiFF Bhavcopy payload; static audit of the research-only strict validator. No acquisition or backtest.

## 1. Continuity preflight and prior PASS reuse
- Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR (PUBLIC); default branch main.
- Part-63 branch read-back: `research/part109-63-udiff-bhavcopy-schema-isin-20261227`; head commit `14e106bd59533ec218cabf471c62cfea2af9bfcf`.
- Part-63 report blob `62706ea19fd50fd1bdc422cc23cf4e43b184be76`; QA blob `ed5fda8d084f5501817c20ba9e2ebc1e1137c2ed`; branch ledger blob `92f633ca5bdc4f8d2ccfd2eefac34477f1ef03ea`.
- Reused Part-63 workbook SHA-256 `b9f2fa369af20381374cdb40c3ebc96c43029401e057225599cfe63b288ba3e8`; distinct Bhavcopy sheet confirms CM ISIN field (`Required-Conditional`, not unconditional).
- Reused prior four raw MII payload integrity PASS anchors without re-download/re-hash:
  - 2026-11-19 V01: 1,284,829 bytes; SHA-256 `75fecd1c851bbfc6a742b0df8578ca80d5055588614338d064629a16ab5d5136`.
  - 2026-11-19 V02: 1,563,770 bytes; SHA-256 `d2506ad45a6026b854e44c6b934e3d7838082efcbcecd70b9119326c7c895def`.
  - 2026-11-20 V01: 1,284,571 bytes; SHA-256 `1de55f0d611b0aeaa2edb272c65d7ab764fe4a1bfc6fb785379494bd0b78a40d`.
  - 2026-11-20 V02: 1,564,844 bytes; SHA-256 `110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d`.
- No PASS work was rerun.

## 2. Smallest cohort retained
- Primary candidate: SHUKRAPHAR → SHUKRAMED; ISIN `INE551C01044`; target series EQ.
- Existing ledger evidence records the official symbol change effective 2026-11-20. The 2026-11-19 MII symbol/CM symbol disagreement remains unresolved against the MII snapshot cutoff.
- Do not join by symbol alone; do not coerce EQ/BE; do not infer MII snapshot cutoff from file date.
- Secondary comparison candidate Brahm Virat Industries Corporation / `INE467D01017` remains separate and is not needed to enlarge this minimum cohort.

## 3. Retained-payload search result
- Searched Library and current-conversation sources for dated NSE CM UDiFF Bhavcopy payloads, exact filename family `BhavCopy_NSE_CM_0_0_0_YYYYMMDD_F_0000`, dates 2026-11-19 and 2026-11-20, and the SHUKRAMED/ISIN row.
- Search surfaced the retained UDiFF format workbook, a February-2026 `sec_bhavdata_full` crosswalk, and archived NSE All Reports text/screenshot references; it did not surface a dated CM UDiFF raw payload or contemporaneous per-file receipt for the two target dates.
- The legacy `sec_bhavdata_full` family, DAT/legacy feed, Trade file, and MII files are not substitutes for the CM UDiFF Bhavcopy payload. No substitution or schema inference was made.
- Therefore no payload bytes, payload SHA-256, gzip/ZIP integrity, actual header, dated `TradDt/BizDt`, SHUKRAMED row, populated ISIN, series, or same-session traded activity can be certified in Part-64.

## 4. Static validator contract finding
- Read `research/nse_udiff/strict_validate.py` and `tests/research/test_nse_udiff_strict_validate.py` from the Part-63 branch.
- The workbook labels CM `ISIN` and `SctySrs` as `Required-Conditional`; the current validator places both in `CM_REQUIRED` and rejects any blank ISIN/series unconditionally. The existing `test_missing_isin_fail` encodes that unconditional behavior.
- This is an applicability-contract gap, not evidence that a blank ISIN should pass. The exact official conditional rule has not been recovered. Keep the validator fail-closed; do not weaken it or claim conformance until the conditional applicability rule is evidenced. Record as a research-only validator over-constraint risk / UNKNOWN.
- No code or test was changed in this part.

## 5. Acceptance
- PASS (reused): Part-63 retained workbook integrity and CM Bhavcopy schema field identification.
- PASS (reused): four retained MII payload byte-count/SHA-256 anchors and prior raw integrity validation.
- COMPLETED: bounded Library/conversation payload-availability search; static validator contract review.
- UNKNOWN: dated CM UDiFF payload availability outside searched scope; actual row-level ISIN and same-session activity; MII snapshot cutoff; exact Required-Conditional applicability rule.
- BLOCKED: date-aligned PIT membership; historical per-session ISIN continuity; accepted PIT rows remain 0; G0 remains BLOCKED.
- Backtest: NOT_RUN_NO_AUTHORIZATION. No new NSE download, endpoint probing, scraping, paid subscription, external contact/application, workflow dispatch, simulation, production edit, merge or spend. Cost ₹0.

## 6. Next admissible action
Use only a pre-existing, provenance-valid dated CM UDiFF Bhavcopy payload if one is located in retained sources. Verify archive integrity and SHA-256, exact header, filename date = `TradDt`, `BizDt`, CM segment/source, and the exact `SHUKRAMED / INE551C01044 / EQ` row including quantity/trade count. Separately establish the MII snapshot cutoff and the official conditional-field rule. If no retained payload or permitted official receipt exists, keep PIT/G0 BLOCKED; do not download or backtest without authorization.

## 7. Invariants
₹0; official/free sources only; no synthetic data, guessed mapping, fabricated timestamps, forward-fill or look-ahead. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2, and separate GCR unchanged. UNKNOWN is neither PASS nor FAIL.
