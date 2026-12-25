# C508-G — Existing NSE Collector Reuse & Raw Payload Recovery Audit
Date: 2026-12-10 (Asia/Kolkata)
Research page: 103
Status: PARTIAL — existing NSE archive artifact recovered, but it contains legacy/full-bhavcopy CSVs rather than original CM-UDiFF ZIP payloads; supporting index/FX files are incomplete or provenance-blocked.

## 1. Preflight and protected scope
- Reused the latest visible repository state and prior C508/C507 reports; did not repeat completed PASS research or recalculate the C508 event study.
- Repository: `duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR`; current main commit observed before this report: `225ab9f971e991713f47e1a05e69ab3735fe6fce`.
- Preserved constraints: ₹0; no paid APIs; no synthetic rows/timestamps; UNKNOWN is neither PASS nor FAIL; no workflow dispatch; no production, selector, ranking, CORE-672 or engine changes.

## 2. Existing collector archive and raw-payload result

### 2.1 Repository working tree
- `data/raw/` contains only `.gitkeep`; no raw NSE file is committed in the current main tree.
- `data/processed/` also contains only `.gitkeep`.
- Therefore the raw data is retained as a GitHub Actions artifact, not as tracked repository files.

### 2.2 Reused Run #398 artifact — no repeated PASS audit
- Run ID: `45027842316`; artifact ID: `14757294944`; artifact name: `prospective-watchlist-audit`.
- Artifact remains available and unexpired; size 31,126,264 bytes; GitHub digest previously verified as `sha256:212a84103f2a9f47681865c7e165fe0247001b02d9563a5cef578636fb0b1898`.
- Existing prior PASS byte-retention/manifest evidence is reused, not recalculated.
- Format inventory for this task: artifact contains 200 `data/raw/sec_bhavdata_full_*.csv` files plus `acquisition_manifest.json`, `acquisition_diagnostics.json` and `sessions.txt`.
- It contains **zero** `BhavCopy_NSE_CM_...csv.zip` / `.csv.zip` members. These are retained Full Bhavcopy + Security Deliverable CSVs, not original CM-UDiFF ZIP payloads.
- Conclusion: an existing raw NSE CSV archive is recoverable from Run #398, but the requested original CM-UDiFF ZIP payloads are not present in this artifact.

### 2.3 Reused Run #457 artifact
- Run ID `48339776190`; artifact ID `16304386064`; name `precision-wires-adaptive-457`; size 63,365,861 bytes.
- GitHub digest and downloaded ZIP SHA-256 match: `c13f00cd9e261b805af3fb3d5d1af3913ba6ef1084f1731627e66a5072d692d1`; ZIP integrity check passed.
- It contains processed NSE panel, security master, QA report, diagnostics and backtest/finalist outputs; no `data/raw/` files and no CM-UDiFF ZIP.
- The embedded QA report says 200 raw_files / 200 sessions / 3,013 symbols / 100% delivery coverage. This does not supersede the previously recorded holiday/session-spine semantic defect or independently prove raw ZIP retention.

## 3. Collector code and workflow inspection
- `collector/nse_download.py` blob SHA-1: `1450b0ad5f577187c426f4be42cf9e65fce1d816`.
- Default output is `data/raw`. The collector tries Full Bhavcopy + Security Deliverable CSV first, then CM-UDiFF ZIP, then a legacy CSV fallback.
- The CM-UDiFF parser receives ZIP bytes in memory and writes only a normalized `sec_bhavdata_full_*.csv`; it does not persist the original ZIP bytes. Thus even a successful UDiFF retrieval is not currently retained as an original ZIP payload.
- The parser's schema guard uses `any(...)` across the required header groups rather than requiring every required group; this is a fail-open schema-validation risk to address only in a separately bounded research-only correction.
- When the source has no parseable date values, the current date check does not fail closed. The Full Bhavcopy validation path also does not compare source DATE1 against the requested filename date. This is consistent with the previously recorded session-spine defect; no code was changed here.
- `.github/workflows/nse_collector.yml` runs a broad collection/selection pipeline, has a 60-minute job timeout, weekday schedule, push trigger and workflow_dispatch. It exceeds the user's 10-minute bounded-job rule and must not be dispatched for this audit.
- `.github/workflows/nse_57_backfill.yml` is a default-branch registration stub with `if: false`; its main-branch job is intentionally disabled.
- Research report/ledger paths are covered by `docs/**` in the collector workflow's `paths-ignore`; this documentation-only commit does not require a collector run.

