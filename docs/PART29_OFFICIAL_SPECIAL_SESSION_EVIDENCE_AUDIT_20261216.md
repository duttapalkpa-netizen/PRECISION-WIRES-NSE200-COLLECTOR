# Part-29 — Official NSE Special-Session Evidence & Security EOD Gap Audit
Date: 2026-12-16 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR

## Mandatory continuity preflight
- Re-read the GitHub continuity ledger context, Part-27 report/append, Part-28 report/append, Part-28 guard and tests, and the retained 200-file archive/manifest.
- Library search found the retained `NIFTY50_calendar_reconciliation_2026-01-21_to_2026-12-09.csv` (and duplicate copy). This file is an index-observation reconciliation, not by itself a security-level EOD publication receipt.
- Reused Run 45027842316 / Artifact 14757294944. ZIP: 31,126,264 bytes; SHA-256 `212a84103f2a9f47681865c7e165fe0247001b02d9563a5cef578636fb0b1898`. Manifest: 200 entries, 2026-02-16 to 2026-11-20. No new download.

## Official NSE circular evidence verified
1. **01-Feb-2026** — NSE Capital Market circular `NSE/CMTR/72349`, dated 16-Jan-2026, states a live trading session on Sunday 01-Feb-2026 and specifies pre-open and normal-market timings. Official source: https://nsearchives.nseindia.com/content/circulars/CMTR72349.pdf
2. **08-Nov-2026** — NSE Capital Market circular `NSE/CMTR/76941`, dated 19-Oct-2026, states a special live Muhurat session on Sunday 08-Nov-2026 and specifies trading timings. Official source: https://archives.nseindia.com/content/circulars/CMTR76941.pdf
3. **2026 CM holiday schedule** — NSE circular `NSE/CMTR/71775`, dated 12-Dec-2025, is the official Capital Market holiday schedule and lists the relevant weekday holidays. Official source: https://nsearchives.nseindia.com/content/circulars/CMTR71775.pdf

These circulars establish that the two weekend dates were Capital Market live-session dates. They do not, by themselves, prove that the requested security-level EOD CSV bytes were captured.

## Retained archive exact check
- 01-Feb-2026: no manifest entry and no raw archive member. This date is earlier than the archive's first date (16-Feb-2026).
- 08-Nov-2026: no manifest entry and no raw archive member, despite falling inside the archive's 16-Feb to 20-Nov date span.
- Therefore exact raw security EOD bytes and SHA-256 are not available in this retained artifact for either special session.
- Direct web retrieval of the two guessed historical `sec_bhavdata_full` URL patterns was not successful. This is recorded as unverified retrieval, not proof that NSE never published the files. No source bytes were downloaded in this part.

## Part-29 evidence gate
Added research-only `qa/part29_official_session_evidence_gate.py`. It refuses to treat a NIFTY index-observation calendar as a Capital Market equity-session register; checks official NSE host, Capital Market Segment, circular reference/date, special-session classification; and separately requires hash-verified security EOD raw files.
- Regression command: `python -m unittest qa.test_part29_official_session_evidence_gate -v`
- Result: 6 tests PASS, 0 FAIL.
- The retained-evidence registry was run through the gate and returned FAIL as intended: 2/2 official circular sessions verified, 0/2 security EOD raw files hash-verified.

## Decision
**OFFICIAL_SPECIAL_SESSION_CIRCULARS_PASS__SECURITY_EOD_RAW_EVIDENCE_NOT_PRESENT**
- Official special-session calendar evidence: PASS (2/2).
- Security-level raw EOD bytes + SHA-256: NOT PRESENT in retained archive (0/2).
- NIFTY50 index observation calendar is not promoted to security-EOD proof.
- 200-session semantic acceptance and production acceptance remain NOT ACCEPTED.
- ₹0; no new NSE download, paid API, external contact, workflow dispatch, production code modification, synthetic rows, forward-fill, Engine A–E rerun, selector/ranking/CORE-672 change, merge or GCR expansion.
