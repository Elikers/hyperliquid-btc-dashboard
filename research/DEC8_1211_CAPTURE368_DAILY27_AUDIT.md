# December 8, 2026 — 12:11 Manila autonomous QA

Repository main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. PR #203 remains open; this is a documentation-only update on its existing branch.

## Actions API
All 10 pages of the requested Actions endpoint were fetched: 1,088 total, 1,000 unique inspected, 88 outside the returned window. Events: 427 schedule / 345 pull_request / 228 push. Results: 992 success / 8 failure; all failures are non-scheduled (6 PR, 2 push). No scheduled failure in this window.

361 successful main/event=schedule captures (#3–#368 within the returned window). Across 360 intervals: min 38.05m, median 59.58m, P90 100.32m, P95 125.72m, max 164.67m; 360/360 >15m, 171 >60m. Latest #367→#368: 64m44s. The first genuine scheduled capture remains #44897289838. November 21 #44898036259 is a push smoke, not scheduled.

## Capture #368
[Run #368](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47980230530), main/event=schedule/success, 11:37:10 Manila. All 16 job steps passed. Four downloaded ZIPs passed CRC, JSON parse and SHA-256 comparison with GitHub metadata:
- Raw candles: artifact 16132790768, 154,268 B, `01ca9a37fdc0f042cf085f2b10731e3e54b6b9ddea0849d800b727bb7b4a4c49`.
- Historical-only: 16132790762, 4,816 B, `4e166d4c2719da8fbed306d234c310d2e478ea3fc32809cb8e66cc74aac3ec25`.
- Classic evidence: 16131919252, 936 B, `b32790669ed14ef92c4572b31f0fb8f1ae1f0a5d7e0627fa1ad2ee5190b6e675`.
- Liquidity Lab: 16131079605, 724 B, `3a91d97fe6405b56452b50f22449b6b036fcabc2b2ccad85364b5ba853aac8b7`.

Raw closed candles 15m/30m/1h: 2,600/1,300/650, unique, ordered, gap-free and valid OHLCV. Classic Macro-Off scores bull/bear 1/5, 1/5, 1/4; no new EMA crossover; session and crossover gates block candidates. ADR14 3,948.2857 USDC. No direction or ladder.

## Daily paper audit #27
[Run #27](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47951893541) is main/event=schedule/success. Actual artifact 16119761513 (3,237 B) passed CRC/JSON; SHA-256 `3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0` matched metadata.

20 read records, 1 duplicate. 24h coverage: 15m 20/96 (76 missing), 30m 20/48 (28 missing), 1h 19/24 (5 missing); coverage 20.83%/41.67%/79.17%. Ledger missing 71/26/5. Two hypothetical LONG candidates (15m/30m) remain DATA_GAP with 1/2 forward bars; unresolved 2, resolved 0. No realized R. Fee hypothesis 7 bps one-way per side, illustrative only. All performance-sufficiency and profitability flags false. Daily #28 is scheduled 23:28 UTC / 07:28 Manila.

## Strategy and safeguards
Classic Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. Pine parity and profitability unverified. No production changes, paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.
