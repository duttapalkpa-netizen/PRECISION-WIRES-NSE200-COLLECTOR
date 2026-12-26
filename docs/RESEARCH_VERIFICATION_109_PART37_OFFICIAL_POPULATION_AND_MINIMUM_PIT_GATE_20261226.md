# PRECISION-WIRES V11.3 — Research Verification 109, Part-37

Date: 26-Dec-2026. Priority: 100/100. Mode: HIGH-IMPACT EVIDENCE-FIRST.

## Preflight and reuse
- Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR; branch: main.
- Pre-Part-37 latest commit: ce5b42c3af022fa8f1b0979d3f1171ac1fe9f2d9.
- Pre-Part-37 Ledger blob: de7ef167b316bf376a4efb7fc465e9e575103fe3.
- Part-36 report blob read-back: 9a221e112fe28412057704ef439a04ddd47a336a.
- Part-36 QA blob read-back: ed68b6524f86baed7735f1f8991e23130e12bfd0.
- Prior four MII raw SHA-256/gzip/schema/internal-ISIN PASS checks reused; no rehash or raw-file reprocessing.

## New official-source evidence
1. NSE/MSD/60315 (19-Jan-2024) explicitly states that CM MII security files are disseminated daily on NSE All Reports from 05-Feb-2024, with filename pattern NSE_CM_security_ddmmyyyy.csv.gz. This confirms the official public daily route and filename pattern; it does not prove which population a previously retained byte stream came from.
2. NSE/MSD/67344 page 3 explicitly distinguishes two same-named report populations on All Reports: (a) “CM - MII - Security File (.gz) (NSE Listed securities)” and (b) “CM - MII - Security File (.gz) (NSE Listed and BSE Exclusive securities)”. Population labels are official PASS; per-file dated receipt binding remains UNKNOWN for all four retained files.
3. NSE/MSD/67344 page 2 distinguishes legacy security.txt/nnf_security.dat field 6 PermittedToTrade value 2 from MII CSV field 17 PrtdToTrad, whose new-value cell is blank. No legacy-to-MII numeric mapping is justified; MII PrtdToTrad semantics remain UNKNOWN/NOT_ESTABLISHED.
4. NSE/MSD/54422 confirms ISO tags were to be published separately; NSE/MSD/57416 confirms the 54422/55276/56654 circular chain and compressed MII filename. These do not themselves provide the missing value dictionary.
5. NSE legacy SLB Security_slb.gz format documentation lists DeleteFlag N=Not Deleted and Y=Deleted. This is a different legacy file/field definition; it is NOT evidence for MII CSV DelFlg. MII DelFlg Y/N remains UNKNOWN. No cross-format proxy mapping accepted.
6. NSE Legend of Series identifies EQ as rolling settlement and BE/BZ as Trade-for-Trade for fully paid equity/ETF shares. The prior BRAHMVIRAT MII EQ vs CM BE mismatch therefore remains NOT_EQUIVALENT; no coercion.

## Minimum-cohort / PIT result
- Four retained MII raw payloads: SHA-256, gzip integrity, 120-column schema and two internal ISIN anchors remain PASS_REUSED from Part-33; not repeated.
- INE551C01044 (SHUKRAMED): 19-Nov MII/CM symbol conflict remains PIT BLOCKED. 20-Nov symbol+series concordance remains narrow PASS_REUSED only; CM Security/Bhavcopy has no ISIN, so no direct CM-to-MII ISIN join and no PIT admission.
- INE467D01017 (BRAHMVIRAT): MII EQ vs CM BE remains NOT_EQUIVALENT.
- Four MII payload-to-All-Reports dated population receipts: UNKNOWN 4/4. Official population names PASS does not bind any retained file to either population.
- MII PrtdToTrad values: UNKNOWN/NOT_ESTABLISHED. MII DelFlg values: UNKNOWN. Snapshot cutoff/availability and receipt provenance: UNKNOWN.
- Accepted PIT rows: 0. Minimum-cohort PIT: BLOCKED. Full historical per-session ISIN continuity: not established. G0: BLOCKED_NOT_ESTABLISHED. Backtest: NOT_RUN (no approval).

## Status summary
- NEW PASS: official daily public All Reports route and filename pattern; official dual population labels and distinction; explicit non-transfer boundary for legacy DelFlg and legacy PrtdToTrad semantics.
- PASS_REUSED: prior four MII SHA-256/gzip/schema/internal ISIN checks; previous circular/source facts.
- BLOCKED: minimum-cohort PIT admission; direct CM-to-MII ISIN reconciliation; historical per-session continuity.
- UNKNOWN: four retained-file population receipts; MII PrtdToTrad codebook; MII DelFlg codebook; per-file snapshot cutoff/availability.
- NOT_RUN: backtest.

## Safeguards and invariants
No new NSE download, scraping, endpoint probing, raw-file reprocessing, rehash, external contact, institutional application, workflow dispatch, backtest, production edit, merge or spend. INR 0. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and separate GCR unchanged. UNKNOWN is neither PASS nor FAIL.

Decision: PART37_OFFICIAL_DAILY_MII_ROUTE_PASS__OFFICIAL_DUAL_POPULATION_LABELS_PASS__FOUR_RETAINED_FILE_RECEIPTS_UNKNOWN__LEGACY_TO_MII_STATUS_MAPPING_PROHIBITED__MII_PRDTTOTRAD_AND_DELFLG_UNKNOWN__MINIMUM_COHORT_PIT_BLOCKED__NO_BACKTEST
