# December 9, 2026 — 18:59 Manila autonomous audit

Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Documentation-only evidence refresh on PR #203; main/source unchanged. Current main capture #394 is the latest completed scheduled capture. Full inventory and actual artifact evidence were checked in this audit.

## Actions inventory

Fetched all 12 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: **1,177/1,177 unique runs**. Events: 459 schedule, 409 pull_request, 307 push, 2 workflow_dispatch. Outcomes: 1,162 success and 15 failure. All 15 failures are non-scheduled (7 pull_request, 8 push); no scheduled failure in this inventory.

There are **388 successful main/event=schedule** capture runs #2–#394. Across 387 intervals: min 38.05m, median 59.75m, P90 101.58m, P95 125.72m, max 164.67m; **387/387 exceed 15m**, 188 exceed 60m. Latest #393→#394 interval is 107.40m. Current-main-SHA subset contains #361–#394 (34 runs; 33 intervals, median 64.17m, max 127.12m). GitHub schedule is best-effort and is not a 15-minute service.

The 18 genuine successful scheduled daily audits are #7–#13, #15, #17, #20–#28. Push-triggered #14/#16/#18/#19 are excluded. November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a successful **push** smoke, not schedule evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

## Capture #394

[Run #394](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48280970800) is main/event=schedule, completed success, all 16 job steps passed. Created 2026-12-09 10:25:33 UTC (18:25:33 Manila).

Downloaded all four actual ZIPs. Each passed ZIP CRC and JSON parsing; locally computed SHA-256 matches GitHub artifact metadata:
- Raw `btc-research-candles-48280970800`, artifact 16272616038, 154,136 B, `d656985a23d44e67f241af7a20dc050469430bd1ad0d065dd2c9761d2633f164`.
- Historical-only artifact 16271033285, 4,703 B, `2162b1f4836e7028a685d245e8a507b49bf00753aa454a253ea967b5dcd168ae`.
- Liquidity Lab artifact 16272186879, 722 B, `71bfc02d3132030b880b452d28824f391262e86ebe33fcd951acd33103854a28`.
- Classic evidence artifact 16272077089, 900 B, `0a4ea02a5399396241e93a64c15d62c2d4f80cb3bda586fc68d119d763884bef`.

Raw closed candles: 15m/30m/1h = 2,600/1,300/650. Each series is ordered, unique, with zero interval gaps and zero invalid OHLCV/negative volume. Independently grouping 15m candles by UTC interval reconstructs 1,299 complete 30m groups and 649 complete 1h groups; all reconstructed OHLCV matches corresponding source candles. Historical-only recovery is excluded from prospective evidence.

Classic Macro-Off #394: 15m bull 7/7, 30m bull 5/7, 1h bull 5/7; no new EMA9/21 crossover on any timeframe, hence no candidate or risk ladder. ADR14 3,916.14 USDC; utilization 45.96%. These are research calculations, not Pine-certified signals.

## Latest scheduled daily audit #28

[Run #28](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48195253198) is main/event=schedule and successful; all nine job steps passed. Actual `btc-paper-audit-48195253198` ZIP, artifact 16232692305, 3,350 B, passed CRC and JSON parsing; SHA-256 `c1480afa51f6f5b5c7180dce6a3f96ba6c8f0b2895ae644290cb0789236cc59f` matches GitHub metadata.

JSON: 22 read records, zero duplicate observations. 24h expected/observed/missing bars: 15m 96/22/74 (22.92% coverage), 30m 48/22/26 (45.83%), 1h 24/22/2 (91.67%). Ledger-specific missing: 69/24/1. Continuous coverage is false on all timeframes.

Hypothetical trades: 15m LONG remains unresolved DATA_GAP after one forward bar; 1h SHORT resolved SL after two forward bars (-1.0000R gross, -1.0732236R illustrative net); no 30m candidate. Fee assumption is 7 bps one-way per side, illustrative not measured. Overlapping rolling windows are not independent samples. Flags remain false: performanceSufficient, originalViprasolVerified, discordEligible, automaticTrading, profitableStrategyVerified, profitabilityClaimAllowed.

## Source, failures and safeguards

Reviewed current-main `research/classic_macro_off.py`, `research/classic_decision.py`, and both capture/daily-audit workflows. Capture cron is `7,12,22,27,37,42,52,57 * * * *`; actual run gaps still show poor execution cadence. Daily audit cron is `28 23 * * *`. No reproducible current-main source/test failure justified a production repair. Historical 15 failed Actions runs are all non-scheduled; their identities are available in the Actions inventory, and current #394/#28 safety and workflow steps passed.

Preserved Classic Macro-Off EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor remains separate with NQ1! provenance gate; BTC-only Lab remains experimental. Original Pine parity still requires independent validation of VWAP/session anchoring, HTF RSI/security merge, DMI/ADX initialization, ATR warmup and risk ladder. No production code, source settings, Pages, paid feeds, secrets, live Discord alerts, wallet orders or automatic trading changed.

## PR and next work

PR #203 remains open/unmerged, head `366c424995ecae5be9597e715d4c8c67db3f64c0`, base main `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Exact-head research-safety CI [#48276965204](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48276965204) passed. This refresh is documentation-only on that branch; production main is untouched.

Next: inspect capture #395 and its real artifacts; inspect daily #29 when its schedule runs; investigate dependable 15-minute collection; continue original Classic Macro-Off Pine parity. Do not infer profitability from two bars or zero trades. Research-only remains mandatory.

## Full 18-archive daily batch verification (completed 18:59 Manila)

Downloaded all 18 actual successful scheduled `btc-paper-audit-*` ZIP archives for runs #7–#13, #15, #17, #20–#28. Each passed ZIP CRC, JSON parsing, archive-size check and locally computed SHA-256 comparison against the GitHub artifact digest. Run-number gaps #14/#16/#18/#19 are push-triggered and excluded.

Across overlapping rolling 24h reports (appearances, not unique samples): **385 read-record appearances**, **25 duplicate-observation appearances**, **12 trade-record appearances** = 9 DATA_GAP, 2 SL, 1 OPEN. Missing-bar appearances sum to 1,234 (15m), 435 (30m), 54 (1h). Every archive carries the illustrative 7 bps one-way-per-side fee assumption; all 18 report `profitableStrategyVerified=false` and `profitabilityClaimAllowed=false`. Rolling windows overlap, so these aggregates are not unique trades or independent statistical observations.

Individual archive summary:

| Daily run | Read records | Duplicate observations | Missing 15m/30m/1h | Trade outcomes |
|---:|---:|---:|---:|---|
| 7 | 19 | 6 | 33/9/0 | none |
| 8 | 29 | 7 | 66/20/0 | none |
| 9 | 22 | 0 | 70/24/2 | 1 DATA_GAP |
| 10 | 23 | 0 | 71/24/1 | 2 DATA_GAP |
| 11 | 23 | 1 | 71/24/2 | 2 DATA_GAP, 1 OPEN |
| 12 | 23 | 0 | 70/24/1 | none |
| 13 | 23 | 0 | 70/24/1 | 1 SL |
| 15 | 27 | 3 | 67/21/0 | none |
| 17 | 27 | 3 | 66/20/0 | none |
| 20 | 21 | 0 | 74/27/3 | 1 DATA_GAP |
| 21 | 12 | 0 | 79/34/12 | none |
| 22 | 11 | 0 | 75/33/11 | none |
| 23 | 11 | 0 | 76/33/11 | none |
| 24 | 21 | 0 | 72/26/3 | none |
| 25 | 25 | 2 | 67/21/1 | none |
| 26 | 26 | 2 | 67/21/0 | none |
| 27 | 20 | 1 | 71/26/5 | 2 DATA_GAP |
| 28 | 22 | 0 | 69/24/1 | 1 DATA_GAP, 1 SL |

