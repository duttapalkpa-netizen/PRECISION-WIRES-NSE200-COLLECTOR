# PRECISION-WIRES Research Verification 106 — Part-74
Date: 19-Dec-2026 (Asia/Kolkata)
Scope: official 18-Dec-2026 NSE CM raw-source acquisition and next matured-cutoff readiness; Rank 31–50 shadow-only.

## Mandatory continuity preflight / reuse
- Read current Master Continuity Ledger (blob SHA `316c5877b8a31467a54e310645ea6ca69c40503b`) through Part-73.
- Read Part-73 report and manifest. Reused Run #553 / artifact 17138800063 and Run #614 / artifact 17294002956; no 200-session rebuild, no Engine A–E / CORE-672 rerun, no selector, RANKING_SCORE, +1 PRESSURE_FADE or Production Top-30 change.
- Part-73's only non-overlap matured cutoff was 2026-12-11 (99/100 overlap with prior cutoffs). Its Rank 31–50 H3+10 was 4/20 (20%), H5+20 1/20 (5%), H1+5 2/20 (10%); shadow cohort remains non-production.
- Current GitHub latest workflow run observed: #3495 / run ID 50450153876, workflow `.github/workflows/persist_imf_emde_panel.yml`, commit `e2c84188e6f9a754433dc1702ed97078ad3a3a46`, conclusion FAILURE. It is the unrelated IMF panel persistence workflow; no NSE market-data evidence or new matured cutoff is produced by that run.

## Official NSE listing verification
The official NSE All Reports page lists the following 18-Dec-2026 CM files:
- Full Bhavcopy and Security Deliverable data: `sec_bhavdata_full_18122026.csv` (395.53 KB).
- Security-wise Delivery Positions: `MTO_18122026.DAT` (129.21 KB).
- CM-UDiFF Common Bhavcopy Final: `BhavCopy_NSE_CM_0_0_0_20261218_F_0000.csv.zip` (204.86 KB).
Official discovery page: https://www.nseindia.in/all-reports

## Acquisition result / provenance boundary
- The official listing is verified, but the original 18-Dec raw bytes could not be retrieved in this execution environment. NSE All Reports page access returned a regional temporary-unavailable message and direct archive retrieval did not yield file bytes.
- Therefore no retrieval timestamp, byte count, row count, file SHA-256, ZIP SHA-256, decompressed CSV hash, or row-level QA is asserted for these 18-Dec files.
- The Library contains the 17-Dec full bhavcopy, not the required 18-Dec original bytes. The processed Run #614 panel is not a substitute for raw-source provenance.
- Acquisition status: `OFFICIAL_LISTING_CONFIRMED__RAW_BYTES_NOT_ACQUIRED__HASH_AND_ROW_QA_NOT_RUN`.

## Matured-cutoff readiness
- As of 19-Dec-2026, the 11-Dec cutoff already has five subsequent trading sessions (14–18 Dec) and is the latest matured H+5 cutoff evidenced by Part-73.
- Cutoffs after 11-Dec have not yet accumulated five subsequent trading sessions; therefore no additional matured H+5 cutoff is presently available. Do not label 12–18 Dec as matured.
- New 18-Dec session can be added to the raw session spine only after its official original bytes are obtained and hashed. It does not itself create a matured forward-outcome cutoff.
- Rank 31–50 stays shadow-only; require a genuinely new matured cutoff and later multi-cutoff independent validation. Production Top-30 unchanged.

## Invariants
₹0 spend; free official public sources only; no synthetic rows, fabricated timestamps, guessed file hashes, paid APIs, external contact, engine rebuild, production promotion, or selector/ranking changes.

## Decision
`PART74_OFFICIAL_18DEC_FILES_LISTED_BUT_RAW_BYTES_UNAVAILABLE__NO_SHA256_OR_SESSION_MANIFEST_ADMISSION__NO_NEW_MATURED_H5_CUTOFF_AFTER_11DEC__RANK31_50_SHADOW_ONLY__TOP30_UNCHANGED`
