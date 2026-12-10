# Research Verification 114 — Actual NSE Input Pairing / Point-in-Time Gate (10-Dec-2026)

## Scope
Bounded, read-only retrieval and reconciliation of the existing Run #398 raw archive and Run #407 processed-panel artifact for the Research Verification 113 single-session extractor. No new NSE acquisition, no full panel rebuild, no selector run, no workflow dispatch.

## Reused artifacts and integrity
- Run #398 artifact ID 14757294944 ZIP SHA-256: `212a84103f2a9f47681865c7e165fe0247001b02d9563a5cef578636fb0b1898` — downloaded from the existing GitHub artifact; independently recomputed hash matches the recorded digest.
- Run #398 acquisition manifest: 200 retained session files; all 200 retained files matched their recorded byte counts and SHA-256 hashes.
- Run #398 raw files contain 188 distinct embedded DATE1 sessions; 12 dates occur twice as duplicate holiday/session labels. The 200-file byte-integrity PASS does not establish 200 unique trading sessions.
- Run #398 security master: 2,631 rows; normalized file SHA-256 `1236532d492820667ca7bee89b8d76008b98c9c6909d5899aabd1e2a948fb25e`; official source URL is NSE EQUITY_L.csv; manifest retrieval timestamp 2026-11-22T14:03:04.487072Z.
- Run #407 artifact ID 14539426731 ZIP SHA-256: `b958d9184eb2df4715364b5825d243593c1c9d9d1290a171ae3ab2833950dfd7` — independently recomputed hash matches the recorded digest.
- Run #407 processed panel SHA-256: `b59b6c5410d4182c718c9e1010acb727ab0c607b4e9030568264d204a9308470`; 503,542 rows, 2,997 unique symbols, 200 distinct dates (2026-02-13 through 2026-11-19).
- Run #407 security master: 2,632 rows; SHA-256 `ed0aa8ab828bd8b8c4b0ae7ce33ef0eaeed586cc4644606ab64c687a903029c0`. Its archive contains no separate security-master source manifest or raw acquisition manifest.

## One-session identity reconciliation
- Run #398 latest raw session: 2026-11-20; 2,760 EQ symbols. Against its bundled 2,631-symbol security master: 359 raw EQ symbols have no master match; 230 master symbols are absent from that session's EQ rows. The master snapshot was retrieved 2026-11-22, after the 2026-11-20 session; it is not proven to be the exact cutoff-time universe.
- Run #407 latest processed session: 2026-11-19; 2,762 EQ symbols. Against its bundled 2,632-symbol security master: 361 panel symbols have no master match; 231 master symbols are absent from the session panel. The processed panel has no ISIN column and the security master has no independent source-time manifest.

## Decision
- Artifact ZIP integrity: PASS for both retained artifacts.
- Run #398 per-file byte/hash reconciliation: 200/200 PASS.
- Unique-session acceptance for Run #398: BLOCKED (188 distinct embedded sessions, not 200).
- Run #398 universe/security-master identity parity: BLOCKED (359 missing joins; 230 master-only symbols; master vintage post-dates cutoff).
- Run #407 full-universe identity parity: BLOCKED (361 missing joins; 231 master-only symbols; no independent security-master/source manifest).
- Cross-run pairing (Run #398 security master with Run #407 panel): REJECTED; different artifact vintages and cutoff dates.
- Research Verification 113 extractor: NOT RUN on market data. A synthetic manifest timestamp, guessed source timestamp, cross-run join, or inferred ISIN would violate the no-fabrication / no-look-ahead rules.
- No decision ledger or filter-evidence output is accepted. No stock-selection, missed-winner, recall, or performance claim is made.

## Next bounded action
Use only a single retained artifact that contains, for the same cutoff, (a) a point-in-time universe/security-master snapshot with source manifest and ISIN parity, (b) matching canonical feature rows before `dropna` and history-depth filtering, and (c) exact source timestamps no later than the decision cutoff. If no such already-retained artifact exists, keep actual-session coverage BLOCKED and request only the missing artifact; do not recollect 200 sessions.

## Invariants
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. GCR remains PAUSED. ₹0; no paid APIs, no synthetic market rows, no forward-fill, no guessed timestamps, no production integration.
