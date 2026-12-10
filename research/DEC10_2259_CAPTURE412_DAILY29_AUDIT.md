# December 10, 2026 — 22:59 Manila GitHub audit



# December 10, 2026 — 22:59 Manila audit refresh

Main verified from the latest successful scheduled capture: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Fresh cutoff 2026-12-10 22:59:51 Manila. All 13 pages of the repository Actions endpoint were fetched: GitHub `total_count=1,244`, 1,244 unique runs. Events: **481 schedule, 454 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,229 success, 15 failure**. All 15 failures are non-scheduled (11 pull_request, 4 push); **zero scheduled failures** in the full returned inventory. One scheduled capture remains the first genuine run [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a **push** daily-audit smoke, not scheduled evidence.

## Capture #412 — scheduled and artifact-verified

[Run #412 / 48562650162](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48562650162) is a completed success on **main**, `event=schedule`, main SHA above, created 2026-12-10 22:00:27 Manila. All 16 job steps, including pre-sampling compile/unit tests, candle collection, evaluation and uploads, succeeded. Downloaded all four actual ZIPs; CRC passed, JSON parsed, exact byte size and computed SHA-256 matched GitHub artifact metadata:

- Raw candles artifact **16413666603**, **154,195 B**, SHA-256 `c5d8cfba36974f94661bc0a847dc4f4e8e35ea2e6d94daa48f6305f2c98cefce`.
- Historical-only **16414030057**, **4,835 B**, SHA-256 `60f3e774c249d1a7a2e4049d0323475e8353c4c3ac5f9ba6128987f22660a1c4`.
- Classic compact evidence **16413835882**, **892 B**, SHA-256 `b2051b6416abb005aa3ff4577514ad8110ca1caeb8239a66f9aefc92c37992a0`.
- Liquidity Lab **16413636942**, **714 B**, SHA-256 `b655123ca2cfe935b22d21cb995b5ef53c158387fb8053963c0ac848969d8c59`.

Raw candle arrays: 15m/30m/1h **2,600/1,300/650**; timestamps unique and ordered, zero interval gaps, zero invalid OHLCV or negative volume. Cross-timeframe reconstruction passed: **1,300** complete 30m groups and **650** complete 1h groups, zero mismatches. Historical-only recovery remains explicitly excluded from forward observations.

There are **406 successful main/event=schedule captures**, #2–#412, across 405 intervals. Minimum **38.05m**, median **60.13m**, P90 **104.02m**, P95 **125.72m**, maximum **164.67m**; **405/405** exceed 15m and **205** exceed 60m. Latest #411→#412 interval **109.02m**. At cutoff #412 was 59m24s old and #413 was absent. These are missing observed executions, not failed scheduled workflow runs. GitHub's eight best-effort cron opportunities/hour do not provide a 15-minute collection service.

Classic Macro-Off #412: 15m bull/bear **2/3**, 30m **1/6**, 1h **0/7**; no new EMA9/21 crossover on any timeframe, so no hypothetical direction or risk ladder. ADR14 **3,982.50 USDC**, utilization **73.6723%**. Macro-On remains blocked on unverified NQ1! provenance; Lab remains separate. Original Viprasol Pine parity remains unverified.

## Daily paper audit #29 — actual JSON

[Run #29 / 48440157938](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48440157938) is a successful main/event=schedule execution. Actual artifact `btc-paper-audit-48440157938`, ID **16351732326**, **2,801 B**, ZIP CRC and JSON passed, SHA-256 `29f860b73dc98a538117e16b64ed441d647f9727ceb2ab1d4925df4a581b0924` matches GitHub metadata. The full inventory contains **19 successful scheduled daily audits**, #7–#29 after excluding four push-triggered run numbers (#14, #16, #18, #19).

JSON: **17 read records**, **0 duplicate observations**; ledger missing 15m/30m/1h **77/30/7**. Separate 24h coverage observed **17/96, 17/48, 16/24**; unobserved **79/31/8**, coverage **17.71% / 35.42% / 66.67%**, and no continuous coverage. Hypothetical candidates/open/closed/resolved **0/0/0/0**, trades array empty; all `performanceSufficient=false`. Illustrative cost hypothesis **7 bps per side**, not measured execution. Flags `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified` and `profitabilityClaimAllowed` are all false. Zero trades and sparse observations are not profitability evidence.

## Source, failures and safeguards

Re-read main capture and daily-audit workflows plus `research/classic_macro_off.py` and `research/classic_decision.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor/NQ1! gate and experimental Lab remain distinct. No deterministic production source/test failure was established; no speculative source repair, workflow schedule change, Pages change, strategy setting change, secret, Discord alert, wallet order or automatic trading was made. Production main remains unchanged. Next: verify #413 and next daily scheduled audit; investigate a reliable no-cost 15-minute collector and continue independent Pine parity. Profitability remains unverified.
