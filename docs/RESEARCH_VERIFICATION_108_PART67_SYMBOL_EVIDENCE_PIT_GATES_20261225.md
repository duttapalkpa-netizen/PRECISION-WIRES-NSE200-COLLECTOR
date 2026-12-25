# Research Verification 108 — Part-67
Date: 2026-12-25 | Priority: 100/100
Branch: research/part67-primary-symbol-evidence-etf-isin-pit-gates-20261225

## Preflight
Re-read the Part-66 GitHub ledger/report/QA/crosswalk before work. Reused Part-35 43-row audit and 20-Nov MII / 22-Nov EQUITY_L current-symbol ISIN anchors; reused Part-22–26 MII field and three-snapshot audit. No repeated panel build or prior PASS replay.

## 34 candidate mappings
A 34-row source index is stored in the companion CSV: 16 issuers, 9 Axis ETFs, 9 SBI ETFs.
- Axis set: NSE/CML/74923 (29-Jun-2026; 1040/2026) states all 9 old/new symbols and ISINs.
- SBI set: NSE/CML/77115 (26-Oct-2026; 1927/2026) states all 9 old/new symbols and ISINs.
- Four issuer symbol-change PDFs were directly retrieved from NSE archive: ASHIKA/CML75304, LYPSAGEMS/CML75101, MIRCELECTR/CML74716, SASTASUNDR/CML73885.
- SHUKRAPHAR: NSE-hosted issuer disclosure quotes NSE approval NSE/LIST/418 and ISIN INE551C01044.
- Other issuer mappings have individual NSE circular references and transcribed circular contents indexed, but several original NSE-hosted PDF bytes were not retrieved. NOVARTIND→EVONILE has issuer name-change disclosure and reported NSE circular CML77171, but primary NSE symbol-change circular PDF remains missing. VIRAT current ISIN anchor is blank. Thus strict direct-primary-source capture for all 34 is NOT PASS.
- The 3 previously unresolved SBI ETF successor identities are resolved at circular level: SETFGOLD→SBIGOLD (INF200KA16D8), SETFNIF50→SBINIFTY50 (INF200KA1FS1), SETFNIFBK→SBIBANKNIF (INF200KA1580), all from CML77115 effective 30-Oct-2026. This is not proof of historic per-session MII continuity or dated membership.

## Historical ISIN / PIT gates
Part-35 current-symbol anchors on 20-Nov MII and 22-Nov EQUITY_L are not historical continuity evidence. ETF circular ISINs are strong instrument identity evidence, not proof that each old-symbol session carried the same ISIN. Previously supplied MII snapshots are 08-Nov (two variants) and 09-Nov plus 20-Nov PIT anchor; no date-aligned daily MII sequence covers all rename boundaries and each old-symbol session. Accepted old/new historical continuity rows remain 0.
MII identity key remains TckrSymb + SctySrs + ISIN. PrtdToTrad, market-specific status, market-specific eligibility and DelFlg are distinct. DelFlg semantics remain UNKNOWN; legacy security.txt flags are not transferable. No date-specific Active/Eligible PIT rows accepted.

## G0 / backtest
G0 permission: BLOCKED_NOT_ESTABLISHED; no independent G0 approval artifact found. NSE All Reports and NSE/MSD/60315 establish public daily dissemination and file naming, but current page retrieval does not provide an unambiguous direct download URL for both same-basename MII categories. No URL guessed, no download attempted.
Rolling Backtest BLOCKED / NOT_RUN. H+1/H+3/H+5 and 2–20% capture NOT_VALIDATED.

## Next
Capture original NSE-hosted circular PDFs for all mirrored references, especially primary CML77171. Establish unambiguous daily MII row selection and capture raw files/receipts/hashes for each session. Validate per-session ISIN and MII status/eligibility. Obtain G0 approval artifact. Only then consider a backtest.

₹0. No synthetic data, guessed mapping, forward-fill, fabricated timestamps, endpoint probe, permission bypass, NSE contact, workflow dispatch, backtest, merge or production changes. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E and GCR unchanged. UNKNOWN is not PASS.
