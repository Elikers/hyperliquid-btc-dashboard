# December 8, 2026 — 00:41 Manila audit



# December 8, 2026 — 00:41 Manila scheduled audit refresh

Main at audit: `d432f9dbaab1804ad3024bf43d8c4c411c95ec98`. Fresh audit cutoff 2026-12-08 00:41:47 Manila (2026-12-07 16:41:47 UTC). All four required durable documents were read before inspection; `DECISIONS.md` remains unchanged.

## Actions inventory and capture cadence

Fetched all 10 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub total_count **1,051**; first 1,000 unique runs inspected, 51 outside window. Event counts: **415 schedule, 328 pull_request, 257 push**. Outcomes: **989 success, 11 failure**; all 11 failures are non-scheduled (**7 pull_request, 4 push**), with no scheduled failure in the returned window.

There are **352 successful main/event=schedule** `Capture BTC research candles` runs, from first genuine scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) through #358. Across 351 intervals: minimum **38.05m**, median **59.22m**, P90 **101.58m**, P95 **128.32m**, maximum **164.67m**; **351/351** exceed 15 minutes and **164** exceed 60 minutes. Latest #357→#358 gap **71.43m**. Capture #358 was created 2026-12-07 16:29:15 UTC / 2026-12-08 00:29:15 Manila; at cutoff it was **12m32s** old. The best-effort cron is not a reliable 15-minute collector.

The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push-triggered smoke with only two observations, not scheduled evidence. Push/pull_request runs are excluded from scheduled counts.

## Capture #358 actual artifact verification

[Run #358 / 47867037998](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47867037998) completed successfully on main SHA above, event=schedule. All 16 capture job steps succeeded, including code/test gate, collection, evaluation, forward evidence and uploads.

Downloaded all four actual ZIP archives; ZIP CRC passed, JSON parsed, and computed SHA-256 matched GitHub artifact metadata:

- Raw candles, artifact **16078974400**, **154,540 B**, SHA-256 `9a51362ddf34908395111a2b36bfcd35c144e574bcdbb40c05a212c708d4e029`.
- Historical-only, artifact **16082105048**, **4,853 B**, SHA-256 `36c47f2c8f3257ac76fcea530f026b3635c22933e28c579a2d75e0310469c1f0`.
- Liquidity Lab, artifact **16081440952**, **727 B**, SHA-256 `5fe63750e6095ebff39559b781072c76547e54d5c6a89f0a86302d673a35c023`.
- Compact paper evidence, artifact **16080551984**, **1,066 B**, SHA-256 `24c1909b9ac4f038444063e95fba940b2673fe565261fbc5b5c1f2c4ccd4438b`.

Raw closed bars 15m/30m/1h **2,600/1,300/650**, unique and ordered, zero interval gaps and zero invalid OHLCV/negative volume. Cross-timeframe reconstruction: 1,299 complete 30m groups and 649 complete 1h groups, one partial boundary each, zero mismatches. Historical archive remains explicitly historical-only and not forward evidence.

## New Classic Macro-Off event (hypothetical only)

Capture #358 differs from #357: 15m now has a raw EMA9/21 **LONG crossover**, Classic Macro-Off bull score **6/7**, bear **0/7**, threshold **5/7**, ADR14 **4,046.428571 USDC**, utilization **70.6796%**. The research-only hypothetical ladder uses entry **47,809**, ATR14×1.5 risk distance **663.1423**, stop **47,145.8577**, and targets **48,472.1423 / 49,135.2846 / 49,798.4269** (1R/2R/3R). This is not an execution or profitability claim. 30m and 1h have no new crossover. The separate BTC-only Lab also reports a LONG, but remains a distinct experimental model. Original Viprasol Pine parity remains false; VWAP/session anchoring, HTF RSI merge, DMI/ADX, ATR warmup and source-export comparison remain outstanding. Macro-On eight-factor remains separate and unchanged.

## Daily paper audit

The returned 1,000-run window contains **16** completed main/event=schedule daily-audit runs, #11–#26; all 16 succeeded. Latest is [daily #26](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47720147425). Daily #27 has not run at cutoff; configured cron is 23:28 UTC / 07:28 Manila on Dec 8.

Downloaded actual `btc-paper-audit-47720147425` archive, artifact **16017022981**, **2,977 B**; CRC passed, JSON parsed, SHA-256 `18d371c631b3cbcdd7f9fa902444c59a049913e1d00b806c87ee1a222fb0a6dc` matched metadata. JSON reports **26 read records**, **2 duplicate observations**; 24h observed unique bars **26/96 (15m), 25/48 (30m), 23/24 (1h)**; missing **70/23/1**; ledger-specific missing **67/21/0**. Hypothetical candidates/open/closed/resolved **0/0/0/0**. Fee hypothesis **7 bps one-way per side**, illustrative only. `performanceSufficient=false` all frames; originalViprasolVerified, Discord, automatic trading and profitability flags false. No inference of profitability from zero trades or incomplete observations.

## Source/safety

Re-read current capture workflow and Classic Macro-Off/decision/parity modules. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; its actual run intervals show poor delivery despite zero scheduled failures in the returned API window. No deterministic production code/test defect established; no source, cron, Pages, strategy settings or permissions changed. Classic remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.
