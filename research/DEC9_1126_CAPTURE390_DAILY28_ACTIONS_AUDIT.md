# December 9, 2026 — 11:26 Manila autonomous audit

Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Actions API cutoff: 2026-12-09 11:26 Manila (03:26 UTC). This refresh is documentation-only on existing PR #203; no production source, workflow, Pages, strategy settings or permissions changed.

## Required project records and current source

Read current-main `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md`, and `research/VERIFICATION_STATUS.md` before inspecting current workflows and research source. Stable decisions D-001 through D-014 remain in force. Current main capture workflow still uses best-effort cron `7,12,22,27,37,42,52,57 * * * *` UTC; daily paper audit cron remains `28 23 * * *` UTC. Macro-Off remains seven factors; Macro-On remains eight-factor and provenance-gated; BTC-only Lab remains isolated.

## Actions API inventory

Fetched all ten pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reports **1,150 total**; **1,000 unique newest runs inspected**, 150 outside this window. Events: **437 schedule, 363 pull_request, 200 push**. Conclusions: **998 success, 2 failure**. Both failures are non-scheduled: PR research-safety #46536798032 and push historical backtest #46147683092. No scheduled failure appears in the returned window.

There are **368 successful main/event=schedule** `Capture BTC research candles` executions in the inspected window, run numbers #20–#390. Across 367 consecutive intervals: minimum **38.05m**, median **59.92m**, P90 **100.32m**, P95 **125.72m**, maximum **164.67m**; **367/367 exceed 15 minutes**, and **183 exceed 60 minutes**. Latest captures: #388 at 00:37:03 UTC, #389 at 01:59:13 UTC, #390 at 03:12:07 UTC. #389→#390 gap is **72m54s**. The 15-minute objective remains unmet; GitHub schedule is best-effort, not a guaranteed collector.

The first genuine scheduled capture remains [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838), predating this newest-1,000 window. November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a **push** smoke, not schedule evidence. Push and pull_request runs are excluded from prospective counts.

The 17 successful main/event=schedule daily audits in this window are run numbers #8–#13, #15, #17, and #20–#28. Run-number gaps include non-scheduled executions and are not treated as missed daily schedule events. All 17 were successful; no scheduled daily-audit failure appears in the inspected window.

## Capture #390 — actual artifact verification

