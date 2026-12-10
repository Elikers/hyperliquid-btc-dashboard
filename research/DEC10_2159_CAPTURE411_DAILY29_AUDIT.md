# December 10, 2026 — 21:59 Manila autonomous audit

Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Audit cutoff: 2026-12-10 21:59:53 Manila (13:59:53 UTC). Documentation-only update on existing PR #204; production source, workflows, Pages, settings and permissions remain unchanged.

## Complete Actions API inventory

Fetched all 13 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: GitHub total_count and unique returned runs both **1,243**. Events: **481 schedule, 453 pull_request, 307 push, 2 workflow_dispatch**. Conclusions: **1,227 success, 15 failure, 1 in_progress**. All 15 failures are non-scheduled: **7 pull_request, 8 push, 0 schedule**. No scheduled failures appear in the complete returned inventory.

There are **405 successful main/event=schedule** `Capture BTC research candles` runs, #2–#411, beginning with first genuine scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). Across 404 intervals: min **38.05m**, median **60.13m**, P90 **103.83m**, P95 **125.72m**, max **164.67m**; **404/404** exceed 15m and **204** exceed 60m. Latest #410→#411 interval **97m55s**. #411 was created 2026-12-10 12:11:26 UTC / 20:11:26 Manila; at cutoff it was **108m27s old**, and #412 was absent. This is an observed collection gap, not a recorded failed workflow or proof of exact missed cron deliveries. Capture cron remains best-effort: `7,12,22,27,37,42,52,57 * * * *` UTC.

Historical provenance: November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is confirmed `BTC paper research daily audit`, **event=push**, successful; it is a smoke run, not scheduled evidence. Push and pull_request executions are excluded from scheduled sample counts.

## Capture #411 actual archive verification

[Capture #411 / 48542992822](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48542992822) is successful **main/event=schedule** on production SHA. All 16 job steps succeeded, including compile/test, collection, evaluation and uploads. Downloaded all four actual ZIPs; ZIP CRC passed, JSON parsed, exact sizes and computed archive SHA-256 matched GitHub artifact metadata:

- Raw candles artifact **16404167902**, **154,136 B**, SHA-256 `c43275f26273efe5fccb39df23321a85f80fd527b61f697d00954223fb1531ea`.
- Compact paper evidence artifact **16404077982**, **880 B**, SHA-256 `6c8074233dbda342956b3bca4ff6412a98eba34f613c0727d4c3439ba194f735`.
- Historical-only artifact **16403998055**, **4,834 B**, SHA-256 `a7939233f7d88f1efb23249fb0373866778394b630536f233c7103bc081dbb77`.
- Liquidity Lab artifact **16403743253**, **706 B**, SHA-256 `11d9ffd568afb4e3395d6b40cc275b8ca5c6b83ffdef451af33ea9acebf62541`.

Raw closed candle arrays: 15m/30m/1h **2,600/1,300/650**. Independent checks found timestamps ordered and unique, zero interval gaps, zero invalid OHLCV/negative volume. Cross-timeframe reconstruction: **1,300/1,300** complete 30m groups and **650/650** complete 1h groups, zero mismatches. These are archived historical bars, not the prospective daily audit sample. Historical-only recovered data remains excluded from forward evidence.

Classic Macro-Off #411: bull/bear scores 15m **2/4**, 30m **1/5**, 1h **1/6** (seven-factor Macro-Off scoring; threshold 5/7). ADR14 **3,982.50 USDC**, utilization **73.6723%**. All three timeframes report no new EMA9/21 crossover; no hypothetical direction or risk ladder. Macro-On's separate eight-factor output remains blocked by unverified NQ1! provenance. Original Pine parity remains false.

## Scheduled daily audit JSON #27–#29

The complete inventory contains **19 successful main/event=schedule** daily audits: #7–#13, #15, #17, #20–#29. Push-triggered #14/#16/#18/#19 are excluded. No scheduled daily-audit failures appear in the inventory.

Downloaded and independently verified the actual ZIP/JSON for all three recent scheduled audits; each passed ZIP CRC, JSON parsing, exact byte-size and SHA-256 metadata checks:

- Daily #27 [run 47951893541](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47951893541), artifact **16119761513**, **3,237 B**, SHA-256 `3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0`: **20 read records**, **1 duplicate observation**; unique/missing bars 15m **20/71**, 30m **20/26**, 1h **19/5**. Coverage 20/96 (20.83%), 20/48 (41.67%), 19/24 (79.17%). Two candidates, both unresolved **DATA_GAP**; no resolved trades.
- Daily #28 [run 48195253198](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48195253198), artifact **16232692305**, **3,350 B**, SHA-256 `c1480afa51f6f5b5c7180dce6a3f96ba6c8f0b2895ae644290cb0789236cc59f`: **22 read records**, **0 duplicates**; unique/missing bars 15m **22/69**, 30m **22/24**, 1h **22/1**. Coverage 22/96 (22.92%), 22/48 (45.83%), 22/24 (91.67%). Two candidates: one unresolved 15m DATA_GAP; one resolved 1h SHORT **SL**, gross **-1.00R**, illustrative net **-1.0732R**.
- Daily #29 [run 48440157938](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48440157938), artifact **16351732326**, **2,801 B**, SHA-256 `29f860b73dc98a538117e16b64ed441d647f9727ceb2ab1d4925df4a581b0924`: **17 read records**, **0 duplicates**; unique/missing bars 15m **17/77**, 30m **17/30**, 1h **17/7**. Separate 24h coverage: 17/96 (17.71%), 17/48 (35.42%), 16/24 (66.67%); unobserved **79/31/8**. Zero candidates, open trades or closed trades.

All daily JSONs use **7 bps one-way per side** as an illustrative fee hypothesis, not measured execution. The replay uses causal later-candle-open entry, excludes pre-observation opens, deduplicates repeated observations, uses stop-first same-bar handling and adverse stop-gap pricing, moves stop to breakeven after TP1 on later bars, and marks later observation gaps DATA_GAP. Coverage counters and ledger missing counters have different inclusion windows and are kept distinct. All performance-sufficiency, original-parity, Discord, automatic-trading and profitability authorization flags remain false. Sparse coverage, DATA_GAP outcomes, one hypothetical SL and zero candidates in #29 are not evidence of profitability.

## Source, safeguards and next steps

Re-read main `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md`, `research/VERIFICATION_STATUS.md`, capture/daily workflows and Classic Macro-Off/decision/ADR/risk modules. Classic Macro-Off remains EMA9/21 crossover, seven factors with 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor/NQ1! provenance gating and experimental BTC Lab remain separate. Pine parity remains unverified, including VWAP/session boundaries, HTF RSI/security merge, DMI/ADX initialization and ATR warmup. No deterministic source/test failure was established; no production source or workflow repair was justified.

Next: verify capture #412 and its actual archives; daily #30 is scheduled for 2026-12-10 23:28 UTC / December 11 07:28 Manila; continue independent Pine parity and investigate reliable no-cost 15-minute collection. No paid feeds, secrets, live Discord trading alerts, wallet orders or automatic trading. Profitability remains unverified.
