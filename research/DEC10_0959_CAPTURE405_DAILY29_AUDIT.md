# December 10, 2026 — 09:59 Manila verification report



# December 10, 2026 — 09:59 Manila audit refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. The four required main documents were read before this audit. Current main's project/handoff/verification notes remain historical December 8 snapshots; this refresh is being added to PR #204, not main.

## Complete Actions inventory

Fetched all 13 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: **1,220/1,220 unique executions**. Events: **473 schedule, 438 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,205 success, 15 failure**. All 15 failures are non-scheduled: **7 pull_request, 8 push, 0 schedule**. Failed runs are #269/#97/#92/#91/#86/#83/#70 on pull_request; and #5/#2 historical backtest, #1 daily audit, #56/#39/#38 research safety, #2/#1 Pages deploy on push. The November 21 daily push failure #44897739711 is not a scheduled failure.

The first genuine scheduled capture remains [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). The November 21 push smoke [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is excluded from scheduled evidence. Current successful main/event=schedule capture population is **399 runs (#2–#405)**. Across 398 intervals: min **38.05m**, median **59.92m**, P90 **100.32m**, P95 **125.15m**, max **164.67m**; **398/398** exceed 15 minutes and **198** exceed 60 minutes. Latest #404→#405 interval **70m01s**. At the 09:59:51 Manila cutoff, #405 was the latest capture at 09:02:12; no #406 appeared, and the eight configured cron opportunities from 09:07 through 09:57 Manila had no corresponding capture run. This is a cadence/coverage gap, not a recorded failed scheduled run. GitHub cron remains best-effort, not a guaranteed 15-minute collector.

## Capture #405 actual artifact verification

[Capture #405](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48444963330) is a successful **main / event=schedule** execution on production SHA, created 2026-12-10 01:02:12 UTC / 09:02:12 Manila. All 16 job steps passed, including compileall, unit tests, collection, evaluation and uploads. Downloaded actual ZIPs and independently checked CRC, JSON parsing, exact byte size and SHA-256 against GitHub artifact metadata:

- Raw `btc-research-candles-48444963330`, artifact 16353317472, **154,207 B**, SHA-256 `e287b94ba1b56a67fc661d869b35fab4d1c06492c988ee7983e8e05f06260e82`.
- Historical-only, artifact 16353047941, **4,780 B**, SHA-256 `3b983411c18c457cabc8f4c2871cebce8af1527b274f7622c00c0371a41526c1`.
- Liquidity Lab, artifact 16353107933, **706 B**, SHA-256 `8a7659803e0e4d52f2bdb39bf049a8b82e58c89660a17213f9c3be646fbfecef`.
- Compact evidence, artifact 16353447452, **902 B**, SHA-256 `0d39a16e775d2216205e62253a10718bb441eed1bbe142245efc75717f249906`.

Raw candle arrays: **2,600/1,300/650** closed 15m/30m/1h bars, ordered, timestamp-unique, zero interval gaps and no invalid OHLCV. This is historical candle archive integrity, not prospective forward sample size. The forward record has no new EMA cross on any timeframe; 15m bull/bear **0/5**, 30m **1/5**, 1h **2/4**; ADR14 **3,982.50 USDC**, utilization **17.8782%**. Entries were blocked by `OUTSIDE_EU_US_SESSION` and `NO_NEW_EMA_CROSS`. Original source parity remains false.

## Scheduled daily paper audit #29

[Daily #29](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48440157938) is a successful **main / event=schedule** run created 2026-12-10 00:29:19 UTC / 08:29:19 Manila; all nine job steps passed. Actual artifact `btc-paper-audit-48440157938`, ID 16351732326, **2,801 B**, SHA-256 `29f860b73dc98a538117e16b64ed441d647f9727ceb2ab1d4925df4a581b0924`; ZIP CRC and JSON parse passed, exact size and SHA match metadata.

Report: **17 read records**, **0 duplicate observations**, no candidates, no open trades, no closed trades, no resolved outcomes. Ledger counters report unique bars **17/17/17** and missing **77/30/7** for 15m/30m/1h. The separate 24h coverage-window calculation reports observed unique bars **17/17/16**, expected **96/48/24**, missing **79/31/8**, coverage **17.71%/35.42%/66.67%**; this distinction is preserved because the ledger and window counters have different inclusion boundaries. No timeframe has continuous 24h coverage. Fee assumption is **7 bps per side** (entry plus exit), illustrative only. `performanceSufficient`, `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified` and `profitabilityClaimAllowed` remain false.

Daily #29's schedule subsection reports 17 successful scheduled captures, 0 failures and 0 incomplete in its 24h sample, versus 192 configured cron opportunities; largest run-creation gap **127.12m**. Its ratio is only 8.85%, and the JSON explicitly says exact missed cron slots were not verified and current cron is applied across the whole window. Do not interpret this as an exact scheduler failure count. Across Actions, there are **19** genuine scheduled daily-audit successes (#7–#13, #15, #17, #20–#29) and zero scheduled daily-audit failures. Push runs #14/#16/#18/#19 remain excluded.

## Source, safeguards, PR and next work

Main capture cron remains `7,12,22,27,37,42,52,57 * * * *`; daily audit cron remains `28 23 * * *` UTC. Macro-Off source retains EMA9/21, 7 factors, minimum 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor NQ1! provenance gate and experimental BTC Lab remain separate. Main source/workflows/Pages/settings are unchanged. Capture #405 compile/test step and daily #29 compile/test step passed. No deterministic production defect justified a source repair.

PR #204 remains open/unmerged, head `aeb6e7214dd3c3c6e50de785d426f2b4752bd5fa`; its exact-head workflow run [#48445317730](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48445317730) completed successfully. This is PR CI, not a scheduled market-data run. No paid feeds, secrets, Discord trade alerts, wallet orders or automatic trading. Next: investigate cadence gap without relaxing provenance gates; verify capture #406 and daily #30 when available; continue independent Classic Macro-Off Pine parity. Profitability and original Viprasol parity remain unverified.

