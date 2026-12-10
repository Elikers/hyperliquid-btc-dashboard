# December 10, 2026 — 17:59 Manila autonomous audit

Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Cutoff: 2026-12-10 17:59:51 Manila (09:59:51 UTC). Documentation-only checkpoint on existing PR #204; production main, Pages and source remain unchanged.

## Actions inventory
Fetched all 13 pages of the requested Actions API: **1,236/1,236 unique runs**. Events: **478 schedule, 449 pull_request, 307 push, 2 workflow_dispatch**. Conclusions: **1,221 success, 15 failure**; all failures are non-scheduled (11 pull_request, 4 push; zero schedule). [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is the November 21 **push** smoke, not schedule evidence. First genuine scheduled capture: [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838).

There are **403 successful main/event=schedule** capture runs #2–#409. Across 402 intervals: min **38.05m**, median **60.10m**, P90 **102.60m**, P95 **125.72m**, max **164.67m**; 402/402 exceed 15 minutes, 202 exceed 60 minutes. Latest #405→406 **70.02m**, #406→407 **113.37m**, #407→408 **102.05m**, #408→409 **140.98m**. #409 created 16:48:51 Manila and was about 71m old at cutoff; #410 absent. These are observed run gaps, not recorded workflow failures or proof of exact missed cron slots. The 15-minute objective remains unmet.

## Capture #409 artifacts
[Run #409](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48508199954) is completed success, main/event=schedule, production SHA; capture job and all 16 reported steps passed. Four actual ZIPs downloaded; CRC, JSON parsing, exact byte size and SHA-256 all matched GitHub metadata:
- Raw artifact 16385242286, 154,296 B, `821c5ee365d00d21441169ecc776437bd9fb5b6350e40543e5a937bc43054d7c`.
- Historical-only 16384442427, 4,820 B, `75369dd62d14b77450677d533d63ee861d820b9331f176fcbd2d670a61748078`.
- Liquidity Lab 16384933505, 735 B, `76806e213fef0503f70928f918cf2e8eebadb4f74a8936ec6ac8f6a01171aa80`.
- Classic evidence 16385408289, 958 B, `d4dc80b4726c03ce7c148523de5b62aa096494f896318d82782b9bf09113b09a`.

Raw 15m/30m/1h arrays: **2,600/1,300/650** unique ordered closed bars; zero interval gaps, invalid OHLCV or negative volume. Historical recovery explicitly excluded from forward evidence.

Classic Macro-Off #409: bull/bear scores 15m **0/7**, 30m **0/7**, 1h **0/5**; no new EMA crossover on any timeframe. ADR14 **3,982.50 USDC**, utilization **62.93%/59.46%/51.50%**. No candidate/risk ladder. Pine/source parity remains unverified. Macro-On eight-factor/NQ1! provenance gate and experimental BTC Lab remain separate.

## Daily paper audit
There are **19 successful main/event=schedule** daily audits, latest #29 [run 48440157938](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48440157938). #30 is not yet due at cutoff (cron 23:28 UTC). Actual `btc-paper-audit-48440157938` ZIP artifact 16351732326: **2,801 B**, CRC passed, JSON parsed, SHA-256 `29f860b73dc98a538117e16b64ed441d647f9727ceb2ab1d4925df4a581b0924` matches GitHub metadata.

JSON: **17 read records**, **0 duplicate observations**; ledger missing 15m/30m/1h **77/30/7**; unique ledger bars **17/17/17**. Separate 24h coverage: **17/96 (17.71%)**, **17/48 (35.42%)**, **16/24 (66.67%)**; unobserved **79/31/8**. Continuous coverage false for all. Candidates/open/closed/resolved **0/0/0/0**; trades array empty. Illustrative fees **7 bps per side**, not measured execution. Replay assumptions: deduplicate first observation; exclude bars opened before capture; enter at first later candle open; preserve ATR14×1.5 risk distance; stop-first same-bar handling; adverse stop-gap pricing; TP1-to-breakeven on later bars; DATA_GAP restrictions. All performance/profitability/authorization flags false. Sparse data and zero trades do not prove profitability.

## Source, CI and boundaries
Main capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC (best-effort); daily audit cron `28 23 * * *`. Macro-Off remains EMA9/21, 7 factors with 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor remains separate. Current PR #204 exact-head safety runs [#48510274708](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48510274708) and [#48510349075](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48510349075) both passed on head `d3fe73b050c0d01462d83641483768042acbbf2e`. Capture #409 compile/tests and all workflow steps passed; no deterministic production failure found. No source, scheduler, Pages, settings, secrets, Discord, wallet or trading-permission changes. Continue no-cost 15m collector investigation and independent Pine parity. Profitability unverified.
