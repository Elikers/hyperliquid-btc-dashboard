# December 10, 2026 — 23:59 Manila audit



# December 10, 2026 — 23:59 Manila autonomous audit

Fresh audit cutoff: **2026-12-10 23:59:51 Manila (15:59:51 UTC)**. Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; the live main SHA was fetched from GitHub. This is a documentation-only checkpoint on the existing open PR #204. Main, Pages, production workflows, strategy settings and permissions are unchanged.

## Complete Actions inventory

Fetched all 13 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`; GitHub reported **1,246** and all **1,246 unique** runs were retrieved. Events: **482 schedule, 455 pull_request, 307 push, 2 workflow_dispatch**. Outcomes at snapshot: **1,231 success, 15 failure**. All 15 failures are non-scheduled: 11 pull_request and 4 push; zero scheduled failures. The first genuine scheduled capture remains [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push-triggered daily-audit smoke, not scheduled evidence.

There are **407 successful main/event=schedule Capture BTC research candles** runs (#2–#413). All **406/406** consecutive intervals exceed 15 minutes; minimum **38.05m**, median **60.17m**, maximum **164.67m**, with **206** intervals over 60 minutes. Latest #412→#413 interval: **104.37m**. Latest #413 [48584194301](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48584194301) was created 2026-12-10 15:44:49 UTC / 23:44:49 Manila; at cutoff it was 15m02s old and #414 was not present. These are observed run gaps, not confirmed failed cron executions. The configured eight best-effort cron opportunities/hour do not provide a dependable 15-minute collector.

## Capture #413 actual archive integrity

Run #413 completed successfully on main, event=schedule, production SHA. All four actual ZIPs were downloaded and passed ZIP CRC and JSON parsing; computed SHA-256 matched GitHub artifact metadata:

- Raw candles, artifact **16421204707**, **154,268 B**, SHA-256 `7623b911a47e72c8498dd535fa278745edbf207f6927764c914e5280184b767e`.
- Historical-only, artifact **16422582754**, **4,840 B**, SHA-256 `6b5c16f5839721b79ed093b62c6f55306ab680f69a0bab2ea89db804c5fb7d57`.
- Liquidity Lab, artifact **16422497924**, **728 B**, SHA-256 `606792e5461ad043c8e02219a21258c88f802cdc61e64d6af3ab1218f527cd32`.
- Classic evidence, artifact **16421449388**, **921 B**, SHA-256 `659f76b0ae189caa1eb62d48e787b01676dcf4aa7a90028ccaeefad61e113762`.

Raw candles: 15m/30m/1h **2,600/1,300/650**; all timestamps ordered and unique, zero interval gaps, zero invalid OHLCV/negative volume. Cross-timeframe reconstruction passed: 30m 1,300 complete groups; 1h 649 complete plus one partial boundary; zero mismatches. Historical-only recovered bars are not prospective evidence.

Classic Macro-Off #413: 15m bull/bear **0/6**, 30m **1/6**, 1h **0/7**; ADR14 **3,982.50 USDC**. No new EMA9/21 crossover; no direction or risk ladder. The artifact explicitly keeps original Viprasol verification false. Macro-On eight-factor provenance gate and BTC-only Lab remain separate.

## Scheduled daily paper audit #29

The full inventory contains **19 successful main/event=schedule** daily audits (#7–#29); push-triggered run #1 is excluded. Latest [daily #29 / 48440157938](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48440157938) completed successfully on main. Its actual `btc-paper-audit-48440157938` ZIP (artifact **16351732326**, **2,801 B**) passed CRC and JSON parsing; SHA-256 `29f860b73dc98a538117e16b64ed441d647f9727ceb2ab1d4925df4a581b0924` matches GitHub metadata.

JSON: **17 read records**, **0 duplicate observations**. Unique 24h bars 15m/30m/1h **17/17/16** of expected **96/48/24**; unobserved **79/31/8**, coverage **17.71%/35.42%/66.67%**. Ledger missing counters **77/30/7**; internal missing **77/30/7** and trailing unobserved **2/1/1** respectively. Hypothetical candidates/open/closed/resolved **0/0/0/0**; trades array empty; performanceSufficient false for all timeframes. Illustrative cost assumption **7 bps one-way per side**, not measured execution. Replay retains deduplication, causal later-candle-open entry, stop-first same-bar handling, adverse stop-gap pricing, later-bar TP1 breakeven and DATA_GAP restrictions. All original parity, profitability, Discord and automatic-trading flags false. Zero trades and sparse sampling do not establish profitability.

## Source and safeguards

Re-read main capture and daily-audit workflows, `research/classic_macro_off.py` and `research/classic_decision.py`. Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R; Pine parity remains unverified (UTC VWAP/session, lower-timeframe security merge, DMI/ADX initialization, ATR warmup). Macro-On's eight-factor/NQ1! provenance gate and experimental Lab remain distinct. No deterministic source/test defect was established; no source, workflow, cron, Pages, strategy setting, secret, Discord alert, wallet or trading permission changed. Profitability remains unverified.
