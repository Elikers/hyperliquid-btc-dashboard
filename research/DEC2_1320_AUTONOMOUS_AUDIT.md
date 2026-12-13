# Dec 2, 2026 — 13:20 Manila autonomous audit

Cutoff: **2026-12-02 05:20:59 UTC**. Repository: [Elikers/hyperliquid-btc-dashboard](https://github.com/Elikers/hyperliquid-btc-dashboard).

## Repository and CI

- Main: [`ed852b474a5addd7bb6675dacdad83042b3883fd`](https://github.com/Elikers/hyperliquid-btc-dashboard/commit/ed852b474a5addd7bb6675dacdad83042b3883fd); GitHub reports the commit signature verified.
- [PR #125](https://github.com/Elikers/hyperliquid-btc-dashboard/pull/125) merged at 03:48:53Z. Latest main CI [#46805326673](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46805326673) completed successfully. The `offline-tests` job passed checkout, Python setup, syntax check, offline market-data/parity tests and no-live-alert verification; the log explicitly reports **Ran 319 tests — OK**.
- Main's latest commit changes documentation only. No strategy, capture workflow, Pine input, live-alert permission or Pages chart was modified.

## Actions inventory and event classification

The exact requested Actions API inventory was paged through all seven pages: **671 unique runs**.

| Workflow | schedule/main success | push success | push failure | scheduled failures/incomplete |
|---|---:|---:|---:|---:|
| Capture BTC research candles | 246 | 5 | 0 | 0 |
| BTC paper research daily audit | 11 | 9 | 1 | 0 |

Across the entire repository inventory, the 15 historical failed runs classify as **8 push + 7 pull_request**; there are no scheduled failures and no incomplete runs. Event provenance matters:

- [Run #44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259), 2026-11-21, is a successful **push** daily-audit smoke, not a scheduled execution.
- [Run #44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838), 2026-11-21, is the first successful **schedule** capture.

## 15-minute capture cadence

Latest genuine scheduled capture: [#251 / run 46802113802](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46802113802).

- Event/branch: `schedule` / `main`; start 03:22:42Z; snapshot 03:22:49.605Z; completion 03:22:57Z; all 16 capture steps succeeded.
- At 05:20:59Z the snapshot was 118.16 minutes old. No #252 was present.
- The configured cron is `7,12,22,27,37,42,52,57 * * * *`. Fifteen configured timestamps after #251 (first 03:27Z, last 05:12Z) had elapsed with no newer run record. This does not establish exact missed trigger delivery or a failed execution.
- Across 245 adjacent successful scheduled-run intervals: minimum 38.87m, median 58.07m, p90 84.71m, p95 103.51m, maximum 150.03m; 245/245 exceed 15m, 101 exceed 60m, 19 exceed 90m, and 7 exceed 120m.

### Capture #251 artifact integrity

| Artifact | ID | ZIP bytes | SHA-256 |
|---|---:|---:|---|
| Raw research candles | 15567595077 | 152,495 | `088ec414f9383af5aef1a7c5b4b90f3192f831a0239d8a5d5a63d8696bfa7e4c` |
| Compact Classic forward | 15566851469 | 932 | `03a822210d36283aef5e473edf65d297a6432064cb9e452c73e1df4321f2a346` |
| Liquidity Lab | 15567181039 | 724 | `f4790420f38a22efe150745c411cff25de72a955b28d75dbb9ba65c465635488` |
| Historical-only candles | 15566574644 | 4,760 | `f4fd75a265cd4c76bd99b9001e29bba60c43651559625fc49dbe1a7d4f677d95` |

All four ZIP CRC checks and GitHub artifact SHA-256 comparisons passed. The compact forward, Lab and historical embedded JSON digests were independently recomputed and matched.

| Timeframe | Historical bars | Duplicate timestamps | Internal gaps | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2,600 | 0 | 0 | 0 |
| 30m | 1,300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

Independent 15m-to-higher-timeframe reconstruction matched 1,299 complete 30m groups and 649 complete 1h groups; one boundary group per higher timeframe was partial, with zero OHLCV mismatches. These are historical lookback bars, not forward observations.

## Daily paper audit — all 11 scheduled JSON archives

All 11 genuine main-branch scheduled daily-audit artifacts were downloaded again. Each archive passed ZIP CRC and its SHA-256 matched GitHub artifact metadata.

| Report | Source records | Duplicate observations | Missing internal bars 15m/30m/1h | Hypothetical trade records |
|---:|---:|---:|---:|---|
| #7 | 19 | 6 | 33/9/0 | none |
| #8 | 29 | 7 | 66/20/0 | none |
| #9 | 22 | 0 | 70/24/2 | 1 DATA_GAP |
| #10 | 23 | 0 | 71/24/1 | 2 DATA_GAP |
| #11 | 23 | 1 | 71/24/2 | 2 DATA_GAP; 1 OPEN after 2 bars |
| #12 | 23 | 0 | 70/24/1 | none |
| #13 | 23 | 0 | 70/24/1 | 1 legacy SL, excluded from causal resolved evidence |
| #15 | 27 | 3 | 67/21/0 | none |
| #17 | 27 | 3 | 66/20/0 | none |
| #20 | 21 | 0 | 74/27/3 | 1 DATA_GAP |
| #21 | 12 | 0 | 79/34/12 | none |

Reports #7–#17 are historical mixed-event reports: 216 distinct source capture IDs include five push-triggered captures. The five push IDs are `44895884495`, `44956151280`, `44959978832`, `44966844586`, and `46232902907`. Do not describe those older reports as scheduled-only. PR #90's collector correction is reflected in #20 and #21: both are strict schedule-only, and #21's 12 source runs were individually verified as successful main-branch scheduled captures.

### Latest report #21

[Daily audit #21 / run 46783924807](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46783924807) is a successful genuine schedule execution, delayed about 94m14s after its configured 23:28Z time. Its artifact #15557529030 is 2,656 bytes; ZIP CRC passed and SHA-256 matched `1d8675853619898c19d31277687a0b1baccacf73c1bbf76e498405deb7c50d37`.

| Timeframe | Observed / expected 24h closed bars | Coverage | Missing internal bars |
|---|---:|---:|---:|
| 15m | 12/96 | 12.5% | 79 |
| 30m | 12/48 | 25% | 34 |
| 1h | 12/24 | 50% | 12 |

It has 12 source records, zero duplicates, zero candidates, zero open trades, zero closed trades and zero resolved causal outcomes. Daily #22 is not due until 2026-12-02 23:28Z. Zero trades is not profitability evidence.

The assumed cost is **7 bps one-way per side**, applied to entry plus exit notional; it is illustrative, not measured spread, slippage, funding or fills. All 11 reports keep original-source verification, profitable-strategy verification, Discord eligibility, automatic trading and profitability-claim flags false. Across overlapping reports, six DATA_GAP candidates, one legacy OPEN after two bars and one noncausal legacy SL are not valid resolved causal performance evidence; valid resolved causal outcomes remain zero.

## Independent original Viprasol Classic Macro-Off reproduction

The original Pine v6 source was re-materialized from the private Library: **64,246 bytes**, SHA-256 `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`. It was not copied into this public repository.

Original source settings reviewed: EMA9/21, closed-bar crossover, minimum score 5 (source clamps to 5/7 when `macroFactorOnInput=false`), seven technical factors, RSI14 confirmation, ADR14/100% exhaustion gate, ATR14×1.5, three 1R/2R/3R targets and breakeven after TP1. The Python path remains separated into `classic_macro_off.py`, `classic_decision.py`, `factors.py`, `adr_gate.py` and `risk_ladder.py`.

Using #251's downloaded closed candles, I independently recomputed the seven factor votes and risk inputs:

| Timeframe | Bull / 7 | Bear / 7 | New EMA9/21 crossover |
|---|---:|---:|---|
| 15m | 1 | 6 | none |
| 30m | 2 | 5 | none |
| 1h | 1 | 4 | none |

All three chart bars were outside the configured New York Europe/US sessions. ADR14 was 3,115.142857 USDC and current UTC-day range usage 17.5915%. ATR14 was 225.821603 / 312.631256 / 485.083207 (15m/30m/1h); ATR×1.5 was 338.732404 / 468.946885 / 727.624810. No candidate, entry or risk ladder was generated. The recomputation matches the archived research output, but is not an authenticated TradingView comparison.

Unresolved parity: VWAP anchor/session semantics, lower-timeframe `request.security` merge behavior, DMI/ADX and ATR warmup, and ADR daily-session boundaries. No authenticated independent TradingView full closed-bar/no-signal export is available. Macro-On eight-factor and experimental Lab remain separate and unchanged.

## Permission and safety disposition

- Main reports `protected=false`; rulesets are empty. Branch-protection GET returns HTTP 403 through the connected GitHub integration. An administrator-capable connection is required to enable required checks, review rules and force-push protection.
- The public Pages chart files and source settings were not changed. The site remains read-only; no paid feed, secret, live Discord alert, wallet order or automatic trading was introduced.
- No new source-code or test failure was found, so no production repair was justified. The significant operational finding is the continued stale capture gap, not a scheduled-run failure.
- Profitability remains unproven.
