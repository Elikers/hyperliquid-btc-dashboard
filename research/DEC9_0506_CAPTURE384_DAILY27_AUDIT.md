# December 9, 2026 — 05:06 Manila audit: capture #384 and daily #27

## Repository

Current main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Documentation-only updates are proposed on PR #203 branch `docs/dec8-0331-postmerge-audit`; main remains unchanged.

## Capture #384

[GitHub Actions run #48157190649](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48157190649), returned by the connected GitHub query filtered to `event=schedule` for the current main SHA. Artifact metadata confirms main branch and exact head SHA. All capture job steps succeeded.

Four downloaded archives passed ZIP CRC, JSON parsing, and SHA-256 comparison with GitHub artifact metadata:

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 16214030978 | 154250 | `f7162ead40da674853b6b0e77df7ef4619b0c231609225c06d8952390dfa7cb6` |
| Historical-only | 16213032333 | 4767 | `af8af6e92b00b8f0a85bd8a86d2fc94f9439905ac44b735c723ded894d6983f9` |
| Liquidity Lab | 16214830952 | 724 | `8dcba7042e182f7489814436525d6e44eca189893e9e05274309c9c95ef5c90e` |
| Compact evidence | 16213476125 | 910 | `86896aa90889bc77395840ecf67e28dd6ad2fe0d8c11b3c336e32af824ace126` |

Raw closed candles: 15m/30m/1h **2,600/1,300/650**. All timestamps unique and ordered; zero interval gaps, invalid OHLCV or negative volume. Evidence reconstruction: 1,300 complete 30m groups; 649 complete 1h groups plus one partial boundary; zero mismatches.

Classic Macro-Off: no new EMA9/21 crossover. Bull/bear scores: 15m 6/0, 30m 5/0, 1h 3/2. ADR14 3,948.2857 USDC, utilization 49.8951%. No hypothetical entry. Preserve EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. Original Pine parity is unverified.

Recent approximate artifact-created intervals: #381→#382 56m04s; #382→#383 62m19s; #383→#384 49m40s. All exceed 15 minutes. Cron remains best-effort.

## Daily paper audit #27

[Run #47951893541](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47951893541), main/event=schedule, successful. Actual `btc-paper-audit-47951893541` ZIP (artifact 16119761513, 3,237 bytes) passed CRC, JSON parse and SHA-256 comparison: `3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0`.

- 20 read records; 1 duplicate observation.
- Unique bars: 15m 20/96, 30m 20/48, 1h 19/24.
- Missing: 76/28/5; coverage 20.83%/41.67%/79.17%.
- Ledger-specific missing: 71/26/5.
- 2 hypothetical LONG candidates; 2 open/unresolved; 0 closed/resolved.
- Both are `DATA_GAP`: 15m one forward bar, 30m two; no verified exit or realized R.
- Illustrative fees: 7 bps one-way per side; not measured execution.
- All performance-sufficiency and profitability flags false.

Daily #28 is not yet due; cron 23:28 UTC = 07:28 Manila on Dec 9.

## Actions inventory limitation

The connected GitHub tool exposes up to 100 workflow runs per commit/event, not the repository-wide paginated Actions endpoint. Current-main/event=schedule query returned 24 successful captures (#361–#384) and one successful daily audit (#27), with no failures in that set. Push query returned one successful Verify research safety run (#604); PR query for current main SHA was empty. This is not a fresh 10-page inventory. The prior full inventory at 02:36 Manila remains 1,123 total / 1,000 inspected / 996 success / 4 failures (2 PR, 2 push, zero scheduled failures). A new full repository-wide inventory remains unverified.

Provenance: #44898036259 was a push smoke with two observations; #44897289838 was the first genuine scheduled capture.

## Source and safeguards

Inspected both workflows and Classic Macro-Off/decision/parity-gate source. Compile and unit-test gate succeeded in capture #384. No deterministic production defect established; no production code, cron, Pages, settings, secrets, paid feeds, Discord alerts, wallet orders or automatic trading changed. Original Pine parity and profitability remain unverified.
