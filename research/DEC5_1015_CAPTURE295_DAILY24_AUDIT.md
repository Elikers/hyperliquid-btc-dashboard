# Capture #295 and daily #24 fresh connected-GitHub audit

Audit cutoff: 2026-12-05 10:15 Manila / 2026-12-05 02:15 UTC. Repository main remains `d458ddf1de95236e078b848e6da6a1c5119f9ce2`; latest commit is signed/verified and dates 2026-12-03 15:44:29Z. The current Actions API endpoint was retrieved with all nine pages: 856 unique runs (343 schedule, 268 push, 243 pull_request, 2 workflow_dispatch). There were 15 failed executions: 8 push and 7 pull_request; zero scheduled failures. Counts are across all workflows, not just the two target workflows.

## Provenance and target workflow counts

- Capture BTC research candles: 289 successful main/event=schedule runs, latest #295. There are also five successful push-triggered capture runs; they are not scheduled observations.
- BTC paper research daily audit: 14 successful main/event=schedule runs (#7-#13, #15, #17, #20-#24); nine successful push-triggered runs and one failed push-triggered run. Push and pull_request do not count as scheduled evidence.
- Historical provenance: #44898036259 is the 2026-11-21 push smoke with only two observations, not a scheduled daily audit. #44897289838 is the first genuine scheduled capture. #44897739711 is a failed push daily audit, not a scheduled failure.

## Capture #295

[GitHub run #47465193257](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47465193257) is main / event=schedule / success, created 2026-12-05 02:03:23Z and completed 02:03:36Z on main SHA `d458ddf1de95236e078b848e6da6a1c5119f9ce2`. All 16 job steps passed, including compile/test gate, public closed-candle collection, Classic evaluation, compact paper evidence, isolated Lab observation, historical-only archive and uploads. Job log confirms 319 tests passed in 0.475s.

All four actual artifacts were downloaded. Each ZIP passed CRC testing; each archive SHA-256 matched the GitHub artifact digest; all JSON members parsed:
- Raw `btc-research-candles-47465193257`: artifact 15909490186, 153,367 bytes, SHA-256 `9679d3d6bacfff4b585f13934237d84024b4711c555eb0d14e6305762359c65d`.
- Historical-only `btc-historical-candles-47465193257`: artifact 15909325346, 4,979 bytes, SHA-256 `9868f451f76fe1e006d0433c559c4fc54508ebbe5dffba1cda7ee355b1f3bbc9`.
- Liquidity Lab `btc-liquidity-forward-47465193257`: artifact 15909090623, 710 bytes, SHA-256 `55c7163cac023f7cf27268e1a9a9621efeb24697fd3f4ad7f1870d37476d1b22`.
- Compact Classic forward `btc-paper-evidence-47465193257`: artifact 15908915759, 900 bytes, SHA-256 `de66559f417e3ab952396b0835e9cccfa56aae56235bffbf17c1ec9ad84c7e01`.

Raw closed candles: 15m/30m/1h = 2,600/1,300/650; zero duplicate timestamps, step gaps or invalid OHLCV. Independent 15m-to-30m/1h reconstruction matched all 1,300 complete 30m and 650 complete hourly groups with zero OHLCV/volume mismatches. Historical-only recovery remains excluded from prospective evidence.

Capture run-creation cadence across 289 scheduled successes (288 intervals): minimum 38.867m, median 59.750m, P90 110.967m, P95 132.383m, maximum 164.667m; 288/288 intervals exceed 15m and 138 exceed 60m. Latest #294→#295 interval was 91.567m. These are run-creation intervals, not an exact count of missed cron slots. The configured schedule `7,12,22,27,37,42,52,57 * * * *` UTC is best-effort, not a guaranteed 15-minute collector.

## Daily paper audit #24

[GitHub run #47453259950](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47453259950) is a genuine main/event=schedule/success run, created 2026-12-05 00:17:18Z. Its actual `btc-paper-audit-47453259950` archive (artifact 15903032136, 2,866 bytes) was downloaded; ZIP CRC passed, SHA-256 matched GitHub metadata (`74c7d26c94b241be84ada6b839e63c4ea2f51ee31be6011d57ae6b62fe14d7b6`) and JSON parsed.

- 21 read records; zero duplicate observations.
- Expected 96/48/24 closed bars for 15m/30m/1h; unique observed 21/21/20; total unobserved 75/27/4; coverage 21.875%/43.75%/83.333%.
- Internal missing bars 72/26/2; leading 0/0/1; trailing 3/1/1. (The JSON's per-ledger `missingClosedBars` is internal gaps only: 72/26/3.)
- No hypothetical candidates, open trades, closed trades or resolved outcomes; `trades=[]`; all per-timeframe performance sufficiency flags false.
- Fee assumption remains 7 bps one-way per side, illustrative, not measured execution cost.
- The embedded 24h schedule report sampled 21 successful scheduled runs and reported a 139.7-minute largest run-creation gap. Its 192-opportunity denominator applies the current cron across the whole window and explicitly warns this can mislead across cron changes; exact missed cron slots are not verified. Its latest sampled capture was #293 because #294/#295 occurred after that audit window.

## Classic Macro-Off and separation

Capture #295 compact Classic forward evidence: bull/bear scores 0/6 (15m), 0/6 (30m), 0/7 (1h); no new EMA9/21 crossover. ADR14 3,988 USDC; current UTC-day range utilization 71.7402%. All timeframes blocked by `OUTSIDE_EU_US_SESSION` and `NO_NEW_EMA_CROSS`; no candidate or risk ladder was generated. Original configuration remains EMA9/21, seven factors with minimum 5/7, ADR14, ATR14×1.5, 1R/2R/3R.

Main source modules `classic_macro_off.py`, `factors.py`, `classic_decision.py`, `adr_gate.py`, `risk_ladder.py`, and `forward_paper_ledger.py` were inspected. The capture workflow runs compileall and the 319-test suite before sampling; daily workflow also runs compileall/tests before its read-only GitHub artifact collection. No deterministic source/test defect was identified for a safe code repair. Exact Pine EMA/factor/session/VWAP/security merge/ATR parity remains unverified. Macro-On eight-factor remains separate and blocked by unverified NQ1!/TradingView provenance; BTC-only Lab remains a separate experimental model. Original settings unchanged.

## CI and boundaries

PR #158 remains open and unmerged. Its exact head `9e5ed5955999f37d6cd9134b070a7a4116575f01` passed research-safety CI [#47460480177](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47460480177); this is pull_request CI, not a scheduled capture. This audit documentation is being added to the existing PR branch, so a new CI run must complete for the updated head before it can be considered verified. Main remains unchanged.

No production source, workflow, cron, Pages asset or original indicator setting changed. No paid feed, secret, live Discord alert, wallet order, automatic trading or profitability claim introduced. Sparse observations and zero trades do not establish profitability or lack thereof.
