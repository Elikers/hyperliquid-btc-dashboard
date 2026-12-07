# December 8, 2026 — 01:40 Manila capture #359 audit



# December 8, 2026 — 01:40 Manila scheduled audit refresh

Main at audit: `d432f9dbaab1804ad3024bf43d8c4c411c95ec98`. Audit cutoff 2026-12-08 01:40:43 Manila (2026-12-07 17:40:43 UTC). All four required documents were read first; `DECISIONS.md` remains unchanged.

## Actions inventory and capture cadence

Fetched all 10 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub total_count **1,053**; 1,000 unique returned runs inspected, 53 outside this window. Events: **416 schedule, 329 pull_request, 255 push**. Outcomes: **989 success, 11 failure**; failures are non-scheduled (**7 pull_request, 4 push**), with no scheduled failure in the returned window.

There are **353 successful main/event=schedule** `Capture BTC research candles` runs in the returned window, from first genuine scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) through #359. Across 352 intervals: minimum **38.05m**, median **59.22m**, P90 **100.32m**, P95 **125.72m**, maximum **164.67m**; **352/352** exceed 15 minutes and **165** exceed 60 minutes. Latest capture #359 [47879890807](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47879890807) was created 2026-12-07 17:31:57 UTC / December 8 01:31:57 Manila, on main SHA above, event=schedule, conclusion=success. At cutoff it was 8m46s old. The 15-minute target remains unmet despite no scheduled failures.

The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke with only two observations, not scheduled evidence. Push and pull_request runs are excluded from capture counts.

## Capture #359 actual artifact integrity

Downloaded all four actual ZIP archives, tested CRC, parsed JSON and compared computed SHA-256 with GitHub artifact metadata; all passed:

- Raw candles artifact **16086403422**, **154,212 B**, SHA-256 `0dde8ff7381f3a69807fef70c0a0b6d64819fd64594ce570ab11463ad3cee0f4`.
- Historical-only artifact **16086028090**, **4,857 B**, SHA-256 `7b11d13f1c9e951bfce2263d6c3af3db406b412d6df06f9a026548f9bbaeae73`.
- Liquidity Lab artifact **16087895069**, **724 B**, SHA-256 `bdda75eabd82a1638e80178356ed77b7b771ec2bb3999640014e8e44110a9be0`.
- Classic paper evidence artifact **16087780303**, **913 B**, SHA-256 `e6333d311e90ea497b091b885b240eafc859f6a97f353c7b16a464b22f5868fa`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**; zero duplicate timestamps, out-of-order timestamps, interval gaps or invalid OHLCV. Cross-timeframe reconstruction: **1,300** complete 30m groups, **649** complete 1h groups, one partial 1h boundary, zero mismatches. Historical-only data remains excluded from prospective observations.

Classic Macro-Off #359: 15m bull/bear **2/4**, 30m **1/4**, 1h **4/2**; no new EMA9/21 crossover on any timeframe, so no hypothetical Classic direction or risk ladder. ADR14 **4,046.428571 USDC**, utilization **70.6796%**. The #358 15m LONG was a prior single-capture hypothetical event; #359 is not a new crossover and does not create a trade outcome. Macro-On remains separately blocked by unverified NQ1! input; BTC-only Lab remains experimental and separate. Original Viprasol Pine parity remains false.

## Scheduled daily paper audit

The returned 1,000-run window contains **16** completed main/event=schedule daily audits (#7–#26); all successful. Latest is daily #26 [47720147425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47720147425). Daily #27 is not yet due at cutoff; configured cron is 23:28 UTC / 07:28 Manila.

Downloaded the actual `btc-paper-audit-47720147425` archive (artifact **16017022981**, **2,977 B**); CRC passed, JSON parsed, computed SHA-256 `18d371c631b3cbcdd7f9fa902444c59a049913e1d00b806c87ee1a222fb0a6dc` matched GitHub metadata. JSON: **26 read records**, **2 duplicate observations**. 24h unique coverage: 15m **26/96** (70 missing), 30m **25/48** (23 missing), 1h **23/24** (1 missing); ledger-specific missing bars **67/21/0**. Hypothetical candidates/open/closed/resolved **0/0/0/0**. Fee hypothesis **7 bps one-way per side**, illustrative only. All timeframes have `performanceSufficient=false`; originalViprasolVerified, profitableStrategyVerified, Discord and automaticTrading remain false. Zero trades and incomplete coverage are not profitability evidence.

## Source and safety

Inspected main capture workflow and `research/classic_macro_off.py`, plus the #359 generated evidence. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC and is not a reliable 15-minute collector. Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. No deterministic production source/test failure was established; no source, cron, Pages, strategy settings, permissions or secrets changed. No paid feeds, live Discord alerts, wallet orders or automatic trading.
