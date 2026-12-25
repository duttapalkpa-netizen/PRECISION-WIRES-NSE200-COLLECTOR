# PRECISION-WIRES V11.3 — Research Verification 108, Part-66
Date: 25-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — bounded reconciliation of 43 unmatched EQ symbol-series pairs
Branch: research/part66-unmatched-43-symbol-crosswalk-20261225
Base: research/part65-pit-membership-source-audit-20261225

## Decision
PART66_43_PAIR_RECONCILIATION_ADVANCED__39_SYMBOL_CHANGE_RECORDS_FOUND__1_ADDITIONAL_ISSUER_OLD_NEW_SYMBOL_EVIDENCE__3_NO_SUCCESSOR_RETAINED_UNKNOWN__HISTORICAL_ISIN_CONTINUITY_NOT_ACCEPTED

## 1. Mandatory continuity preflight
- Reused Part-65 report/QA and its exact source-boundary conclusions; no repeat of raw-session hashing, 20-Nov MII identity crosswalk or field-semantics review.
- Reused Part-34 43-row unmatched gap CSV and Part-36 symbol-change evidence register.
- Reused Library `NSE_Symbol_Change_History.csv` as a candidate change index. Its raw source receipt/provenance and exact official publication metadata were not independently re-established in this bounded step; therefore entries not separately backed by Part-36 evidence remain CANDIDATE_ONLY.
- Reused NSE All Reports and official circular evidence for the distinct daily MII report categories; no MII download, endpoint probe, NSE contact or permission-dependent processing.

## 2. Reconciliation outcome
- Input gap rows: 43 unique `(TckrSymb, SctySrs)` pairs, all series EQ.
- 39/43 old symbols have a corresponding old→new row in the retained NSE Symbol Change History file.
- Of those 39, five have Part-36 cross-reference evidence: ABCOTS→ABCIND, AKZOINDIA→JSWDULUX, ARISINFRA→ARIS, LTIM→LTM (primary NSE source evidence); INFIBEAM→CCAVENUE (NSE Clearing corroboration only; primary NSE listing circular still not retrieved).
- An additional issuer filing pair supports VISA Steel old symbol VISASTEEL (28-Apr-2026 company-name change notice) and later NSE archive issuer filing identifying VISACHROME (16-Oct-2026). This supports old/new symbol identity but not the exact exchange effective date; retain date UNKNOWN.
- Three ETF old symbols (SETFGOLD, SETFNIF50, SETFNIFBK) have no successor row in the retained change-history file. No successor is guessed; retain UNKNOWN.
- Full 43-row candidate crosswalk is saved separately. It records exact candidate symbol, available effective date, source class, ISIN anchor when previously evidenced, and caveat.

## 3. Evidence interpretation
- The 39 symbol-history entries are not automatically accepted as official-source PASS because the stored CSV's original download receipt, official URL, publication timestamp and raw-file hash were not independently reverified in this step.
- The four Part-36 cross-referenced primary NSE cases retain their existing source-level PASS only for the symbol change itself, not for every historical session's ISIN continuity.
- INFIBEAM remains corroborative-only.
- VISASTEEL→VISACHROME remains issuer-filing identity corroboration; effective exchange symbol-change date and historical ISIN continuity UNKNOWN.
- No old symbol is deleted, silently overwritten or converted to a current symbol in the canonical 20-Nov PIT master. The original 43 gap records remain immutable.
- No MII presence, Active/Eligible status, tradability, delisting, suspension or historical ISIN continuity is inferred from symbol change alone.

## 4. Gate status
- Identity-change candidates found: 40/43 (39 retained history rows + 1 VISASTEEL issuer-filing old/new evidence).
- Successor unresolved: 3/43 (SETFGOLD, SETFNIF50, SETFNIFBK).
- Part-36 primary source-backed symbol changes: 4.
- Part-36 corroborative-only: 1.
- Other symbol-history candidates needing primary-source revalidation: 34.
- VISASTEEL exact effective date: UNKNOWN.
- Accepted new historical per-session ISIN continuity rows: 0.
- PIT accepted Active/Eligible membership rows: 0.
- G0 permission: BLOCKED_NOT_ESTABLISHED.
- Fixed Rolling Backtest and matured H+1/H+3/H+5: BLOCKED / NOT_RUN; 2%–20% stock capture: NOT_VALIDATED.

## 5. Next admissible action
Revalidate the 34 candidate-only changes against individual NSE listing circulars/official issuer notices and capture exact source URLs, notice/effective dates and stable ISIN anchors. Separately resolve the three ETF successor gaps using authoritative dated NSE/MII or issuer evidence. Historical continuity may be accepted only when the same ISIN is independently demonstrated for each relevant session. Do not build a PIT membership adapter or start backtest before its gates pass.

## 6. Preservation
₹0; no synthetic data, guessed mapping, forward-fill, fabricated timestamps, NSE download, endpoint probe, external contact, workflow dispatch, backtest, merge, production code or production ranking changes. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR unchanged. UNKNOWN is neither PASS nor FAIL.
