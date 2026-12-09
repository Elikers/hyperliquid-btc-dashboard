# December 9, 2026 — 19:59 Manila full Actions and artifact audit

## Repository and Actions
Production main is `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (unchanged). Retrieved all 12 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: **1,180/1,180 unique runs**, 1,165 success and 15 failures. Events: 459 schedule, 412 pull_request, 307 push, 2 workflow_dispatch. All failures are non-scheduled: 7 pull_request and 8 push; no scheduled failure in this inventory.

There are **388 successful main/event=schedule Capture BTC research candles** executions, #2–#394. All 387 adjacent run-creation intervals exceeded 15 minutes (previous verified distribution: minimum 38.05m, median 59.75m, P90 101.58m, P95 125.72m, maximum 164.67m; 188 exceeded 60m). Latest #393→#394: **107m24s**. GitHub cron is best-effort; target unmet. First genuine scheduled capture remains [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke, not scheduled evidence.

## Capture #394
[Run #394](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48280970800) is successful, main, event=schedule, SHA `759bf4d...`. All 16 capture job steps succeeded. Downloaded all four actual ZIP artifacts; all ZIP CRC checks passed, JSON parsed, and local SHA-256 matched GitHub artifact digest:
- Raw candles: artifact 16272616038, 154,136 B, SHA-256 `d656985a23d44e67f241af7a20dc050469430bd1ad0d065dd2c9761d2633f164`.
- Historical-only: artifact 16271033285, 4,703 B, SHA-256 `2162b1f4836e7028a685d245e8a507b49bf00753aa454a253ea967b5dcd168ae`.
- Liquidity Lab: artifact 16272186879, 722 B, SHA-256 `71bfc02d3132030b880b452d28824f391262e86ebe33fcd951acd33103854a28`.
- Classic paper evidence: artifact 16272077089, 900 B, SHA-256 `0a4ea02a5399396241e93a64c15d62c2d4f80cb3bda586fc68d119d763884bef`.

Closed candles: 15m/30m/1h = 2,600/1,300/650; ordered unique timestamps, zero interval gaps, zero invalid OHLCV/negative volume. Embedded reconstruction: 1,299 complete 30m groups and 649 complete 1h groups plus one partial boundary; zero mismatches. Historical-only recovery remains excluded from prospective evidence.

Classic Macro-Off output is explicitly `VIPRASOL_CLASSIC_MACRO_OFF`, 7 factors, 5/7 threshold. Bull scores 15m/30m/1h = 7/7, 5/7, 5/7; no new EMA9/21 crossover on any timeframe. ADR14 = 3,916.142857 USDC, utilization 45.9636%. No hypothetical entry/risk ladder. Pine/session parity remains uncertified.

## Daily paper audit #28
Only 18 successful main/event=schedule daily audits are present: #7–#13, #15, #17, #20–#28. Push-triggered #14/#16/#18/#19 excluded. [Daily #28](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48195253198) artifact 16232692305, 3,350 B; downloaded actual ZIP passed CRC and JSON parsing; SHA-256 `c1480afa51f6f5b5c7180dce6a3f96ba6c8f0b2895ae644290cb0789236cc59f` matches GitHub digest.

22 read records, 0 duplicate observations. Coverage expected/observed/missing: 15m 96/22/74 (22.92%); 30m 48/22/26 (45.83%); 1h 24/22/2 (91.67%). All timeframes report discontinuous coverage. Two hypothetical candidates: 15m LONG unresolved DATA_GAP after one forward bar; 1h SHORT resolved SL after two forward bars (-1R gross, illustrative -1.0732236R net); no 30m candidate. Fee hypothesis 7 bps one-way per side, not measured. Flags remain false: originalViprasolVerified, discordEligible, automaticTrading, profitableStrategyVerified, performanceSufficient/profitabilityClaimAllowed. These two short observations are not evidence of profitability or reliable performance.

## Source and safeguards
Read main PROJECT_STATE.md, DECISIONS.md, HANDOFF.md, research/VERIFICATION_STATUS.md and inspected `research/classic_macro_off.py`, `research/classic_decision.py`, capture and daily-audit workflows. Preserve Macro-Off EMA9/21, 5/7 of seven factors, ADR14, ATR14×1.5, 1R/2R/3R; Macro-On eight-factor with NQ1! provenance remains separate; BTC-only Lab remains experimental. Original Pine parity still requires VWAP/session, HTF RSI merge, DMI/ADX initialization, ATR warmup and risk-ladder equivalence.

No production code, cron, Pages, settings, secrets, Discord alerts, wallet orders or trading permissions changed. PR #203 remains open/unmerged. Its current head `f00d3aa84a093b0a24f0854c95068e757eb947f2` has completed successful `offline-tests` check [#48287638844](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48287638844); no merge performed.