[Run #390 / 48219057339](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48219057339) completed on main, event=schedule, at 2026-12-09 03:12:07 UTC / 11:12:07 Manila. All 16 job steps succeeded, including compileall, full research unit tests, closed-candle collection, Macro-Off evaluation, paper evidence, isolated Lab observation and all uploads.

Downloaded all four capture ZIPs plus the historical-only ZIP. Every ZIP CRC passed, JSON parsed, and computed archive SHA-256 matched GitHub artifact metadata:

- Raw candles `btc-research-candles-48219057339`, artifact **16244402347**, **154,145 B**, SHA-256 `e6d7813b3db8c1fdff1598a95f8b7c902c7cae205b059feecc80d215e83c4ad0`.
- Historical-only `btc-historical-candles-48219057339`, artifact **16244855842**, **4,677 B**, SHA-256 `28b84142360bc895d00cafc2da1527043b175d4cf66c8f222d7134a171d1bd64`.
- Liquidity Lab `btc-liquidity-forward-48219057339`, artifact **16244711565**, **713 B**, SHA-256 `7f118ea3b4f2b8dc45880595346abd96f8a6985d6336c22cf04abf5a761243be`.
- Compact paper evidence `btc-paper-evidence-48219057339`, artifact **16244492182**, **926 B**, SHA-256 `5017314401727518293dbafe387df9b5117cd679d78fbe8ea64a52738640e170`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**. Numeric-string-aware checks found unique, strictly ordered timestamps, zero interval gaps, and zero invalid OHLCV/negative volume in each timeframe. Historical-only recovery remains explicitly excluded from prospective observations.

Classic Macro-Off #390: 15m bull/bear **0/6**, no crossover; 30m **0/6**, raw SHORT crossover but blocked outside the configured session; 1h **1/5**, no crossover. No candidate or risk ladder was emitted. ADR14 **3,916.14 USDC**, utilization **21.63%**. Original Pine parity remains unverified.

## Daily paper audit #28 — actual scheduled JSON

[Run #28 / 48195253198](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48195253198) is a completed successful main/event=schedule execution. Downloaded actual `btc-paper-audit-48195253198`, artifact **16232692305**, **3,350 B**. ZIP CRC passed, JSON parsed, and SHA-256 **c1480afa51f6f5b5c7180dce6a3f96ba6c8f0b2895ae644290cb0789236cc59f** matches GitHub metadata.

- Read records: **22**; duplicate observations: **0**.
- 24h coverage: 15m **22/96** (22.92%), 30m **22/48** (45.83%), 1h **22/24** (91.67%).
- Missing 24h bars: **74/26/2**; ledger-specific missing: **69/24/1**.
- 15m LONG: **DATA_GAP**, one forward bar, unresolved, no exit or realized R.
- 30m: no hypothetical candidate.
- 1h SHORT: **SL**, two forward bars; gross **-1.0000R**, illustrative net **-1.0732236R**.
- Fee hypothesis: **7 bps one-way per side** on entry and exit notional; illustrative, not measured execution cost.

Replay assumptions include deduplication, causal first later observed candle-open entry, exclusion of pre-observation opens, ATR14×1.5 risk distance, stop-first same-bar handling, adverse stop-gap pricing, target-touch flags, TP1 breakeven on later bars, and DATA_GAP for interrupted observations. Overlapping candidates are not a portfolio equity model.

Daily JSON schedule audit reports 192 configured opportunities using the current cron across the whole 24h window, 22 observed scheduled successes, zero observed failures, maximum run-creation gap **86.58m**. Exact missed cron slots are not verified; the report itself warns that current cron is applied to the full window despite configuration changes.

All `performanceSufficient`, `profitableStrategyVerified`, `profitabilityClaimAllowed`, `originalViprasolVerified`, `discordEligible` and `automaticTrading` flags remain false. Two observed trade records, one loss and one unresolved gap do not establish strategy performance.

## Failures, source and safeguards

The only two failures in the newest 1,000 runs remain non-scheduled:
- PR #46536798032: one scheduled-only evidence/timestamp-window regression test failed on its PR branch; not a scheduled production run.
- Push #46147683092: historical replay failed with `NameError: Counter is not defined` after tests; current main's backtest source contains the Counter import.

Current #390 capture's full compile/unit-test gate passed, and #28 daily audit's safety/test gate passed. No reproducible current-main defect justified a source repair. No speculative change made.

Classic Macro-Off remains EMA9/21, 7 factors, 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Independent parity tasks remain VWAP/session anchoring, higher-timeframe RSI/security merge, DMI/ADX initialization, ATR14 warmup and exact ladder validation against independently authenticated Pine reference outputs. Macro-On eight-factor and experimental BTC-only Lab remain separate.

No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading, Pages changes or source-setting changes. Research-only boundaries preserved.


## All 17 scheduled daily-audit archive integrity checks (completed 11:26–11:31 Manila)

Expanded the artifact review beyond the latest daily JSON. Retrieved the actual `btc-paper-audit-*` ZIP for each of the 17 genuine main/event=schedule daily runs in the inspected window (#8–#13, #15, #17, #20–#28). All **17/17** downloaded archives passed ZIP CRC, JSON parsing and computed ZIP SHA-256 equality with the GitHub artifact metadata digest.

Across the 17 rolling 24-hour snapshots (overlapping windows; appearances are not independent observations): **366 read-record appearances**, **19 duplicate-observation appearances**, and **12 trade-record appearances**. Trade outcome appearances: **9 DATA_GAP, 2 SL, 1 OPEN**. The same hypothetical candidate can recur in multiple snapshots, so these are not 12 unique trades. Every daily JSON uses the **7 bps one-way-per-side illustrative fee** hypothesis and keeps original Viprasol verification, profitable-strategy verification and profitability-claim permission false. Three capture-related ZIPs are not included in these daily-audit aggregate counts.
