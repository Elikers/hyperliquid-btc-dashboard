# Autonomous BTC research audit — 2026-12-02 19:29 Manila / 11:29:24 UTC

## Scope and provenance

Read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md` and `research/VERIFICATION_STATUS.md` before the live audit. Re-read the original Library source `Pasted text(20261120-173911).txt` (64,246 bytes; SHA-256 `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`). The source declares a Pine v6 indicator, not an order-executing strategy. Current repository source, both scheduled workflows, current main commit, Actions inventory, job logs and artifacts were inspected.

## Current main and CI

- Main is `932b6f98c04c9211f3d482adfcbe2c408e0182ff`, the signed/verified PR #134 documentation commit; parent `bcaa3c6b934f2876e001f476a22533082bfae901`. Commit verification reports `verified=true` at 2026-12-02 10:31:07Z.
- Latest main safety run [#46861988301](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46861988301) is `event=push`, not a scheduled market capture. Syntax, offline market-data/parity, and no-live-alert checks passed; job log confirms 319 tests passed.
- PR #133 and PR #134 are merged. Current audit found no deterministic production-source or test defect requiring a code repair.

## Full Actions inventory

The requested `/actions/runs?per_page=100` endpoint was fetched across all seven pages: 694 runs total; event counts are 292 schedule, 247 push, 153 pull_request, and 2 workflow_dispatch. There are 679 successes and 15 failures. All 15 historical failures are non-scheduled: 8 push and 7 pull_request; no scheduled failure or incomplete target execution is present.

- `Capture BTC research candles`: 249/249 successful main-branch `event=schedule` executions; 5 additional push executions.
- `BTC paper research daily audit`: 11/11 successful main-branch `event=schedule` executions; 10 additional push executions (9 success, 1 failure).
- [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains the successful 2026-11-21 push smoke, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

## Capture cadence and current gap

Latest genuine capture is [#254 / run #46858989583](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46858989583), main, `event=schedule`, started 10:13:41Z, snapshot 10:13:48.400Z, completed 10:13:57Z. All 16 job steps succeeded; pre-sampling tests passed (319). At the 11:29:24Z audit cutoff, #254 was 75.72 minutes old and #255 was absent. The 11:27Z configured opportunity had passed; 11:37Z was the next configured opportunity. This is an observed run-creation gap, not proof of exact missed cron dispatches or a recorded scheduled failure.

Across 248 adjacent successful scheduled-capture run-creation intervals: minimum 38.87m, median 58.27m, p90 86.22m, p95 111.83m, maximum 150.03m; 248/248 exceed 15m, 104 exceed 60m, 22 exceed 90m, and 10 exceed 120m. #253→#254 was 145.62m. The eight configured cron instants/hour remain best-effort, not a guaranteed 15-minute service.

## Capture #254 artifacts

Downloaded all four archives; every ZIP CRC passed and each archive SHA-256 matched GitHub artifact metadata. Embedded JSON record digests were independently recomputed where present.

| Artifact | ID | ZIP bytes | SHA-256 |
|---|---:|---:|---|
| `btc-historical-candles-46858989583` | 15593025834 | 4,757 | `2cdec74c5026be54393432d4968edbc709de9ab1cb7f18642f4be038e9288a1a` |
| `btc-research-candles-46858989583` | 15592711360 | 152,335 | `cf1a1e134ede42a246829630f90bc3db4a857e309209bd1779a9c6b7a7998dc8` |
| `btc-paper-evidence-46858989583` | 15592611464 | 884 | `9d7ea02978673af36e5f4803ed21554ccc90a3afde0a8f15b00673a9f83f91a9` |
| `btc-liquidity-forward-46858989583` | 15592287254 | 712 | `95b89c92280bd2463c4194453c6ef97dae513619bc18e961721c29eb89da6081` |

Raw candle quality:

| Timeframe | Bars | Duplicate timestamps | Internal gaps | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2,600 | 0 | 0 | 0 |
| 30m | 1,300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

Independent aggregation of the 15m bars reconstructed all 1,300 complete 30m bars and all 650 complete 1h bars with zero OHLCV mismatches. Historical-only recovery is 96/48/24 bars and explicitly marks `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`; it is excluded from prospective sample size. The compact Classic forward record is only one new observation per timeframe.

## Classic Macro-Off independent reproduction

Reimplemented the repository's current `factors.py`, `classic_macro_off.py`, `adr_gate.py`, and `risk_ladder.py` formulas independently against the downloaded #254 raw candles. Results match the archived `VIPRASOL_CLASSIC_MACRO_OFF` forward record:

| Timeframe | Bull | Bear | New EMA9/21 crossover |
|---|---:|---:|---|
| 15m | 0/7 | 5/7 | None |
| 30m | 1/7 | 5/7 | None |
| 1h | 0/7 | 5/7 | None |

No new crossover; no hypothetical direction or risk ladder. ADR14 = 3,115.142857 USDC; current UTC-day range usage = 39.580849%. ATR14 = 223.107397 / 327.069627 / 489.220913 and ATR14×1.5 = 334.661095 / 490.604440 / 733.831370 USDC for 15m/30m/1h.

Original-source-supported Macro-Off settings remain explicit: `macroFactorOnInput=false`, EMA9/21 closed-bar crossover, 5/7 of seven technical factors, RSI14, MACD12/26/9, DMI14/14, volume SMA20, 15m confirmation RSI14, ADR14/100% exhaustion gate, ATR14×1.5, 1R/2R/3R, breakeven after TP1, New York Europe 03:00–12:00 and US 08:00–17:00 windows, and weekend blocking. Macro-On eight-factor stays separate; BTC-only Liquidity Lab remains experimental and separate.

This is independent reproduction of the repository research formulas, not certified TradingView parity. Remaining blockers: VWAP anchor/session alignment; lower-timeframe `request.security` merge semantics; DMI/ADX and ATR initialization/warmup; ADR daily-session boundaries; the previously documented +0.297805 USDC screenshot stop discrepancy; and no authenticated contiguous TradingView 15m/30m/1h exports including zero-signal bars. Do not tune settings to one screenshot.

## Daily paper audit — all 11 scheduled JSON archives

Downloaded all eleven genuine scheduled `btc-paper-audit-*` archives. All 11 ZIP CRC checks passed and all archive SHA-256 digests matched GitHub metadata.

| Audit | Records | Duplicate observations | Missing 15m/30m/1h bars |
|---|---:|---:|---|
| #7 | 19 | 6 | 33/9/0 |
| #8 | 29 | 7 | 66/20/0 |
| #9 | 22 | 0 | 70/24/2 |
| #10 | 23 | 0 | 71/24/1 |
| #11 | 23 | 1 | 71/24/2 |
| #12 | 23 | 0 | 70/24/1 |
| #13 | 23 | 0 | 70/24/1 |
| #15 | 27 | 3 | 67/21/0 |
| #17 | 27 | 3 | 66/20/0 |
| #20 | 21 | 0 | 74/27/3 |
| #21 | 12 | 0 | 79/34/12 |

The reports are overlapping rolling windows, not independent samples. I independently cross-matched all 33 source run IDs in strict schedule-only reports #20 and #21 against the full Actions inventory: all 33 are successful main-branch `Capture BTC research candles` `event=schedule` runs. Older reports #7–#17 are mixed-event; five source IDs are push runs and must not be described as scheduled evidence.

Latest daily [#21 / run #46783924807](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46783924807), artifact 15557529030, has 12 records, zero duplicate observations, coverage 12/96 (15m), 12/48 (30m), 12/24 (1h), and missing internal bars 79/34/12. Its schedule audit records 12 successful observations, zero failures and zero incomplete runs; the 12/192 configured-opportunity ratio is not exact missed-slot attribution. Daily #21 started 01:02:14Z on Dec 2, about 94m14s after the 23:28Z Dec 1 cron time. Daily #22 is not due until 2026-12-02 23:28Z.

Historical hypothetical trade rows across the rolling reports: six `DATA_GAP` records; one legacy `OPEN` after only two observed bars (#11); one legacy `SL` in #13 without causal-entry metadata, excluded from valid causal performance; and one causally entered 1h SHORT in #20 with one forward bar observed before `DATA_GAP`. #21 has zero candidates/open/closed trades. There are **zero valid resolved causal outcomes** across these reports. Zero trades and the two-bar OPEN are not profitability evidence.

The assumed fee remains 7 bps one-way per side on entry plus exit notional; it is illustrative, not measured execution cost. All `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified`, and `profitabilityClaimAllowed` flags remain false.

## Safety, Pages and permissions

- Current capture workflow remains read-only, uses eight best-effort cron opportunities/hour, 5-minute job timeout, and runs compileall plus all 319 research tests before sampling. Daily audit is read-only and restricts prospective evidence to successful main-branch schedule runs.
- Pages files are unchanged: `docs/index.html` SHA `1a12b4ba4811fa44beef7041a2b76fc1c63c054e`; `docs/app.js` SHA `a356480ba9ff88df11e950ce9c06ae407ff57661`.
- `main.protected=false`; repository rulesets endpoint is empty. Branch-protection GET returns HTTP 403 `Resource not accessible by integration`; the connected integration cannot inspect or configure that endpoint.
- No production code/test failure justified a repair. No production source, capture/audit workflow, Pine setting, Macro-On, Classic Macro-Off, Lab or Pages asset changed. No paid feed, secret, live Discord trade alert, wallet order or automatic trading was introduced. Profitability remains unproven.

## Next checks

1. Check whether capture #255 appears after the 11:37Z opportunity and continue measuring real intervals.
2. Inspect daily #22 only after its 23:28Z scheduled window.
3. Continue full-bar independent Classic Macro-Off parity; keep Macro-On and Lab isolated.
4. Keep all live trading/alert permissions disabled until separately verified and explicitly authorized.
