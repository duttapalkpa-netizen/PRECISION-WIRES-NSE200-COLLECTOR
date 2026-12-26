# PRECISION-WIRES V11.3 — Research Verification 109 / Part-46
Date: 2026-12-27 (Asia/Kolkata)
Priority: 100/100 — official research-data basket classification + minimum-cohort evidence inventory
Mode: HIGH-IMPACT EVIDENCE-FIRST | ₹0

## 1. Mandatory GitHub preflight and no-repeat
- Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR; branch: main.
- Current main HEAD before Part-46: a646834d787b278be95263b9e34647655cc79976.
- Master Continuity Ledger blob read-back: dab3459970bd76ccae3b61bed5453311598cf692.
- Part-45 report blob: 34834e8f2a5adbccda236b0938b43ac371da63db
- Part-45 QA blob: 4948a9f447ccc01184248f36a28270b6870b0d62.
- Part-45 report and QA were fetched/read back; prior PASS work reused.
- Repository tree checked: `config/universe.csv` is only 7 bytes and contains only the header `SYMBOL`; it is not a 3,027-stock universe. No 3,027-stock universe CSV or equivalent complete symbol file was located in the current tracked tree search. This is a repository inventory result, not proof no copy exists elsewhere in Library or artifacts.

## 2. NEW OFFICIAL NSE DATA-LIST CLASSIFICATION PASS
Primary NSE document: “Data List Under The NSE Data Sharing Policy For Research and Analysis” (PDF dated/path 2025-07-28):
https://nsearchives.nseindia.in/web/sites/default/files/inline-files/Data%20list%20under%20NSE%20Data%20Sharing%20Policy%20for%20Research%20and%20Analysis_20250728.pdf

Read directly from the official PDF:
- First basket (freely available research data) includes “Historical Reports”, NSE All Reports, securities available for trading for the day, daily security-wise OHLC/turnover data, and daily/monthly Bhavcopy and related archives (PDF pp.1–2).
- A separate “First Basket (Voluminous data; >2GB; Chargeable)” section lists historical End-of-Day data (including Bhavcopy/security/trade details), corporate data, and historical securities/contracts master (PDF p.6).
- The document's opening scope states these baskets concern data available for non-commercial academic research; restricted data is a separate second basket.
- Therefore the public historical-report list is a valid official source-discovery pointer for specific daily report families, but the document does not establish that the retained MII Security Master payloads are the same thing as the free daily report families, nor does it create blanket authorization for this project's systematic archive/simulation use.
- Part-44/45 operational constraints remain in force: no automated collection/scraping, no assumed simulation permission, no institutional application/contact, no paid route.

## 3. Minimum two-ISIN / two-session cohort — evidence inventory, no raw replay
Existing verified evidence was inventoried; no raw files were downloaded, materialized, rehashed, reparsed or changed.

### Retained MII payload SHA-256 (PASS_REUSED from Part-28/33)
| Date | Variant | Bytes | SHA-256 | Integrity |
|---|---|---:|---|---|
| 2026-11-19 | Variant-01 | 1,284,829 | 75fecd1c851bbfc6a742b0df8578ca80d5055588614338d064629a16ab5d5136 | PASS_REUSED |
| 2026-11-19 | Variant-02 | 1,563,770 | d2506ad45a6026b854e44c6b934e3d7838082efcbcecd70b9119326c7c895def | PASS_REUSED |
| 2026-11-20 | Variant-01 | 1,284,571 | 1de55f0d611b0aeaa2edb272c65d7ab764fe4a1bfc6fb785379494bd0b78a40d | PASS_REUSED |
| 2026-11-20 | Variant-02 | 1,564,844 | 110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d | PASS_REUSED |

Part-28's existing screenshot linkage:
- Variant-02 hashes match the saved screenshot's “NSE Listed and BSE Exclusive” filenames/hashes for both dates: strong user-screenshot linkage, not a contemporaneous NSE receipt.
- Variant-01 screenshot A shows date-labelled save filenames but no payload hashes; official NSE-only population binding remains unproven. Do not infer it by elimination.
- Official per-file population receipt/cutoff remains unresolved.

### Minimum cohort
- SHUKRAMED / INE551C01044: 19-Nov CM identity is SHUKRAPHAR/EQ; 20-Nov is SHUKRAMED/EQ. Official symbol-change effective date is 20-Nov. MII retained files contain SHUKRAMED/EQ; 19-Nov is future-effective relative to CM record. 20-Nov symbol/series concordance is a narrow identity PASS_REUSED, not PIT admission.
- BRAHMVIRAT / INE467D01017: dated CM records show BRAHMVIRAT/BE on both sessions; retained MII observations report EQ. EQ and BE are distinct; no coercion.
- CM Security/Bhavcopy records lack an ISIN column, so no direct CM-to-MII ISIN join is claimed.
- MII PrtdToTrad=3 = BSE listed is officially defined by MSD/67344. PrtdToTrad 0/1 and DelFlg Y/N semantics remain unresolved; no legacy-field mapping.
- Four retained payloads have no verified contemporaneous per-file official report-label receipt in the inspected project record.
- Accepted PIT rows remain 0; G0/use-admissibility remains not established; no backtest.

## 4. New acceptance and scope
- NEW PASS: Official NSE research-data list retrieved and read; daily report/OHLC/Bhavcopy discovery basket distinguished from the separate >2GB chargeable historical EOD/security-master basket.
- NEW PASS: Current tracked `config/universe.csv` read-back confirms it is a header-only placeholder, not the claimed 3,027-stock universe.
- PASS_REUSED: four MII byte SHA-256/gzip/schema/composite-key/ISIN checks; four CM file SHA-256/schema checks; two-date SHUKRAMED CM EQ identity chain; Part-28 Variant-02 screenshot linkage.
- PIT: no promotion. The current minimum cohort still does not pass population, effective-date, series and MII field-semantic gates.
- No NSE/BSE collection, scraping, endpoint probing, raw reprocessing, rehash, backtest, simulation, workflow dispatch, external contact, institutional application, paid route, production edit or spend. ₹0.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and separate GCR unchanged.

Decision:
PART46_OFFICIAL_NSE_RESEARCH_DATA_BASKETS_CLASSIFIED__DAILY_REPORT_DISCOVERY_DISTINGUISHED_FROM_CHARGEABLE_HISTORICAL_MASTER__TRACKED_UNIVERSE_FILE_CONFIRMED_HEADER_ONLY__MINIMUM_COHORT_EVIDENCE_REUSED__PIT_NOT_PROMOTED__NO_BACKTEST
