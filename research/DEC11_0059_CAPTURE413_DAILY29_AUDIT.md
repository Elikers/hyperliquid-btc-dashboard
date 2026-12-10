# December 11, 2026 — 00:59 Manila verified audit checkpoint

Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. This refresh is documentation-only on PR #204; main, Pages, source settings and production workflows remain unchanged.

## Complete GitHub Actions inventory

Fetched the requested `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100` endpoint across 13 pages and deduplicated all **1,247/1,247** runs. Event counts: **482 schedule, 456 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,232 success, 15 failure**. Failures: **7 pull_request and 8 push; zero schedule failures**. The run inventory is complete for this snapshot.

There are **407 successful main/event=schedule** `Capture BTC research candles` executions, #2–#413. The first genuine scheduled capture is [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a **push** smoke and is excluded from scheduled evidence. Across **406** consecutive intervals: minimum **38.05m**, median **60.13m**, P90 **104.30m**, P95 **125.72m**, maximum **164.67m**; **406/406** exceed 15 minutes and **206** exceed 60 minutes. Latest #412→#413 interval is about **104m22s**. At 00:59:51 Manila, #413 (created 23:44:49 Manila) was about **75m02s** old; #414 was absent. These are observed run-creation gaps, not proof of exact missed cron slots or failed workflow executions. The 15-minute objective remains unmet.

## Capture #413 — four actual archives verified

[Scheduled run #413 / 48584194301](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48584194301) is completed success, `event=schedule`, branch `main`, production SHA above. The capture job succeeded. Downloaded all four actual ZIPs; ZIP CRC and JSON parsing passed, archive byte sizes matched GitHub metadata, and computed SHA-256 matched GitHub artifact digests:

- Raw candles artifact **16421204707**, **154,268 B**, SHA-256 `7623b911a47e72c8498dd535fa278745edbf207f6927764c914e5280184b767e`.
- Historical-only artifact **16422582754**, **4,840 B**, SHA-256 `6b5c16f5839721b79ed093b62c6f55306ab680f69a0bab2ea89db804c5fb7d57`.
- Liquidity Lab artifact **16422497924**, **728 B**, SHA-256 `606792e5461ad043c8e02219a21258c88f802cdc61e64d6af3ab1218f527cd32`.
- Classic/paper evidence artifact **16421449388**, **921 B**, SHA-256 `659f76b0ae189caa1eb62d48e787b01676dcf4aa7a90028ccaeefad61e113762`.

Raw closed candle counts 15m/30m/1h: **2,600/1,300/650**. Independent numeric OHLCV checks found ordered unique timestamps, zero interval gaps, zero invalid OHLC and zero negative volume in all three frames. Cross-timeframe reconstruction: **1,300** complete 30m groups and **649 complete + 1 partial** 1h group, zero mismatches. The historical archive explicitly says `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`; it is not prospective evidence.

Classic Macro-Off #413: 15m bull/bear **0/6**, 30m **1/6**, 1h **0/7**; no new EMA9/21 crossover and no hypothetical direction/risk ladder. ADR14 **3,982.50 USDC**; 15m/30m utilization **78.59%**, 1h **73.67%**. Original Viprasol/Pine parity remains false. The separate eight-factor Macro-On result is blocked by unverified NQ1! provenance; BTC-only Lab remains experimental.

## Scheduled daily paper audit #29 — actual JSON rechecked

The full inventory contains **19 successful main/event=schedule** daily audits (#7–#29). Latest remains [#29 / 48440157938](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48440157938). The actual `btc-paper-audit-48440157938` ZIP (artifact **16351732326**, **2,801 B**) was downloaded again; CRC passed, JSON parsed, and SHA-256 `29f860b73dc98a538117e16b64ed441d647f9727ceb2ab1d4925df4a581b0924` matched GitHub metadata.

JSON reports **17 read records**, **0 duplicate observations**. Unique 24h coverage: 15m **17/96** (79 unobserved; 17.71%), 30m **17/48** (31 unobserved; 35.42%), 1h **16/24** (8 unobserved; 66.67%). Ledger-specific missing counters are **77/30/7**; they differ from the 24h coverage counters because their inclusion boundaries differ. Hypothetical candidates/open/closed/resolved: **0/0/0/0**, trades array empty. The 7 bps per-side fee is illustrative, not measured execution cost. `performanceSufficient=false`, `profitableStrategyVerified=false`, `originalViprasolVerified=false`, `discordEligible=false`, `automaticTrading=false`, `profitabilityClaimAllowed=false`. Zero trades and incomplete observations are not profitability evidence.

Daily #30 is not yet due at this cutoff; workflow cron is 23:28 UTC / 07:28 Manila on December 11.

## Source, parity and safeguards

Inspected main capture and daily-audit workflows, `research/classic_macro_off.py`, `classic_decision.py`, ADR gate and risk ladder. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC (best-effort). Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Outstanding parity includes TradingView VWAP/session anchoring, HTF RSI/security merging, DMI/ADX initialization and ATR warmup. Macro-On eight-factor and Lab remain separate. No reproducible production source/test failure was established; no production code, cron, Pages, credentials, Discord alerts, wallet orders or trading permissions changed.

The prior PR #204 head `4f3ecbdd2e04e092318cc5e3d04951e69be073ac` has exact-head research-safety CI success [#48587564031](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48587564031). This new documentation commit requires its own CI result before it can be called verified.

