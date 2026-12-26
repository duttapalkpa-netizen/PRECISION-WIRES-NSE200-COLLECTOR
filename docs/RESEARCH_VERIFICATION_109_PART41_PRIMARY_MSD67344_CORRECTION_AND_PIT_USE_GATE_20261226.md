# PRECISION-WIRES V11.3 — Research Verification 109, Part-41

Date: 26-Dec-2026 (Asia/Kolkata)
Priority: 100/100
Mode: HIGH-IMPACT EVIDENCE-FIRST
Scope: primary NSE circular correction; official data-use boundary; minimum-cohort PIT admissibility; no raw MII content replay and no backtest.

## 1. Mandatory GitHub preflight
- Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR; branch main.
- Pre-Part-41 HEAD: 6726806e9e2506927bc7b2a22c9aa3687b1068a0.
- Master Ledger blob: 05fc6b94758be9412bc5bf8442c528bc1500da76.
- Part-40 report blob: 36e7790d2d688df78f806e46f8b4c06ec778c1cd.
- Part-40 QA blob: 55ba6be98e769b01b7391ed87e89d622470f5d08.
- All three were fetched and read back. Part-40 PASS items reused; no rehash/reprocessing of retained raw MII.

## 2. NEW OFFICIAL PRIMARY SOURCE PASS — NSE/MSD/67344
Direct primary PDF successfully retrieved and inspected:
https://nsearchives.nseindia.com/content/circulars/MSD67344.pdf
- Dated 28-Mar-2025, NSE/MSD/67344, 5 pages.
- Pages 3 (PDF page index 2), section D, distinguish two daily MII populations:
  1. "CM - MII - Security File (.gz) - (NSE Listed securities)"
  2. "CM - MII - Security File (.gz) - (NSE Listed and BSE Exclusive securities)"
- Same dated filename pattern NSE_CM_security_ddmmyyyy.csv.gz is used for the two differently named report variants. The display label / actual dated receipt is needed to bind a byte stream to a population.
- Page 2 (PDF page index 1), section C.2, explicitly documents field 17 PrtdToTrad new value 3 = "BSE listed" in NSE_CM_security_ddmmyyyy.csv.gz. The same section documents legacy security.txt / nnf_security.dat field 6 PermittedToTrade value 2 = BSE listed. This is not a mapping of legacy value 2 to MII value 3; the fields and values are distinct.
- Page 2 also states these securities are in Eligible state but tradeable only upon invocation of the alternative trading venue mechanism.
- NEW PASS: primary circular, dual report labels, MII field-17 value 3 definition and the limited tradeability condition.
- CORRECTION to earlier research wording: prior notes said the MII PrtdToTrad new-value cell was blank / no new value documented. That statement is superseded for value 3: primary MSD/67344 explicitly documents 3 = BSE listed. It does NOT document the complete PrtdToTrad 0/1/2 codebook, and does NOT identify which of the four retained 19/20-Nov files is which population. Thus 0/1/2 remain UNKNOWN/NOT_ESTABLISHED; no population is inferred for retained files.

## 3. Official daily dissemination and circular chain — reuse
- NSE/MSD/60315 (19-Jan-2024) official primary source confirms the daily website All Reports route, CM filename pattern NSE_CM_security_ddmmyyyy.csv.gz and effective date 05-Feb-2024. Reused, not re-tested.
- NSE/MSD/57416 (04-Jul-2023) official primary source references the 54422 / 55276 / 56654 circular chain and compressed MII naming. Reused.
- Direct primary retrieval attempts for https://nsearchives.nseindia.com/content/circulars/MSD55276.pdf and https://nsearchives.nseindia.com/content/circulars/MSD56654.pdf still returned internal access errors. Status NOT_RETRIEVED in this attempt. No secondary copy promoted as primary evidence.

