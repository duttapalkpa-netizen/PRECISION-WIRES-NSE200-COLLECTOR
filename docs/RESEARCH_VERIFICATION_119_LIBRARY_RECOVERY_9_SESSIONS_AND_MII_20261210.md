# Research Verification 119 — Library Recovery of Nine NSE Sessions and 20-Nov MII Audit (10-Dec-2026)

## Scope and method
Re-opened Library folders `/Reports-Archives` and `/PRECISION-WIRES/Reports-Archives`, materialized the exact dated archives, and inspected ZIP members offline. No new network acquisition, paid API, workflow dispatch, or production integration.

## Nine additional NSE CM UDiFF Bhavcopies
All nine archives contain one CM BhavCopy ZIP whose embedded `TradDt` exactly matches the filename/requested date. Each inner ZIP contains one CSV with 34 columns; row counts and hashes are recorded below.

| Session | Rows | Outer archive SHA-256 | BhavCopy ZIP SHA-256 | CSV SHA-256 |
|---|---:|---|---|---|
| 2026-01-29 | 3,308 | `5cec532eeddff314510a77ff7cf23e24c52e084f72446ab9bade9ef5af4937b1` | `ce70afc5581a58ff38943fed83c2afa1fcf3de5a19f1d30cacd876aa6f7f37ab` | `cc03350460f8cbe3339e2a3ea27f19ed5dc5a1bf48b56dbdecfead6e0f00e60d` |
| 2026-01-30 | 3,262 | `e45d661d9a5991f9568ae695a0ad113b38811554ad48812037c3e4d19c0bb168` | `1d5fb06c393e07f37a7b79e400b2a1dada05a71b4fecef6a245af300dd717386` | `fc7265e5170ce0d78f0fb47f1988970f1911e1bd4fc7b804a773033fa64edc32` |
| 2026-02-02 | 3,289 | `4e8520de5283b877d208521c0031d24f9f690834556de39b3508bea462b38bb4` | `8e1d0968af15889e786655cbb14bf044c57c1e2c8e137e914d9289c0d72c867b` | `ad6a185b6f1eaeadbbfed16a355cb60254c15514c23a604f357c487eb2619127` |
| 2026-02-03 | 3,320 | `dbbf98987e3919254d5d3e81e3a0a2779d9e323034e66ff992a6e19224247b6c` | `f292e463a3098127ee0ac9c44d05da1822faba738cb2c55441f222f845acf7b4` | `1b374cdaeaa5af15a15e1a6c16e1aae8f557ddfa86f21461f2261fe2a33814f4` |
| 2026-02-04 | 3,299 | `e1de10ae657c4f53b83b7eb52a4c5aba679019053d0c0a9ea9bcac8de54eeb7d` | `ac6692f9d79c1194100119835f87e96ce55b5cca2c79aad94b047f3688002583` | `77526989a2b1821c1e2340c2bce916f5f64d71e83b2f4516881fe320af5b9543` |
| 2026-02-10 | 3,272 | `51abeb8bdf63fdcd51494bf7d96efe1e8c9fee125caa9ceef87497c23559444c` | `da754502d213d27c6adf8fb33fa39c539f645b02a3ad43c2206be7143bf8cc93` | `29aab83b1b9d86ffa0f99b0deaaad4bd8fad64b0068aa5846437c82d6707541a` |
| 2026-02-11 | 3,255 | `3b7c4eb8b4c04f8c5930e589082a83e374867a235af3ac6ec5e858f69dd921d0` | `0f7b9ef100c96585c38b127ce855c9ea5a1d10cf2daf8be81b6f25501e1622a9` | `b1d3f5cb4c10ce13bf43396ba979e4c33176c4157bc55e04c5a91a2429d53f1e` |
| 2026-02-12 | 3,266 | `1fa808e70473e0679db66b2825db94347ecb06d1c17994768cc257d045ae449a` | `59c604e6aa4f4ef174a3cf7667f297946be3dc28d85d4789536c96d192e80909` | `e14004c598edd606bf410c0553f7c677e12d9a6e41a3017f6a104095ba3821a1` |
| 2026-02-13 | 3,250 | `52192e2fd2a1419983902b4bfafc1e2ed2a1385984aa3bbd8b1ee449b4a781e8` | `3dc35df878a1867886a8696b699fc04b9f808b1caa3264475a5eff4fa7bcf72f` | `85aca8ed2645672248efbd3cda80effb84bc0183f300d3f4fadf70cdcc0fca60` |

For each session, matching date-named `NSE_CM_security_*.csv.gz` is also present in the same archive. The security files' `UpdDt` values are not accepted as validated session as-of timestamps; see MII audit below.

## 20-Nov-2026 security master audit
The 20-Nov archive contains:
- `NSE_CM_security_20112026.csv.gz`: 48,153 rows × 120 columns; gzip SHA-256 `110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d`; decompressed CSV SHA-256 `63ec4c552e1332aebe3792b8c438185dc645c226aaf7bf2191a0acdabd4de0ad`.
- `UpdDt` spans 1,279,386,828 to 1,479,672,170 (2,140 unique values); maximum epoch corresponds to 2016-11-21 UTC, not a 2026-11-20 as-of vintage. The file also contains dummy ISIN values such as `DUMMYSAN005`. Therefore filename date alone is insufficient and this file FAILS the 20-Nov-2026 PIT MII security-master timestamp/provenance gate.
- `sec_bhavdata_full_20112026.csv`: 3,583 rows × 15 columns, every `DATE1` is 20-Nov-2026. This is daily bhavcopy/security-trading coverage, not a complete listed-security master and cannot replace MII master.

## Reconciliation with RV115/RV118 — important distinction
- The Library now contains 12 early-window candidate session Bhavcopies: 29/30-Jan and 02–06/09–13-Feb 2026 (three were previously validated in RV118; nine are validated here).
- These 12 dates are NOT the same as the 12 raw-file DATE1 mismatches discovered in RV115 (03-Mar, 26-Mar, 31-Mar, 03-Apr, 14-Apr, 01-May, 28-May, 26-Jun, 14-Sep, 02-Oct, 20-Oct, 10-Nov). Do not treat the early-window files as repairing those in-window stale/duplicate raw responses.
- Do not add these 12 files to the canonical panel yet: UDiFF `TradDt` schema needs a tested adapter and exact session-set reconciliation against the original requested-date manifest and exchange calendar. Existing 188-session corrected panel remains research-only; 200-session gate remains NOT PASS.
- Overall session archive recovery: 12/12 early-window candidate dates found and content-date validated across RV118/RV119. Original in-window 12 DATE1 mismatch sessions remain a separate unresolved issue.
- 20-Nov-2026 MII as-of master: NOT VALIDATED / BLOCKED, despite a date-named archive member.

## Next bounded action
Search all remaining Library archive folders for the 12 in-window mismatch sessions' exact original NSE Bhavcopy files or trustworthy daily MII-equivalent evidence. If found, validate embedded session dates and content hashes. Then build an explicit date-set reconciliation (expected sessions vs available embedded dates) before any schema adapter or canonical panel update. No user re-upload should be requested until the relevant Library folders are exhausted.

## Invariants
Research branch only. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E and IPO-PLX V2.0 unchanged. GCR remains PAUSED. ₹0; no paid APIs, synthetic rows, forward-fill, guessed timestamps, workflow dispatch or production integration.
