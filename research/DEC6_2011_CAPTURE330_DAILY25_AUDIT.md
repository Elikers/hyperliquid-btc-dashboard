# BTC research capture #330 and daily audit #25 — 2026-12-06 20:11 Manila

## Scope and provenance

Main: 3841ed13853a239d6528bef475c807aca31387f9. Capture [#330](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47643779701) is main/event=schedule/success. Main research safety CI [#47642880177](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47642880177) passed. Actions first page reported 963 total executions initially and 965 at final recheck; its newest 100 contained 37 schedule, 18 push and 45 pull_request runs, with no failures in that page. Pagination beyond page 1 was blocked by the connected fetch allowlist, so no new full-inventory event/failure totals are claimed. Last complete inventory baseline: 959 runs, 15 failures (8 push, 7 pull_request, 0 schedule).

Nov 21 push smoke [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) had only two observations and is not a scheduled audit. First genuine scheduled capture: [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838).

## Capture #330

Created 2026-12-06 11:25:57Z / 19:25:57 Manila. All 16 steps passed, including compilation, unit tests, candle collection, seven-factor evaluation, forward evidence, isolated Lab and all artifact uploads. #329→#330 run-creation interval: 54.48 minutes, not a 15-minute cadence.

### Artifacts

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 15984978548 | 154006 | a1d83c067c2e92e57940a17a1f188a2bcf2c2fe1a7821329a129355e5cf70a49 |
| Historical-only | 15985341382 | 4858 | 608bb9b28cc4b0f58e2b4a398f38a9a5b2f11f507507849e684dd3f421770bb0 |
| Classic evidence | 15985201923 | 951 | f3e8810f6b24b6157cc8e9a62db3518e5b26fc07e3911442fa26781a8104859e |
| Liquidity Lab | 15984908889 | 732 | 4f05a525834a82cae638f0fc8a5ef65ec4243c18d72e23a75bf01bf6eea49e71 |

All four archives were downloaded. ZIP CRC, JSON parsing and SHA-256 vs GitHub metadata passed. Embedded forward and Lab record hashes independently recomputed exactly. STATUS.txt is plain text and was not treated as JSON.

### Candle quality

| Timeframe | Bars | Duplicates | Gaps | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2600 | 0 | 0 | 0 |
| 30m | 1300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

15m→30m reconstruction: 1299 complete groups, one partial/non-overlap boundary, zero mismatches. 15m→1h: 649 complete groups, one partial/non-overlap boundary, zero mismatches.

## Classic Macro-Off

| Timeframe | Bull | Bear | Crossover | Blockers |
|---|---:|---:|---|---|
| 15m | 6/7 | 0/7 | none | WEEKEND, NO_NEW_EMA_CROSS |
| 30m | 5/7 | 0/7 | none | WEEKEND, NO_NEW_EMA_CROSS |
| 1h | 5/7 | 0/7 | LONG | WEEKEND |

ADR14: 3940.0714 USDC. Utilization 62.9176% (15m), 55.7604% (30m/1h). No hypothetical direction/risk ladder. Original settings remain EMA9/21, 5/7 of seven factors, ADR14, ATR14×1.5, 1R/2R/3R. Pine parity is not authenticated: VWAP/session anchoring, confirmation RSI merge, DMI/ADX initialization and ATR warmup remain open. Macro-On eight-factor and BTC-only Lab remain separate.

## Daily paper audit #25

[Run #47585731885](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47585731885), main/event=schedule/success. Artifact ID 15959838887, 2959 bytes, CRC/JSON/SHA verified; SHA-256 b06d423f37c12f078789c9f16f8f3225581263388901c51c49289fad3e17dfe5.

- Read records 25; duplicate observations 2.
- Ledger unique bars: 25 / 25 / 23.
- Full-window expected/observed/missing: 96/25/71 (15m), 48/25/23 (30m), 24/22/2 (1h).
- Internal missing: 67 / 21 / 0.
- Hypothetical candidates, open trades, closed trades and resolved outcomes: all zero.
- Fee assumption: illustrative 7 bps one-way per side, not measured execution.
- All performance sufficiency flags false. Zero trades/sparse observations are not profitability evidence.

Daily workflow schedule: 28 23 * * * UTC (07:28 Manila, Dec 7). Daily #26 was not yet due at cutoff.

## Safety and next work

No production code change justified. No paid feeds, secrets, live alerts, wallet orders, automatic trading or strategy-setting changes. No profitability claim. Next: inspect daily #26 only after its real scheduled run, verify next scheduled capture artifacts, and continue original Pine parity work while preserving Macro-On and Lab separation.