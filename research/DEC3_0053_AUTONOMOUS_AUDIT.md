# Autonomous BTC Dashboard QA — 2026-12-03 00:54 Manila / 16:54:04 UTC

## Executive status

- Current main is signature-verified at c96cfb14205d267a6142c5f048857f3591d2395f. The commit is the documentation-only PR #141 audit update. Main CI #46909958103 passed 319 tests; scheduled capture #257 also passed the same 319-test pre-sampling gate.
- New genuine scheduled capture #257 completed successfully on main: run #46929635207, created 16:53:47Z, completed 16:54:04Z, snapshot 16:53:54.979Z. It followed #256 by 119.07 minutes.
- All four #257 capture archives were downloaded. ZIP CRC and GitHub artifact SHA-256 matched 4/4; embedded forward, Lab and historical archive digests matched.
- All eleven scheduled daily paper-audit JSON archives (#7, #8, #9, #10, #11, #12, #13, #15, #17, #20, #21) were downloaded and rechecked. ZIP CRC and GitHub artifact SHA-256 matched 11/11.
- Daily #22 is scheduled for 2026-12-02 23:28Z / 2026-12-03 07:28 Manila; it is not yet due at this audit cutoff.
- No deterministic current source/test failure justified a code repair. This update is documentation-only. Original Pine source/settings, capture/daily workflows, Pages assets, Macro-On, Lab and trading permissions are unchanged.

## Repository and Actions inventory

Current main commit:
- SHA: c96cfb14205d267a6142c5f048857f3591d2395f
- Signature: verified
- Commit message: Research: Dec 2 23:49 autonomous BTC audit
- [Main commit](https://github.com/Elikers/hyperliquid-btc-dashboard/commit/c96cfb14205d267a6142c5f048857f3591d2395f)
- [Main safety CI #46909958103](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46909958103): push CI, 319 tests passed. This is not a market capture.

The complete eight-page Actions API inventory contains 711 runs:

| Event | Count |
|---|---:|
| schedule | 295 |
| push | 254 |
| pull_request | 160 |
| workflow_dispatch | 2 |
| Total | 711 |

There are 15 historical failed executions, all non-scheduled:
- 8 push failures
- 7 pull_request failures
- 0 scheduled failures

Failed run IDs and event classifications:
- pull_request: 46536798032, 44961487475, 44956803305, 44956743245, 44956075345, 44954306734, 44895687785
- push: 46147683092, 44963599180, 44897739711, 44894718022, 44893501442, 44893487622, 44890019678, 44890002483

Target workflow totals:
- Capture BTC research candles: 252 successful main-branch schedule runs, 5 successful push runs, 0 scheduled failures.
- BTC paper research daily audit: 11 successful main-branch schedule runs, 10 push runs (9 success, 1 failure), 0 scheduled failures.

Reference event provenance was directly rechecked:
- [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a successful push-triggered daily-audit smoke test, not a scheduled execution.
- [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first successful scheduled capture.

## Capture #257 and cadence

[Capture #257 / run #46929635207](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46929635207):
- event=schedule, branch=main, conclusion=success
- created/started 16:53:47Z
- frozen candle snapshot 16:53:54.979Z
- completed 16:54:04Z
- capture job successful; checkout, Python setup, compile/test gate, closed-candle collection, seven-factor evaluation, compact forward evidence, isolated Lab observation, historical-only archive and four artifact uploads all passed
- 319 unit tests passed before sampling

The preceding capture #256 started at 14:54:43Z. The #256-to-#257 run-creation interval is 119.07 minutes.

Across 252 successful main-branch scheduled captures there are 251 intervals:
- minimum 38.87 minutes
- median 58.60 minutes
- nearest-rank P90 88.00 minutes
- nearest-rank P95 119.07 minutes
- maximum 150.03 minutes
- 251/251 intervals exceed 15 minutes
- 107 exceed 60 minutes, 25 exceed 90 minutes, 12 exceed 120 minutes

The configured cron remains eight best-effort UTC opportunities per hour at minutes 7, 12, 22, 27, 37, 42, 52 and 57. Actual run creation timestamps are not exact cron-slot timestamps. Do not infer exact missed slots. The 15-minute collection objective remains unmet despite successful scheduled jobs.

## Capture #257 artifact integrity and raw candles

All four artifacts were downloaded and checked against GitHub metadata:

| Artifact | Artifact ID | Bytes | SHA-256 |
|---|---:|---:|---|
| btc-research-candles-46929635207 | 15633321773 | 152306 | 32b50be006bddda6d7bd2181622bfa124220bdc8f7a0f54b54d47fab4475f5f9 |
| btc-historical-candles-46929635207 | 15634275132 | 4707 | 27d42d520fd407e7fa04ae3e645150f7eccd33a434dcc385107563a46731da55 |
| btc-paper-evidence-46929635207 | 15634140404 | 920 | 82052884a8c67a28835e07a776fde21083bbcb47bd8deb25984241c9be860bb3 |
| btc-liquidity-forward-46929635207 | 15633516564 | 729 | c10e91444f8350d11aa3225b5f138fe87f0b6255595f04a2dbd556febb6d4172 |

All four ZIP CRC checks passed. Forward and Lab recordSha256 values were independently recomputed and matched; the historical archiveSha256 was independently recomputed and matched.

Raw closed candles:
| Timeframe | Bars | Duplicate timestamps | Internal gaps | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2600 | 0 | 0 | 0 |
| 30m | 1300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

Independent aggregation of 15m candles matched 1,299 complete 30m groups and 649 complete 1h groups with zero OHLCV/trade-count mismatches. One leading higher-timeframe bar is only partially represented at the bounded lookback edge; the trailing lower-timeframe group is incomplete because the next constituent candle was not yet closed. These are not internal gaps in the raw timeframe series.

The separate historical-only archive contains 96/48/24 bars (15m/30m/1h), but explicitly sets historicalOnly=true and recoveredCandlesAreForwardObservations=false. It is excluded from prospective paper sample size. The compact forward artifact has one observation per timeframe at this capture, not a performance sample. The separate BTC-only Lab observation has no candidate and remains experimental.

## Daily paper audit artifacts and evidence

The eleven successful scheduled daily audit runs and artifact IDs:
| Report | Run ID | Artifact ID | ZIP SHA-256 |
|---|---:|---:|---|
| #7 | 44964265413 | 14729919613 | 6848eb0beb2acaa329072e976e9ec668c99298ffb0d7b839ec9a8b4c826c3230 |
| #8 | 45086242420 | 14779148578 | e92e0c627d4e344acd7f175da9acdb2920850a25b714296070847237c86213e1 |
| #9 | 45294870463 | 14875024558 | a9ef824d090a59bd898a4cf100f361484ad593556ab318e31a5dc625aaf15132 |
| #10 | 45515555131 | 14975899439 | 7579f15eef6c1bed381b62e8ec6b746e18987df79ae9cc1444122ad89fa959d8 |
| #11 | 45726652713 | 15074552333 | cb03b641f8892dc6b786344ab37444072b24b568045b49918b60dc1e852b0aa6 |
| #12 | 45915791456 | 15161958107 | dd48e6c174e28aef8139be354023bb0fe4f17af05c0dc7f40dcd6fd0a58f3e0a |
| #13 | 46086453006 | 15239147281 | 99f7cb975e3eb298cabf9a530dd8cea9f7fddce960301abc7a174f398b9e05a2 |
| #15 | 46204558396 | 15287296240 | 6748ee3a24b315723edc29812e58f806fbb5458eb1d7b5ea93298384fe9764f6 |
| #17 | 46327090734 | 15335563707 | 9ba6561a3fb890f4bb1232b58cd0c81abdfe112c888354119742f4c01d934f5f |
| #20 | 46543203541 | 15437895611 | 302012a00c86be1f9c19e022b7127a2e43172a71231b08374f824c0a4b3e463b |
| #21 | 46783924807 | 15557529030 | 1d8675853619898c19d31277687a0b1baccacf73c1bbf76e498405deb7c50d37 |

All 11 archives passed ZIP CRC and SHA-256 comparisons against GitHub artifact metadata. Each archive contains one daily_forward_audit.json.

Report-level sample/coverage summary (missing bars ordered 15m/30m/1h):
| Report | Records | Duplicates | Missing bars | Hypothetical trade records |
|---|---:|---:|---:|---|
| #7 | 19 | 6 | 33/9/0 | 0 |
| #8 | 29 | 7 | 66/20/0 | 0 |
| #9 | 22 | 0 | 70/24/2 | 1 DATA_GAP |
| #10 | 23 | 0 | 71/24/1 | 2 DATA_GAP |
| #11 | 23 | 1 | 71/24/2 | 2 DATA_GAP, 1 OPEN |
| #12 | 23 | 0 | 70/24/1 | 0 |
| #13 | 23 | 0 | 70/24/1 | 1 legacy SL |
| #15 | 27 | 3 | 67/21/0 | 0 |
| #17 | 27 | 3 | 66/20/0 | 0 |
| #20 | 21 | 0 | 74/27/3 | 1 DATA_GAP |
| #21 | 12 | 0 | 79/34/12 | 0 |

Latest report #21:
- 12 capture records, zero duplicate observations.
- Expected 24h closed bars: 96/48/24; observed unique closed bars: 12/12/12.
- Internal missing bars: 79/34/12. Additional leading unobserved bars: 5/2/0. Total unobserved: 84/36/12.
- Coverage: 12.5% / 25% / 50%; no timeframe has continuous coverage.
- Zero candidates, zero open trades, zero closed trades, zero resolved outcomes.
- Schedule-health window: 12 observed successful scheduled captures against 192 configured cron opportunities; zero recorded scheduled failures and zero incomplete runs. This ratio is not a per-slot success probability and exact skipped slots are not verified.

Provenance:
- Independently cross-checked all 21 source run IDs in report #20 and all 12 in report #21: 33/33 are completed successful main-branch event=schedule captures.
- Older mixed-event reports #7–#17 contain five verified push-triggered capture IDs: 44895884495, 44956151280, 44959978832, 44966844586 and 46232902907. They must not be counted as scheduled successes.
- All other source IDs in the two strict reports were independently confirmed against the current Actions inventory.

Historical trade interpretation:
- Six DATA_GAP candidate records across the rolling reports.
- One legacy OPEN record after only two forward bars; it is unresolved, not a win.
- One legacy SL record without causal-entry metadata; it is excluded from valid causal performance.
- The causal 1h SHORT in report #20 has only one forward bar before DATA_GAP and is unresolved.
- Zero valid resolved causal outcomes across these reports.

The fee assumption is 7 bps one-way per side, applied to entry and exit notional as an illustrative hypothesis. It is not measured spread, slippage, funding or actual fills. All reports keep originalViprasolVerified=false, discordEligible=false, automaticTrading=false, profitableStrategyVerified=false and profitabilityClaimAllowed=false. A zero-trade report is not evidence of profitability.

## Independent Classic Macro-Off reproduction from #257

The original private Library Pine v6 source was re-materialized and SHA-256 verified: 64,246 bytes, SHA-256 00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de. It was not copied into this public repository.

The original source settings were rechecked:
- EMA9/21 with bar-close crossover.
- Explicit Macro-Off override; seven technical factors, minimum score 5/7.
- 15m RSI14 confirmation.
- Europe 03:00–12:00 and US 08:00–17:00 America/New_York session windows; weekend entries blocked.
- ADR14 with 100% exhaustion threshold.
- ATR14 stop multiplier 1.5; 1R/2R/3R targets; move stop to breakeven after TP1.

Independent implementation of the repository's current seven-factor formulas on #257 raw candles reproduced the compact forward artifact:
| Timeframe | Bull | Bear | New EMA9/21 crossover |
|---|---:|---:|---|
| 15m | 3/7 | 2/7 | None |
| 30m | 0/7 | 6/7 | None |
| 1h | 1/7 | 5/7 | None |

ADR14 is 3,115.142857 USDC. Current UTC-day range usage is 49.307530%. Independently calculated ATR14×1.5 distances are:
- 15m: 383.947085 USDC
- 30m: 499.478150 USDC
- 1h: 687.663812 USDC

No new EMA crossover occurred. The 30m and 1h bearish scores do not create entries without a new crossover. No hypothetical entry or risk ladder was emitted.

This is an independent reproduction of the current Python research formulas, not certified TradingView parity. Remaining differences/blockers include TradingView session VWAP anchoring, lower-timeframe request.security merging with lookahead_off, DMI/ADX and ATR initialization details, daily ADR/session boundary equivalence, and the previously recorded +0.297805 USDC single-screenshot stop discrepancy. No source setting or parameter was tuned. No authenticated contiguous TradingView exports containing every closed bar, factor booleans and zero-signal bars for all three timeframes are available.

Macro-On eight-factor research remains separate and unchanged. The BTC-only Lab remains separate and experimental.

## Source, workflow, safety and permissions

Current capture workflow uses the best-effort eight-slot cron, five-minute timeout, non-cancelling concurrency, compileall and the full research unit suite before sampling. The daily audit uses 23:28Z cron, a 25-minute timeout, read-only Actions permission, the same pre-read test gate and uploads btc-paper-audit-<run_id>. The current collector independently allowlists only completed successful main-branch schedule captures and validates observation timestamps; push, pull_request, manual, failed and incomplete runs are excluded from prospective paper evidence.

Historical failures:
- #46536798032: old timestamp-window regression test; current collector enforces after < capturedAtUtc <= now and the regression test is present in the passing suite.
- #46147683092: old historical backtest failed on missing Counter; current source imports Counter and regression coverage is in the 319-test suite. The dedicated historical workflow has not been rerun end-to-end after the fix.
- #44963599180: old historical workflow shell continuation failure; current workflow command is corrected.
- #44897739711: old push-triggered daily-audit artifact redirect HTTP 401; current safe redirect handler strips the GitHub bearer token on approved HTTPS artifact-storage redirects.
These are historical non-scheduled failures. No current deterministic code/test failure justified a production repair in this audit.

Branch protection remains a permission blocker:
- Repository metadata reports admin permission, but the connected GitHub integration cannot read the branch-protection endpoint (HTTP 403 Resource not accessible by integration).
- main.protected=false; rulesets endpoint is empty.
- No branch protection change was attempted.

Pages files remain unchanged:
- docs/index.html SHA 1a12b4ba4811fa44beef7041a2b76fc1c63c054e
- docs/app.js SHA a356480ba9ff88df11e950ce9c06ae407ff57661

No paid feeds, secrets, live Discord trading alerts, wallet orders or automatic trading were used or enabled.

## Next priorities

1. Continue checking real scheduled capture intervals; do not infer exact skipped cron slots.
2. Inspect daily #22 only after its actual scheduled execution.
3. Continue full-bar independent Classic Macro-Off parity using authenticated original TradingView reference exports if available; keep Macro-On and Lab separate.
4. Rerun the dedicated historical backtest workflow only through a safe current-main trigger when available.
5. Preserve original Pine source/settings, working Pages chart and all research-only safety flags.

## Disposition

Capture #257 and all inspected artifacts are intact. Scheduled jobs are succeeding when launched, but actual cadence remains far from 15 minutes. Paper coverage is inadequate, there are no valid resolved causal outcomes, TradingView parity is incomplete, and profitability is unproven.
