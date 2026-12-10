# December 10, 2026 — 06:59 Manila autonomous audit

Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. All four required main-branch documents were read before the audit: PROJECT_STATE.md, DECISIONS.md, HANDOFF.md and research/VERIFICATION_STATUS.md. Detailed update is proposed on PR #204; production main is unchanged.

## Complete Actions inventory

Fetched all 13 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: **1,209/1,209 unique runs**. Events: **468 schedule, 432 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,194 success, 15 failure**. All 15 failures are non-scheduled: **7 pull_request and 8 push**, zero schedule failures. The push-triggered daily-audit failure #44897739711 is not a scheduled failure.

Historical provenance remains explicit: first genuine scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838); November 21 push smoke [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is not scheduled evidence.

## Capture #403

[Run #403 / 48425127156](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48425127156) is a successful main/event=schedule run on the production SHA, created 2026-12-09 22:54:30 UTC / 2026-12-10 06:54:30 Manila. Four actual artifacts were downloaded. All passed ZIP CRC and JSON parsing, with computed SHA-256 matching GitHub artifact metadata:

- Raw candles artifact **16344237392**, **154,337 B**, SHA-256 `dd38e75526d36bd533732c01cf01bd4e286fc59ddc263f0e863086890ad8a992`.
- Historical-only artifact **16344731271**, **4,781 B**, SHA-256 `c46c7486204e23325c359ca45647e0de070629ef24f3f19da8fcc5ddc49f2c82`.
- Liquidity Lab artifact **16344283783**, **730 B**, SHA-256 `5d480a0fb5ca9c5efd0e23c8a43e30584cdb445b9390bc8f78c5d74b16b385a3`.
- Compact forward evidence artifact **16344931085**, **956 B**, SHA-256 `8deefe3a2ae13524aa8a93dae867d248d230a0df0e1d9604d3d30dcc9d59809b`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**. All have unique ordered timestamps, zero interval gaps, zero invalid OHLCV and zero negative volume. Independent 15m reconstruction: **1,299 complete 30m groups** and **649 complete 1h groups**, one partial/non-overlap boundary each, zero OHLCV mismatches. Historical-only recovery remains excluded from prospective evidence.

There are **397 successful main/event=schedule captures** in the full inventory (run numbers #2–#403, with gaps in run numbering). Across **396** consecutive intervals: minimum **38.05m**, median **59.90m**, P90 **100.32m**, P95 **125.15m**, maximum **164.67m**; **396/396** exceed 15 minutes and **197** exceed 60 minutes. Latest #402→#403 interval is **62m29s**. The 15-minute collection objective remains unmet; GitHub cron is best-effort.

## Scheduled daily paper audit — all 18 actual archives

The 18 genuine main/event=schedule runs are #7–#13, #15, #17 and #20–#28. Push-triggered #14/#16/#18/#19 are excluded. All **18/18 actual btc-paper-audit ZIPs** were downloaded; each passed ZIP CRC, JSON parsing, exact byte-size verification and SHA-256 comparison with GitHub artifact metadata. No scheduled archive was missing, expired or corrupt.

Across overlapping 24-hour reports: **385 read-record appearances**, **25 duplicate observations**, missing-bar appearances **1,234 (15m), 435 (30m), 54 (1h)**, and **12 hypothetical trade records**: **9 DATA_GAP, 1 OPEN, 2 SL**. These are overlapping report appearances, not unique missing candles or independent statistical samples. All 18 use the illustrative **7 bps one-way-per-side** cost hypothesis, not measured execution costs. All timeframe `performanceSufficient` values and all `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified` and `profitabilityClaimAllowed` flags remain false.

Latest actual scheduled audit is #28 [run 48195253198](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48195253198), archive **16232692305**, **3,350 B**, SHA-256 `c1480afa51f6f5b5c7180dce6a3f96ba6c8f0b2895ae644290cb0789236cc59f`. Its report has 22 read records, zero duplicates; ledger missing bars 69/24/1 (15m/30m/1h). Separate 24-hour coverage has 22/96, 22/48 and 22/24 observed (22.92%, 45.83%, 91.67%), hence 74/26/2 unobserved. One 15m LONG is unresolved DATA_GAP after one forward bar; one 1h SHORT closed at SL after two forward bars (-1R gross, approximately -1.0732R illustrative net); no 30m candidate. Daily #29 is not yet due at this 06:59 Manila cutoff; workflow cron is 23:28 UTC / 07:28 Manila.

## Strategy, source and safeguards

Main capture workflow retains best-effort cron `7,12,22,27,37,42,52,57 * * * *` UTC. Daily audit retains `28 23 * * *` UTC. Classic Macro-Off remains the separate seven-factor configuration, 5/7 threshold, EMA9/21 crossover, ADR14 and ATR14×1.5 with 1R/2R/3R ladder. Capture #403: 15m bull/bear 4/2, 30m 5/1, 1h 4/2; no new crossover. ADR14 3,916.14 USDC; utilization 107.9889%. Entries blocked by ADR_EXHAUSTED and NO_NEW_EMA_CROSS (15m/1h also outside session). Macro-On eight-factor/NQ1! provenance gate and experimental BTC-only Lab remain separate.

Original Pine parity remains unverified: VWAP/session anchoring, HTF RSI merge, DMI/ADX initialization, ATR warmup and ADR/session boundary equivalence still need independent source-reference comparisons. No reproducible production source/test failure was established. No production code, cron, Pages, source settings, credentials, Discord alerts, wallet orders or trading permissions changed. No paid feeds, secrets, live alerts or automatic trading. Zero trades and very short forward observations are not profitability evidence.
