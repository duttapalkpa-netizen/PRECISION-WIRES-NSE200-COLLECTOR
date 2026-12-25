# Research Verification 127 — UDiFF Bhavcopy ZIP integrity, sample-schema and research-only validator (11-Dec-2026)

## Scope and preflight
- Re-read the current Master Continuity Ledger through RV126 and reused RV122–RV126 findings.
- Reused existing RV124 legacy-session validator evidence; did not apply that validator to UDiFF.
- Located both Library files: `Bhavcopy.zip` and `Bhavcopy(1).zip`, plus `UDiFF Trade and Bhavcopy File Formats - 30 Jun 2026.xlsx`.
- No NSE acquisition, external contact, automated download, workflow dispatch, production integration, or raw-sample redistribution to GitHub.

## Raw-file identity and archive QA
- `Bhavcopy.zip`: 90,738 bytes; SHA-256 `786a5ae1329f27a4f08af794737cb380e82de6a53db6751b518d2309512130fa`.
- `Bhavcopy(1).zip`: 90,738 bytes; same SHA-256. The two Library objects are byte-identical duplicates; preserve both source objects, but treat them as one sample, not independent evidence.
- ZIP signature valid; central directory readable; CRC/member integrity test returned no bad member.
- Archive contains one directory entry and four CSV members; 6,279 total data rows:
  - CD, 2023-12-06: 9 rows.
  - CM, 2023-12-07: 2,598 rows.
  - CO, 2023-12-07: 3,632 rows.
  - FO, 2023-12-11: 40 rows.
- All four CSVs have exactly the same 34-column header and UTF-8-decodable content. For every row, TradDt matched the date embedded in the member filename; BizDt was a valid ISO date; Src was NSE.
- CM-specific strict checks: all 2,598 rows passed required-field presence, numeric identifier, non-negative price/value/quantity/trade-count/lot-size checks and date/segment checks. No row-level validator errors.
- The sample is a 2023 test/sample archive, not a 2026 market-date acquisition and not evidence of a complete 200-session panel.

## Official workbook identity and schema
- Workbook size: 35,556 bytes; SHA-256 `b9f2fa369af20381374cdb40c3ebc96c43029401e057225599cfe63b288ba3e8`; four sheets.
- Bhavcopy schema contains 34 tags: TradDt, BizDt, Sgmt, Src, FinInstrmTp, FinInstrmId, ISIN, TckrSymb, SctySrs, XpryDt, FininstrmActlXpryDt, StrkPric, OptnTp, FinInstrmNm, OpnPric, HghPric, LwPric, ClsPric, LastPric, PrvsClsgPric, UndrlygPric, SttlmPric, OpnIntrst, ChngInOpnIntrst, TtlTradgVol, TtlTrfVal, TtlNbOfTxsExctd, SsnId, NewBrdLotQty, Rmks, Rsvd1–Rsvd4.
- CM-required fields enforced by the research validator: TradDt, BizDt, Sgmt, Src, FinInstrmTp, FinInstrmId, ISIN, TckrSymb, SctySrs, OpnPric, HghPric, LwPric, ClsPric, LastPric, PrvsClsgPric, TtlTradgVol, TtlTrfVal, TtlNbOfTxsExctd, SsnId, NewBrdLotQty.
- Conditional-field applicability outside CM is not fully specified in the workbook's CM/COM columns. The CD sample also contains Sgmt=IR rows although the published Standard Value List in this workbook does not list IR. These are retained as explicit schema/applicability exceptions, not silently mapped or failed as CM rows. The workbook uses COM in its applicability columns while sample filenames/value list use CO; no unsupported equivalence is introduced.

## Research-only implementation and tests
- Added `research/nse_udiff/strict_validate.py`: fail-closed ZIP/member/path/CRC checks, exact filename/header checks, source/date validation, and CM-only required-field/numeric checks. Non-CM conditional field rules are explicitly warned as uncertified. Initial implementation commit `4f56efc3e13241f0bc537e1ffb6a3a50a23b6dc5`; read-back corrections fixed filename/date regex escaping (`9793c3b17a9bb10d8f43ba3ee292c77ce7734ba84`) and rejected Windows-style backslash traversal (`509630626aa508494babc62063f01b676c774cf0`).
- Added `tests/research/test_nse_udiff_strict_validate.py`: 11 synthetic regression fixtures, covering valid CM, corrupt/empty ZIP, wrong schema, date mismatch, missing ISIN, segment mismatch, negative volume, unsafe path and extra header.
- Local regression result: 11/11 PASS (about 0.002 seconds). These fixtures are test inputs only, not market observations.
- Applied validator to the Library sample ZIP: PASS; 4 CSV members; 6,279 rows; CM 2,598; zero errors; 3 non-CM applicability warnings (CD, CO, FO).

## Acceptance and remaining blockers
- ZIP byte integrity / duplicate identity: PASS.
- Official 34-column schema extraction: PASS.
- CM sample strict validation: PASS.
- Non-CM conditional schema certification: UNKNOWN / PARTIAL.
- Official sample authenticity beyond the Library-provided file provenance: not independently re-downloaded in this task.
- Exact date-specific NSE request contract, project institutional eligibility, automated collection permission and raw retention permission: UNKNOWN / NOT_GRANTED. No 12-date market acquisition authorized.
- Canonical 200-distinct-session panel: BLOCKED; do not promote sample rows into market history.
- ₹0; no synthetic market rows, forward-fill, guessed mapping, fabricated timestamps or look-ahead; Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E and IPO-PLX V2.0 unchanged.

## Library naming and duplicate control
- Renamed the primary sample to `NSE_UDiFF_BhavCopy_Sample_2023-12-06_to_2023-12-11.zip` and the byte-identical duplicate to `NSE_UDiFF_BhavCopy_Sample_DUPLICATE_Identical_SHA256_786a5ae1.zip`. Both original byte objects are retained.

## Next bounded action
- Independently verify the exact permitted single-file download/retention boundary through an already authorized user browser session or documented permission evidence; do not contact NSE without explicit user authorization.
- Only after that gate is resolved, define the 12 missing-session UDiFF request contract and run a dedicated ≤10-minute research-only acquisition/validation job. No broad collector dispatch.
