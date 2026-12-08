# December 8, 2026 — 09:42 Manila autonomous audit

Main inspected: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Latest successful scheduled capture: #366 / run [47960873576](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47960873576), created 2026-12-08 01:14:36 UTC / 09:14:36 Manila, branch main, event=schedule. All 16 capture job steps passed. #365 / 47949673123 was created 08:00:09 Manila; #365→#366 interval **74m27s**. At the 09:42:21 Manila cutoff, #366 was 27m45s old. The 15-minute target remains unmet.

## Actions API inventory

Fetched all ten pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reports **1,079** total; **1,000 unique** runs inspected and **79** fall outside the returned window. Event counts: **426 schedule, 341 pull_request, 233 push**. Outcomes: **991 success, 9 failure**; all nine failures are non-scheduled (**7 pull_request, 2 push**), with zero scheduled failures in this returned window. The two push failures are historical-backtest runs; PR failures are research-safety checks. No scheduled capture or daily-audit failure appears in the returned 1,000.

There are **360 successful main/event=schedule** `Capture BTC research candles` executions in the returned window, from first genuine scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) through #366. Across **359** consecutive intervals: minimum **38.05m**, median **59.30m**, P90 **101.58m**, P95 **128.32m**, maximum **164.67m**; **359/359** exceed 15m and **169** exceed 60m. This is clear evidence that the current GitHub schedule is not a 15-minute collection service.

November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) was separately fetched and confirmed as a successful **push** run of `BTC paper research daily audit`, not a schedule execution. The first genuine scheduled capture is [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). Push and pull_request runs are excluded from all scheduled counts.

## Capture #366 actual artifact integrity

Downloaded all four actual ZIPs from run #366. Every ZIP CRC passed; all JSON parsed; calculated archive SHA-256 matched the GitHub artifact metadata:

- Raw candles `btc-research-candles-47960873576`, artifact **16123321894**, **154,186 B**, SHA-256 `e9b684ac5e91cc6df61b8287d68681e94d0a46099b1019c6994eaa89fa59f729`.
- Historical-only `btc-historical-candles-47960873576`, artifact **16121889323**, **4,815 B**, SHA-256 `8a57f718c7d0b8fa58c3e6881de673db2e207d39494aaac305b3525cfe607355`.
- Compact Classic evidence `btc-paper-evidence-47960873576`, artifact **16123167087**, **918 B**, SHA-256 `4dd71eee1f143c08acedf491da8f6c001ff2b227cdb4c90d6510237a1400d644`.
- Liquidity Lab `btc-liquidity-forward-47960873576`, artifact **16123626161**, **712 B**, SHA-256 `db3dd82b77d9b9f6b88bfcec474ef7f017770040c417b163a9e840749a4556d2`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**. Independently checked timestamp uniqueness, order, exact interval continuity and OHLCV bounds: zero duplicates, gaps or invalid OHLCV for each timeframe. Historical recovery is a separate archive and is not prospective evidence.

## Classic Macro-Off #366

- 15m: bull/bear **1/5**, no new crossover.
- 30m: bull/bear **0/5**, raw EMA crossover **SHORT**, but blocked by `OUTSIDE_EU_US_SESSION`.
- 1h: bull/bear **1/5**, no new crossover.
- ADR14 **3,948.2857 USDC**, utilization **18.9449%**, 14 complete closed UTC days.

No hypothetical direction or risk ladder was authorized. Macro-Off source remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. The current implementation explicitly says factor-computation parity, Pine VWAP/session boundaries, lower-timeframe security merge and ATR parity are not certified. Macro-On eight-factor remains separately gated by NQ1! provenance; BTC-only Lab remains separate.

## Scheduled daily paper audit #27

[Run #27 / 47951893541](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47951893541) is a genuine main/event=schedule success at 2026-12-08 00:14:20 UTC / 08:14:20 Manila. All nine audit job steps passed. Downloaded actual artifact `btc-paper-audit-47951893541`, ID **16119761513**, **3,237 B**; CRC passed, JSON parsed, and SHA-256 **3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0** matched GitHub metadata.

- Read records **20**; duplicate observations **1**.
- 24h unique closed-bar coverage: 15m **20/96** (76 missing; 20.83%), 30m **20/48** (28 missing; 41.67%), 1h **19/24** (5 missing; 79.17%).
- Ledger-specific missing bars: **71 / 26 / 5** (15m/30m/1h).
- Hypothetical candidates: **2**; 15m LONG **1** and 30m LONG **1**; both unresolved **DATA_GAP**; open/unresolved **2**, closed/resolved **0**, no realized R. The 15m candidate had one forward bar observed; 30m had two. Neither has an exit or a measured outcome.
- Illustrative cost assumption: **7 bps one-way per side**, not measured execution.

Replay assumptions include first-observation deduplication, causal later-candle-open entry (pre-observation opens excluded), ATR14×1.5 risk distance re-anchored to executable entry, uninterrupted future bars required for resolution, stop-first same-bar handling, adverse stop-gap pricing, TP1-to-breakeven on later bars and DATA_GAP quarantine. `performanceSufficient=false` for all frames; `originalViprasolVerified=false`, `profitableStrategyVerified=false`, `profitabilityClaimAllowed=false`, `discordEligible=false`, `automaticTrading=false`. Two unresolved candidates are not wins, losses or profitability evidence.

The fresh 1,000-run inventory contains **17** successful main/event=schedule daily audits, latest #27. The November 21 #44898036259 push smoke is not counted.

## Source, CI and safety

Re-read the four required main documents and inspected both workflow definitions plus `research/classic_macro_off.py` and `research/classic_decision.py`. Capture cron is `7,12,22,27,37,42,52,57 * * * *` UTC (best-effort); daily audit cron is `28 23 * * *` UTC. Capture #366's 16 steps and daily #27's nine steps passed. No deterministic production code/test failure was established; no production code, schedule, Pages, settings, secrets or permissions changed.

PR #203 remains open on `docs/dec8-0331-postmerge-audit`. Its exact current head before this update, `d332ebc4c5f955b32760c68fe6c45943d34ed285`, passed research-safety CI [#47955293623](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47955293623). This audit is being appended to that PR and will require a new exact-head CI result.

No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Original Viprasol Pine parity and profitability remain unverified.


## Historical November 21 push-smoke artifact (explicitly not scheduled)

Separately downloaded the actual artifact from [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259). GitHub confirms the run event is `push`, workflow `BTC paper research daily audit`, completed success. Artifact `btc-paper-audit-44898036259`, ID **14704572593**, **1,004 B**, SHA-256 `13753408abba1b3c671cbaeac2fb4919b2158744d6184dca7df2c2637dd1fa58`; ZIP CRC passed and JSON parsed. The JSON contains **2 read records**, 2 unique bars per timeframe, zero hypothetical candidates and zero resolved trades; `performanceSufficient=false` for all timeframes, `hasEnoughSamplesForProfitClaim=false`, and `profitabilityClaimAllowed=false`. This is a smoke-test artifact only and is not counted among scheduled daily audits or scheduled candle captures. The first genuine scheduled capture remains #44897289838.
