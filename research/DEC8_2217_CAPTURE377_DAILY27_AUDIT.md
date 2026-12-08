# December 8, 2026 — 22:17 Manila autonomous audit

Main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Audit cutoff: 2026-12-08 22:17 Manila (14:17 UTC). This refresh is documentation-only on the existing open PR #203 branch; main, production source, cron, Pages and strategy settings remain unchanged.

## Actions API inventory

Fetched all 10 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reports **1,113 total**; **1,000 unique** runs inspected and **113** are outside the returned window. Events: **424 schedule / 354 pull_request / 222 push**. Outcomes: **994 success / 6 failure**. The six failures are **4 pull_request research-safety and 2 push historical-backtest**, with **0 scheduled failures** in the inspected window.

There are **357 successful main/event=schedule** `Capture BTC research candles` runs in the returned window. The first genuine scheduled capture remains [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838); the November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a **push** smoke with only two observations and is excluded from schedule evidence. Across **356** consecutive successful schedule intervals: minimum **38.05m**, median **60.10m**, P90 **101.58m**, P95 **128.32m**, maximum **164.67m**; **356/356 exceed 15m** and **178 exceed 60m**. Latest #376→#377 interval is **76m45s**. Capture #377 was created **21:55:21 Manila**; at cutoff it was **22m18s old**. The 15-minute goal remains unmet; GitHub cron is best-effort.

## Capture #377 actual artifact verification

[Run #377 / 48075433492](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48075433492) completed on **main**, **event=schedule**, SHA `759bf4d563b9e8b079cff65b416ad4d3a75213e1`, at 2026-12-08 13:55:21 UTC / 21:55:21 Manila. All **16/16 job steps** succeeded.

Downloaded all four actual ZIPs, ran ZIP CRC tests, parsed JSON, and independently computed SHA-256; all match GitHub artifact metadata:

- Raw candles `btc-research-candles-48075433492`, artifact **16174306213**, **154,280 B**, SHA-256 `b6a9ce393c4beca8c570d2dbe22d8f04f2a05890909ffe0242468149cf3162e2`.
- Historical-only `btc-historical-candles-48075433492`, artifact **16172963583**, **4,785 B**, SHA-256 `3463d719cab061ea72934a92ee3f0c3ee05d97a01133ad56a7123884b5454e70`.
- Liquidity Lab `btc-liquidity-forward-48075433492`, artifact **16173188440**, **733 B**, SHA-256 `0b5da1e3edba579abb79be61562504947f31f350d4af2d01346ca0bc5c9ebe62`.
- Compact paper evidence `btc-paper-evidence-48075433492`, artifact **16172539154**, **920 B**, SHA-256 `b7a311a8fe4d8c827f0cae4764d13dabd4cd32c6a05bbef2c9800f15ad16394b`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**. Each timeframe has unique ordered timestamps, zero interval gaps and zero invalid OHLCV/negative volume. Cross-timeframe reconstruction found **1,299 complete 30m groups + 1 partial boundary**, **649 complete 1h groups + 1 partial boundary**, and zero OHLCV mismatches. Historical-only archive remains excluded from prospective evidence.

Classic Macro-Off #377: 15m bull/bear **5/1**, 30m **2/3**, 1h **4/1**; all frames report `NO_NEW_EMA_CROSS`, so no hypothetical direction or risk ladder. ADR14 **3,948.2857 USDC**, utilization **41.0051%**. Original Pine parity remains unverified.

## Latest scheduled daily paper audit #27 — actual JSON

[Run #27 / 47951893541](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47951893541) is a genuine main/event=schedule success. Downloaded actual `btc-paper-audit-47951893541` archive, **3,237 B**, artifact **16119761513**. ZIP CRC and JSON parsing passed; computed ZIP SHA-256 `3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0` matches GitHub metadata.

JSON: **20 read records**, **1 duplicate observation**. 24h unique observed bars 15m/30m/1h **20/96, 20/48, 19/24**; missing **76/28/5**, coverage **20.83% / 41.67% / 79.17%**. Ledger-specific missing counts **71/26/5**. Two hypothetical LONG candidates remain open/unresolved, both `DATA_GAP`: 15m has **1** forward bar, 30m has **2**; 1h has no candidate. **0 closed/resolved trades**, no exit price and no realized R. Illustrative cost is **7 bps one-way per side**, not measured execution. All `performanceSufficient`, original Viprasol, Discord, automatic trading and profitability flags remain false.

The run's embedded 24h schedule audit records **20 successful scheduled runs / 192 configured cron opportunities (10.42%)**, with a largest observed run-creation gap of **105.63m**. This ratio uses the current cron across the whole measurement window, is not an exact missed-slot count, and is not itself candle coverage. The 17 scheduled daily audits #11–#27 are all successful; push/manual runs are excluded. Daily #28 has not yet occurred at this cutoff.

## Source, parity and safeguards

Re-read main `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, `research/classic_macro_off.py` and `research/classic_decision.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit remains `28 23 * * *` UTC. No deterministic production source/test failure was established, so no production code change was justified.

Classic Macro-Off remains EMA9/21 crossover, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor remains separately gated on NQ1! provenance; BTC-only Lab remains experimental. Remaining Pine parity work: VWAP/session boundaries, HTF RSI/security merge, DMI/ADX initialization, ATR warmup and exact risk-ladder parity. The public Pages chart and settings were not changed.

PR #203 remains open, unmerged, and its current head `93f43f87779f41f02ef36ecd7a5a450ad5a2d0ff` has successful exact-head research-safety CI [#48066906023](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48066906023). This is PR CI, not a scheduled capture. The new documentation commit will require its own CI result.

No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability is not established.
