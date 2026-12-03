# December 3, 2026 — Capture #267 and full Actions audit

Audit cutoff: 2026-12-03 15:42 UTC (23:42 Manila). Repository: Elikers/hyperliquid-btc-dashboard.

## Repository and Actions inventory

- Main: `ce4ace6feb1af03c096e09e20772946402634756` (verified GitHub commit); capture #267 ran on this exact main SHA.
- Retrieved all eight pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100`: 772 runs total: 309 schedule, 267 push, 194 pull_request, 2 workflow_dispatch.
- 15 historical failures: 8 push and 7 pull_request; zero scheduled failures in the retrieved inventory.
- 262 successful main/event=schedule capture runs. 12 successful main/event=schedule daily paper audit runs; latest is daily #22.
- November 21 provenance remains: #44898036259 was a push smoke, not scheduled; #44897289838 was the first scheduled capture. The failed #44897739711 was push, not schedule.
- Capture workflow cron remains `7,12,22,27,37,42,52,57 * * * *` UTC (best-effort); daily paper audit cron remains `28 23 * * *` UTC.

## Capture #267

- Run [#47134896456](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47134896456): main / event=schedule / success, created 2026-12-03 15:08:15Z, completed 15:08:31Z, head SHA `ce4ace6feb1af03c096e09e20772946402634756`.
- All 16 job steps succeeded, including compile/test gate, closed public candle collection, Classic evaluation, compact evidence, separate Lab observation and all uploads.
- Four artifacts downloaded and independently ZIP-CRC checked; SHA-256 matched GitHub artifact metadata:
  - raw `btc-research-candles-47134896456`, ID 15739211778, 152,516 bytes, `d643b5fd15a97ddfdbc35e25951aee87fb20867bb91e1ea5da4f2171dfcabdaf`
  - historical-only ID 15739457821, 4,812 bytes, `d597fb243fab8e4ece13b86a77b4306c34664b8f5062239e22d0586b4e116391`
  - Classic forward ID 15739997519, 905 bytes, `1dc5ad54c45b7b71c682221cc90aba0437b69fb374ac8fc3094ddeb1fff31e8d`
  - Liquidity Lab ID 15739596796, 708 bytes, `a27c68b4dbe958389c19a89a0fa59e8095423f37e68a97326e3d895ee16001c4`
- Raw closed candles: 15m/30m/1h = 2,600/1,300/650; zero duplicate timestamps, interval gaps or invalid OHLCV. All JSON members parsed; cross-timeframe reconstruction flag passed with 1,300 complete 30m groups and 650 complete 1h groups, zero mismatches.
- Latest capture interval #266→#267: 140.883 minutes. #268 absent at cutoff; #267 was 33m34s old.
- Across 261 intervals between 262 successful scheduled captures: min 38.867m, median 59.033m, P90 104.300m, P95 132.383m, max 164.667m; 261/261 exceed 15m and 117 exceed 60m. These are run-creation intervals, not proof of exact missed cron slots. The 15-minute collection target remains unmet.

## Classic Macro-Off and separate models

- Capture #267 Classic compact record checksum matches its embedded SHA-256.
- EMA9/21 new crossover: none on 15m, 30m or 1h. Seven-factor bull/bear scores: 15m 2/5; 30m 0/7; 1h 1/6. Minimum 5/7.
- ADR14: 3,047.142857 USDC; current UTC-day ADR utilization 288.9264%. All timeframes blocked by `ADR_EXHAUSTED` and `NO_NEW_EMA_CROSS`; no hypothetical direction or 1R/2R/3R ladder.
- Classic Macro-Off remains source-supported by `macroFactorOnInput=false`, but Pine calculation/session/lower-timeframe parity is not certified. Original Viprasol verification, Discord eligibility and automatic trading remain false.
- Macro-On eight-factor remains separate and blocked by unverified NQ1!/TradingView provenance. BTC-only Lab remains separately experimental; it also produced no candidate. No source settings changed.

## Daily paper audit

- Latest genuine scheduled daily run remains #22 [#47010463293](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47010463293); daily #23 is not yet due. Its cron is Dec 3 23:28 UTC / Dec 4 07:28 Manila, 7h46m after this audit cutoff.
- Re-downloaded daily #22 artifact ID 15675045120, `btc-paper-audit-47010463293`, 2,679 bytes; ZIP CRC passed and SHA-256 matches GitHub metadata: `094210c7339b24e20dc136c168c8e359dacff2815d2765d3b2187476af17201b`.
- JSON: 11 read records, zero duplicate observations; expected 96/48/24 bars, observed 11/11/11, internal missing 75/33/11, coverage 11.46%/22.92%/45.83%; zero candidates, open trades, closed trades or resolved outcomes; all performance sufficiency flags false.
- Fee assumption is 7 bps one-way per side, illustrative rather than measured. Zero trades and sparse observations are not evidence of profitability or lack thereof. Rolling reports overlap and must not be summed as independent trades.

## Scope and disposition

No deterministic code/test failure was found in this audit; no production code, workflow schedule, Pages asset, Pine setting or trading permission was changed. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Continue research-only collection and parity work; do not claim profitability.
