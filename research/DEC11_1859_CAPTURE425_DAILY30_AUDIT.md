# December 11, 2026 — 18:59 Manila verified capture #425 checkpoint

Production `main` remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. This checkpoint is documentation-only on the existing PR #205 branch; production source, Pages and cron are unchanged.

## Actions inventory and provenance

Retrieved all 13 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: **1,294 unique runs**. Event totals: **498 schedule, 487 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,279 success, 15 failure**. All 15 failures are non-scheduled: **7 pull_request and 8 push**, zero scheduled failures. The 13 older failures include PR research-safety checks, push research-safety checks, historical backtests, one push daily-audit smoke and two Pages deployment attempts; the two latest-window failures are one PR safety check and one push historical backtest. November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a **push** smoke, not scheduled evidence. First genuine scheduled capture is [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838).

There are **419 successful main/event=schedule** `Capture BTC research candles` runs through #425. Successful run numbers absent: **#16, #18, #21, #196, #280**; these are gaps in the successful sequence, not assumed failed runs. All observed consecutive intervals exceed 15 minutes. For the latest fully retrieved 302-interval segment (#121–#425): min **38.05m**, median **62.48m**, P90 **113.37m**, P95 **132.38m**, max **164.67m**; 172 exceed 60m. Latest #424→#425 gap is **101.28m**. The 15-minute target remains unmet; the current eight-opportunity UTC cron is best-effort, not a guaranteed collector.

## Capture #425 actual artifacts

[Capture #425 / run 48762729963](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48762729963) is main/event=schedule/success, created 2026-12-11 10:20:40 UTC / 18:20:40 Manila, on production SHA above. All 16 job steps passed, including pre-sampling compileall/unit tests, collection, evidence generation and uploads.

Downloaded all four actual ZIPs; each passed ZIP CRC, JSON parsing and local SHA-256 comparison with GitHub artifact metadata:

- Raw candles artifact **16510803829**, **154,115 B**, SHA-256 `f2093a954e1cbc8f860fcbc7cd67d3df15bae645a82504f7c8d10c90e964454e`.
- Historical-only artifact **16511621036**, **4,740 B**, SHA-256 `d2e8de42da8ab166f92358a24633293d0434c4d5b459832c6868cf42d8cc36aa`.
- Liquidity Lab artifact **16511606019**, **725 B**, SHA-256 `906c904abb07f5520ef9dab78c5e5d5c4dbd339654f6449574ccf1e27921bd4b`.
- Compact Classic evidence artifact **16511795853**, **903 B**, SHA-256 `2eb0c7fb478a417f58b8125404bce3cfdc741d127f3c7f8f7d2e5b96ce0ed345`.

Raw closed bars are 15m/30m/1h **2,600/1,300/650**; timestamps are unique, ordered and interval-contiguous, with zero invalid OHLCV/negative volume. Cross-timeframe reconstruction passes: 1,299 complete 30m groups and 649 complete 1h groups, one partial boundary each, zero mismatches. Historical archive marks `historicalOnly=true`, `recoveredCandlesAreForwardObservations=false` and `profitabilityClaimAllowed=false`.

Classic Macro-Off #425: 15m bull/bear **6/1**, 30m **4/2**, 1h **4/2**, denominator **7**, threshold **5**. No new EMA9/21 crossover on any timeframe, no hypothetical direction or risk ladder. ADR14 **4,124.3571 USDC**, utilization **31.1564%**. Original Viprasol parity remains false.

## Scheduled daily paper audit #30

There are **20 successful genuine main/event=schedule** daily audits, #7–#30 (run-number gaps and push-triggered runs are excluded). Latest remains [#30 / 48682079731](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48682079731). Re-downloaded actual artifact **16473215272**, **2,717 B**; ZIP CRC and JSON parsing passed, SHA-256 `6c789692491693b8e8fa502e18e7492559c23761acafe05a1fa731c0d269fac1` matched GitHub metadata.

JSON: **15 read records**, **0 duplicate observations**. 24h closed-bar coverage: 15m **15/96** (81 unobserved, 15.625%), 30m **15/48** (33 unobserved, 31.25%), 1h **15/24** (9 unobserved, 62.5%). Ledger-specific missing counts **78/32/9** use different inclusion boundaries. Hypothetical candidates/open/closed/resolved **0/0/0/0**. Illustrative fee hypothesis **7 bps per side**, not measured execution. All `performanceSufficient`, `profitableStrategyVerified`, `profitabilityClaimAllowed`, original-parity, Discord and automatic-trading flags remain false. Schedule audit reports 15 successful observations against 192 current-cron opportunities over its 24h window, largest run-creation gap **140.98m**; exact missed cron slots are not verified. Zero trades and sparse observations are not profitability evidence. Daily #31 is not yet due (configured 23:28 UTC / 07:28 Manila).

## Source and safeguards

Re-read the four required main documents and inspected current capture/daily workflows plus Classic Macro-Off and decision code. Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On's separate eight-factor/NQ1! provenance gate and experimental BTC Lab remain isolated. Remaining independent Pine parity work: VWAP/session boundaries, HTF RSI merge, DMI/ADX initialization, ATR warmup and authenticated original-reference comparison. No deterministic production source/test defect was found in the verified scheduled jobs; no speculative source change was made. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.
