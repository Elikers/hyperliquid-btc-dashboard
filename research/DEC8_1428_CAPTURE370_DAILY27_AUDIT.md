# December 8, 2026 — 14:28 Manila autonomous audit

Main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Audit cutoff: 2026-12-08 14:28:15 Manila (06:28:15 UTC). This is documentation-only; no production source, schedule, Pages, strategy settings, secrets, Discord, wallet or trading permissions changed.

## Actions inventory

Fetched all ten pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reports **1,093** total; **1,000 unique** returned runs inspected and **93** fall outside this window. Returned event counts: **425 schedule / 347 pull_request / 228 push**. Outcomes: **992 success / 8 failure**. The eight failures are **6 pull_request research-safety** and **2 push historical-backtest**, with **0 scheduled failures** in the returned window.

## Scheduled capture

There are **358 successful main/event=schedule** `Capture BTC research candles` executions in the returned window. Across **357** consecutive successful-run intervals: minimum **38.05m**, median **59.67m**, P90 **101.58m**, P95 **128.32m**, maximum **164.67m**; **357/357 exceed 15m**, and **171 exceed 60m**. Latest run is [#370 / 47996005467](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47996005467), main, schedule, success, created **2026-12-08 13:39:46 Manila**. The prior #369 was created 12:40:47 Manila, a **58m59s** interval. At cutoff, #370 was **48m29s old** and no later scheduled capture appeared in the 1,000-run inventory. The 15-minute collection target remains unmet; GitHub Actions cron is best-effort.

Historical provenance: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) (Nov 21) is a **push** daily-audit smoke with only two observations, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture. Push and pull_request runs are excluded from scheduled capture statistics and prospective evidence.

## Capture #370 actual artifact integrity

Downloaded the four actual ZIPs. All ZIP CRC tests passed, JSON parsed, and independently calculated SHA-256 matched GitHub artifact metadata:

- Raw candles `btc-research-candles-47996005467`, artifact **16138958385**, **154,378 B**, SHA-256 `dc4899511e03ef8096e8894fd04b67554dd43a7992ffc15e85437b6639f3b555`.
- Historical-only `btc-historical-candles-47996005467`, artifact **16138958372**, **4,814 B**, SHA-256 `23a35411448bb3410b899eee7b8c5e27790c37aa19e4bc568f569d8386723bf2`.
- Liquidity Lab `btc-liquidity-forward-47996005467`, artifact **16139775203**, **721 B**, SHA-256 `ae6a7044988e50e7c3c641d48788a6ad740825350f894670495bbe68ddec325f`.
- Classic evidence `btc-paper-evidence-47996005467`, artifact **16139425932**, **965 B**, SHA-256 `725045329cb83d93e21dc247642a5d7f9446e359489b3d272dbd1bafc235e6c7`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**. Each has unique ordered timestamps, zero interval gaps and zero invalid OHLCV/negative volume. Cross-timeframe reconstruction: 30m **1,300 complete groups**, 1h **649 complete + 1 partial boundary**, zero mismatches. Historical-only archive sets `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`; it is not prospective evidence.

## Classic Macro-Off observation

Capture #370 `forward_observation.json` is explicitly `VIPRASOL_CLASSIC_MACRO_OFF`, `originalViprasolVerified=false`, `discordEligible=false`, `automaticTrading=false`. 15m: raw LONG crossover, bull **5/7**, blocked by `OUTSIDE_EU_US_SESSION`. 30m: no new crossover, bull **3/7**, bear **2/7**, blocked by session and `NO_NEW_EMA_CROSS`. 1h: raw LONG, bull **4/7**, blocked by session and `INSUFFICIENT_CONFLUENCE`. ADR14 **3,948.29 USDC**, utilization **25.71%**. No direction or risk ladder was authorized. Classic settings remain EMA9/21, 7 factors, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and BTC-only Lab remain separate.

## Scheduled daily paper audit

The inventory contains **17 successful main/event=schedule** `BTC paper research daily audit` executions, #7–#27. Push-triggered runs #6 and other push executions are excluded. Latest is [daily #27 / 47951893541](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47951893541), schedule, success, created **2026-12-08 08:14:20 Manila**. Daily #28 is not yet due at cutoff (configured cron 23:28 UTC / 07:28 Manila).

Downloaded actual `btc-paper-audit-47951893541`, artifact **16119761513**, **3,237 B**. ZIP CRC passed, JSON parsed, SHA-256 **3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0** matched GitHub metadata.

JSON: **20 read records**, **1 duplicate observation**. 24-hour unique closed bars 15m/30m/1h **20/96, 20/48, 19/24**, coverage **20.83% / 41.67% / 79.17%**, missing **76/28/5**. Ledger-specific missing bars **71/26/5**. Hypothetical candidates/open/unresolved/closed-resolved **2/2/2/0**: one 15m LONG with **1** forward bar and one 30m LONG with **2** forward bars; both `DATA_GAP`, no exit, no realized R. 1h candidates **0**. Illustrative fees **7 bps one-way per side**, not measured execution. All `performanceSufficient`, `profitableStrategyVerified`, `originalViprasolVerified`, `discordEligible`, `automaticTrading` and `profitabilityClaimAllowed` remain false. Two bars or zero resolved trades are not profitability evidence.

## Source and safeguards

Main capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron remains `28 23 * * *` UTC. Capture workflow runs compileall and research unit tests before collection. Macro-Off uses seven factors, min 5/7, ADR14 and the separate ATR14×1.5 / 1R/2R/3R ladder. Source explicitly leaves TradingView VWAP/session anchoring, HTF RSI/security merge, DMI/ADX initialization and ATR warmup parity unverified. Macro-On eight-factor remains gated by NQ1! provenance; BTC-only Lab remains experimental. No deterministic production code/test defect was established; no production code change was justified.

## Next

Verify the next genuine scheduled capture and daily audit artifacts; investigate a dependable 15-minute collector separately from best-effort cron; continue independent Pine parity research. Preserve the working public Pages chart and all research-only restrictions.