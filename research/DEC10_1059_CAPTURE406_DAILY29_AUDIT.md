# December 10, 2026 — 10:59 Manila audit refresh

Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Fresh Actions inventory retrieved all 13 pages: **1,223/1,223** runs (474 schedule, 440 pull_request, 307 push, 2 workflow_dispatch); **1,208 success, 15 failure**. Failures: 7 pull_request and 8 push; **zero scheduled failures** in the returned inventory. The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke and excluded; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

## Capture #406 — actual archive verification

[Run #406 / 48460376484](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48460376484) is completed success, `event=schedule`, branch main, production SHA, created **2026-12-10 10:55:34 Manila**. All 16 capture job steps passed, including compile/test gate, candle collection, Classic evaluation and uploads. Downloaded all four actual ZIPs; each passed ZIP CRC and JSON parsing, exact byte-size and SHA-256 matched the GitHub artifact metadata:

- Raw candles artifact **16361611165**, **154,294 B**, SHA-256 `4214303656200f2b9da8fac4fe26b46fde2a599b45abf61d3a6ab54e2d9d4bee`.
- Historical-only artifact **16361431662**, **4,815 B**, SHA-256 `daa37487911a49886fd338d9c7492b1cb70d4091f39b66e362cca1eb7a5d9104`.
- Classic evidence artifact **16361036511**, **930 B**, SHA-256 `9e0cb43debddb2fdd69f2ceddae85d7e17f626d84585125e7ce57fbfe378fb82`.
- Liquidity Lab artifact **16360991621**, **734 B**, SHA-256 `02035a0d0e8e499570119778a352454e207b4f9d4fdc06f49a8e31e0d76d04d6`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**; each timeframe is timestamp-ordered with zero duplicates, interval gaps or invalid OHLCV. Historical recovery explicitly remains `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`; it is not prospective evidence.

## Capture cadence

There are **400** successful main/event=schedule captures (#2–#406), from first scheduled #44897289838. Across 399 consecutive intervals: minimum **38.05m**, median **59.92m**, P90 **102.20m**, P95 **125.72m**, maximum **164.67m**; **399/399** exceed 15 minutes and **199** exceed 60 minutes. Latest #405→#406 interval is **113m22s**. This is a material collection gap despite no recorded scheduled workflow failures. The GitHub cron remains best-effort and is not a 15-minute collector.

## Scheduled daily audit #29 — actual JSON verified

[Daily #29 / 48440157938](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48440157938) is completed success, `event=schedule`, main and production SHA, created **2026-12-10 08:29:19 Manila**. Downloaded actual `btc-paper-audit-48440157938` artifact **16351732326**, **2,801 B**; ZIP CRC and JSON parsing passed; SHA-256 `29f860b73dc98a538117e16b64ed441d647f9727ceb2ab1d4925df4a581b0924` exactly matches GitHub metadata.

JSON: **17 read records**, **0 duplicate observations**. Ledger missing bars 15m/30m/1h **77/30/7**. 24h coverage unique observations **17/96, 17/48, 16/24** (17.71%, 35.42%, 66.67%); unobserved **79/31/8**. All three windows report non-continuous coverage. Hypothetical candidates/open/closed/resolved **0/0/0/0**, trades array empty, `performanceSufficient=false` for every timeframe. Illustrative fee hypothesis **7 bps one-way per side**, not measured execution. Assumptions include first capture per closed bar, deduplication, causal later-candle-open entry, stop-first same-bar resolution, adverse stop-gap pricing, TP1-to-breakeven on later bars, and DATA_GAP blocking. Daily report's 24h schedule audit records 17 scheduled capture runs, 17 successes, zero failures, largest run-creation gap **127.12m**; 192 cron opportunities are a rough configured count, not exact verified missed slots. Zero trades and low coverage are not profitability evidence.

## Independent Classic Macro-Off observation

Capture #406 Classic Macro-Off: 15m **0 bull / 6 bear**, 30m **0/6**, 1h **1/5**; no new EMA9/21 crossover. ADR14 **3,982.50 USDC**, utilization **42.3101%**. All three timeframes blocked by `OUTSIDE_EU_US_SESSION` and `NO_NEW_EMA_CROSS`; no hypothetical direction or risk ladder. Baseline remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. Original Pine parity remains unverified, including VWAP/session anchoring, HTF RSI merge, DMI/ADX initialization and ATR warmup. All profitability, original-source verification, Discord and automatic-trading flags remain false.

## Source and safety

Inspected main capture and daily-audit workflow definitions and Classic Macro-Off, decision, ADR14 and risk-ladder modules. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron remains `28 23 * * *` UTC. No deterministic production source/test defect established; no production source, cron, Pages, strategy settings, secrets, alerts, wallet orders or permissions changed. No paid feeds or automated trading. Full audit cutoff **2026-12-10 10:59:51 Manila**.

---

