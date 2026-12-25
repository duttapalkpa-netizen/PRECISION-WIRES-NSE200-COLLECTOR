# PRECISION-WIRES V11.3 — Part-102 MII Field-Semantics & PIT Evidence Boundary
Date: 2026-12-26 (Asia/Kolkata)
Base: Part-101 HEAD 1e6bd2ac77b4f20d640a28d142ad8779d9a174b9
Scope: Research-only; highest-impact unresolved Part-92 downstream gate. No production or selector changes.

## Executive result
Part-102 completed a bounded evidence-boundary audit of the NSE Capital Market MII identity fields and report populations. It confirms which interpretations are directly supported by official NSE documentation and which are not. It does NOT establish a full-universe PIT membership result, a MII DelFlg semantic mapping, or historical ISIN continuity. Those remain UNKNOWN/BLOCKED, not PASS.

## Reused completed evidence (not rerun)
- Part-92: 200-date canonical manifest structural QA; 6/6 regression PASS. Its next required step was raw-file byte/hash/embedded DATE1 verification (completed in later parts).
- Part-101: canonical raw-file integrity 200/200 byte/hash/DATE1 PASS. The 12 source-vintage receipt/URL/publication-time gaps remain UNKNOWN.
- Prior MII operational crosswalk (Library Page-25): two user-provided daily MII payloads (2026-11-08 and 2026-11-09), 120 columns, identity fields TckrSymb, SctySrs, ISIN; PrtdToTrad column 17; DelFlg column 53. It explicitly keeps MII DelFlg semantics UNKNOWN.
- Prior identity baseline: 2,767/2,803 exact SYMBOL+SERIES matches; 36 unmatched; 3 ISIN conflicts; 10 neither-source; 26 Run-614-only. These are not accepted PIT membership counts.

## Official NSE facts verified
1. NSE circular NSE/MSD/67344 dated 2025-03-28 distinguishes two CM MII security-master populations:
   - “NSE Listed securities”
   - “NSE Listed and BSE Exclusive securities”
   Both are displayed under date-based MII filename nomenclature, but the two populations are separate report rows. For NSE-only PIT membership, the NSE-listed-only population is the relevant category; the combined population cannot be substituted without explicit filtering evidence.
2. The same circular states MII field 17 PrtdToTrad value 2 identifies BSE-listed securities that are tradeable only upon invocation of the alternative trading venue mechanism. Therefore PrtdToTrad=2 is not ordinary NSE-listed membership and must not be treated as normal NSE tradability.
3. NSE circular NSE/MSD/60315 (2024-01-19) establishes daily website dissemination of the date-based MII file nomenclature. It does not itself provide the MII CSV field dictionary.
4. NSE Masters Data v1.6 legacy security.txt documentation defines Delete Flag N=Active and Y=Deleted for that legacy file format. That definition is NOT proof that the MII CSV column DelFlg has identical semantics.

## MII field interpretation matrix
| Field / concept | Evidence status | Safe handling |
|---|---|---|
| TckrSymb + SctySrs + ISIN | Observed in supplied MII snapshots | Composite identity key; never symbol-only |
| PrtdToTrad=2 | Official MII circular interpretation | BSE-listed; alternative venue only after invocation; exclude from default NSE-only membership |
| MII DelFlg | No authoritative MII-specific field crosswalk found in inspected sources | Preserve raw value; semantic status UNKNOWN |
| Legacy security.txt Delete Flag | Official for security.txt only | Do not transfer meaning to MII DelFlg |
| NSE-listed-only vs NSE-listed+BSE-exclusive | Official separate report populations | Use only exact NSE-listed-only population for NSE-only PIT; retain provenance |
| Market-specific status / eligibility | Separate columns from permission/deletion | Do not conflate with DelFlg or PrtdToTrad |

## What Part-102 did not claim
- No MII/UDiFF daily payload bytes were newly acquired.
- No exact per-date official MII report download receipt, direct URL, or publication timestamp was recovered.
- No complete 200-session date-aligned MII universe exists in the evidence inspected here.
- No full PIT inclusion/exclusion denominator or historical ISIN continuity was accepted.
- The 2,767/2,803 identity baseline is not converted into PASS.
- No H+1/H+3/H+5 matured labels, fixed rolling backtest, cost-aware replay, 2%–20% capture rate, or stock picks are promoted.

## Part-102 disposition
- Official MII population distinction: PASS (circular-level definition).
- PrtdToTrad=2 interpretation: PASS (circular-level definition).
- MII DelFlg semantics: UNKNOWN.
- Date-specific MII original receipt / source-vintage provenance: UNKNOWN.
- Full 200-session MII PIT universe: BLOCKED / NOT ACCEPTED.
- Historical ISIN continuity: NOT ESTABLISHED.
- Fixed rolling backtest and matured H+1/H+3/H+5: NOT READY / NOT VALIDATED.
- Final Acceptance: BLOCKED.

## Next mandatory action (Part-103)
Obtain a permitted, exact, date-aligned official NSE MII export for each required session with report-population label (NSE-listed-only), original request/download receipt, exact URL, retrieval/publication timestamp, raw bytes and SHA-256. If no direct export/permission can be evidenced, keep the affected dates UNKNOWN and do not manufacture a download. Then run PIT/ISIN identity reconciliation using TckrSymb+SctySrs+ISIN and explicit population boundaries. MII DelFlg remains raw/unknown until an MII-specific authoritative field definition is produced.

## Safety / invariants
₹0; official/free sources only; no paid APIs, mirrors, synthetic rows, guessed URLs/mappings, fabricated timestamps, forward-fill, date relabelling, look-ahead leakage, workflow dispatch, merge or production integration. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR remain unchanged. UNKNOWN is neither PASS nor FAIL.
