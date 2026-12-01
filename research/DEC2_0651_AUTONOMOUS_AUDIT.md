# ELIKERS BTC Dashboard — autonomous QA audit

**Cutoff:** 2026-12-02 06:51:04 Asia/Manila (2026-12-01 22:51:04 UTC)  
**Repository:** `Elikers/hyperliquid-btc-dashboard`  
**Main:** `6a4e68cfa0bbbb1d87ef68f36b4c689d6e95d51c` (signature verified)

## 1. Required documents and current repository

Read before inspection: `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md`, and `research/VERIFICATION_STATUS.md`.

- [PR #117](https://github.com/Elikers/hyperliquid-btc-dashboard/pull/117) merged.
- Main post-merge CI [#46751387854](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46751387854) passed **319 tests**, syntax checks and the no-live-alert check.
- The current main log explicitly records `test_excludes_capture_timestamp_outside_24h_window ... ok`.
- This audit's proposed changes are documentation-only. Production code, capture and daily workflows, original Pine source/settings, Macro-Off, Macro-On, Lab and `docs/**` Pages files are unchanged.

## 2. Actions inventory and event provenance

The exact repository Actions endpoint was paginated across seven pages: **646 total runs**.

| Workflow | Genuine main `event=schedule` success | Scheduled failure | Scheduled incomplete |
|---|---:|---:|---:|
| Capture BTC research candles | 243 | 0 | 0 |
| BTC paper research daily audit | 10 | 0 | 0 |

There are **15 historical failures overall**: 8 `push`, 7 `pull_request`, and zero scheduled failures. These are not failures of the scheduled capture or scheduled daily-audit executions.

Reference runs:

- [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259): daily-audit smoke, **event=push** (2026-11-21).
- [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838): first genuine scheduled capture, **event=schedule**.

### Historical PR fixture failure and resolution

[PR run #46536798032](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46536798032) failed one test on a PR branch, not on schedule. The test's supposed stale timestamp (2026-11-20 11:59:59 UTC) was only 23h 03m before its original test clock (2026-11-21 11:03 UTC), so the assertion was wrong. [PR #90](https://github.com/Elikers/hyperliquid-btc-dashboard/pull/90) corrected the fixture clock to 12:00 UTC, making 11:59:59 exactly 24h 1s stale, and also added the scheduled-run provenance allowlist. Its final PR CI passed 318 tests. Current main CI independently confirms the same regression test passes in the 319-test suite.

## 3. Capture cadence

Latest genuine scheduled capture: [#248 / run #46750300093](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46750300093).

| Detail | Verified value |
|---|---|
| Event / branch | `schedule` / `main` |
| Started | 2026-12-01 21:34:10 UTC |
| Completed | 2026-12-01 21:34:31 UTC |
| Snapshot timestamp | 2026-12-01 21:34:16.131 UTC |
| Job steps | 16/16 success |
| Pre-sampling tests | 319 passed |
| Snapshot age at cutoff | 76.8 minutes |
| Newer capture #249 | Not present |

Across 242 adjacent scheduled run-start intervals:

| Metric | Minutes |
|---|---:|
| Minimum | 38.87 |
| Median | 57.67 |
| P90 | 84.32 |
| P95 | 90.67 |
| Maximum | 150.03 |
| Over 15 minutes | 242/242 |
| Over 60 / 90 / 120 minutes | 98 / 16 / 6 |

The 15-minute observation objective is unmet. These are actual run-start gaps; exact missed cron slots are not asserted because GitHub schedule creation is best-effort. At cutoff 22:51:04 UTC, the next configured cron opportunity (22:52 UTC) was not yet due.

## 4. Capture #248 archive integrity

All four artifacts were independently downloaded. Every ZIP passed CRC testing and the downloaded archive SHA-256 matched the GitHub artifact digest.

| Artifact | Artifact ID | SHA-256 |
|---|---:|---|
| Raw BTC candles | 15541758353 | `262fb15b88b693afce3fee44f13ead7c3a9dffe163e7471d7624fcca2a945144` |
| Classic forward | 15542572015 | `aba3e32f7c422ca738de8b4a5456d054d9610dd251d315291c6a764b4d680a56` |
| Liquidity Lab | 15541908159 | `ffeaeed103639eaa3841ba165f3c2596160626f679eb94d57d211b06085f0956` |
| Historical-only recovery | 15541573450 | `fcda2e249a788f391afeba9e42e4303a74521d22c0b1cf6f77e9c8dc2aad35db` |

The embedded canonical JSON digests independently recomputed and matched:

- Classic forward `recordSha256`: `460e6399ca25c94643a196168061f4ac0735c3e47505846a394b1038cdbebfac`.
- Lab `recordSha256`: `687ae3609c6f373783bee23558b112383fca1ab873ecafeb6d419be5c326bde2`.
- Historical-only `archiveSha256`: `382a1fe41203f14fdf50fd8c257b6f8a86ff3d39c16deaa65605750393c65445`.

### Raw candle checks

| Timeframe | Closed bars | Duplicate timestamps | Internal gaps | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2,600 | 0 | 0 | 0 |
| 30m | 1,300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

Reconstruction from 15m candles matched all 1,300 complete 30m groups and all 649 complete 1h groups, with zero OHLCV mismatches. The leading 1h lookback group is partial at the start of the 15m history; the trailing 15m group is not yet a completed 1h candle. These boundary groups were excluded, not counted as internal gaps.

The 2,600/1,300/650 bars are historical lookback data, not 2,600/1,300/650 forward observations.

## 5. Daily paper-audit archives and provenance

All ten genuine scheduled daily-audit workflow archives (#7–#13, #15, #17, #20) were downloaded. All ten passed ZIP CRC and GitHub SHA-256 verification, each contained one `daily_forward_audit.json`, and none was truncated.

**Important correction:** the nine pre-PR-90 reports (#7–#17) are genuine scheduled audit executions, but their underlying rolling ledger was not strictly schedule-only. Their 216 distinct capture source IDs included 211 scheduled and 5 push-triggered captures. The five push IDs were `44895884495`, `44956151280`, `44959978832`, `44966844586`, and `46232902907`. Therefore their historical general ledger/coverage must not be described as pure scheduled forward evidence.

PR #90 changed `research/collect_forward_artifacts.py` to build an allowlist from completed, successful, main-branch `event=schedule` capture runs, then check each record's capture timestamp against the 24h window. Push, pull_request, manual, failed, incomplete and non-main artifacts are excluded from prospective replay and coverage. Schedule-health reporting still counts real scheduled failures/incomplete executions.

### Historical report inventory

The 24h coverage columns are observed unique closed bars / expected bars (15m/30m/1h). “Missing” is the ledger's internal missing-bar count, not the full-window unobserved count.

| Report | Read records | Duplicates | Internal missing 15m/30m/1h | Trade rows | 24h coverage 15m/30m/1h |
|---|---:|---:|---:|---:|---|
| #7 | 19 | 6 | 33/9/0 | 0 | 19/96 · 18/48 · 14/24 |
| #8 | 29 | 7 | 66/20/0 | 0 | 28/96 · 27/48 · 23/24 |
| #9 | 22 | 0 | 70/24/2 | 1 DATA_GAP | 22/96 · 22/48 · 21/24 |
| #10 | 23 | 0 | 71/24/1 | 2 DATA_GAP | 22/96 · 22/48 · 22/24 |
| #11 | 23 | 1 | 71/24/2 | 2 DATA_GAP + 1 OPEN | 23/96 · 23/48 · 22/24 |
| #12 | 23 | 0 | 70/24/1 | 0 | 23/96 · 23/48 · 23/24 |
| #13 | 23 | 0 | 70/24/1 | 1 legacy SL (noncausal) | 23/96 · 22/48 · 22/24 |
| #15 | 27 | 3 | 67/21/0 | 0 | 27/96 · 26/48 · 23/24 |
| #17 | 27 | 3 | 66/20/0 | 0 | 27/96 · 26/48 · 23/24 |
| #20 | 21 | 0 | 74/27/3 | 1 DATA_GAP | 20/96 · 20/48 · 20/24 |

Reports #7–#17 are historical mixed-event diagnostics only. In their trade rows, the legacy #11 OPEN had only two forward bars; the #13 SL's exit candle opened before the first observation and is noncausal. The DATA_GAP rows have no exit or realized R. None establishes profitability.

### Latest strict scheduled-only report #20

[Daily audit #20 / run #46543203541](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46543203541) is a genuine completed scheduled daily-audit run. Its JSON has:

- `readRecords=21`, `duplicateObservations=0`.
- `successfulScheduledRunAllowlistCount=200`.
- `nonScheduledArtifactsExcluded=true`.
- `truncatedAtArtifactLimit=false`, `hasEnoughSamplesForProfitClaim=false`.
- Internal missing bars 74/27/3; 24h expected 96/48/24, observed 20/20/20, total unobserved 76/28/4.
- One causal hypothetical 1h SHORT: signal reference entry 59,237 USDC; first executable bar opened at 11:00 UTC at 59,668 USDC after one pre-observation bar was excluded; risk distance 769.852989; stop 60,437.852989; TP1/2/3 58,898.147011 / 58,128.294021 / 57,358.441032. Only one forward bar was observed; outcome remains `DATA_GAP`, no exit price and no gross/net R.

The ledger uses an illustrative **7 bps one-way cost per side** on entry plus exit notional, not measured fees, spread, slippage or funding. It also assumes stop-first ordering when stop and target touch in one OHLC bar, and does not model overlapping candidates as portfolio equity.

All `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified` and `profitabilityClaimAllowed` flags are false. Daily audit #21 is due 2026-12-01 23:28 UTC / 2026-12-02 07:28 Manila, after this cutoff.

## 6. Independent original Viprasol Classic Macro-Off parity

The Library source `Pasted text(20261120-173911).txt` was re-materialized and hashed:

- 64,246 bytes; SHA-256 `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`.
- Source default is `macroFactorOnInput=true`; Classic Macro-Off is the explicit source-supported override `false`.
- Requested Classic settings: EMA9/21 closed-bar crossover, seven technical factors, minimum 5/7, 15m RSI14 confirmation, ADR14 exhaustion at 100%, ATR14×1.5 stop, 1R/2R/3R targets and breakeven after TP1.

I independently reimplemented the repository's seven-factor formulas against the #248 raw candles and matched the embedded Classic results:

| Timeframe | Bull | Bear | New EMA9/21 crossover | Candidate |
|---|---:|---:|---|---|
| 15m | 0/7 | 5/7 | None | None |
| 30m | 0/7 | 5/7 | None | None |
| 1h | 2/7 | 3/7 | None | None |

The hourly fast EMA is above the slow EMA, but it was already above on the preceding closed bar; therefore this is not a new crossover. No hypothetical entry or risk ladder was created.

| Metric | 15m | 30m | 1h |
|---|---:|---:|---:|
| ATR14 | 220.549230 | 333.047068 | 514.929115 |
| ATR14×1.5 | 330.823845 | 499.570602 | 772.393673 |

ADR14 is 3,106.357143 USDC; current UTC-day range usage is 72.3355%.

This is an independent reproduction of the current research implementation, not certification against TradingView. Remaining parity blockers:

1. Pine `ta.vwap(hlc3)` session anchoring versus the UTC-day research VWAP approximation.
2. Lower-timeframe `request.security(..., lookahead_off)` merge/confirmation semantics.
3. Exact `ta.dmi(14,14)` and ATR/RMA initialization/warmup.
4. Pine daily-session boundary versus UTC day grouping for ADR14.
5. Authenticated, contiguous original TradingView exports for all closed bars, including zero-signal bars.

Macro-On eight-factor and experimental BTC-only Lab remain separate. No source settings were edited.

## 7. Permissions, safety and disposition

- Main branch currently reports `protected=false`; rulesets are empty; branch-protection API returns HTTP 403 `Resource not accessible by integration`. Owner/admin must enable required CI checks, reviews and force-push/deletion protection.
- The capture code and all tests pass. No production-code repair was justified. GitHub schedule latency is not a deterministic code failure; adding cron entries cannot guarantee a 15-minute service-level interval.
- No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claims were introduced.
- Preserve the working Pages chart and source settings. Continue collecting genuine scheduled-only observations, inspect daily audit #21 after its actual scheduled run, and continue Pine parity only with authenticated TradingView reference bars.

**Conclusion:** capture #248 and its artifacts are valid, but the snapshot is stale and all observed scheduled intervals exceed 15 minutes. The latest strict daily ledger has one unresolved DATA_GAP and no valid resolved causal outcome. ELIKERS remains research-only; profitability is unproven.