## 4. Current NSE Terms of Use — material admissibility blocker
Official current Terms page:
https://betanseapi.nseindia.com/static/nse-terms-of-use
- Section 8 states NSE website content is NSE property and restricts copying, storing, reproducing and dissemination without prior written permission, while separately addressing information available for download.
- Section 8 expressly says website content/data shall not be used for gaming, virtual trading or simulation activities under any circumstances.
- Section 9 prohibits systematic or automated data collection (including scraping, data mining, extraction and harvesting).
- Project purpose includes historical stock selection/backtesting. Therefore, do not treat the public All Reports download route as blanket permission for bulk historical collection, persistent archiving, or simulation/backtesting. No legal conclusion is offered; operational gate remains BLOCKED pending a clearly applicable permitted-use basis. User instruction excludes institutional permission/contact route, so no such route is pursued.
- No new NSE data acquisition, automated collection, scraping, endpoint probing, or use of raw MII data for simulation was performed.

## 5. Minimum two-ISIN / two-session PIT gate — no new raw-data admission
Existing cohort results reused without repeating raw-data operations:
- INE551C01044 / SHUKRAMED: 19-Nov-2026 PIT BLOCKED; 20-Nov symbol+series concordance PASS_REUSED only, not PIT admission. CM file lacks ISIN; direct CM-to-MII ISIN join unavailable.
- INE467D01017 / BRAHMVIRAT: MII EQ vs CM BE NOT_EQUIVALENT; no coercion.
- MII PrtdToTrad=3: now officially documented as BSE listed; this does not establish the value for any specific retained row without permitted row-level inspection and population receipt.
- MII PrtdToTrad 0/1/2: UNKNOWN/NOT_ESTABLISHED.
- MII DelFlg Y/N: UNKNOWN.
- Four retained 19/20-Nov file-to-population receipts: UNKNOWN 4/4.
- Per-file snapshot cutoff/availability: UNKNOWN.
- Accepted PIT rows: 0.
- Minimum cohort PIT / G0: BLOCKED.
- Backtest: NOT_RUN; not authorized.

## 6. Part-41 acceptance
- NEW PASS: official primary NSE/MSD/67344 retrieved and read; exact dual population display names confirmed; MII PrtdToTrad value 3 = BSE listed confirmed; tradeability condition confirmed.
- CORRECTION: prior "PrtdToTrad new value blank" wording superseded for value 3. No blanket field-codebook mapping inferred.
- PASS_REUSED: NSE/MSD/60315 route, NSE/MSD/57416 circular chain, Part-40 four retained-file byte metadata match and Part-33 SHA-256/gzip/schema/internal-ISIN checks.
- BLOCKED: NSE/MSD/55276 and MSD/56654 primary retrieval; permitted use for project archive/simulation not established; minimum PIT/G0.
- UNKNOWN: PrtdToTrad 0/1/2 semantics, DelFlg Y/N semantics, four exact population receipts, per-file snapshot cutoff/availability, direct CM-to-MII ISIN join.
- Accepted PIT rows remain 0. Backtest NOT_RUN.

## 7. Safeguards / invariants
No new NSE download, scraping, automated collection, endpoint probing, raw MII reprocessing, rehash, external contact, institutional application, workflow dispatch, backtest, production edit, merge or spend. INR 0.
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and separate GCR unchanged. UNKNOWN is neither PASS nor FAIL.

Decision: PART41_PRIMARY_MSD67344_RETRIEVED__DUAL_MII_POPULATIONS_CONFIRMED__PRDTTOTRAD_VALUE_3_BSE_LISTED_CONFIRMED__PRIOR_BLANK_VALUE_STATEMENT_CORRECTED__PRDTTOTRAD_0_1_2_AND_DELFLG_UNKNOWN__FOUR_FILE_POPULATION_RECEIPTS_UNKNOWN__NSE_DATA_USE_SIMULATION_GATE_BLOCKED__MINIMUM_PIT_G0_BLOCKED__NO_BACKTEST
