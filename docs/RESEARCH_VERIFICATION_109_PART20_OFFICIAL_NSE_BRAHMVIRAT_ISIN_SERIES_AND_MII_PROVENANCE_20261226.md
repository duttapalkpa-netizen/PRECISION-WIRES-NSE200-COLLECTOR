# PRECISION-WIRES V11.3 — Research Verification 109 Part-20
Date: 2026-12-26 (Asia/Kolkata)
Scope: official NSE identity-chain adjudication for BRAHMVIRAT and bounded MII provenance/field-semantics recheck.
Mode: HIGH-IMPACT EVIDENCE-FIRST; ₹0; research-only.

## 1. Mandatory preflight
- Re-read main Master Continuity Ledger before work. Preflight blob SHA-1: a79ff45f32e9f675e4d614c2c7185ec905f29201.
- Latest preflight main commit: 03f9ffa81d0ecc89e99fe7c9f912cdda542f57e5.
- Part-19 report/QA and the Part-18 dated NSE Bhavcopy/Security-file results were reused. No repeat hashing, re-download or raw payload processing was performed.

## 2. New official NSE identity-chain evidence
1. NSE Circular NSE/CML/75748, dated 14-Aug-2026, effective 17-Aug-2026, Annexure row 132 records VIRAT / Virat Industries Limited / EQ / ISIN INE467D01017. Official URL: https://nsearchives.nseindia.com/content/circulars/CML75748.pdf
2. NSE Circular NSE/CML/77472, Ref 2075/2026, dated 17-Nov-2026, states VIRAT changes to BRAHMVIRAT effective 19-Nov-2026 and describes the issuer as in the Permitted to Trade category. It does not state the ISIN or the new series. Official URL: https://nsearchives.nseindia.com/content/circulars/CML77472.pdf
3. Part-18 already SHA-256-verified dated NSE CM Bhavcopy ZIPs:
   - 19-Nov-2026: 207,935 bytes; SHA-256 d05c39d1e6510cc2539141e57f3e548617b2892354f5cd765258faccffedaa4d.
   - 20-Nov-2026: 209,665 bytes; SHA-256 627df3757f5c6d1aa5ba8f3ad8db623fb5334f9620d64f1cf1a1533835de2ac3.
   Both dated Bhavcopies record BRAHMVIRAT / BE / INE467D01017. The prior raw-file QA also confirmed exact trade dates, CM segment, NSE source, stock instrument type and zero duplicate composite keys.
4. Current official NSE quote page for BRAHMVIRAT displays ISIN INE467D01017, Series BE / ESM-1 and status Permitted to trade. This is a current snapshot only, not historical PIT proof: https://www.nse.in/get-quote/equity/BRAHMVIRAT/BRAHM-VIRAT-INDUSTRIES-CORPORATION-LIMITED

### Adjudication
- PASS: Official NSE Aug listing circular anchors VIRAT / EQ / INE467D01017 before the rename.
- PASS: Official NSE Nov circular anchors the VIRAT → BRAHMVIRAT symbol transition effective 19-Nov-2026.
- PASS: Date-specific official NSE CM Bhavcopy evidence anchors BRAHMVIRAT / BE / INE467D01017 on 19 and 20-Nov-2026.
- Bounded identity chain is therefore corroborated across the official pre-change listing circular, official name/symbol-change circular and date-specific official CM Bhavcopies.
- IMPORTANT LIMIT: this does not prove that the MII Security Master row should be EQ or BE. The MII payloads and Bhavcopy are distinct report families. Part-91/Part-16 recorded BRAHMVIRAT identity presence in MII, but the exact per-payload All Reports population label is still unbound. Do not overwrite or reconcile the MII series based on Bhavcopy.

## 3. MII provenance and field semantics — bounded recheck
- Official NSE Circular NSE/MSD/67344 (28-Mar-2025) explicitly distinguishes two MII report labels: “NSE Listed securities” and “NSE Listed and BSE Exclusive securities”; both use the date-based basename NSE_CM_security_ddmmyyyy.csv.gz. It identifies MII field 17 as PrtdToTrad and introduces value 2 = BSE listed, tradeable only when the alternative trading venue mechanism is invoked. Official URL: https://nsearchives.nseindia.com/content/circulars/MSD67344.pdf
- The circular does not define generic MII PrtdToTrad values 0 and 1 in the located text. Keep their semantics UNKNOWN.
- Library semantic search surfaced the prior page-24 evidence-boundary table and page-25 crosswalk. They explicitly limit legacy security.txt Delete Flag N/Y semantics to that legacy format and do not map them to MII CSV DelFlg. MII DelFlg remains UNKNOWN.
- Bounded Library search for contemporaneous 19/20-Nov per-payload All Reports receipt/response metadata and a directly applicable MII CSV field codebook did not surface those items. Status is NOT_FOUND_IN_BOUNDED_LIBRARY_SEARCH, not proof that no such evidence exists elsewhere.
- Because the two official MII report labels share the same date-based basename, no payload may be assigned to a population by size, row count, raw value distribution, or filename alone.

## 4. Cohort and PIT decision
- SHUKRAMED / INE551C01044 / EQ: Part-19 official symbol-change and issuer filing evidence plus Part-18 dated CM records retain the two-session symbol/ISIN continuity PASS. Reused; not reprocessed.
- BRAHMVIRAT / INE467D01017: official identity chain PASS for the dated CM Bhavcopy records, with BE series on 19/20-Nov. MII-vs-Bhavcopy series/population binding remains UNKNOWN.
- MII identity presence is not equivalent to active/eligible PIT membership.
- MII population provenance: UNKNOWN.
- MII PrtdToTrad 0/1 semantics: UNKNOWN.
- MII DelFlg Y/N semantics: UNKNOWN.
- Minimum-cohort date-by-population MII PIT admission: BLOCKED.
- Full-universe PIT accepted rows: 0.
- Historical per-session ISIN accepted: 0.
- Full PIT Decision Ledger: BLOCKED / NOT_BUILT.
- G0: BLOCKED_NOT_ESTABLISHED.
- Backtest: NOT RUN; no authorization assumed.

## 5. Status and scope guard
PASS:
- Ledger preflight.
- Official NSE VIRAT / EQ / INE467D01017 pre-change identity anchor.
- Official NSE VIRAT → BRAHMVIRAT effective-date symbol mapping.
- Date-specific official NSE CM Bhavcopy BRAHMVIRAT / BE / INE467D01017 evidence (reused Part-18 byte/hash QA).
- Official NSE MII report-family distinction and PrtdToTrad=2 meaning.

UNKNOWN / BLOCKED:
- Per-file MII report population assignment for 19/20-Nov payloads.
- Generic MII PrtdToTrad=0/1 semantics.
- MII DelFlg Y/N semantics.
- MII-vs-Bhavcopy series reconciliation.
- Minimum-cohort PIT admission, full PIT Decision Ledger and G0.

NOT DONE:
- No MII raw download, no raw rehash, no new source acquisition, no backtest, no simulation, no workflow dispatch, no external contact, no production edit, no merge, no spend.

## 6. Immutable invariants
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56 Steps × 12 Filters), IPO-PLX V2 and GCR unchanged. No synthetic data, guessed mappings, fabricated timestamps, forward-fill, look-ahead leakage or proxy promotion. UNKNOWN is neither PASS nor FAIL. ₹0.
