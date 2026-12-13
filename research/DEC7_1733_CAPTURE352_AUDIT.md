# December 7, 2026 — Capture #352 and scheduled daily audit #26 (17:33 Manila)

Current main at audit start: `bacd5f0bd8c503d109dbe7508a5b1fa9ffe72a10`. The latest completed main/event=schedule capture in the 1,000-run Actions API window is #352 [47790777195](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47790777195), created 2026-12-07 09:31:09 UTC / 17:31:09 Manila. It ran on main at the current main SHA, completed successfully, and all 16 substantive job steps succeeded.

## Full Actions inventory and capture cadence

Fetched all 10 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100`. GitHub reports total_count **1,034**; the returned 1,000-run window was deduplicated to **1,000**. Event counts: **409 schedule, 321 pull_request, 270 push**. Outcomes: **987 success, 13 failure**. All 13 failures are non-scheduled (7 pull_request, 6 push); no scheduled failures appear in this returned window. The 34 runs beyond the first 1,000 are excluded.

There are **346 successful main/event=schedule** runs named `Capture BTC research candles` in the returned window, through #352. Across 345 intervals, minimum **38.05m**, median approximately **59.18m**, maximum **164.67m**; **345/345** exceed 15 minutes and **159** exceed 60 minutes. Latest #351→#352 gap: **89m30s**. The workflow's eight UTC cron opportunities per hour remain best-effort and do not meet the 15-minute collection target.

The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push-triggered smoke with only two observations, not scheduled evidence. The first genuine scheduled capture remains [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). Push and pull_request successes are not counted as scheduled capture successes.

## Capture #352 artifact verification

All four actual ZIP artifacts from #352 were downloaded. Each ZIP CRC test passed; all contained JSON parsed successfully; calculated SHA-256 matched GitHub artifact metadata:

- Raw candles `btc-research-candles-47790777195`, artifact ID **16046359036**, **154,168 B**, SHA-256 `61ad98ffc03a88bbce2f1307ead3d5e47c7306c5374a2f7d0918869d436b0c8d`.
- Historical-only `btc-historical-candles-47790777195`, ID **16046259529**, **4,828 B**, SHA-256 `09dcedd8da99e1ce42eb6bf47eb8b5cb763cdba76ecc67931058e9ab2609ac76`.
- Liquidity Lab `btc-liquidity-forward-47790777195`, ID **16045913544**, **719 B**, SHA-256 `c94a75d6d5f64982953f9853dfa3b0ebd8d5ad34d9233b486c248cf2ce5c42dc`.
- Classic evidence `btc-paper-evidence-47790777195`, ID **16045379392**, **916 B**, SHA-256 `5320faeadaef56f2251dbc9fcc16fbc086410461fc8e60a9b3c1a60aa6ad780c`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**. Independent checks found zero duplicate timestamps, out-of-order timestamps, interval gaps or invalid OHLCV/negative volume. Historical-only archive contains 96/48/24 bars but explicitly sets `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`; do not add those bars to prospective evidence.

Classic Macro-Off evidence: bull/bear scores 15m **6/1**, 30m **6/1**, 1h **7/0**; denominator 7, threshold 5. ADR14 **4,046.428571 USDC**; utilization approximately **70.68% / 70.68% / 68.50%**. No raw EMA9/21 crossover on any frame; no hypothetical direction or risk ladder. `originalViprasolVerified`, `discordEligible` and `automaticTrading` are false. ATR14×1.5 and 1R/2R/3R remain configured risk rules, not evidence of a trade in this capture.

## Scheduled daily paper audit #26

[Run #26 / 47720147425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47720147425) is a completed main/event=schedule success, created 2026-12-07 00:06:09 UTC / 08:06:09 Manila. It is not the November 21 push smoke. Actual `btc-paper-audit-47720147425` artifact ID **16017022981**, **2,977 B**, SHA-256 `18d371c631b3cbcdd7f9fa902444c59a049913e1d00b806c87ee1a222fb0a6dc`, passed ZIP CRC, JSON parsing and GitHub digest comparison.

- 26 read records; 2 duplicate observations.
- Unique ledger bars 15m/30m/1h: **26/26/24**; ledger missing bars **67/21/0**.
- Separate 24h coverage: 15m **26/96** (70 missing: 67 internal, 3 trailing); 30m **25/48** (23 missing: 2 leading, 19 internal, 2 trailing); 1h **23/24** (1 trailing). The ledger and 24h coverage windows differ.
- Hypothetical candidates **0**, open **0**, closed/resolved **0**, trades array empty; `performanceSufficient=false` for all frames.
- Illustrative cost hypothesis: **7 bps one-way per side** on entry plus exit notional; not measured execution.
- Replay assumptions include first capture per closed bar, causal later-candle-open entry, stop-first same-bar resolution, adverse stop-gap pricing, TP1-to-breakeven on later bars, and data-gap restrictions.
- 24h schedule-health report: 26/26 scheduled runs completed successfully, zero failures/incomplete; run-creation gaps 43.38–82.15m. Configured 192 cron opportunities are not an exact missed-slot count. Forward coverage remains 27.08% / 52.08% / 95.83%, not continuous.

No candidates or zero trades are not profitability evidence. All profitability, original-source verification, Discord and automatic-trading flags remain false. Daily #27 is not due at this audit cutoff; its configured cron is 23:28 UTC daily (07:28 Manila next day).

## Source and safeguards

Inspected `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, `research/classic_macro_off.py`, `classic_decision.py`, `adr_gate.py`, `atr_reference_alignment.py` and `pine_parity_gate.py`. Capture cron is `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron is `28 23 * * *` UTC. Classic Macro-Off preserves EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and BTC-only experimental Lab remain separate. Pine parity is unverified; independent original TradingView reference exports and VWAP/session, ADR boundary, HTF RSI/security merge, DMI/ADX and ATR warmup comparisons remain outstanding. No deterministic source/test failure was found; no production code, cron, settings, Pages or permissions changed. No paid feeds, secrets, live Discord alerts, wallet orders or auto-trading.

# Detailed audit

Run: https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47790777195

Main SHA: bacd5f0bd8c503d109dbe7508a5b1fa9ffe72a10

Artifact integrity and JSON structure were independently checked from downloaded archives. Raw candle OHLCV validation parsed numeric string fields before checking low ≤ open/close ≤ high and nonnegative volume. The three raw timeframes each have the expected closed-candle count and no duplicate, order, interval-gap or OHLCV violations.

The daily audit JSON was inspected directly. The ledger's missing-bar counts are not interchangeable with the separate 24-hour coverage breakdown because their time windows differ. No trade performance statistic is meaningful because no hypothetical trades were generated and coverage is incomplete.

No source or production changes were made. The remaining highest-priority engineering gap is reliable prospective 15-minute capture, not archive parsing or ZIP integrity.
