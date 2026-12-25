# Part-25 — NSE Calendar Reconciliation Audit
Date: 2026-12-15 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR

## Continuity preflight
- Re-read the default-branch Master Continuity Ledger, Part-24 report, V11.4 Forward-Label V2 acceptance specification, existing calendar-aware regression artifact, and exact Library calendar file.
- Reused the two existing Library copies of `NIFTY50_calendar_reconciliation_2026-01-21_to_2026-12-09.csv`; both are byte-identical. No repeated NSE download, no rerun of Part-24 tests, and no membership broad search.
- Part-24 helper and tests remain research-only; no production code was touched.

## Retained-file integrity
- Two Library copies: 34,057 bytes each; identical raw bytes.
- SHA-256: `ad08b0791fae7169b6210844351ccb3913a3ec4778d6e10fc5ffb4c381998f7e`.
- 323 consecutive daily date rows from 2026-01-21 through 2026-12-09; zero duplicate dates; strict ascending order; no missing calendar days.
- Calendar classes: 217 regular weekdays, 90 ordinary weekends, 14 official weekday holidays, 2 special weekend sessions; 219 expected exchange sessions in this date interval.
- Independent classification comparison against the official 2026 NSE holiday notices and the two special-session circulars: zero class mismatches, zero weekday mismatches, zero expected-session-flag mismatches, zero non-MATCH status rows.

## Official source basis
- NSE 2026 holiday circular NSE/CMTR/71775: https://nsearchives.nseindia.com/content/circulars/CMTR71775.pdf
- 15-Jan-2026 CM-segment holiday amendment NSE/CMTR/72260: https://archives.nseindia.com/content/circulars/CMTR72260.pdf
- Union Budget Sunday session NSE/CMTR/72349: https://nsearchives.nseindia.com/content/circulars/CMTR72349.pdf
- Diwali Muhurat Sunday session NSE/CMTR/76941: https://archives.nseindia.com/content/circulars/CMTR76941.pdf
- NSE holidays page: https://www.nseindia.in/resources/exchange-communication-holidays
- The official holiday list includes 15-Jan and 25-Dec; both lie outside this retained CSV's 21-Jan to 09-Dec coverage. 15-Jan amendment was still included in the audit rule and a dedicated regression test.

## H+1/H+3/H+5 session mappings
- 20-Nov-2026 cutoff: H+1 23-Nov; H+3 26-Nov; H+5 30-Nov.
- 23-Nov-2026 cutoff: H+1 25-Nov; H+3 27-Nov; H+5 01-Dec.
- These mappings match the prior calendar-aware regression record; no old test result was rewritten.

## Bounded offline regression
Command: `python -m unittest qa.test_part25_calendar_audit -v`
Result: 6 tests PASS, 0 FAIL. Runtime under 1 second.
Tests cover the 15-Jan holiday amendment, 24-Nov weekday holiday, Union Budget Sunday session, Muhurat Sunday session, ordinary Saturday and ordinary weekday classification.
Audit command ran against the retained CSV and emitted the JSON result. No NSE market rows were synthesized or counted.

## Decision and limitations
**PASS — calendar classification cross-check only.**
Not accepted as:
- original NSE calendar-file provenance (the retained artifact is a NIFTY50 calendar reconciliation);
- independent proof of `observation_present` (that field was not rejoined to raw NIFTY50 index rows);
- per-security NSE EOD DATE1/session completeness;
- 20-Nov-2026 point-in-time active/eligible membership or ISIN identity;
- the 200-session semantic dataset acceptance or a production session spine.

The existing 20-Nov membership remains UNKNOWN/BLOCKED; Full-Universe Decision Ledger remains NOT BUILT. Historical target performance remains NOT ACCEPTED.

## Persistence and invariants
- Added an isolated audit script, six deterministic regression tests and the result JSON; report and continuity ledger are committed separately.
- No NSE acquisition, paid source, external contact, synthetic market rows, forward-fill, guessed mapping, fabricated timestamp, broad workflow dispatch, production selector/ranking/CORE-672/Engines A–E modification, merge or GCR work.
- ₹0 spend; UNKNOWN is neither PASS nor FAIL.
