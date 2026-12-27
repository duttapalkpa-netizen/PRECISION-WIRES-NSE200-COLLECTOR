# PRECISION-WIRES V11.3 — Research 109 / Part-63
Date: 2026-12-27 (Asia/Kolkata)
Scope: retained official UDiFF Bhavcopy format workbook schema inspection only.

## Preflight and reuse
- Re-read `docs/PRECISION_WIRES_V11_3_CONTINUITY_ACCEPTANCE_LEDGER.md`; Part-62 is the latest recorded gate.
- Reused prior PASS: official NSE Forms & Formats resource identification; Trade/Bhavcopy separation; zero-cost subscription boundary; retained MII raw integrity checks from Part-54. No repeat download or workflow run.
- Part-62 exact resource URL remains inaccessible to the web research interface, but the identical named workbook was already retained in the user's Library and was inspected locally from that retained copy. No new NSE request/download was made.

## New evidence — CM UDiFF Bhavcopy schema
- Retained workbook: `UDiFF Trade and Bhavcopy File Formats - 30 Jun 2026.xlsx`, 35,556 bytes.
- Workbook SHA-256: `b9f2fa369af20381374cdb40c3ebc96c43029401e057225599cfe63b288ba3e8`.
- Workbook opens successfully; sheets: File Nomenclature, Trade File Format, Bhavcopy File Format, Standard Value List_latest.
- Independently inspected the distinct `Bhavcopy File Format` sheet (34 field rows plus header; 9 columns). CM-specific rows:
  - Trade Date: `TradDt`, VARCHAR(10), Required, CM=Yes.
  - Business Date: `BizDt`, VARCHAR(10), Required, CM=Yes.
  - ISIN: `ISIN`, VARCHAR(12), Required-Conditional, CM=Yes; description: ISIN of the security.
  - Symbol: `TckrSymb`, VARCHAR(12), Required, CM=Yes; all symbols/scrips eligible for trading on trade day should be populated.
  - Series: `SctySrs`, VARCHAR(4), Required-Conditional, CM=Yes.
  - Close: `ClsPric`, NUMERIC(25,6), Required, CM=Yes.
  - Total traded quantity: `TtlTradgVol`, NUMERIC(25), Required, CM=Yes.
- This is schema-level evidence from the Bhavcopy sheet itself, not an inference from the separate Trade sheet.
- Filename nomenclature sheet describes NSE CM BhavCopy naming as `BhavCopy_NSE_CM_0_0_0_YYYYMMDD_F_0000.csv.gz` (final example; provisional P also listed).

## Acceptance and limitations
- PASS: retained workbook byte integrity / SHA-256 computed; workbook opens; distinct Bhavcopy sheet inspected; CM ISIN field and CM applicability explicitly present; date/symbol/series/close/quantity fields identified.
- UNKNOWN: live/dated NSE Bhavcopy payload schema conformance and actual populated ISIN for any selected session; no dated UDiFF CM Bhavcopy raw sample was available in the retained search.
- BLOCKED: date-aligned PIT membership, same-session activity proof, historical ISIN continuity, accepted PIT rows (remain 0), G0 (remains BLOCKED).
- The workbook's `Required-Conditional` designation is retained verbatim; do not overstate it as unconditional required.
- No Trade schema substitution, MII population substitution, guessed symbol/ISIN mapping, synthetic row, download, scraping, endpoint probing, subscription, contact/application, workflow dispatch, simulation, backtest, production edit, or spend.
- Backtest: NOT_RUN_NO_AUTHORIZATION. Cost: ₹0.

## Minimum cohort and next gate
- Retain minimum cohort: SHUKRAPHAR → SHUKRAMED / INE551C01044 / EQ.
- Next evidence gate: use only an already retained and provenance-valid dated CM UDiFF Bhavcopy payload if one exists; verify header against the schema, DATE/BizDt, SHUKRAMED row, ISIN=INE551C01044, series EQ, and quantity/activity fields. If no such payload exists, keep row/activity UNKNOWN and PIT/G0 BLOCKED; do not download without an authorized permitted route.

## Invariants
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2, and separate GCR unchanged. UNKNOWN is neither PASS nor FAIL.
