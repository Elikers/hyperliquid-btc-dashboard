# December 6, 2026 — Capture #332, Actions inventory and daily paper audit #25

Audit cutoff: 22:10 Manila (14:10 UTC). Repository: [Elikers/hyperliquid-btc-dashboard](https://github.com/Elikers/hyperliquid-btc-dashboard).

## Main and workflow provenance

Current main at audit start: `7d871ea571c33d1d1efdd2a8e5708c7d908c3a57`. The main commit is a documentation-only descendant of the source SHA used by capture #332. Current-main research-safety CI [#47655044322](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47655044322) passed. Exact-current-SHA event=schedule lookup returned no runs; the latest scheduled capture was on its parent source SHA `3841ed13853a239d6528bef475c807aca31387f9`.

All 10 pages of the requested Actions endpoint were fetched and deduplicated: 972 unique runs; 385 schedule, 287 push, 298 pull_request, 2 workflow_dispatch. Fifteen failures: 8 push, 7 pull_request, zero schedule. Successful main/schedule counts: 326 capture workflows and 15 daily paper audits. The Nov 21 run [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke with two observed bars only, not a scheduled audit. First genuine scheduled capture: [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838).

## Capture #332

[Run #47654885690](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47654885690), run number 332, event=schedule, branch main, successful, created 2026-12-06 13:25:21Z. All 16 steps passed.

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 15989937607 | 154,000 | `5bae5d45568a785dbfbb0be1ae09fd85a5938c214ac68701efba2259e93455c6` |
| Classic evidence | 15989564124 | 923 | `654d500d1ca6bc5285c6706afd061c83872ae9514e0077620a6a43e5b40ab94b` |
| Historical-only | 15989314930 | 4,854 | `0d87ad9c31f865dcb74aef1e47dfcdca00791cea96a42ec84ae817bfd009bb81` |
| Liquidity Lab | 15989299855 | 726 | `68cba713c364e0126c2525e0a9a0fbd659c47c3fd249bf4f38a8d4029bc88a58` |

All four archives were downloaded. ZIP CRC, JSON parsing and SHA-256 against GitHub artifact metadata passed. Raw bars 15m/30m/1h: 2,600/1,300/650, all ordered, unique, consecutive and OHLCV-valid. Cross-timeframe reconstruction from 15m yielded 1,299 complete 30m and 649 complete 1h groups, zero mismatches and one unmatched boundary per larger timeframe. Forward and Lab embedded record hashes recomputed exactly. Historical archive is explicitly marked historical-only.

Classic Macro-Off: 15m bull/bear 7/0; 30m 6/0; 1h 6/0. ADR14 3,940.0714 USDC; utilization 111.5716%. All three frames blocked by WEEKEND, ADR_EXHAUSTED and NO_NEW_EMA_CROSS; no crossover, candidate or risk ladder. Macro-On eight-factor remains separately labeled and unverified; BTC-only Lab remains experimental.

## Cadence

326 successful scheduled captures yield 325 intervals: min 38.05m, median 59.22m, P90 103.83m, P95 129.05m, max 164.67m. All 325 exceed 15m; 151 exceed 60m. Latest #331→#332 gap 69m31s. Run-creation intervals are not exact missed-cron counts. Configured cron remains best-effort and does not meet 15-minute collection.

## Daily paper audit #25

[Run #47585731885](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47585731885), genuine main/schedule/success. Artifact ID 15959838887, 2,959 bytes, freshly downloaded; ZIP CRC and JSON parsing passed; SHA-256 `b06d423f37c12f078789c9f16f8f3225581263388901c51c49289fad3e17dfe5` matched metadata.

Read records 25; duplicates 2. Ledger unique bars 25/25/23; ledger missing bars 67/21/1; candidates/open/closed/resolved/awaiting-entry all zero; trades empty. Separate 24h coverage expected/observed/missing: 96/25/71 (15m), 48/25/23 (30m), 24/22/2 (1h); internal gaps 67/21/0. Hourly ledger gap count 1 covers all 23 ledger bars, including one outside the coverage window; coverage's internal-gap count 0 is restricted to 22 in-window observations and its two missing boundary bars. Keep these scopes separate.

Fee hypothesis 7 bps one-way per side, not measured. Causal first later observed open entry, pre-observation bars excluded, uninterrupted bars for resolution, stop-first same-bar, adverse gap stop and TP1-to-breakeven. Daily audit's 24h schedule sample: 25 successful, 0 failed, 0 incomplete out of 192 configured opportunities; observed ratio 13.02%, maximum run gap 91.57m. Exact missed slots unverified; push/manual excluded. Original source, profitability, Discord and automatic trading flags false.

Daily #26 is due 23:28 Manila (15:28 UTC); not yet run at cutoff.

## Source review and safety

Reviewed Classic Macro-Off/decision/factor/ADR/ATR/parity modules, forward ledger, artifact collector, tests and capture/daily workflows. Original settings remain EMA9/21, 5/7 of seven factors, ADR14, ATR14×1.5, 1R/2R/3R. Pine parity remains unverified for VWAP/session/ADR anchoring, higher-timeframe RSI merge, DMI/ADX initialization, ATR warmup and authenticated contiguous reference bars. No deterministic code/test defect found. No production source or settings changed.

No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claims.
