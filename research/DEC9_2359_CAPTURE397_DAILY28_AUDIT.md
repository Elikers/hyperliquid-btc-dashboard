# December 9, 2026 — 23:59 Manila full Actions and artifact audit



# December 9, 2026 — 23:59 Manila autonomous audit update

This section supersedes the earlier December 8 / capture #359 status above. Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`.

## Full Actions inventory and trigger classification

Fetched all 12 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: GitHub reports **1,190** and all **1,190 unique runs** were inspected. Events: **462 schedule, 419 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,175 success, 15 failure**. All 15 failures are non-scheduled (**7 pull_request, 8 push**); no scheduled failure appears in this inventory.

There are **391 successful main/event=schedule** capture runs among 396 total capture workflow executions. Across **390 consecutive scheduled intervals**, minimum **38.05m**, median **59.87m**, maximum **164.67m**; **390/390 exceed 15m**, and **191 exceed 60m**. Latest is capture #397 [48334996204](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48334996204), created 2026-12-09 23:20:14 Manila, schedule/main/success on the production SHA. The 15-minute objective remains unmet.

Daily audit inventory: **18 successful main/event=schedule runs (#7–#13, #15, #17, #20–#28)**, zero scheduled failures. Runs #14, #16, #18 and #19 are push-triggered and excluded. The November 21 #44898036259 is a successful **push** smoke, not scheduled evidence; #44897289838 remains the first genuine scheduled capture.

## Capture #397 actual archives

Run #397 produced four unexpired artifacts, all downloaded and independently checked. ZIP CRC passed, JSON parsed, actual byte sizes matched GitHub metadata and computed SHA-256 matched each artifact digest:

- Raw `btc-research-candles-48334996204`, artifact **16300489495**, **154,162 B**, SHA-256 `82d5b9bbb6230b9afe661b483a8b210dfb32780624068673cd4d05ca05141e00`.
- Historical-only `btc-historical-candles-48334996204`, artifact **16300264812**, **4,712 B**, SHA-256 `1c21bac7d6b756ff6094d555783f6ed7d5fbf27e6dc1a29bbc975164ab62571a`.
- Liquidity Lab `btc-liquidity-forward-48334996204`, artifact **16300930418**, **723 B**, SHA-256 `2712eaae7fe8c12219566245600e114424f582325a69415553ab0e366f68654f`.
- Classic paper evidence `btc-paper-evidence-48334996204`, artifact **16300484572**, **917 B**, SHA-256 `e7cef5c7fa678f57ed5cbe4121e3456cd82d2034c0faa38534f87d7bd8008333`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**, ordered and unique, zero interval gaps, invalid OHLCV or negative volume. Reconstructed from 15m: **1,299 complete 30m groups and one partial boundary; 649 complete 1h groups and one partial boundary; zero mismatches**. Historical-only archive is explicitly not forward evidence.

Classic Macro-Off #397: 15m bull/bear **6/1**, 30m **7/0**, 1h **7/0**; no new EMA9/21 crossover on any timeframe. ADR14 **3,916.14 USDC**, utilization **100.3028%**. ADR exhaustion and no-new-cross gates block candidates. No entry or risk ladder was created.

## Actual scheduled daily audit artifacts #27 and #28

Both genuine scheduled JSON ZIPs were downloaded and independently verified against GitHub metadata:

- #27 [47951893541](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47951893541), artifact **16119761513**, **3,237 B**, SHA-256 `3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0`.
- #28 [48195253198](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48195253198), artifact **16232692305**, **3,350 B**, SHA-256 `c1480afa51f6f5b5c7180dce6a3f96ba6c8f0b2895ae644290cb0789236cc59f`.

Both passed ZIP CRC and JSON parsing. #27: **20 read records**, **1 duplicate**; unique bars 15m/30m/1h **20/20/19**, missing **71/26/5**, coverage **20.83%/41.67%/79.17%**. Two LONG candidates (15m one forward bar; 30m two forward bars) both ended unresolved `DATA_GAP`; no closed trades.

#28: **22 read records**, **0 duplicates**; unique bars **22/22/22**, missing **69/24/1**, coverage **22/96 (22.92%)/22/48 (45.83%)/22/24 (91.67%)**. One 15m LONG unresolved `DATA_GAP` after one forward bar; one 1h SHORT resolved `SL` after two forward bars, **-1.0000R gross / -1.0732236R illustrative net**. 30m had no candidate. Both reports assume **7 bps one-way per side**, not measured fees. All performance sufficiency, original Viprasol, profitable strategy, Discord and automatic trading flags remain false. Two forward bars or zero trades are not profitability evidence. Daily #29 had not yet run by this cutoff.

## Source and parity review

Reviewed current-main `research/classic_macro_off.py`, `classic_decision.py`, `forward_observation.py`, `risk_ladder.py` and the capture workflow. Macro-Off explicitly disables the macro factor, scores seven factors with minimum 5/7, retains ADR14 and the EMA crossover gates, and uses the ATR risk ladder. The 8-factor Macro-On path remains separate and NQ1!-provenance-blocked; BTC-only Lab remains separate. Original Viprasol parity remains unverified, including VWAP/session anchoring, HTF RSI merge, DMI/ADX initialization and ATR warmup. No reproducible current-main code/test defect justified production edits. Main, Pages, workflow schedule, strategy settings and permissions remain unchanged.

## Documentation PR

PR #204 remains open and unmerged. Its current head `5cb17001245ab0ace24684ecd92f1dc6bc1fb6d9` passed the exact-head `Verify research safety` run [#48331207762](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48331207762) with event=pull_request. This audit update is being added to the same documentation-only PR; its new head requires a fresh CI result before merge.

No paid feeds, secrets, live Discord trading alerts, wallet orders or automatic trading.
