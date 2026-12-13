# Capture #351 — December 7, 2026, 16:08 Manila

Run: [47776658974](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47776658974) — main, event=schedule, success. Source commit: `df27c28aecaca82180952a4c114841c918660535`.

All substantive capture job steps succeeded. All four actual ZIP artifacts were downloaded and checked: ZIP CRC passed, JSON parsed, SHA-256 matched GitHub metadata.

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 16040548225 | 154130 | `ef5a8d4843601d4549adf79418d1f7cae39aae7ecb9a0af29a50e0f28eb47c22` |
| Classic evidence | 16041335408 | 914 | `bf62a6db1f7f1616863d2dd219a940aa615dd283c1f1bed1bf5280909bdc711c` |
| Liquidity Lab | 16040124923 | 712 | `e1701d2c678c2dfa239d6cecff0fa52021288babf0232e00fcea28e35b0df1c2` |
| Historical-only | 16041235756 | 4813 | `3ca5020b84b58debcd50482b0dc5da70f42d01180512cf66f34a34e790e53e53` |

Raw candles: 15m/30m/1h = 2600/1300/650; no duplicates, interval gaps, out-of-order timestamps or invalid OHLCV. Reconstructed 30m and 1h bars: 1300 and 650 complete groups; zero OHLCV mismatches.

Classic Macro-Off: bull/bear 15m 4/2, 30m 6/0, 1h 6/0; ADR14 4046.4286 USDC, utilization 63.9576%. All timeframes blocked by outside-session and no-new-EMA-cross. No direction or risk ladder. Pine parity unverified. Macro-On and BTC-only Lab remain separate.

Latest confirmed scheduled daily audit remains #26 (run 47720147425): 26 records, 2 duplicates, ledger unique bars 26/26/24, ledger missing 67/21/0; separate 24h coverage 26/96, 25/48, 23/24; zero candidates/open/closed/resolved trades; 7 bps one-way-per-side illustrative fee; performance sufficiency false. Daily #27 is not due until Dec 8 07:28 Manila.

The 15-minute collection objective remains unmet. Artifact upload timestamps are not treated as authoritative workflow run-creation times. No profitability claim is supported. Research-only safeguards and all strategy settings preserved.
