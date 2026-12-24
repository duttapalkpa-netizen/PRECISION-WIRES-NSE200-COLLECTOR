# Research Verification 108 — Part-44: Run #553 Downstream Consumer Execution
Date: 24-Dec-2026 (Asia/Kolkata) | Priority: 100/100 Impact
Base: research/part43-run553-real-artifact-integration-20261224
Branch: research/part44-run553-downstream-consumer-execution-20261224

## Decision
PART44_PART57_PART58_PART63_OFFLINE_EXECUTION_PASS_WITH_FAIL_OPEN_METRIC_PARITY__PART63_CANONICAL_SIDECARS_PASS__PART58_READER_SCHEMA_GAP_IDENTIFIED__NO_PRODUCTION_CHANGE

## Scope and immutable input
- Reused Run #553 / Run ID 50098090645 / artifact ID 17138800063; no new workflow dispatch or source acquisition.
- Downloaded ZIP size 63,733,200 bytes; SHA-256 b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd; ZIP integrity PASS.
- Exact inputs: universe CSV 259,326 rows; selected predictions 3,000 rows; metrics JSON; 100 cutoff dates.
- Checked-in source blob identities: Part-57 ada85e952c40e3a4bbc19bf7fcb7de22eb68f4ba; Part-58 a5eece05649c5c8268ad2de80ce0f65ff2da9706; Part-63 214fda2c3d564e925fd7e49dcd6e755469a8cf01. Executed these exact source implementations in an isolated offline environment. No production imports or writes.

## Part-57 execution
- PASS: artifact ZIP digest/integrity; 259,326 universe rows; 3,000 selected rows; unique composite keys; selected keys subset of universe.
- PASS: all three embedded producer JSON values reconcile to the legacy raw date-only denominator of 265,522 rows.
- FAIL_OPEN (expected finding): producer Precision matches eligible-population Precision for all targets, but Recall and Base Rate do not match eligible-population calculations for all targets.
- Output SHA-256: 8e791bd96f6de4e0dfbf510b37434f3909339f2bde2e3a7fb759ee784b8883be.

## Part-58 execution
- PASS: CSV structure, unique composite keys, selected-key join 3,000/3,000, selected-label equality, H+1 censoring preservation.
- FAIL_OPEN: original producer JSON vs eligible-population metric parity; Precision matches 3/3, Recall 0/3, Base Rate 0/3. This is a surfaced data-contract defect, not a validator crash.
- Part-58 input contract expects producer-style nested JSON maps precision/recall/base_rate[target]. It does not directly consume Part-63 row-array JSON sidecar or Part-43 eligible-metrics row JSON. No schema adapter is present in this script.
- Output JSON SHA-256: 96a40072683b4b9425a36487005d8e69846647ab30ef90a7aae78fa88062c0fb.
- Output CSV SHA-256: 465c1826794dcadab99e28c832483e6e6c5364352fd0c98f0466e87067461602.

## Part-63 execution
- PASS: exact composite-key checks, selected/universe label identity, Decimal parsing, count conservation, censored H+1 UNKNOWN semantics, and exact CSV/JSON serialization parity.
- Coverage: 259,326 universe rows; 2,931 distinct symbols; 100 cutoffs; 3,000 selected rows; 3,000/3,000 selected-key join; duplicate keys 0.
- Original JSON parity: Precision PASS 3/3; Recall FAIL 3/3; Base Rate FAIL 3/3.
- Corrected canonical results:
  - T5_H1: valid 259,174; censored UNKNOWN 152; positives 23,307; selected 3,000; TP 693; FP 2,307; FN 22,614; Precision 23.10%; Recall 2.9733556442%; Base Rate 8.9928002037%.
  - T10_H3: valid 259,326; censored 0; positives 10,209; selected 3,000; TP 1,265; FP 1,735; FN 8,944; Precision 42.16666667%; Recall 12.39102752%; Base Rate 3.9367437125%.
  - T20_H5: valid 259,326; censored 0; positives 2,083; selected 3,000; TP 563; FP 2,437; FN 1,520; Precision 18.76666667%; Recall 27.02832453%; Base Rate 0.8032360812%.
- CSV sidecar SHA-256: 560df1dde6c803d704e507b6c36caf1396357c0935c724177ad1673b3387abdc.
- JSON sidecar SHA-256: 993ae482491bb80323ac5127db7aa4205b255c09075f48b3da661716204d4f61.
- Manifest SHA-256: e4355eeeb920ae97569a31e5865762435d2b9d13474d85e902df6d0177f6c471.

## Integration finding / next bounded action
- Part-57 and Part-58 are valid artifact/eligible-universe audit readers but their current output semantics expose legacy producer-metric parity as FAIL_OPEN.
- Part-63 emits corrected sidecars with canonical eligible metrics, but its JSON is a three-row array; Part-58 expects nested metric maps. Therefore downstream reader interoperability is NOT_PASS until a separately tested schema adapter or reader contract is implemented. No source script was changed in this part.
- Next: implement an isolated, research-only adapter contract (no production import) to map Part-63 row-array JSON to Part-58 expected nested maps, then execute Part-58 against that adapter output and assert all three metrics × three targets parity. Inventory any remaining external alert/report consumers separately.
- V11.3 OHLC trade replay remains NOT_RUN; this artifact does not provide the independently verified OHLC bars required. No trade-performance claim.
- No CI dispatch, production patch, selector/ranking change, PR, merge, deployment, NSE contact/acquisition, or spend. ₹0.

## Acceptance
- Part-57 offline artifact audit: PASS with eligible metric parity FAIL_OPEN finding.
- Part-58 offline validator: PASS execution; original JSON metric parity FAIL_OPEN.
- Part-63 canonical sidecar generation: PASS; CSV/JSON exact parity PASS.
- Part-57/58/63 cross-reader schema interoperability: BLOCKED / NOT_PASS pending adapter contract.
- Production and whole-research completion: unchanged; not claimed.