## 4. Library recovery — index and FX files

### 4.1 NIFTY 50
- Found `NIFTY_50_Historical_Price_Return_2026-01-21_to_2026-12-09.csv` in Library.
- Original file bytes: 14,975; SHA-256 `0fa0a211939a624522984e7720c279351255cd861081d38669c749182bcb5371`.
- Structural QA: 219 data rows; columns Index Name, Date, Open, High, Low, Close; no duplicate dates; numeric OHLC values present and internally consistent.
- Required 10–19 Nov event window has seven of eight requested dates (11, 12, 13, 16, 17, 18, 19 Nov); 10-Nov-2026 is absent.
- The file itself contains no source URL, retrieval timestamp/timezone, export receipt or official-source provenance. Therefore it is a useful Library candidate, but **not yet an admitted official Nifty Indices export**; provenance gate remains UNKNOWN/PARTIAL.

### 4.2 NIFTY METAL
- Targeted Library search found no NIFTY METAL historical OHLC CSV/export artifact.
- Status: NOT_FOUND_IN_SEARCHED_LIBRARY; raw bytes, date coverage, hash and QA unavailable.

### 4.3 FX / FBIL
- Found `Daily Interbank Forex Rates (USD vis-a-vis INR) (1).txt`.
- Original bytes: 348,819; SHA-256 `ac8cbec57bc8c87b2c4cacd5a02f68620e44672f488bd711fd0f81565ca6bf1c`.
- Header identifies the source as **Reserve Bank of India**, with Interbank Open/High/Low/Close and RBI Reference Rate fields. Its visible date range is 08-Aug-2000 through 31-Jul-2026.
- It does not cover the required 10–19 Nov 2026 window and is not an FBIL original CSV. Do not relabel it as FBIL or use it to fill the C508 window.

## 5. Acceptance matrix
| Requirement | Result |
|---|---|
| Existing NSE raw archive artifact found | PASS — Run #398 artifact reused |
| Original CM-UDiFF ZIPs found in repo/artifacts | NOT_FOUND |
| Existing 200 Full Bhavcopy CSV archive | FOUND — prior byte/hash PASS preserved |
| Run #457 processed artifact integrity | PASS |
| NIFTY 50 Library CSV located | PARTIAL — 7/8 dates; provenance absent |
| NIFTY METAL CSV/export located | NOT_FOUND |
| FBIL original CSV for 10–19 Nov | NOT_FOUND |
| Existing RBI interbank text file | FOUND, but wrong source classification and stale window |
| Original raw bytes + URL + retrieval timestamp + hash + schema/row QA for all C508 sources | NOT_MET |
| C508 adjusted event study | NOT_RUN; no new computation authorized by this audit |

## 6. Exact next action
1. Preserve Run #398 raw CSV archive and its existing PASS evidence; do not recollect or rebuild the 200-session archive.
2. Keep the NIFTY 50 Library file quarantined as PARTIAL until its official export URL and retrieval receipt can be established; 10-Nov is missing.
3. Keep NIFTY METAL and FBIL original CSV as NOT_CAPTURED. Do not substitute the RBI text file or secondary sources.
4. A future collector correction must be research-only and bounded: persist original UDiFF ZIP bytes before parsing; require all schema fields; require source DATE1 to equal requested session; keep the job under 10 minutes; no dispatch until explicitly approved and source-use rights are established.
5. C508 event study remains blocked until the missing original payloads pass byte, provenance, schema and row-level QA.

## 7. Continuity
- Report path: `docs/GCR_C508G_EXISTING_NSE_COLLECTOR_REUSE_RAW_PAYLOAD_RECOVERY_AUDIT_20261210.md`.
- No production/selector/ranking/CORE-672/engine change; no workflow dispatch; no new source acquisition.
- C508-G status: PARTIAL / NOT_ACCEPTED for original CM-UDiFF + complete official index/FX payload recovery.
