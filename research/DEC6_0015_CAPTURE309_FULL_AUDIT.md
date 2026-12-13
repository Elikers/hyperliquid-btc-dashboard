# Capture #309 — full Actions, artifact and Classic Macro-Off audit

**Audit cutoff:** 2026-12-06 00:15:43 Asia/Manila (2026-12-05 16:15:43 UTC)  
**Main:** `477da45cf76f3ffbf4836632bfeb1442642abff2` (verified signed commit)  
**Latest capture:** [#309 / run 47540124659](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47540124659)  
**Latest daily audit:** [#24 / run 47453259950](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47453259950)

## Actions inventory and provenance

The exact `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100` endpoint was paginated through all ten pages: 897 unique executions, 358 schedule, 269 push, 268 pull_request, 2 workflow_dispatch. Fifteen failures: eight push and seven pull_request; zero scheduled failures. Successful main-branch schedule counts: 303 capture runs and 14 daily paper-audit runs.

November 21 provenance: #44898036259 is a push smoke with two observations, not scheduled; #44897289838 is the first real scheduled capture. Failed #44897739711 is push, not a scheduled failure.

## Capture #309

Run #47540124659 is main / event=schedule / success, created 16:07:13Z on main SHA `477da45cf76f3ffbf4836632bfeb1442642abff2`. The capture job and all 16 steps completed successfully.

Four downloaded archives were checked against GitHub artifact metadata. ZIP CRC, JSON parsing and SHA-256 all passed:

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw research candles | 15941380678 | 153,792 | `bff44d5cfeadcda9794868a39bf50f9b5b7550bb32792da3fedaf8801ff2a396` |
| Historical-only candles | 15941335953 | 4,954 | `09a673af44255f201b2955818790af4f9e8af3f8a8beb47185b0f318ce57ca5d` |
| Liquidity Lab forward | 15941102549 | 712 | `c1ad5cccbc3188b13e2adf99fde5075596c2ac34c845976746bfc8e248a3a25c` |
| Classic paper evidence | 15941057549 | 897 | `47e5b7861fb710355d5144fe508230ca6c1652c112359d5680746b95c100e374` |

Raw closed candle counts: 2,600 / 1,300 / 650 for 15m / 30m / 1h. Zero duplicates, internal gaps or invalid OHLCV. Cross-timeframe reconstruction: 1,300 complete 30m groups and 650 complete 1h groups, zero mismatches. Embedded forward record checksums matched.

## Capture cadence

Across 302 intervals between 303 successful scheduled captures: min 38.87m, median 59.80m, P90 104.30m, P95 131.52m, max 164.67m. All 302 exceeded 15m; 146 exceeded 60m. #308→#309 was 49.80m. #309 was 8m30s old at cutoff. These are run-creation intervals, not exact missed cron-slot proof. Cron remains eight best-effort opportunities/hour; 15-minute collection remains unmet.

## Daily paper audit archives

All 14 successful main/event=schedule daily artifacts (#7–#13, #15, #17, #20–#24) were freshly downloaded. All 14/14 passed ZIP CRC, JSON parse and GitHub SHA-256 checks.

| Daily | Reads | Duplicates | Missing 15m/30m/1h | Trade ledger |
|---:|---:|---:|---:|---|
| #7 | 19 | 6 | 77/30/10 | 0 |
| #8 | 29 | 7 | 68/21/1 | 0 |
| #9 | 22 | 0 | 74/26/3 | 1 DATA_GAP |
| #10 | 23 | 0 | 74/26/2 | 2 DATA_GAP |
| #11 | 23 | 1 | 74/26/3 | 2 DATA_GAP + 1 OPEN |
| #12 | 23 | 0 | 74/26/2 | 0 |
| #13 | 23 | 0 | 73/26/2 | 1 legacy SL |
| #15 | 27 | 3 | 69/22/1 | 0 |
| #17 | 27 | 3 | 69/22/1 | 0 |
| #20 | 21 | 0 | 76/28/4 | 1 DATA_GAP |
| #21 | 12 | 0 | 84/36/12 | 0 |
| #22 | 11 | 0 | 85/37/13 | 0 |
| #23 | 11 | 0 | 85/37/13 | 0 |
| #24 | 21 | 0 | 75/27/4 | 0 |

Daily #24 expected 96/48/24 bars, observed 21/21/20; total missing 75/27/4, internal missing 72/26/2. It has zero duplicate observations, candidates, open/closed trades or resolved outcomes.

Across the 14 reports: 20 duplicate observations within reports, six DATA_GAP records, one OPEN after two forward bars, and one legacy SL without independently verified causal entry/fill metadata. No verified causal closed outcome. Reports overlap; do not sum them as independent samples. Fee assumption: 7 bps one-way per side, illustrative only. All profitability, source-parity and authorization flags remain false.

## Original Viprasol Classic Macro-Off source review

Rechecked the Library Pine source (64,246 bytes; SHA-256 `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`). Original source defaults Macro-On; Classic Macro-Off is an explicit `macroFactorOnInput=false` configuration. Relevant source rules: EMA9/21 bar-close crossover; seven technical factors (VWAP, RSI14, MACD 12/26/9, EMA alignment, DMI/ADX 14/14, volume>SMA20 with candle direction, 15m confirmation RSI14); minimum 5/7; New York Europe 03:00–12:00 and US 08:00–17:00 windows; weekend block; ADR14 at 100%; ATR14×1.5; 1R/2R/3R; breakeven after TP1.

Capture #309: bull/bear 1/5 on all three timeframes; no new crossover; ADR14 3,988 USDC; UTC-day range utilization 128.8616%. All frames blocked by WEEKEND, ADR_EXHAUSTED and NO_NEW_EMA_CROSS. No direction or ladder.

Macro-On eight-factor and BTC-only experimental Liquidity Lab remain separate. Exact Pine parity is still blocked by unverified VWAP anchor/session, request.security RSI barmerge, DMI/ATR seed/warmup, ADR daily boundary and absence of independently authenticated contiguous TradingView reference exports including zero-signal bars. No source changes were warranted.

## Safety

Research-only. No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claim. Working docs/Pages and source settings unchanged.
