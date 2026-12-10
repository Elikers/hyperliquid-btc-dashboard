# December 10, 2026 — 16:59 Manila audit checkpoint

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Latest capture #409 [run 48508199954](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48508199954) is a completed successful main/`event=schedule` run created 2026-12-10 16:48:51 Manila. Its job completed successfully; all 16 listed job steps succeeded.

## Complete Actions inventory

Fetched all pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100`: **1,234 unique runs**, matching GitHub total_count. Events: **478 schedule, 447 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,219 success, 15 failure**. All 15 failures are non-scheduled (7 pull_request, 8 push); no scheduled failure in the inventory.

There are **403 successful main/event=schedule** runs named Capture BTC research candles, from first genuine schedule [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) (run #2) through #409. Across 402 intervals: min **38.05m**, median **60.10m**, P90 **102.60m**, P95 **125.72m**, max **164.67m**; **402/402** exceed 15 minutes and **202** exceed 60 minutes. Latest #408→#409 is **141m**. This is a severe observed cadence gap, not a recorded workflow failure or proof every cron event was delivered. The 15-minute objective remains unmet.

November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a **push** smoke with two observations, excluded from scheduled evidence.

## Capture #409 actual artifact integrity

Downloaded all four actual ZIP archives. Each passed ZIP CRC, JSON parsing, exact byte-size comparison and SHA-256 comparison against GitHub artifact metadata:

- Raw candles, artifact **16385242286**, **154,296 B**, SHA-256 `821c5ee365d00d21441169ecc776437bd9fb5b6350e40543e5a937bc43054d7c`.
- Historical-only, artifact **16384442427**, **4,820 B**, SHA-256 `75369dd62d14b77450677d533d63ee861d820b9331f176fcbd2d670a61748078`.
- Liquidity Lab, artifact **16384933505**, **735 B**, SHA-256 `76806e213fef0503f70928f918cf2e8eebadb4f74a8936ec6ac8f6a01171aa80`.
- Compact Classic evidence, artifact **16385408289**, **958 B**, SHA-256 `d4dc80b4726c03ce7c148523de5b62aa096494f896318d82782b9bf09113b09a`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**, ordered and unique, zero interval gaps, zero invalid OHLCV and zero negative volume. Cross-timeframe reconstruction reports 1,299 complete 30m groups and 649 complete 1h groups, one partial boundary in each and zero mismatches. Historical archive declares `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`.

## Classic Macro-Off #409

Separate `forward_observation.json` reports no raw EMA crossover and no candidate on all three frames. Scores (bull/bear): 15m **0/7**, 30m **0/7**, 1h **0/5**. ADR14 **3,982.50 USDC**; utilization 15m **62.93%**, 30m **59.46%**, 1h **51.50%**. 1h additionally blocked by `OUTSIDE_EU_US_SESSION`; all frames blocked by `NO_NEW_EMA_CROSS`. No hypothetical direction or risk ladder. Original Pine parity remains false.

## Daily paper audit #29 actual JSON

Latest scheduled daily audit remains [#29 / 48440157938](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48440157938); 19 successful main/event=schedule daily runs are present (#7–#13, #15, #17, #20–#29). The actual `btc-paper-audit-48440157938` ZIP (artifact **16351732326**, **2,801 B**) passed CRC and JSON parsing; SHA-256 `29f860b73dc98a538117e16b64ed441d647f9727ceb2ab1d4925df4a581b0924` matches artifact metadata.

JSON: **17 read records**, **0 duplicate observations**. Ledger missing bars 15m/30m/1h **77/30/7**. In the 24h window, unique bars **17/17/16** of expected **96/48/24**, unobserved **79/31/8**, coverage **17.71%/35.42%/66.67%**. Hypothetical candidates/open/closed/resolved **0/0/0/0**, empty trades array. Illustrative fee assumption **7 bps per side**, not measured execution. `performanceSufficient=false`, `profitableStrategyVerified=false`, `profitabilityClaimAllowed=false`, `originalViprasolVerified=false`, `discordEligible=false`, `automaticTrading=false`. Zero trades and sparse coverage are not profitability evidence.

## Source and safeguards

Inspected main `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, `research/classic_macro_off.py`, `research/classic_decision.py`, `research/adr_gate.py`, and `research/risk_ladder.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC and best-effort; daily audit cron remains `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor NQ1! provenance gating and experimental BTC Lab remain separate. No deterministic production code/test defect found; no production source, workflows, Pages, settings or permissions changed.

Next: verify daily #30 after its actual scheduled run; inspect capture #410; continue exact Pine parity research and investigate a dependable no-cost 15-minute collector. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability and original Viprasol parity remain unverified.
