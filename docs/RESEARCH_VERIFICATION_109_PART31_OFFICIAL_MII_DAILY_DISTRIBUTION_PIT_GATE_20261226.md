# PRECISION-WIRES V11.3 — Research Verification 109 / Part-31
Date: 2026-12-26 | Priority: 100/100 | Cost: ₹0

## Decision
PART31_OFFICIAL_NSE_DAILY_MII_WEBSITE_DISSEMINATION_ROUTE_AND_FILENAME_RULE_PASS__PER_FILE_HISTORICAL_RECEIPT_UNKNOWN__BRAHMVIRAT_EQ_BE_SERIES_CROSSWALK_UNKNOWN__SHUKRA_MII_SNAPSHOT_CUTOFF_UNKNOWN__MINIMUM_COHORT_PIT_BLOCKED__NO_BACKTEST

## 1. Mandatory GitHub preflight
- PUBLIC repository, main branch.
- Latest pre-Part-31 commit: 06b2e41bbc7ca6e1abb488caecce2d6c2085030a.
- Master Continuity Ledger blob SHA-1: 811d10c9896497d5691a854072843a98707c3932.
- Part-30 symbol-change PASS 2/2 reused; no repeat processing of completed work.

## 2. New official NSE evidence — daily MII dissemination PASS
NSE Member Service Department Circular NSE/MSD/60315, Circular Ref. 03/2024, dated 19-Jan-2024, states:
- NSE disseminates MII security and contract master files on a daily basis on its website.
- CM file nomenclature: NSE_CM_security_ddmmyyyy.csv.gz.
- Website display name: “CM - MII - Security File (.gz)”.
- Official route: https://www.nseindia.com/all-reports
- The website dissemination arrangement became effective 05-Feb-2024.
- Official circular: https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf

This establishes the official public daily distribution channel and canonical filename/display-name convention. It does NOT establish a contemporaneous receipt for any particular 19/20-Nov-2026 downloaded payload, its NSE-only vs NSE+BSE-exclusive population label, download time, response headers, or availability timestamp. Therefore historical per-file receipt remains UNKNOWN.

## 3. Existing four-payload raw evidence — reused, not rehashed in Part-31
The four retained MII raw payload SHA-256 values and byte counts from Part-109/16 and Part-109/28 remain the evidence anchors:
| Date / variant | Bytes | SHA-256 |
|---|---:|---|
| 19-Nov Variant-01 | 1,284,829 | 75fecd1c851bbfc6a742b0df8578ca80d5055588614338d064629a16ab5d5136 |
| 19-Nov Variant-02 | 1,563,770 | d2506ad45a6026b854e44c6b934e3d7838082efcbcecd70b9119326c7c895def |
| 20-Nov Variant-01 | 1,284,571 | 1de55f0d611b0aeaa2edb272c65d7ab764fe4a1bfc6fb785379494bd0b78a40d |
| 20-Nov Variant-02 | 1,564,844 | 110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d |
These are prior verified raw-byte hashes, explicitly reused; Part-31 did not redownload or rehash the payloads.

## 4. Smallest cohort — identity and PIT boundary
| Company | ISIN | MII / CM observations | New result | PIT |
|---|---|---|---|---|
| Shukra Medtech | INE551C01044 | 19-Nov MII already SHUKRAMED; CM 19-Nov SHUKRAPHAR EQ; official symbol effective 20-Nov; 20-Nov CM SHUKRAMED EQ | Symbol mapping PASS (Part-30 reused); snapshot cutoff/availability UNKNOWN | BLOCKED |
| Brahm Virat Industries Corporation | INE467D01017 | MII BRAHMVIRAT EQ; CM BRAHMVIRAT BE on 19/20-Nov | Symbol mapping PASS (Part-30 reused); EQ-vs-BE equivalence UNKNOWN | BLOCKED |

- Composite identity must remain (TckrSymb,SctySrs,ISIN); no symbol-only join and no EQ↔BE coercion.
- Dated CM Security_File has no ISIN column, so it cannot independently prove historical ISIN continuity.
- The NSE 17-Nov-2026 BRAHMVIRAT circular confirms name/symbol effective 19-Nov and says the issuer is under “Permitted to Trade” category at NSE. It does not document the MII SctySrs EQ versus CM BE relationship. Official circular: https://nsearchives.nseindia.com/content/circulars/CML77472.pdf

## 5. Gate status
- Official NSE public daily MII website dissemination route / canonical filename / display label / effective date: PASS (new).
- Contemporaneous NSE All Reports receipt and population label for each of four historical payloads: UNKNOWN.
- BRAHMVIRAT MII EQ vs CM BE series equivalence: UNKNOWN.
- SHUKRAMED 19-Nov MII snapshot availability/cutoff timestamp: UNKNOWN.
- MII PrtdToTrad 0/1 semantics: UNKNOWN.
- MII DelFlg Y/N semantics: UNKNOWN.
- Minimum-cohort PIT: BLOCKED.
- Full-universe PIT accepted rows: 0.
- Historical per-session ISIN continuity accepted: 0.
- G0: BLOCKED_NOT_ESTABLISHED.
- Backtest: NOT_RUN.

## 6. Controls
No new NSE data download, scraping, endpoint probing, external contact, institutional application, simulation, backtest, workflow dispatch, production edit, merge, or spend. Existing Library evidence and public official NSE circular only. ₹0.
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and separate GCR unchanged. UNKNOWN is neither PASS nor FAIL.

## 7. Next highest-impact work
1. Find contemporaneous retained receipt / response metadata for each of the four exact payload hashes; do not infer a population label from size or row count.
2. Find an authoritative NSE MII/CM series crosswalk for BRAHMVIRAT EQ vs BE.
3. Establish MII snapshot generation/cutoff/availability timestamp semantics for the SHUKRAMED effective-date boundary.
4. Keep PIT blocked until each required identity, date, series, population, and availability gate is evidenced.
