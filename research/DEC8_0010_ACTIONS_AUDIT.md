# December 8, 2026 — 00:10 Manila audit refresh

Main remains `e4ccfc719f531ab5fe72dcb9f5c11e814efed909`; PR #201's documentation branch contains the prior 23:19 refresh and its exact-head offline CI passed. Fresh audit cutoff: 2026-12-08 00:10:04 Manila (2026-12-07 16:10:04 UTC).

## Fresh Actions inventory

Fetched all 10 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reports `total_count=1,048`; the first 1,000 unique returned runs were inspected, so 48 are outside this window. Events: **414 schedule, 327 pull_request, 259 push**. Outcomes: **989 success, 11 failure**. All 11 failures are non-scheduled: **7 pull_request, 4 push** (one research-safety, one daily-audit, two historical-backtest push failures). No scheduled failure appears in the returned window.

There are **351 successful main/event=schedule** `Capture BTC research candles` runs in the returned window, from first genuine scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) through #357. Across 350 intervals: minimum **38.05m**, median **59.22m**, P90 **101.58m**, P95 **128.32m**, maximum **164.67m**; **350/350** exceed 15 minutes and **163** exceed 60 minutes. Latest intervals: #355→#356 **83m55s**, #356→#357 **67m28s**. Capture #357 was created 2026-12-07 15:17:49 UTC / 23:17:49 Manila; at cutoff it was **52m15s** old and no #358 was present. Best-effort GitHub cron remains far from a 15-minute service.

The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke with only two observations, not scheduled evidence. The first genuine scheduled capture remains [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). Push and pull_request successes are excluded from scheduled capture counts.

## Capture #357 actual artifacts

[Run #357 / 47852303238](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47852303238) is a completed **main/event=schedule** success on main SHA above, created 2026-12-07 15:17:49 UTC. Downloaded all four actual ZIP archives, tested ZIP CRC, parsed JSON, and compared computed SHA-256 with GitHub artifact metadata; all passed:

- Raw candles, artifact ID **16072374875**, **154,138 B**, SHA-256 `d65705c19f8f444f007e2a8aa8d1ed0c8ee0baa48aff503d8c4659eaea48f9d3`.
- Historical-only, ID **16074672233**, **4,827 B**, SHA-256 `76bef1a073aa2fbf4546b9a6e836d233aed7e0187e210884175d3c9152fbde8d`.
- Liquidity Lab, ID **16072729322**, **722 B**, SHA-256 `a058292879e065f47482f56685fe831654fb29f00f0a0ffef894c0fcf0c5abf1`.
- Classic evidence, ID **16072679415**, **902 B**, SHA-256 `dce4b38c0fc9405facd5d443900ec9c1ef90a52e0c84fc3c34bb13618b45e8ff`.

Raw closed candle JSON: 15m/30m/1h **2,600/1,300/650**; each timeframe has unique, ordered timestamps, zero interval gaps and zero invalid OHLCV/negative volume after numeric-string parsing. Cross-timeframe reconstruction reports 1,299 complete 30m groups and 649 complete 1h groups, one partial boundary in each, and zero mismatches. Historical archive has 96/48/24 bars and explicitly sets `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`; it is not prospective evidence.

Classic Macro-Off evidence in #357: bull/bear 15m **4/3**, 30m **1/6**, 1h **1/5**; ADR14 **4,046.428571 USDC**, utilization **70.6796%**. All frames report `NO_NEW_EMA_CROSS`; no hypothetical direction or risk ladder. Original-source parity remains false. Macro-On eight-factor and BTC-only experimental Lab remain distinct.

## Scheduled daily paper audit

The 1,000-run window contains **20** main/event=schedule `BTC paper research daily audit` runs (#7–#26); all 20 are successful. Latest is daily #26 [47720147425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47720147425). Daily #27 has not run yet at cutoff; configured cron is 23:28 UTC / 07:28 Manila, December 8. The November 21 push-triggered daily smoke/failure is not counted as a scheduled execution.

Downloaded the actual `btc-paper-audit-47720147425` archive (artifact ID **16017022981**, **2,977 B**). ZIP CRC passed; JSON parsed; computed SHA-256 `18d371c631b3cbcdd7f9fa902444c59a049913e1d00b806c87ee1a222fb0a6dc` matches GitHub metadata.

JSON: **26 read records**, **2 duplicate observations**. Ledger unique bars 15m/30m/1h **26/26/24**, ledger missing **67/21/0**. Separate 24-hour coverage: **26/96**, **25/48**, **23/24** (27.08%, 52.08%, 95.83%), missing **70/23/1**. Hypothetical candidates/open/closed/resolved **0/0/0/0**, trades array empty; `performanceSufficient=false` for all timeframes. Illustrative cost hypothesis **7 bps one-way per side**, not measured execution. Replay assumptions preserve deduplication, causal later-candle-open entry, stop-first same-bar handling, adverse stop-gap pricing, TP1-to-breakeven on later bars and data-gap restrictions. Profitability, original Viprasol verification, Discord and automatic-trading flags remain false. Zero trades and incomplete observations are not profitability evidence.

## Source and safeguards

Re-read current main `.github/workflows/btc-forward-capture.yml` and `research/classic_macro_off.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; it is best-effort. Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. The implementation uses UTC Hyperliquid daily boundaries and explicitly does not certify Pine session parity. Macro-On eight-factor and experimental BTC-only Lab remain separate. No deterministic source/test defect was established, so no production code, cron, Pages, strategy settings, credentials or permissions changed. Original Pine parity and profitability remain unverified. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.

---

