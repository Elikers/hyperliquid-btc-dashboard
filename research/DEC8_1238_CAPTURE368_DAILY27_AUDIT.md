# December 8, 2026 — 12:38 Manila autonomous QA

Repository main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Documentation-only refresh on PR #203 branch `docs/dec8-0331-postmerge-audit`.

## Actions API
All 10 pages fetched: 1,089 total, 1,000 unique inspected, 89 outside the returned window. Events: 426 schedule / 346 pull_request / 228 push. Outcomes: 992 success / 8 failure; six PR research-safety failures and two push historical-backtest failures; no scheduled failures in the returned window.

360 successful main/event=schedule captures in the window; 359/359 intervals exceed 15 minutes. Interval min/median/P90/P95/max: 38.05 / 59.58 / 100.32 / 125.72 / 164.67 minutes; 171 exceed 60 minutes. Latest #368 [47980230530](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47980230530) was created 11:37:10 Manila and was 61m46s old at 12:38:56; no #369 appeared. First scheduled capture remains #44897289838. November 21 #44898036259 is a push smoke, not scheduled.

## Capture #368 artifact integrity
All four actual ZIPs downloaded; ZIP CRC passed, every JSON parsed, SHA-256 matched GitHub metadata:
- Raw 16132790768, 154,268 B, `01ca9a37fdc0f042cf085f2b10731e3e54b6b9ddea0849d800b727bb7b4a4c49`.
- Historical-only 16132790762, 4,816 B, `4e166d4c2719da8fbed306d234c310d2e478ea3fc32809cb8e66cc74aac3ec25`.
- Classic evidence 16131919252, 936 B, `b32790669ed14ef92c4572b31f0fb8f1ae1f0a5d7e0627fa1ad2ee5190b6e675`.
- Liquidity Lab 16131079605, 724 B, `3a91d97fe6405b56452b50f22449b6b036fcabc2b2ccad85364b5ba853aac8b7`.

Raw bars 15m/30m/1h: 2,600/1,300/650; zero duplicate, unordered, gap or invalid OHLCV bars. Classic Macro-Off bull/bear scores 1/5, 1/5, 1/4; no crossover; blocked by session and no-new-cross. ADR14 3,948.2857 USDC. No direction or ladder.

## Daily audit #27
[Run #27](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47951893541) is main/event=schedule/success. Actual artifact 16119761513 (3,237 B) CRC/JSON passed; SHA-256 `3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0` matches metadata.

17 successful scheduled daily audits (#7–#27); push runs excluded. 20 read records, one duplicate. Coverage 15m 20/96 (76 missing), 30m 20/48 (28 missing), 1h 19/24 (5 missing). Ledger missing 71/26/5. Two hypothetical LONG candidates remain DATA_GAP, with 1/2 forward bars; unresolved 2, resolved 0. Fee assumption 7 bps one-way per side. All sufficiency/profitability/authorization flags false.

November 21 push smoke artifact 14704572593 was also re-downloaded and verified: CRC/JSON passed; SHA-256 `13753408abba1b3c671cbaeac2fb4919b2158744d6184dca7df2c2637dd1fa58`. Two observations only; not profitability evidence.

## Strategy and CI
Classic Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor remains separately provenance-gated; BTC-only Lab experimental. Original Pine parity remains unverified. PR #203 previous exact-head CI #47984853004 passed; new documentation commits require fresh CI. No production code, cron, Pages, settings, secrets, Discord alerts, wallet orders or trading permissions changed. No paid feed or live trading.
