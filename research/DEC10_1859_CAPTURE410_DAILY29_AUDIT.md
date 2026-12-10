# December 10, 2026 — 18:59 Manila audit report

Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Cutoff: 2026-12-10 18:59:50 Manila (10:59:50 UTC). Documentation-only update on existing PR #204; production main, Pages, workflows and strategy settings are unchanged.

## Fresh Actions inventory and scheduled capture cadence

Fetched all 13 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: GitHub reports and all **1,239/1,239 unique runs** were inspected. Events: **479 schedule, 451 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,224 success, 15 failure**; failures are non-scheduled (11 pull_request, 4 push; 0 schedule). [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a November 21 **push** smoke, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

There are **404 successful main/event=schedule** `Capture BTC research candles` runs, #2–#410. Across 403 intervals: min **38.05m**, median **60.12m**, P90 **103.83m**, P95 **125.72m**, max **164.67m**; **403/403** exceed 15 minutes and **203** exceed 60 minutes. Latest #409→#410 is **104m40s**. At cutoff #410 was 26m19s old and #411 was absent; four configured schedule times had passed since #410. This is observed missing execution cadence, not proof of four failed workflow executions or exact missed cron delivery. The 15-minute objective remains unmet; GitHub schedule is best-effort.

## Capture #410 actual artifact verification

[Run #410 / 48526245745](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48526245745) completed successfully on main, event=schedule, production SHA, at 2026-12-10 10:33:31 UTC / 18:33:31 Manila. All listed job steps, including compileall, unit tests, candle collection, evaluations and uploads, succeeded.

Downloaded all four actual ZIP archives. ZIP CRC passed, JSON parsed, and computed archive SHA-256 matched GitHub artifact metadata:
- Raw `btc-research-candles-48526245745`, artifact **16393599782**, **154,147 B**, SHA-256 `344618e3dfeecaaf15507922096317832ad88b5fde3d9ee55dec058bebdbc0a9`.
- Historical-only `btc-historical-candles-48526245745`, artifact **16395630061**, **4,821 B**, SHA-256 `fbc7111d671348fb383b8323cc498ac17b136c5671640c2015eb996987557409`.
- Liquidity Lab `btc-liquidity-forward-48526245745`, artifact **16393979550**, **719 B**, SHA-256 `0172632c70d83bdb2eb0aa45fc38f1c011994425476f266e6ef2a056ba39609d`.
- Compact paper evidence `btc-paper-evidence-48526245745`, artifact **16393489864**, **891 B**, SHA-256 `a1f982712ab27d32f75c0d375e2928da0dad00a07d72f2c37ac7b16fafe775e3`.

Raw closed candle counts 15m/30m/1h: **2,600/1,300/650**. All three arrays have unique ordered timestamps, zero interval gaps, zero invalid OHLC and zero negative volume. Historical recovery is separately labelled `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`; it is excluded from prospective evidence.

## Classic Macro-Off #410 observation

The compact `VIPRASOL_CLASSIC_MACRO_OFF` evidence reports bull/bear scores: 15m **0/6**, 30m **0/6**, 1h **1/6**; no EMA9/21 crossover on any timeframe, no hypothetical direction and no risk ladder. ADR14 is **3,982.50 USDC**, utilization **73.6723%**. This is a blocked research observation, not a trade or parity-certified signal.

The preserved independent configuration remains EMA9/21 crossover, seven factors with 5/7 minimum, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On's eight-factor/NQ1! provenance gate remains separate; BTC-only Lab remains experimental. Source inspection confirms `classic_macro_off.py` still explicitly marks `originalViprasolVerified=false`, `discordEligible=false`, `automaticTrading=false`. Pine parity remains unverified, especially VWAP/session/day boundaries, lower-timeframe security merge, DMI/ADX initialization and ATR warmup.

## Scheduled daily paper audit #29 — actual JSON

The inventory contains **19 successful main/event=schedule** `BTC paper research daily audit` runs; latest is [#29 / 48440157938](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48440157938). No daily #30 is present yet; its configured schedule is 23:28 UTC (December 10) / 07:28 Manila (December 11).

Downloaded actual `btc-paper-audit-48440157938`, artifact **16351732326**, **2,801 B**. ZIP CRC passed, JSON parsed, SHA-256 `29f860b73dc98a538117e16b64ed441d647f9727ceb2ab1d4925df4a581b0924` matches metadata. JSON reports **17 read records**, **0 duplicate observations**. Ledger unique bars/missing: 15m **17/77**, 30m **17/30**, 1h **17/7**. Separate 24-hour coverage: 15m **17/96 (17.71%)**, 30m **17/48 (35.42%)**, 1h **16/24 (66.67%)**; unobserved **79/31/8**. The 1h ledger and coverage counters differ because their inclusion windows differ; retain both as reported.

Hypothetical candidates/open/closed/resolved: **0/0/0/0**, trades array empty. Illustrative fee hypothesis is **7 bps one-way per side**, not measured execution. All `performanceSufficient`, profitability, Discord and automatic-trading flags are false. The daily report records 17 successful scheduled captures and zero failures in its sample, but explicitly says exact missed cron slots are not verified and current cron is applied approximately across the window. Sparse coverage and zero trades are not profitability evidence.

## Failures, source and safeguards

Across the complete Actions inventory, **15 failures** are all non-scheduled (11 pull_request, 4 push); no scheduled failure. Historical push smoke #44898036259 is excluded. Capture #410's code verification step passed. No reproducible production code/test defect was established, so no speculative source changes or schedule changes were made. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Public dashboard and source settings remain untouched.

