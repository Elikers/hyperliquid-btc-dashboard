# December 10, 2026 — 19:59 Manila autonomous audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Cutoff: 2026-12-10 19:59:51 Manila (11:59:51 UTC). This is a documentation-only checkpoint on existing PR #204. Main, Pages, production workflows and strategy settings remain unchanged.

## Current-main Actions evidence and scope limitation

Connected GitHub fetch confirms current main SHA above and returns the schedule-triggered workflow runs attached to that exact head. The returned schedule list includes capture #361–#410, daily audits #27–#29, and separate historical/Lab workflows. It contains no capture #411 and no daily #30. The GitHub connector exposes commit-filtered workflow-run lookup, artifact and job endpoints, but not the requested repository-wide paginated `GET /actions/runs?per_page=100&page=N` endpoint. Therefore the previous PR #204 full inventory of 1,239 runs at 18:59 remains the last full-repository count; this 19:59 pass does not claim a newly fetched 1,239-run inventory or fresh failure totals. The first genuine scheduled capture remains [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push smoke and is excluded from scheduled evidence.

## Capture #410 and collection gap

[Capture #410 / 48526245745](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48526245745) is a successful main/event=schedule run on the production SHA. Its artifact metadata timestamps are 2026-12-10 10:33:50–10:33:52 UTC (18:33:50–18:33:52 Manila). Capture #409 artifacts were created 08:49:10–08:49:12 UTC; the observed #409→#410 interval is about **104m40s**. At the 19:59:51 Manila cutoff, #410 was about **86m20s old** and #411 was absent from the current-main schedule run list. This is a material collection gap, not a recorded failed workflow or proof of exact missed cron deliveries.

Downloaded all four actual #410 ZIPs. Each passed ZIP CRC and JSON parsing; computed archive SHA-256 matched GitHub artifact metadata:
- Raw candles artifact **16393599782**, **154,147 B**, SHA-256 `344618e3dfeecaaf15507922096317832ad88b5fde3d9ee55dec058bebdbc0a9`.
- Historical-only artifact **16395630061**, **4,821 B**, SHA-256 `fbc7111d671348fb383b8323cc498ac17b136c5671640c2015eb996987557409`.
- Liquidity Lab artifact **16393979550**, **719 B**, SHA-256 `0172632c70d83bdb2eb0aa45fc38f1c011994425476f266e6ef2a056ba39609d`.
- Classic evidence artifact **16393489864**, **891 B**, SHA-256 `a1f982712ab27d32f75c0d375e2928da0dad00a07d72f2c37ac7b16fafe775e3`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**. Independent checks found zero duplicate timestamps, out-of-order timestamps, interval gaps, invalid OHLCV values or negative volume. Cross-timeframe reconstruction found 1,300 complete 30m groups and 649 complete plus one partial 1h group, with zero OHLC reconstruction mismatches. Historical-only recovered candles remain excluded from prospective evidence. Capture job compile/test, collection, evaluation and upload steps all succeeded.

Classic Macro-Off #410: bull/bear scores 15m **0/6**, 30m **0/6**, 1h **1/6**; no EMA9/21 crossover and no hypothetical direction/risk ladder. ADR14 **3,982.50 USDC**, utilization **73.6723%**. The 6-factor observed score reflects seven-factor denominator with macro disabled and factor status; no score alone creates a candidate.

## Recent genuine scheduled daily-audit JSON artifacts

Independently downloaded and parsed the actual daily JSON archives for scheduled main runs #27, #28 and #29. All three ZIP CRC checks passed, JSON parsed, and computed archive SHA-256 matched artifact metadata.

- Daily #27 [run 47951893541](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47951893541), artifact **16119761513**, **3,237 B**, SHA-256 `3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0`: **20 read records**, **1 duplicate observation**. Ledger unique/missing: 15m 20/71, 30m 20/26, 1h 19/5. 24h coverage: 20/96 (20.83%), 20/48 (41.67%), 19/24 (79.17%). Two hypothetical candidates, both unresolved **DATA_GAP** (15m and 30m); no resolved trade.
- Daily #28 [run 48195253198](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48195253198), artifact **16232692305**, **3,350 B**, SHA-256 `c1480afa51f6f5b5c7180dce6a3f96ba6c8f0b2895ae644290cb0789236cc59f`: **22 read records**, **0 duplicate observations**. Ledger unique/missing: 15m 22/69, 30m 22/24, 1h 22/1. 24h coverage: 22/96 (22.92%), 22/48 (45.83%), 22/24 (91.67%). Two candidates: one unresolved 15m **DATA_GAP**, one resolved 1h **SL** at the stop; gross **-1.0R**, illustrative net **-1.0732R**.
- Daily #29 [run 48440157938](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48440157938), artifact **16351732326**, **2,801 B**, SHA-256 `29f860b73dc98a538117e16b64ed441d647f9727ceb2ab1d4925df4a581b0924`: **17 read records**, **0 duplicate observations**. Ledger unique/missing: 15m 17/77, 30m 17/30, 1h 17/7. 24h coverage: 17/96 (17.71%), 17/48 (35.42%), 16/24 (66.67%). No candidates, open or closed trades.

All three reports use **7 bps one-way per side** as an illustrative cost assumption, not measured execution. The #27/#28 DATA_GAPs are unresolved rather than wins/losses; #28 has one stop-loss resolution. All performance-sufficiency, original Viprasol verification, Discord, automatic-trading and profitability authorization flags remain false. The #29 zero-trade result is not evidence of profitability. Coverage remains discontinuous.

## Source, parity and safeguards

Re-read main capture and daily-audit workflow definitions plus `research/classic_macro_off.py` and `research/classic_decision.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC (best-effort); daily audit cron remains `28 23 * * *` UTC. Preserve independent Classic Macro-Off: EMA9/21 crossover, 7 factors with 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor/NQ1! provenance gate and experimental BTC Lab remain separate. Original Pine parity is still unverified, including VWAP/session/day boundaries, lower-timeframe security merge, DMI/ADX initialization and ATR warmup. No deterministic production source/test failure was established; no source, cron, Pages, settings, permissions or secrets changed. No paid feeds, live Discord alerts, wallet orders or automatic trading.

## PR/CI status

PR #204 remains open and unmerged. Its current head `6ecbd557d9910320929585ebcfd257e6223c55a0` has exact-head research-safety CI [#48531071347](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48531071347) completed successfully. This new documentation checkpoint will require its own CI run; do not treat the previous pass as validation of the new commit.
