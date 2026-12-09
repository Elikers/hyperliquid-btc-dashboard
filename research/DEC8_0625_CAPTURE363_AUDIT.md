# December 8, 2026 — 06:25 Manila audit

Main commit: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Actions inventory fetched at 06:25 Manila (2026-12-07 22:25 UTC), all 10 pages, 1,000 unique newest runs out of GitHub's 1,062 total; 62 outside window.

## Actions inventory and provenance

Events: 420 schedule, 333 pull_request, 247 push. Conclusions: 990 success, 10 failure. All 10 failures are non-scheduled: 7 pull_request safety checks, 2 push historical backtests, 1 push daily audit. No scheduled failure in the returned 1,000-run window.

There are 357 successful main-branch, event=schedule `Capture BTC research candles` runs from first genuine scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) through #363. The latest #363 is [run 47929166305](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47929166305), created 2026-12-07 22:00:05 UTC / Dec 8 06:00:05 Manila, on main SHA above. #362→#363 interval: 62.55 minutes. At 06:25 Manila #363 was about 25 minutes old; #364 was not in the retrieved inventory.

November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push-triggered smoke with only two observations, not scheduled evidence. Push and pull_request runs are excluded from prospective scheduled capture counts.

The 15-minute objective remains unmet. Main capture workflow is best-effort GitHub cron `7,12,22,27,37,42,52,57 * * * *` UTC. No 15-minute service guarantee is inferred.

## Capture #363 actual artifact inspection

Downloaded all four actual GitHub Actions ZIP archives. ZIP CRC passed, all JSON parsed, and local SHA-256 matched GitHub artifact metadata:

- Raw `btc-research-candles-47929166305`, artifact 16109371000, 154,069 bytes, SHA-256 `17919411e5d2004de4b6d77ee41bb09023b73bf97877dd272de8ba444648dc7b`.
- Historical-only artifact 16109026688, 4,817 bytes, SHA-256 `3f20c45f0f45ea5aaa7d3092d15e7f807f25ec2312cd29de90b9e305ec4a431c`.
- Liquidity Lab artifact 16109006673, 706 bytes, SHA-256 `1d1f5ec1bcd12b6b4ba8860886cdd80d9919381d88175fe3feb9cd488c6c282e`.
- Compact paper evidence artifact 16109460936, 891 bytes, SHA-256 `a03a080473287fa84c970b238c1bed9ad6d7fdc53a5a8336e063b9f14d2fd943`.

Raw closed candle JSON: 15m/30m/1h = 2,600/1,300/650. Each timeframe has unique ordered timestamps, zero interval gaps and zero invalid OHLCV/negative volume. Cross-timeframe reconstruction in the artifact passes: 1,300 complete 30m groups and 650 complete 1h groups, zero mismatches. Historical-only archive is separate and marked historical-only; not prospective evidence.

Classic Macro-Off evidence at capture time (2026-12-07 22:00:16.751 UTC): 15m bull/bear 5/1, 30m 5/0, 1h 4/1. All three have `rawCrossover=null`, `hypotheticalDirection=null`, reason `NO_NEW_EMA_CROSS`. ADR14 4,046.428571 USDC, utilization 70.679612%. No new Classic trade candidate or risk ladder. Macro-On remains blocked by unverified NQ1! provenance; BTC-only Lab remains a separate experiment.

## Scheduled daily paper audit

The retrieved Actions window contains 16 successful main/event=schedule daily audits, #7–#26. Four runs in the numerical #7–#26 range (#14, #16, #18, #19) were push-triggered and are not scheduled executions. The latest actual scheduled daily audit is #26 [run 47720147425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47720147425). Daily #27 is not yet due at this audit cutoff; configured cron is 23:28 UTC / 07:28 Manila on Dec 8.

Downloaded actual daily artifact 16017022981 (2,977 bytes). ZIP CRC and JSON parsing passed; SHA-256 matched metadata: `18d371c631b3cbcdd7f9fa902444c59a049913e1d00b806c87ee1a222fb0a6dc`.

JSON: 26 read records, 2 duplicate observations. In 24h coverage, observed unique bars 15m/30m/1h = 26/96, 25/48, 23/24; missing = 70/23/1; coverage = 27.08%/52.08%/95.83%. Ledger-specific missing = 67/21/0. Hypothetical candidates/open/closed/resolved = 0/0/0/0. Trades array empty. Illustrative transaction-cost assumption = 7 bps one-way per side, not measured execution. `performanceSufficient=false` for all timeframes; `profitableStrategyVerified=false`, `profitabilityClaimAllowed=false`, `originalViprasolVerified=false`, `discordEligible=false`, `automaticTrading=false`.

The two-observation push smoke #44898036259 is not scheduled evidence. Zero trades and incomplete coverage are not profitability evidence.

## Source and safeguards

Re-read main `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, `research/classic_macro_off.py` and `research/classic_decision.py`. Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Its code explicitly leaves Pine parity unverified (UTC Hyperliquid versus Pine VWAP/day boundaries, lower-timeframe security merge, ATR parity). Macro-On eight-factor provenance gate remains separate; no NQ1! substitution. BTC-only Lab remains experimental. No deterministic source/test defect found; no production code, scheduler, Pages or strategy settings changed.

## Documentation workflow

The existing PR #203 remains open at head `75eddfa9d45a3e3e438ad9be59e33f7ba444637c`. Its project-state documents are already very large (>850 KB each; PROJECT_STATE >1 MB), so this audit is added as a standalone report rather than attempting a risky Contents-API rewrite of those large files. PR #203 has not been merged. This report is committed to its documentation branch for review.

No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading were enabled. Profitability and original Viprasol Pine parity remain unverified.
