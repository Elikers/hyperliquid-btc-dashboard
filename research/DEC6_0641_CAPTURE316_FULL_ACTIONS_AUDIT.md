# Capture #316 full Actions audit — 2026-12-06 06:41 Manila

## Scope and provenance

Audited the full 10-page Actions run inventory (918 unique runs), main source/workflows and four required project documents. Main SHA: `6f19514d2a48b9af48dbc15ea9a8e9e98af3bf91`.

- Event counts: 365 schedule, 276 pull_request, 275 push, 2 workflow_dispatch.
- 15 failed runs: 8 push and 7 pull_request; zero scheduled failures in the inventory.
- Successful main/event=schedule captures: 310. Successful main/event=schedule daily paper audits: 14.
- [Nov 21 #44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke with two observations, not scheduled. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture. [#44897739711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897739711) is a failed push.

## Capture #316

[Run #47574966652](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47574966652) is main/event=schedule/success, created 2026-12-05 22:06:28Z. All 16 capture steps passed, including compile/test gate and all uploads.

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 15955657864 | 153,861 | `16c19605d0cb4420725f86e5a7bf5ed230e2069f1af35ddc2ed40a2b0983f80b` |
| Historical-only | 15956156409 | 4,908 | `75605a142ad0901ac6ae863f95f8245f01cbabbf9b1437033644d637b095b8ad` |
| Classic evidence | 15956400250 | 903 | `3b6050f061f9fef0be6fd4a4ffe2849646de3fed1dc66b95bedd80ba979ddc53` |
| Liquidity Lab | 15956185981 | 715 | `e6341304a02e310a7856fdb6febff229c62f6efa597a79f4bb30e3c655f0e3bb` |

All four ZIPs passed CRC validation; all JSON members parsed; hashes match the GitHub artifact registry. Raw closed candles: 2,600/1,300/650 for 15m/30m/1h, zero duplicate timestamps, internal gaps or invalid OHLCV. The workflow cross-timeframe audit passed.

## Cadence

Across 309 intervals: min 38.867m, median 59.667m, P90 104.017m, P95 129.050m, max 164.667m. All 309 exceeded 15m; 147 exceeded 60m. Latest #315→#316: 52.467m. These are run-creation gaps, not exact missed cron-slot counts. Cron remains best-effort at `7,12,22,27,37,42,52,57 * * * *` UTC; 15-minute collection remains unmet.

## Daily paper audit

Latest genuine scheduled daily is #24 [run #47453259950](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47453259950). Its artifact ID 15903032136 (2,866 B) was downloaded; ZIP CRC and JSON passed; SHA-256 `74c7d26c94b241be84ada6b839e63c4ea2f51ee31be6011d57ae6b62fe14d7b6` matches GitHub. Daily #25 is scheduled 2026-12-05 23:28Z / Dec 6 07:28 Manila and was not yet due at audit time.

- Read records 21; duplicate observations 0.
- Expected/observed bars: 96/48/24 expected; 21/21/20 observed.
- Full-window missing: 75/27/4; internal missing: 72/26/2 (15m/30m/1h).
- Candidates 0; open 0; closed 0; resolved 0.
- Illustrative cost: 7 bps one-way per side; not measured execution cost.
- Performance sufficiency, source verification, profitability, Discord eligibility, automatic trading and profitability authorization all false.

Prior 14-report review documented six DATA_GAP records, one OPEN after only two forward bars, and one legacy SL without verified causal entry/fill metadata. No verified causal closed outcome. Reports are overlapping rolling windows, not independent samples. Sparse/zero trades and the two-bar Nov 21 push smoke do not establish profitability or its absence.

## Classic Macro-Off

Capture #316 bull/bear: 15m 4/1, 30m 4/2, 1h 4/2; threshold 5/7. No EMA9/21 crossover. ADR14 3,988 USDC; UTC-day ADR utilization 128.8616%. All frames blocked by WEEKEND, ADR_EXHAUSTED and NO_NEW_EMA_CROSS; no hypothetical risk ladder. Preserve EMA9/21, seven factors at 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and BTC-only Lab remain separate.

Source review confirms Classic Macro-Off selects `macroFactorOnInput=false`. UTC-day VWAP is an explicit approximation. Pine VWAP/session anchoring, confirmation RSI security merge, DMI/ADX and ATR initialization, and ADR session boundaries remain unverified. No source edit was justified.

## Safety

No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading, Pages/source-setting changes or profitability claims. Research only.
