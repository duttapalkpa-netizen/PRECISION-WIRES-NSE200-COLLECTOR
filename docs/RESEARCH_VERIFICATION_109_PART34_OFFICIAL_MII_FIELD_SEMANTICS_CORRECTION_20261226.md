# PRECISION-WIRES V11.3 — Research Verification 109, Part-34
**Date:** 26-Dec-2026
**Priority:** 100/100 — authoritative MII field semantics correction
**Mode:** HIGH-IMPACT EVIDENCE-FIRST; read-only source audit and research-document correction.

## 1. Mandatory continuity preflight
- Repository: `duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR`; branch `main`.
- Pre-Part-34 HEAD / Part-33 ledger commit: `a3a4ebe02c8b4c09e77fc9494696b2d265a9dd57`.
- Master Ledger blob SHA-1: `fb197e444dcaa5f483a93b83dca2b7efb5412023`.
- Part-33 report blob: `b406b70d79e8d6ae2e026f89f66880896f78fe9d`.
- Part-33 QA blob: `74c7a7ec33dbf1e48bd3c220e746d399d201974f`.
- Ledger, Part-33 report, and QA JSON were re-read. Prior raw-byte SHA, gzip, schema, two-ISIN, and two-session checks are reused; not rerun.

## 2. Critical official-source re-audit
Primary official source: NSE Circular NSE/MSD/67344, dated 28-Mar-2025, PDF page 2 (the PDF text extraction labels it page 2 of 5). Official URL: https://nsearchives.nseindia.com/content/circulars/MSD67344.pdf
The source lines 63–72 explicitly state:
- Narrative: a new value “2 – BSE listed” is introduced in the existing field of security master.
- Table row with explicit value 2: `security.txt` / `nnf_security.dat`, field 6, `PermittedToTrade`, value 2, description BSE listed.
- Separate row for `NSE_CM_security_ddmmyyyy.csv.gz`, field 17, `PrtdToTrad`: the “New value provided” cell is blank. The text continues that such securities are tradeable only upon invocation of alternative trading venue mechanism, but the table does not explicitly assign numeric 2 to MII field 17.
- The same circular page 3 separately identifies the two official All Reports populations: NSE-listed securities and NSE-listed plus BSE-exclusive securities.
Independent corroboration: NSE/CMTR/73927 (28-Apr-2026), consolidated circular, page 92, reproduces the same table distinction: legacy `security.txt` field 6 has value 2; MII field 17 `PrtdToTrad` has blank value/description cells. Official-source browser extraction: https://avantiscdnprodstorage.blob.core.windows.net/legalupdatedocs/55296/NSE-issued-a-circular-regarding-the-Capital-Market-Consolidated-Circular-April282026.pdf#page=92

## 3. Correction to earlier project statements
- Earlier Part-97 / Part-32 / Part-33 wording that treated `PrtdToTrad=2` as an explicitly confirmed MII CSV value is NOT SUPPORTED by the inspected official table. This is a research-document/source-interpretation correction, not a change to raw data.
- MII `PrtdToTrad=2`: UNKNOWN / NOT ESTABLISHED as an MII field-value mapping from these circulars. Do not import the legacy field-6 value.
- MII `PrtdToTrad=0`: UNKNOWN.
- MII `PrtdToTrad=1`: UNKNOWN.
- MII `DelFlg=N/Y`: UNKNOWN. Legacy DeleteFlag meanings in a different file format are not transferable.
- BSE-exclusive cohort/venue fact remains established separately: the relevant report population is explicitly labelled NSE Listed and BSE Exclusive; such securities are subject to alternative trading venue invocation. This population/venue rule does not prove a numeric MII field-17 code.
- The two report labels are official, but per-file receipt-to-label binding for the four retained 19/20-Nov payloads remains UNKNOWN. No population assignment by file size, row count, or field values.

## 4. Other official documents checked
- NSE/MSD/54422 (14-Nov-2022) says ISO tags for standardized files would be published separately; the reviewed circular itself does not define `PrtdToTrad` or `DelFlg` values: https://nsearchives.nseindia.com/content/circulars/MSD54422.pdf
- NSE/MSD/57416 (04-Jul-2023) references NSE/MSD/54422, 55276 and 56654 and confirms the compressed MII security-file nomenclature; it does not publish the requested field codebook in the reviewed text: https://nsearchives.nseindia.com/content/circulars/MSD57416.pdf
- NSE/MSD/60315 (19-Jan-2024) confirms daily public All Reports dissemination and filename pattern; it is not a field-value dictionary: https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf
- Search did not produce a publicly accessible, official NSE MII codebook/ISO-tag attachment explicitly defining `PrtdToTrad=0/1/2` and `DelFlg=Y/N`. This is a bounded search result, not proof that no such document exists.

## 5. Revised acceptance and PIT gate
| Item | Part-34 decision |
|---|---|
| NSE/MSD/67344 legacy field-6 value 2 | PASS — legacy field only |
| NSE/MSD/67344 MII field-17 numeric value 2 | UNKNOWN / NOT ESTABLISHED |
| MII PrtdToTrad 0 / 1 | UNKNOWN |
| MII DelFlg Y / N | UNKNOWN |
| Two official MII report population labels | PASS — labels exist |
| Per-file payload-to-label receipt binding | UNKNOWN (4/4 retained files) |
| Part-33 raw byte/SHA/schema and bounded identity checks | PASS_REUSED |
| SHUKRAMED 19-Nov PIT | BLOCKED |
| SHUKRAMED 20-Nov symbol/series concordance | PASS_REUSED, not PIT admission |
| BRAHMVIRAT EQ/BE equivalence | NOT_EQUIVALENT; no coercion |
| Minimum-cohort MII PIT admission | BLOCKED |
| Accepted PIT rows | 0 |
| Full PIT decision ledger | BLOCKED / NOT BUILT |
| Backtest | NOT_RUN |

## 6. Data, scope and safeguards
No new NSE download, scraping, endpoint probing, file reprocessing, rehash, external contact, institutional application, workflow dispatch, backtest, production edit, or spend. ₹0. Only official public NSE circulars and existing GitHub artifacts were reviewed. The prior raw file evidence is reused, not promoted.
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and separate GCR unchanged. UNKNOWN is neither PASS nor FAIL.

**Decision:** PART34_OFFICIAL_NSE_CIRCULAR_REAUDIT_PASS__LEGACY_SECURITY_TXT_FIELD6_VALUE2_PASS_LEGACY_ONLY__MII_PRDTTOTRAD_0_1_2_UNKNOWN__MII_DELFLG_Y_N_UNKNOWN__OFFICIAL_DUAL_POPULATION_LABELS_PASS__PER_FILE_RECEIPT_BINDING_UNKNOWN_4_OF_4__PART33_RAW_SHA_SCHEMA_IDENTITY_CHECKS_REUSED_PASS__MINIMUM_COHORT_PIT_BLOCKED__NO_BACKTEST.
