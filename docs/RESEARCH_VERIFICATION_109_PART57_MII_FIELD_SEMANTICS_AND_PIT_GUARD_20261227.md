# PRECISION-WIRES V11.3 — Research Verification 109 / Part-57
Date: 2026-12-27 (Asia/Kolkata)
Priority: 100/100 — minimum EQ cohort PIT guard / official MII field semantics
Mode: HIGH-IMPACT EVIDENCE-FIRST | ₹0 | no simulation/backtest | no production changes

## 1. Mandatory ledger preflight
- Current Master Continuity Ledger fetched first from main; pre-Part-57 blob SHA-1: cc5521c6ee77552539df6996fa56b1235b309cfa.
- Part-56 report and QA fetched and read back. Part-56 issuer-identity PASS, Part-55 policy PASS and Part-54 retained-byte integrity PASS are reused, not rerun.
- Repository: PUBLIC; default branch: main.

## 2. New official NSE evidence — MII dissemination and field/venue semantics
- NSE Circular NSE/MSD/60315, dated 19-Jan-2024 (Circular 03/2024), states that CM MII security master file nomenclature is NSE_CM_security_ddmmyyyy.csv.gz, published daily on the NSE All Reports website effective 05-Feb-2024. Official source: https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf
- NSE Circular NSE/MSD/67344, dated 28-Mar-2025 (Circular 13/2025), distinguishes two website MII entries sharing the dated basename: “NSE Listed securities” and “NSE Listed and BSE Exclusive securities”. Official source: https://nsearchives.nseindia.com/content/circulars/MSD67344.pdf#page=3
- The same 2025 circular specifies that BSE-exclusive securities are provisioned in the security master with PrtdToTrad value 2 and a “$” suffix; they may be in an “Eligible” state but are tradeable at NSE only when the alternative trading venue mechanism is invoked. Official source: https://nsearchives.nseindia.com/content/circulars/MSD67344.pdf#page=3
- On invocation, the exchange communicates the event; the circular states the BSE-exclusive securities are treated as NSE securities for that day and EOD trading/price data is included as per NSE format. Official source: https://nsearchives.nseindia.com/content/circulars/MSD67344.pdf#page=4
- This proves an important PIT control: a security-master row or an eligibility flag alone cannot prove actual NSE tradeability/activity for BSE-exclusive instruments; invocation evidence is a separate event gate. A dated MII security master is an instrument/security reference, not a substitute for dated trading activity or per-session membership acceptance.

## 3. Minimum cohort application — limited scope
- Candidate remains SHUKRAPHAR → SHUKRAMED / ISIN INE551C01044 / EQ.
- Reused Part-54 retained raw-byte audit: four payloads have raw SHA-256, gzip, schema and unique-key PASS; SHUKRAMED/EQ/ISIN appears in all four.
- The retained SHUKRAMED rows have PrtdToTrad=0 (as previously parsed from the retained user-provided bytes). Under the cited circular, the special BSE-exclusive marker is value 2. This supports only the narrow statement that the retained rows are not marked with the circular's BSE-exclusive value 2; it does not prove the official report variant, NSE listing status for the date, active/eligible PIT membership, tradeability, or trading activity.
- Official publication cadence and report labels are now independently corroborated. However, no contemporaneous per-file NSE receipt/response or archive provenance has been obtained for the four retained user-provided payloads. Their official origin/variant/population/cutoff remain UNKNOWN 4/4.
- The 19-Nov pre-effective SHUKRAMED content conflict remains unresolved. The official 20-Nov rename-effective date is not changed. No 19-Nov membership is inferred.
- Dated active/eligible PIT remains BLOCKED; accepted PIT rows 0; historical per-session ISIN continuity UNKNOWN; G0 BLOCKED.

## 4. Acceptance matrix
| Gate | Result |
|---|---|
| Current ledger preflight | PASS |
| Part-56 report/QA read-back | PASS |
| NSE daily MII publication path/cadence | NEW PASS — dissemination rule only |
| Two MII report labels / same dated basename | PASS_REUSED_AND_CORROBORATED |
| PrtdToTrad=2 and BSE-exclusive invocation semantics | NEW PASS — field/venue guard |
| Four retained payload raw SHA/gzip/schema/keys | PASS_REUSED_PART54 |
| SHUKRAMED retained content PrtdToTrad=0 | PASS_REUSED_CONTENT_ONLY |
| Official receipt/origin/variant/population/cutoff | UNKNOWN 4/4 |
| Dated active/eligible PIT | BLOCKED |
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
PART57_OFFICIAL_NSE_MII_DAILY_DISSEMINATION_PASS__BSE_EXCLUSIVE_PRTRDTOTRADE_2_AND_INVOCATION_GATE_PASS__RETAINED_SHUKRAMED_PRTRDTOTRADE_0_CONTENT_ONLY_REUSED__OFFICIAL_RECEIPTS_UNKNOWN_4_OF_4__DATED_PIT_BLOCKED__ACCEPTED_PIT_0__G0_BLOCKED__NO_BACKTEST_NO_SPEND
