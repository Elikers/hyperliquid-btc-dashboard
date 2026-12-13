# Full Actions audit and capture #351 revalidation — 2026-12-07 16:45 Manila



# December 7, 2026 — Full Actions inventory and capture #351 re-audit (16:45 Manila)

Main at audit cutoff: `69f9ed982dae2f68ba2123be364dac11873d8e6e` (PR #196 merge). The latest capture remains #351 [run 47776658974](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47776658974), main/event=schedule/success, source SHA `df27c28aecaca82180952a4c114841c918660535`. Main's post-merge research-safety run #587 [47778828583](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47778828583) is **push/success**, not a scheduled capture. No #352 existed in the 1,000-run API window at 16:45 Manila; #351 was 43.4 minutes old.

## Complete Actions API page-window audit

Fetched all 10 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reports `total_count=1031`; the 1,000-item page window was deduplicated to **1,000**. Events: **408 schedule, 320 pull_request, 272 push**. Conclusions: **987 success, 13 failure**. All 13 failures are non-scheduled: **7 pull_request and 6 push**; zero scheduled failures in this returned window. Failures include the Nov 21 push daily-audit smoke #44897739711, two push historical-backtest runs, and older push/PR research-safety checks. The 31 runs outside the returned page window are not counted.

There are **345 successful main/event=schedule Capture BTC research candles** runs in the returned window, from first genuine scheduled capture #2 [44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) through #351. Across 344 intervals: min **38.05m**, median **59.18m**, P90 **102.20m**, P95 **128.32m**, max **164.67m**; **344/344** exceed 15 minutes and **158** exceed 60 minutes. Latest #350→#351 interval was **105m38s** (06:16:01Z→08:01:39Z). This definitively fails the 15-minute capture objective despite zero scheduled failures in the returned window. GitHub schedule dispatch is best-effort; no cron change was made.

The Nov 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a **push** smoke with only two observed bars, not scheduled evidence. The first genuine scheduled capture is #44897289838. The old daily audit push failure #44897739711 is likewise not a scheduled failure.

## Capture #351 actual artifact revalidation

Run #351 [47776658974](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47776658974) job `capture` and all 16 listed steps succeeded, including pre-sampling research checks, closed candle collection, factor evaluation, Classic/Lab/historical generation and all uploads. All four actual ZIPs were downloaded again; ZIP CRC passed, every JSON member parsed, and independently calculated SHA-256 matched GitHub artifact metadata:
- Raw candles ID 16040548225, **154,130 B**, `ef5a8d4843601d4549adf79418d1f7cae39aae7ecb9a0af29a50e0f28eb47c22`.
- Classic evidence ID 16041335408, **914 B**, `bf62a6db1f7f1616863d2dd219a940aa615dd283c1f1bed1bf5280909bdc711c`.
- Liquidity Lab ID 16040124923, **712 B**, `e1701d2c678c2dfa239d6cecff0fa52021288babf0232e00fcea28e35b0df1c2`.
- Historical-only ID 16041235756, **4,813 B**, `3ca5020b84b58debcd50482b0dc5da70f42d01180512cf66f34a34e790e53e53`.

Closed candles 15m/30m/1h = **2,600/1,300/650**; each timeframe has ordered timestamps, zero duplicate timestamps, zero interval gaps, no invalid OHLCV and no negative volume. Reconstructed from 15m: **1,300 complete 30m** and **650 complete 1h** groups; zero OHLCV mismatches. Historical archive remains historical-only and is not forward evidence.

Classic Macro-Off evidence: bull/bear 15m **4/2**, 30m **6/0**, 1h **6/0**; ADR14 **4,046.4286 USDC**, utilization **63.9576%**. No raw EMA9/21 crossover; all frames blocked by outside-session and no-new-cross. No hypothetical direction or risk ladder. Preserve EMA9/21, seven factors/5-of-7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and BTC-only experimental Lab remain separate. Original Pine parity is unverified.

## Latest scheduled daily paper audit #26

Full Actions inventory still identifies #26 [run 47720147425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47720147425) as latest completed main/event=schedule daily audit; 16 such scheduled audit runs are in the 1,000-run window. Actual artifact ID 16017022981, **2,977 B**, SHA-256 `18d371c631b3cbcdd7f9fa902444c59a049913e1d00b806c87ee1a222fb0a6dc`; downloaded again, ZIP CRC and JSON parsing passed and hash matches metadata.

JSON: **26 read records**, **2 duplicate observations**; unique ledger bars 15m/30m/1h **26/26/24**, ledger missing **67/21/0**. Separate 24h coverage: 15m **26/96** (70 missing: 67 internal, 3 trailing); 30m **25/48** (23 missing: 2 leading, 19 internal, 2 trailing); 1h **23/24** (1 trailing). Candidates **0**, open **0**, closed/resolved **0**, trades array empty, performanceSufficient=false. Fee assumption **7 bps one-way per side** on entry plus exit notional is illustrative, not measured. Causal later-candle entry, deduplication, stop-first same-bar, adverse stop-gap, TP1-to-breakeven and gap restrictions remain documented. No profitability inference is valid. Daily #27 is not due until **2026-12-08 07:28 Manila** (2026-12-07 23:28Z).

## Source and safety

Re-read the four required project documents and inspected main's `classic_macro_off.py`, `classic_decision.py`, `factors.py`, `adr_gate.py`, `risk_ladder.py` and `pine_parity_gate.py`. Current code retains the requested seven-factor Macro-Off denominator, 5/7 threshold, EMA9/21 new-cross gate, ADR14 and ATR-based risk ladder; exact TradingView Pine parity remains unverified due to VWAP/session anchoring, ADR day boundary, HTF RSI/security merge, DMI/ADX initialization and ATR warmup. Macro-On and Lab remain separate. No deterministic source/test defect was found; no production code, cron, Pages, source settings, permissions or secrets changed. No paid feed, live Discord alert, wallet order, automatic trading or profitability claim.
