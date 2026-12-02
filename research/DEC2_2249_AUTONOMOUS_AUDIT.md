# Autonomous BTC research audit — 2026-12-02 22:49 Manila / 14:49:07 UTC

## Executive result

- Current `main`: signature-verified `9584b792ce2f45d7c90a51e3b75a0d51091b5eaf` (PR #138, docs-only post-merge commit).
- Latest genuine scheduled capture remains #255, run [46882146784](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46882146784), created 2026-12-02 12:32:38Z, snapshot 12:32:45.674Z, completed 12:32:57Z. At this audit cutoff it is 136m29s old. No #256 is present in the complete Actions inventory; 18 configured cron opportunities elapsed since #255, but exact missed-slot attribution is not available. Next configured opportunity is 14:52Z.
- Capture cadence remains far below the 15-minute objective. No scheduled capture failure is recorded; the issue is absence/delay of scheduled executions, not a failed Python capture job.
- Four #255 capture archives and all eleven scheduled daily-audit JSON archives were downloaded, CRC-checked and SHA-256 matched to GitHub artifact metadata (15/15).
- Latest daily audit remains #21, run [46783924807](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46783924807). Daily #22 is due at 23:28Z and is not yet due.
- Independent Classic Macro-Off raw-candle calculations reproduce the compact #255 observation. No new EMA9/21 crossover occurred, so no candidate or 1R/2R/3R ladder was emitted. TradingView parity and profitability remain unverified.

## Required durable documents read first

Read current-main copies of:
- `PROJECT_STATE.md`
- `DECISIONS.md`
- `HANDOFF.md`
- `research/VERIFICATION_STATUS.md`

D-001 through D-014 remain in force. In particular, preserve the public Pages chart, keep original Viprasol Classic Macro-Off separate from Macro-On and experimental Lab, and count only successful main-branch `event=schedule` capture runs as prospective evidence.

## Current main, PRs and CI

- Current main ref: `9584b792ce2f45d7c90a51e3b75a0d51091b5eaf`; GitHub commit verification is valid.
- PR #137 and PR #138 are merged documentation-only updates. The compare from capture #255's head commit `80998202912dc82d32bd6273fa7f4ec2b24a0dcd` to current main contains only `HANDOFF.md`, `PROJECT_STATE.md`, `research/VERIFICATION_STATUS.md`, and the two prior audit reports; no source, workflow, Pine setting or Pages asset changed.
- PR #138 verification: [PR CI #46896925500](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46896925500) and [main push CI #46897013443](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46897013443) passed. The main log records 319 tests passed and the no-live-alert guard. These are PR/push CI runs, not market captures.
- Capture #255 itself also ran the 319-test suite successfully before sampling; its collection step then produced 2,600/1,300/650 closed bars.
- Current source/workflow files inspected: `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, `research/capture_public_btc.py`, `research/collect_forward_artifacts.py`, `research/forward_paper_ledger.py`, `research/factors.py`, `research/adr_gate.py`, `research/classic_macro_off.py`, `research/classic_decision.py`, `research/risk_ladder.py`, and their tests.

## Complete Actions inventory

Fetched all eight pages of the requested Actions API with `per_page=100` (703 runs total):

| Event | Runs |
|---|---:|
| schedule | 293 |
| push | 251 |
| pull_request | 157 |
| workflow_dispatch | 2 |
| **Total** | **703** |

There are 15 retained historical failures: 8 push and 7 pull_request. No scheduled run in this inventory has a failure conclusion.

Target workflow breakdown:

| Workflow | schedule / main | push |
|---|---:|---:|
| Capture BTC research candles | 250 success, 0 failure, 0 incomplete | 5 success |
| BTC paper research daily audit | 11 success, 0 failure, 0 incomplete | 9 success, 1 failure |

Reference event classification:
- [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is the successful 2026-11-21 **push** daily-audit smoke test, not a scheduled daily audit.
- [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first successful 2026-11-21 **schedule** capture.

The old daily-audit push failure [#44897739711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897739711) was an artifact-storage redirect HTTP 401, not a scheduled failure. Current `collect_forward_artifacts.py` strips the GitHub bearer token on approved cross-host HTTPS artifact redirects and includes redirect-security regression tests. The historical backtest push failure #46147683092 was a missing `Counter` import, now present in current source; its dedicated historical workflow has not yet been rerun. PR test failure #46536798032 was an out-of-window timestamp regression; current collector filtering and regression test are present, and current main CI passes.

## 15-minute capture cadence

The workflow still has eight best-effort UTC cron opportunities per hour: `7,12,22,27,37,42,52,57`. GitHub does not guarantee schedule dispatch.

The 250 successful main-branch scheduled captures produce 249 adjacent run-creation intervals:

| Metric | Minutes |
|---|---:|
| Minimum | 38.87 |
| Median | 58.45 |
| P90 | 87.72 |
| P95 | 118.23 |
| Maximum | 150.03 |
| Intervals greater than 15m | 249/249 |
| Greater than 60m | 105 |
| Greater than 90m | 23 |
| Greater than 120m | 11 |

Latest capture intervals include #250→#251 142.50m, #251→#252 132.98m, #252→#253 132.38m, #253→#254 145.62m, and #254→#255 138.95m.

Do not infer exact skipped cron slots from run-creation timestamps. The eight cron expressions are opportunities, not guaranteed executions. The current gap is operational scheduling/dispatch, not a recorded scheduled Python failure.

## Capture #255 artifact integrity and candle data

Run [#46882146784](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46882146784) is main / event=schedule / completed / success. Its capture job completed 16/16 steps. Four artifacts were downloaded and verified:

| Artifact | ID | Size | SHA-256 |
|---|---:|---:|---|
| Raw research candles | 15602652797 | 152,404 B | `37d4d55739cb96ee336d12df5e94893878cbdc5ebe346961002e87cb1f418f25` |
| Historical-only recovery | 15603765581 | 4,746 B | `41f3a6d12aac8322ff1e4146c0d2a0b07f495837136ed805146f0889ed9fa9dd` |
| Liquidity Lab forward | 15603510886 | 720 B | `2edcc45d64cce431b30b0c2a64333839dfb16de39f2ce208c34934371be8b2dd` |
| Classic forward evidence | 15601584002 | 909 B | `eb5681f72ae1ae0629c191481e6e967d2df59e087ce141f5fe02de0c61b5855a` |

All four ZIP CRC checks passed and each SHA-256 equals the GitHub artifact API digest. Embedded record digests independently match for Classic forward (`44507d81a94e49aa20fd8127ad9bff757e6fa930f836996609537706e924a971`), Lab forward (`6a4eda5a8ee9e5b8a260c06cd68b24fb42c79c7d7b4f1ae7297f2e7076e6355a`) and historical-only recovery (`c8de5669c145b0945b96ed145c354ddee28822b5f062affe021967dd7378c025`).

Raw closed candles:

| Timeframe | Bars | Duplicate timestamps | Internal gaps | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2,600 | 0 | 0 | 0 |
| 30m | 1,300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

Independent 15m aggregation reconstructed all 1,300 30m candles and 649 complete 1h candles with zero OHLCV or trade-count mismatches. One leading hourly group is only partially covered by the bounded 15m lookback; the trailing 12:00 UTC hour was still in progress at the 12:32:45.674Z snapshot and is correctly absent from the closed 1h series. The historical-only archive contains 96/48/24 bars and is not prospective evidence. The compact Classic artifact is only one new observation per timeframe, not a performance sample.

## Daily paper audit artifacts

The eleven real scheduled `btc-paper-audit-*` archives were downloaded. All 11 ZIP CRC checks and SHA-256 values match the GitHub artifact API digests. Runs are #7, #8, #9, #10, #11, #12, #13, #15, #17, #20 and #21.

| Report | Records | Duplicate observations | Missing internal bars 15m/30m/1h |
|---|---:|---:|---:|
| #7 | 19 | 6 | 33 / 9 / 0 |
| #8 | 29 | 7 | 66 / 20 / 0 |
| #9 | 22 | 0 | 70 / 24 / 2 |
| #10 | 23 | 0 | 71 / 24 / 1 |
| #11 | 23 | 1 | 71 / 24 / 2 |
| #12 | 23 | 0 | 70 / 24 / 1 |
| #13 | 23 | 0 | 70 / 24 / 1 |
| #15 | 27 | 3 | 67 / 21 / 0 |
| #17 | 27 | 3 | 66 / 20 / 0 |
| #20 | 21 | 0 | 74 / 27 / 3 |
| #21 | 12 | 0 | 79 / 34 / 12 |

These are overlapping rolling 24-hour reports; do not sum their record or duplicate counts as independent samples. Reports #7–#17 are legacy mixed-event reports and contain five push-triggered source captures. Exclude those push IDs from strict prospective schedule evidence. Reports #20 and #21 are schedule-only: all 21/21 source IDs in #20 and all 12/12 source IDs in #21 were independently verified against the complete Actions inventory as completed successful main-branch `event=schedule` captures.

Latest #21:
- 12 records; zero duplicate observations.
- Unique observed closed bars: 12/96 (15m), 12/48 (30m), 12/24 (1h).
- Internal missing bars: 79 / 34 / 12; total unobserved including leading edges: 84 / 36 / 12.
- Coverage: 12.5% / 25% / 50%; no timeframe has continuous coverage.
- Zero candidates, zero open trades, zero closed trades and zero resolved causal outcomes.
- Its schedule-health window reports 12 successful scheduled runs, zero failures, zero incomplete, against 192 configured opportunities. This is a volume comparison, not proof of exact missed slots.

Across the overlapping historical reports, the unique candidate history comprises six DATA_GAP outcomes, one legacy OPEN after only two observed bars, one legacy SL without causal-entry metadata, and one causally entered 1h SHORT in #20 that had only one forward bar before DATA_GAP. The legacy SL is not a valid causal performance result; the two-bar OPEN is unresolved. There are zero valid resolved causal outcomes.

The ledger's fee/slippage assumption is 7 bps one-way per side applied to entry plus exit notional. It is illustrative, not measured spread, slippage, funding or fills. All daily reports keep `originalViprasolVerified=false`, `discordEligible=false`, `automaticTrading=false`, `profitableStrategyVerified=false`, and `profitabilityClaimAllowed=false`. Zero candidates or zero trades is not evidence of profitability.

Daily #22 is scheduled for 2026-12-02 23:28Z (2026-12-03 07:28 Manila), after this audit cutoff; it is not overdue.

## Independent original Viprasol Classic Macro-Off reproduction

The original user-supplied Pine v6 Library file was re-materialized and hashed: 64,246 bytes, SHA-256 `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`. It was not copied into the public repository.

The original Pine source defaults Macro-On. The selected Classic configuration explicitly sets `macroFactorOnInput=false`, giving seven technical factors and `minScoreEff=min(5,7)=5`. Original source settings confirmed:
- EMA9/EMA21, bar-close crossover.
- Seven technical factors: VWAP, RSI14, MACD(12,26,9), EMA alignment, DMI/ADX(14,14), volume above SMA20 with candle direction, and 15m RSI14 confirmation.
- Minimum score 5/7.
- New York Europe 03:00–12:00 and US 08:00–17:00 sessions; weekend entries blocked.
- ADR14, block at 100% of ADR used.
- ATR14 × 1.5 stop distance; targets 1R/2R/3R; breakeven after TP1.

Independent reimplementation of the current main `factors.py`, `adr_gate.py`, `classic_macro_off.py` and Wilder ATR calculations against #255 raw candles reproduces the compact Classic record:

| Timeframe | Bull | Bear | New EMA9/21 crossover |
|---|---:|---:|---|
| 15m | 5/7 | 0/7 | None |
| 30m | 3/7 | 2/7 | None |
| 1h | 2/7 | 3/7 | None |

ADR14 = 3,115.142857 USDC; UTC-day range usage = 39.580849%. ATR14 × 1.5 distances are 272.784994 / 434.274814 / 700.640314 USDC for 15m/30m/1h. The latest bars are on Wednesday within the selected New York session windows. No new crossover occurred; therefore no candidate, hypothetical entry or risk ladder was produced.

This reproduces the repository's research formulas, not certified TradingView parity. Outstanding differences include `ta.vwap(hlc3)` anchor/session behavior, lower-timeframe `request.security` merge semantics, DMI/ADX and ATR warmup initialization, Pine daily ADR boundaries, and the previously recorded +0.297805 USDC stop discrepancy. Independent contiguous TradingView exports including zero-signal bars are still required. Macro-On eight-factor remains separate; BTC-only Lab remains experimental and separate. Original Pine settings are unchanged.

## Pages and permissions

- `docs/index.html` blob remains `1a12b4ba4811fa44beef7041a2b76fc1c63c054e`.
- `docs/app.js` blob remains `a356480ba9ff88df11e950ce9c06ae407ff57661`.
- [Public ELIKERS BTC Dashboard](https://elikers.github.io/hyperliquid-btc-dashboard/) remains the working Pages chart.
- `main.protected=false`; repository rulesets endpoint is empty. Branch-protection GET returns HTTP 403 `Resource not accessible by integration`. The connected integration cannot read or configure branch protection; administrator-capable GitHub access remains required.

## Disposition

No deterministic scheduled capture, daily collector, strategy or test defect was found that justified a production code change. The 15-minute gap is a GitHub schedule/dispatch reliability problem; adding more cron entries is not a guarantee of execution. The latest main/PR CI and #255 capture pre-sampling tests pass. This audit therefore changes documentation only.

No paid feeds, secrets, wallet orders, automatic trading, live Discord trade alerts or unverified profitability claims were introduced.
