# December 10, 2026 — 12:59:50 Manila audit refresh

Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Cutoff: 2026-12-10 12:59:50 Manila (04:59:50 UTC). All 13 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N` were fetched: **1,227/1,227 unique runs**. Event counts: **475 schedule, 443 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,212 success, 15 failure**. All 15 failures are non-scheduled: **7 pull_request and 8 push; zero scheduled failures**.

## Scheduled capture cadence

There are **401 successful main/event=schedule** `Capture BTC research candles` runs, #2–#407, beginning with first genuine scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a **push** smoke, excluded from scheduled evidence. Across 400 consecutive scheduled intervals: minimum **38.05m**, median **60.10m**, P90 **102.05m**, P95 **125.15m**, maximum **164.67m**; **400/400 exceed 15m**, **200 exceed 60m**. Latest #406→#407 interval: **102m03s**.

Latest is [capture #407 / 48473365522](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48473365522), a successful main/event=schedule execution created **2026-12-10 04:37:37 UTC / 12:37:37 Manila**. All 16 steps succeeded, including compileall, unit tests, collection, Classic evaluation, forward evidence, Lab isolation and artifact uploads. At cutoff #407 was 22m13s old; #408 was not yet present. The 04:57 UTC cron opportunity was only 2m50s past at cutoff, so do not classify it as a missed/failed execution. Workflow cron remains best-effort `7,12,22,27,37,42,52,57 * * * *` UTC; it does not provide a dependable 15-minute service.

## Capture #407 actual artifact integrity

Downloaded all four actual ZIPs. Each passed ZIP CRC, JSON parsing, exact byte-size comparison and SHA-256 comparison with GitHub artifact metadata:

- Raw candles `btc-research-candles-48473365522`, artifact **16367780049**, **154,212 B**, SHA-256 `8b9672601c7f76f19b673037d494dce937b52a5c85368662c77559b440b9bdd2`.
- Historical-only `btc-historical-candles-48473365522`, artifact **16367620546**, **4,803 B**, SHA-256 `b3f706ecd4cbdf6b671a2e5f39620fe7ab07d9e867c7445ba0ab8c7cfac09fd4`.
- Liquidity Lab `btc-liquidity-forward-48473365522`, artifact **16366882442**, **717 B**, SHA-256 `552b78d013577eecd2205c2b8da3d88d38a04e26d425d706a7552f49e1950a44`.
- Classic evidence `btc-paper-evidence-48473365522`, artifact **16366744713**, **927 B**, SHA-256 `83272a62ab1489a0fa5d12a74d982cc89508bd596d95c7bda4e60b58d982384a`.

Raw closed candle arrays contain 15m/30m/1h **2,600/1,300/650** bars. All timestamps are ordered and unique; zero duplicate timestamps, interval gaps or invalid OHLCV/negative volume after numeric parsing. These are historical arrays, not prospective forward sample counts. Historical-only recovery is explicitly marked `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`.

## Classic Macro-Off #407 observation

Actual `forward_observation.json`: 15m bull/bear **0/6**, 30m **0/6**, 1h **1/5**; threshold **5/7**. ADR14 **3,982.50 USDC**. ADR utilization: 15m/30m **43.7163%**, 1h **42.3101%**. All timeframes have no new EMA crossover and are blocked by `OUTSIDE_EU_US_SESSION` and `NO_NEW_EMA_CROSS`; no hypothetical direction or risk ladder. `sourceVerified=false`, `originalViprasolVerified=false`, `discordEligible=false`, `automaticTrading=false`.

## Scheduled daily paper audit

There are **19 successful main/event=schedule** daily audits (#7–#13, #15, #17, #20–#29); push-triggered #14/#16/#18/#19 and the November 21 push smoke are excluded. No scheduled daily-audit failure appears in the complete 1,227-run inventory. Latest is [daily #29 / 48440157938](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48440157938), successful schedule on main at 2026-12-10 00:29:19 UTC / 08:29:19 Manila.

Downloaded actual `btc-paper-audit-48440157938` ZIP (artifact **16351732326**, **2,801 B**). ZIP CRC and JSON parse passed; actual ZIP SHA-256 **`29f860b73dc98a538117e16b64ed441d647f9727ceb2ab1d4925df4a581b0924`** matches GitHub artifact metadata.

JSON: **17 read records**, **0 duplicate observations**. Ledger missing bars 15m/30m/1h **77/30/7**. Separate 24h coverage: observed **17/96, 17/48, 16/24**; unobserved **79/31/8**; coverage **17.71% / 35.42% / 66.67%**. Hypothetical candidates/open/closed/resolved **0/0/0/0**; trade list empty; all `performanceSufficient=false`. Illustrative fee assumption **7 bps one-way per side**, not measured fills. Schedule subreport records 17 successful scheduled captures, 0 failures, 0 incomplete, largest run-creation gap **127.12m**; 192 cron opportunities is a rough current-cron comparison and `exactMissedCronSlotsVerified=false`. Zero trades and sparse coverage are not profitability evidence. All performance/authorization flags remain false.

## Source, CI and safeguards

Main `.github/workflows/btc-forward-capture.yml` retains best-effort schedule above; `.github/workflows/btc-paper-audit.yml` schedules daily at `28 23 * * *` UTC. Main `research/classic_macro_off.py` retains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R; `classic_decision.py` keeps eight-factor Macro-On provenance gating separate. Macro-On's NQ1! restriction and experimental BTC-only Lab remain isolated.

No deterministic production source/test failure was found; #407's research tests passed. No production code, schedule, Pages, strategy settings, credentials, Discord alerts, wallet orders or trading permissions changed. PR #204's previous exact-head safety CI [#48468981357](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48468981357) passed for prior head `0e22a4cdac78c899588feb1aa4f3484febce7918`; this new documentation commit requires its own CI and is not yet CI-verified. Profitability and original Pine parity remain unverified.
