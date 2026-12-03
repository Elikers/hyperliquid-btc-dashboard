# December 3 11:21 Manila — capture #262 and paper evidence audit

Audit cutoff: **2026-12-03 03:21:26 UTC / 11:21:26 Manila**. Repository: [Elikers/hyperliquid-btc-dashboard](https://github.com/Elikers/hyperliquid-btc-dashboard). Main at cutoff: [15048ce](https://github.com/Elikers/hyperliquid-btc-dashboard/commit/15048cecf3e53a6b4e29f8daad31a2db5c80d22d), signature verified.

## Actions provenance

The requested Actions API was paginated across eight populated pages: **739 runs** (303 schedule, 261 push, 173 pull_request, 2 workflow_dispatch). There are 15 historical failures: 8 push and 7 pull_request; none are scheduled. The November 21 reference #44898036259 is a push smoke with only two source records, not a scheduled daily audit. #44897289838 remains the first genuine scheduled capture. Failed daily push #44897739711 is not a scheduled failure.

| Workflow | Successful main/schedule executions in inventory |
|---|---:|
| Capture BTC research candles | 257 |
| BTC paper research daily audit | 12 |
| BTC historical-only archive audit | 12 |
| BTC prospective liquidity Lab paper ledger | 11 |

## Capture #262

[Run #47025348758](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47025348758) is a genuine main/event=schedule success. Created 03:08:40Z, completed 03:08:59Z. All 16 steps passed, including the 319-test pre-sampling suite and all upload stages.

| Timeframe | Bars | Duplicate timestamps | Internal gaps | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2,600 | 0 | 0 | 0 |
| 30m | 1,300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

Raw candle windows: 2026-11-06 01:14:59.999Z through 2026-12-03 02:59:59.999Z. Cross-timeframe reconstruction reports 1,300 complete 30m and 650 complete 1h groups, zero mismatches. ZIP CRC and GitHub SHA-256 checks passed for the raw bundle (artifact 15680078688, 152,221 bytes, `8e54de01503de9ad78095a82ca3e15245312a76c2ad3c93c4dd70638290146ec`), historical-only archive (15680328358, 4,674 bytes, `41168fe2a6a8e127bab19ff5db94c79515a6da0932bfd498159bca7fb26a60d4`), Classic forward evidence (15679724410, 919 bytes, `478599a4ef4ea37469c02909e0012cc2c94521fdd042f3178e1234ae2160427e`), daily #22 (15675045120, 2,679 bytes, `094210c7339b24e20dc136c168c8e359dacff2815d2765d3b2187476af17201b`), historical reconciliation #14 (15675581793, 970 bytes, `08b74d2f492e335c11fe7e4be64314e250c8b9cb1b7c6bc9406af5d4afc9b54b`) and Lab ledger #13 (15676010073, 848 bytes, `777c5ef2180e383bc18853d8c3c437f7e69a327a22dbf47b622ab76c12c6a88d`). All downloaded ZIPs passed CRC and SHA checks; embedded Lab observation digest also matched.

### Collection cadence

The #261→#262 run-creation gap is **157 minutes**. Across 256 adjacent scheduled intervals: min 38.867m, median 58.967m, P90 93.033m, P95 125.150m, max 157m; 256/256 exceed 15m and 112 exceed 60m. These are run-creation times, not exact missed cron slots. At cutoff #262 was 12m27s past completion; the 03:14:59.999Z 15m close occurred after its capture. The configured eight opportunities/hour are best-effort, not a 15-minute service guarantee.

## Daily paper audit #22

[Run #47010463293](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47010463293) is a genuine main/event=schedule success. It started 01:18:32Z and completed 01:18:55Z on Dec 3, **110m32s after** the configured 23:28Z opportunity. All nine steps passed. Its rolling 24-hour report window ended at 01:18:39Z, so it predates capture #262 and does not include it.

The JSON contains 11 read records, zero duplicate observations and zero trades. Unique observed closes: 11/96 (15m, 11.46%), 11/48 (30m, 22.92%) and 11/24 (1h, 45.83%). Missing closes: 85/37/13; internal missing: 75/33/11. Continuous coverage is false for all timeframes. Rolling overlapping records include six DATA_GAP, one legacy OPEN after two forward bars and one legacy SL without causal-entry metadata. There are zero valid resolved causal outcomes. 7 bps one-way per side is illustrative, not measured execution. hasEnoughSamplesForProfitClaim=false; original-source verification, profitability, Discord and automatic-trading flags remain false.

## Other scheduled research workflows

- [Historical-only audit #14 / run #47012363060](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47012363060): 11 source archives, 181/91/45 unique historical bars (15m/30m/1h), zero internal historical gaps. Explicitly historical-only; it does not improve forward evidence.
- [Liquidity Lab ledger #13 / run #47012116635](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47012116635): 11 prospective records, zero duplicate closes, zero candidates, zero resolved/unresolved trades. Lab remains independent of Classic and unverified for profitability.

## Independent Classic Macro-Off reproduction

The current research/classic_macro_off.py uses source-supported macroFactorOnInput=false, seven factors and a 5/7 threshold. Capture #262 values: bull/bear 2/3 (15m), 1/4 (30m), 0/5 (1h). No EMA9/21 crossover, candidate or 1R/2R/3R ladder. ADR14 = 3,047.142857 USDC; UTC-day range usage = 23.759962%. Independently recomputed ATR14×1.5 = 276.813595 / 415.537408 / 658.815734 USDC (15m/30m/1h).

These are formula reproductions, not certified TradingView parity. EMA9/21, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R source settings remain unchanged. Macro-On eight-factor and experimental BTC-only Lab remain separate.

## Engineering disposition and limits

Inspected current capture/daily workflow definitions, Classic factors/decision/ADR/risk code, forward observation writer and causal ledger. Workflows and the 319-test pre-sampling suite succeeded; no deterministic current source/test defect justified a code change. Capture cron remains eight best-effort opportunities/hour and daily audit at 23:28Z. No workflow/strategy/Pine/Pages change was made. Branch protection remains an outstanding permission/configuration check. No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claims were introduced.

References: [November 21 push smoke #44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is not a scheduled daily audit; [first scheduled capture #44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is genuine schedule evidence.


### Artifact inventory completion (same audit cutoff)

The fourth capture artifact was also downloaded separately: Lab forward observation artifact **15679704472**, 711 bytes, SHA-256 `84f30d27105c8cf1d7aba52dcf4014ed2f56fe69dac0cb8a8478d1663c147abc`; ZIP CRC passed. Its embedded record SHA-256 `bf05f8b611bf3f289fa5f3bc45d9e18abb6502a752a1b12650731ad4053d8a25` independently recomputed and matched. All four capture #262 artifacts are therefore individually downloaded and verified, not merely inspected inside the raw bundle.
