# PRECISION-WIRES V11.3 — Research Verification 109, Part-38

Date: 26-Dec-2026. Priority: 100/100. Mode: HIGH-IMPACT EVIDENCE-FIRST.

## Preflight
- Main Ledger fetched before work. Pre-Part-38 HEAD: 500eec5dd4f1d5b8a4c822640d0736a004a94a5c; Ledger blob: c334cc193e7b2a8339a6fea865d642c86dd9012d.
- Part-37 report blob read-back: 58a87658464b020c2e086b601ec20cc9e369c930; QA blob: 22db711c8361aa746d99a53c799f61caf22e3f34.
- Part-37 PASS route/population labels and previous raw SHA/gzip/schema/ISIN checks reused; no duplicate raw processing.

## New official-source review
- Official NSE/MSD/57416 (04-Jul-2023) confirms that the MII standardisation chain includes circulars 54422, 55276 and 56654, and that compressed MII security files use NSE_CM_security_ddmmyyyy.csv.gz. It does not reproduce a field-value dictionary.
- Publicly indexed copy of NSE/MSD/56654 (09-May-2023), Circular 23/2023, states that the update concerns ISO-tagged MII file formats and that there is no change in the values/content currently provided in those files. This is useful boundary evidence: the May update is not a status-code value change. However, the full primary NSE-hosted annexure was not independently retrieved in this run; the indexed copy is secondary-hosted and is not accepted to assign any MII field values.
- Official NSE/MSD/54422 and NSE/MSD/57416 remain primary evidence that ISO tags/header standardisation is a distinct layer. Header/tag names alone do not define status values.
- Official NSE/MSD/67344 page 2 still distinguishes legacy security.txt field-6 value 2 from MII field-17 PrtdToTrad with blank new-value cells. No cross-format transfer.
- NSE/MSD/60315 public All Reports route and NSE/MSD/67344 two population labels are PASS_REUSED, but the four retained MII files still lack dated receipt/population binding.

## Minimum cohort and gate status
- Four retained MII raw SHA-256/gzip/120-column schema/two internal ISIN anchors: PASS_REUSED, not recalculated.
- INE551C01044: 19-Nov PIT BLOCKED; 20-Nov symbol+series concordance PASS_REUSED only, not PIT admission; CM file lacks ISIN.
- INE467D01017: MII EQ vs CM BE remains NOT_EQUIVALENT.
- MII PrtdToTrad 0/1/2: UNKNOWN/NOT_ESTABLISHED. MII DelFlg Y/N: UNKNOWN. Four file population receipts: UNKNOWN 4/4. Snapshot cutoff/availability UNKNOWN.
- Accepted PIT rows 0; minimum-cohort PIT BLOCKED; G0 BLOCKED_NOT_ESTABLISHED; backtest NOT_RUN.

## Outcome
- NEW PASS: no new semantic mapping was established; official circular chain and distinction between ISO-tag updates and field-value semantics reaffirmed. The secondary-hosted 56654 copy is recorded as discovery lead only, not authoritative value evidence.
- BLOCKED: public primary annexure retrieval for 55276/56654 and minimum-cohort PIT admission.
- UNKNOWN: MII PrtdToTrad/DelFlg codebooks, four dated file population receipts, per-file cutoff/availability.
- No backtest: no approval.

## Safeguards
No NSE download, scraping, endpoint probing, raw-file reprocessing, rehash, external contact, institutional application, workflow dispatch, backtest, production edit, merge or spend. INR 0. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and separate GCR unchanged. UNKNOWN is neither PASS nor FAIL.

Decision: PART38_OFFICIAL_CIRCULAR_CHAIN_REVIEWED__56654_SECONDARY_COPY_DISCOVERY_ONLY__NO_FIELD_VALUE_CODEBOOK_ESTABLISHED__MII_PRDTTOTRAD_AND_DELFLG_UNKNOWN__FOUR_RECEIPTS_UNKNOWN__MINIMUM_COHORT_PIT_BLOCKED__NO_BACKTEST
