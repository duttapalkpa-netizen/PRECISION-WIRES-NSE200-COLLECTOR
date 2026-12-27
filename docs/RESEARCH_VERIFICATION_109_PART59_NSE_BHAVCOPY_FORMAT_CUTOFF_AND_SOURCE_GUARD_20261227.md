# PRECISION-WIRES V11.3 — Research Verification 109 / Part-59
Date: 2026-12-27 (Asia/Kolkata)
Priority: 100/100 — official EOD source lineage / format cutoff guard
Mode: HIGH-IMPACT EVIDENCE-FIRST | ₹0 | no simulation/backtest | no production changes

## 1. Mandatory ledger preflight
- Current Master Continuity Ledger fetched first from main; pre-Part-59 blob SHA-1: 0cf005717454116acf37241010b45a327481649a.
- Part-58 report/QA fetched and read back. Part-54 raw-byte integrity, Part-55 policy, Part-56 issuer identity, Part-57 MII field semantics and Part-58 master-vs-trade-activity PASS are reused; no PASS task repeated.
- Repository PUBLIC / main.

## 2. NEW official NSE source-lineage PASS — Bhavcopy format cutoff
- NSE Circular NSE/MSD/74764, Circular 48/2026 dated 18-Jun-2026, states CM website EOD report display name “Bhavcopy File (DAT)”, filename pattern FCM_INTRM_BCDDMYYYY.DAT and website location All Reports; the circular also describes Extranet path /cmftp/common/bhavcopy. Official source: https://nsearchives.nseindia.com/content/circulars/MSD74764.pdf
- The same circular explicitly discontinues Extranet .MS/.MD bhavcopy formats and the listed NNF API broadcasts effective 12-Oct-2026 (pp.1–2). It states other existing modes/formats remain unchanged (p.3).
- Therefore, as of this research date 27-Dec-2026, legacy .MS/.MD and the specifically listed broadcast route are not acceptable as current post-cutoff collection targets. The circular does not say the website .DAT report is discontinued; it identifies it as the website Bhavcopy File (DAT).
- NSE All Reports currently indexes “Bhavcopy File (DAT)”, “CM-UDiFF Common Bhavcopy Final (zip)”, and “CM - Market Activity Report” as distinct report entries. It separately marks legacy “CM - Bhavcopy(csv)” and “CM - Common Bhavcopy(csv)” discontinued from 08-Jul-2024. Official page: https://www.nseindia.com/all-reports (search-indexed official result: https://betanseapi.nseindia.com/all-reports).
- This is a source-lineage/format governance PASS only. No file downloaded, no historical availability asserted, and no receipt, session population, field schema, ISIN content, or byte hash is established for the user's 19/20-Nov retained MII files.

## 3. Minimum EQ cohort application
- Candidate remains SHUKRAPHAR → SHUKRAMED / ISIN INE551C01044 / EQ.
- MII identity/security master and EOD Bhavcopy are separate source classes. Part-58 establishes that Bhavcopy is EOD values for securities traded on that day; this Part adds the 2026 website/extranet format cutoff.
- The 18-Jun circular does not supply historical per-file receipts or resolve the 19-Nov pre-effective SHUKRAMED content discrepancy.
- Four retained MII payload raw SHA-256/gzip/schema/unique-key PASS remain reused from Part-54; official origin/receipt/variant/population/cutoff UNKNOWN 4/4.
- Dated active/eligible PIT BLOCKED; accepted PIT rows 0; same-session trade activity UNKNOWN; historical per-session ISIN continuity UNKNOWN; G0 BLOCKED.
- No inference that any 19/20-Nov report was obtained from a particular format or path. No new bytes means no new SHA-256.

## 4. Acceptance matrix
| Gate | Result |
|---|---|
| Current ledger preflight | PASS |
| Part-58 report/QA read-back | PASS |
| NSE 18-Jun-2026 CM website Bhavcopy DAT identity/path | NEW PASS — source-lineage only |
| .MS/.MD and listed broadcast cutoff 12-Oct-2026 | NEW PASS — cutoff only |
| All Reports distinct report entries / legacy CSV discontinued | PASS — current catalogue observation |
| Four retained MII raw SHA/gzip/schema/keys | PASS_REUSED_PART54 |
| Official MII receipt/origin/variant/population/cutoff | UNKNOWN 4/4 |
| Dated active/eligible PIT | BLOCKED |
| Same-session trade activity | UNKNOWN |
| Accepted PIT rows | 0 |
| Historical per-session ISIN continuity | UNKNOWN |
| G0 | BLOCKED |
| Backtest/simulation | NOT_RUN_NO_AUTHORIZATION |

## 5. Controls
- No NSE/BSE download, scraping, endpoint probing, institutional contact/application, workflow dispatch, simulation, backtest, production edit or spend.
- ₹0.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56 Steps × 12 Filters), IPO-PLX V2 and separate GCR unchanged.
- UNKNOWN is neither PASS nor FAIL.

## Decision
PART59_OFFICIAL_NSE_BHAVCOPY_DAT_WEBSITE_SOURCE_AND_PATH_PASS__LEGACY_MS_MD_AND_LISTED_BROADCAST_CUTOFF_2026_10_12_PASS__RETAINED_MII_RECEIPTS_UNKNOWN_4_OF_4__DATED_PIT_BLOCKED__SAME_SESSION_ACTIVITY_UNKNOWN__ACCEPTED_PIT_0__G0_BLOCKED__NO_BACKTEST_NO_SPEND
