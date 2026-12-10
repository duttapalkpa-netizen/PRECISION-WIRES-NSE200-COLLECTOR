# PRECISION-WIRES V11.3 — Research Verification 120
## Holiday-calendar adjudication of the 12 DATE1 mismatch dates
**Date:** 10-Dec-2026  
**Scope:** Research-only; calendar adjudication, Library MII lead inspection, no panel mutation.

### Finding
The 12 previously flagged filename-vs-embedded-DATE1 dates are all official 2026 NSE Capital Market trading holidays, not regular trading sessions:
- 2026-03-03 — Holi
- 2026-03-26 — Shri Ram Navami
- 2026-03-31 — Shri Mahavir Jayanti
- 2026-04-03 — Good Friday
- 2026-04-14 — Dr. Baba Saheb Ambedkar Jayanti
- 2026-05-01 — Maharashtra Day
- 2026-05-28 — Bakri Id
- 2026-06-26 — Muharram
- 2026-09-14 — Ganesh Chaturthi
- 2026-10-02 — Mahatma Gandhi Jayanti
- 2026-10-20 — Dussehra
- 2026-11-10 — Diwali-Balipratipada

This matches the Library file `NIFTY50_calendar_reconciliation_2026-01-21_to_2026-12-09.csv` and the official NSE Capital Market circular NSE/CMTR/71775, dated 12-Dec-2025:
- Official NSE circular: https://nsearchives.nseindia.com/content/circulars/CMTR71775.pdf
- Official NSE holidays page: https://www.nseindia.in/resources/exchange-communication-holidays

### Interpretation / acceptance boundary
- These 12 dates must be removed from the expected *regular trading-session* set. They are not 12 missing Bhavcopy trading sessions.
- The 12 archive filename-vs-DATE1 mismatches remain genuine provenance/content-label defects in those archive entries. Preserve originals and hashes; do not relabel or silently repair.
- Do not count these holiday entries toward a 200-session dataset. Rebuild the expected-session calendar from the official NSE calendar before any session coverage denominator is calculated.
- No canonical panel merge, no 200-session PASS, no backtest authorization, no selector/ranking/production change.

### Additional Library lead inspected
Inspected `/V11.3/security_master.csv.gz`:
- 1,559,788 compressed bytes; SHA-256 `3bc5db8e1f6d7674b26664a9c3711decab171e7dce2ad3beb78f2da5837d8490`.
- Decompressed CSV: 48,011 rows × 120 columns.
- `UpdDt` range 1,279,386,828–1,478,378,812 (2010–2016 epoch range); 477 rows have dummy ISIN values.
- This is not a 2026-11-20 PIT/as-of MII security master; reject for that gate.
- Four opaque ZIP uploads inspected: they contain NSE archive members dated 06-Oct-2025, 03-Oct-2025, 17-Dec-2025 and 28-Jul-2026; none provides the required 20-Nov-2026 MII vintage.

### Current disposition
- Holiday adjudication: PASS (12/12 dates agree with official NSE circular).
- Archive provenance defects: OPEN; preserve and exclude from regular-session denominator.
- 20-Nov-2026 PIT security master: NOT FOUND / UNKNOWN; the inspected security_master is rejected as stale.
- 200-session canonical panel: NOT COMPLETE / NOT PASS.
- Production selector, RANKING_SCORE, +1 PRESSURE_FADE and CORE-672 unchanged.
- GCR remains PAUSED. ₹0 spend. No synthetic rows, forward-fill, guessed timestamps, paid API, workflow dispatch or production integration.

### Next bounded action
Create an official-calendar-based expected-session manifest for the target panel window and reconcile the 188 validated embedded dates against that manifest. Separately continue Library search for a correctly dated MII security master with a defensible as-of vintage. Do not ask for re-upload until Library archive/upload search is exhausted.
