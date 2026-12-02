# Autonomous BTC research audit — 2026-12-02 21:47 Manila / 13:47:14 UTC

## Scope and method

Read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md` and `research/VERIFICATION_STATUS.md` before live inspection. Queried repository metadata, main commit, the exact Actions API `/actions/runs?per_page=100` across all seven pages, target workflow runs/jobs, current workflow YAML and research source, artifact metadata, downloaded ZIPs, branch protection, rulesets and Pages file blobs.

## Main, PR and CI

- Main: `2fb5633366a4c77c5980847f88ed5e150c466ce0`; GitHub commit signature verified, parent `80998202912dc82d32bd6273fa7f4ec2b24a0dcd`.
- PR [#136](https://github.com/Elikers/hyperliquid-btc-dashboard/pull/136) merged at 13:29:03Z. It changed only `PROJECT_STATE.md`, `HANDOFF.md`, `research/VERIFICATION_STATUS.md` and the prior audit report.
- Main safety CI [#46891959564](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46891959564) is `event=push`, not a market capture. Its job log confirms 319 tests passed and the unverified-alert guard remained active.

## Actions inventory and event provenance

All seven pages of the requested API returned 699 runs:

| Event | Runs |
|---|---:|
| schedule | 293 |
| push | 249 |
| pull_request | 155 |
| workflow_dispatch | 2 |
| Total | 699 |

There are 15 historical failures: 8 push and 7 pull_request; no scheduled failure or incomplete scheduled execution was found.

| Target workflow | Main `event=schedule` successes | Push executions |
|---|---:|---:|
| Capture BTC research candles | 250 | 5 successful |
| BTC paper research daily audit | 11 | 10 (9 success, 1 failure) |

Reference classifications were independently re-fetched:
- [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259): successful daily-audit **push** smoke, Nov 21; not a scheduled audit.
- [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838): first genuine successful **scheduled** capture.

## Capture cadence — #255 remains latest

[Capture #255](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46882146784) is main/event=schedule, run #255:
- Start: 2026-12-02 12:32:38Z
- Frozen candle snapshot: 12:32:45.674Z
- Completed: 12:32:57Z
- All 16 substantive job steps succeeded, including pre-sampling verification, candle capture, Classic evaluation, forward evidence and four uploads.

At 13:47:14Z the run-start age is 74m36s. No #256 exists in the refreshed 699-run inventory. Ten configured cron opportunities after #255 had passed (12:37, 12:42, 12:52, 12:57, 13:07, 13:12, 13:22, 13:27, 13:37 and 13:42Z); next configured opportunity is 13:52Z. This is an observed absence, not exact missed-slot attribution.

Across 249 start-to-start intervals between the 250 successful scheduled captures:

| Metric | Minutes |
|---|---:|
| Minimum | 38.87 |
| Median | 58.45 |
| P90 (nearest-rank) | 87.72 |
| P95 (nearest-rank) | 118.23 |
| Maximum | 150.03 |
| Intervals >15m | 249/249 |
| >60m / >90m / >120m | 105 / 23 / 11 |

The workflow cron remains eight best-effort opportunities per hour. The intended 15-minute collection objective is not met.

## Capture #255 artifact integrity

All four downloaded ZIPs passed `ZipFile.testzip()` and their SHA-256 exactly matched GitHub artifact metadata:

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw research candles | 15602652797 | 152,404 | `37d4d55739cb96ee336d12df5e94893878cbdc5ebe346961002e87cb1f418f25` |
| Historical-only candles | 15603765581 | 4,746 | `41f3a6d12aac8322ff1e4146c0d2a0b07f495837136ed805146f0889ed9fa9dd` |
| Liquidity Lab forward | 15603510886 | 720 | `2edcc45d64cce431b30b0c2a64333839dfb16de39f2ce208c34934371be8b2dd` |
| Classic compact paper evidence | 15601584002 | 909 | `eb5681f72ae1ae0629c191481e6e967d2df59e087ce141f5fe02de0c61b5855a` |

Independent raw candle checks:

| Timeframe | Closed bars | Duplicate timestamps | Internal gaps | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2,600 | 0 | 0 | 0 |
| 30m | 1,300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

Reaggregating 15m candles independently matched all 1,300 30m candles and 649 complete 1h candles with zero OHLCV mismatches. One leading 1h group is partial at the bounded lookback edge. The historical-only archive contains 96/48/24 bars, is marked historical-only and is excluded from prospective forward sample size. The compact Classic artifact is one new observation per timeframe, not a continuous test sample.

## Daily paper audit — all eleven scheduled JSON archives

The 11 scheduled runs (#7–#13, #15, #17, #20, #21) each had a live, non-expired `btc-paper-audit-*` artifact. All eleven were downloaded; every ZIP CRC and GitHub SHA-256 passed.

| Daily run | Artifact ID | Records | Duplicate observations | Internal missing 15m/30m/1h |
|---:|---:|---:|---:|---|
| #7 | 14729919613 | 19 | 6 | 33 / 9 / 0 |
| #8 | 14779148578 | 29 | 7 | 66 / 20 / 0 |
| #9 | 14875024558 | 22 | 0 | 70 / 24 / 2 |
| #10 | 14975899439 | 23 | 0 | 71 / 24 / 1 |
| #11 | 15074552333 | 23 | 1 | 71 / 24 / 2 |
| #12 | 15161958107 | 23 | 0 | 70 / 24 / 1 |
| #13 | 15239147281 | 23 | 0 | 70 / 24 / 1 |
| #15 | 15287296240 | 27 | 3 | 67 / 21 / 0 |
| #17 | 15335563707 | 27 | 3 | 66 / 20 / 0 |
| #20 | 15437895611 | 21 | 0 | 74 / 27 / 3 |
| #21 | 15557529030 | 12 | 0 | 79 / 34 / 12 |

### Latest daily #21

[Run #46783924807](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46783924807) is a genuine main/event=schedule success. Its artifact has 12 records and no duplicate observations.

| Coverage | 15m | 30m | 1h |
|---|---:|---:|---:|
| Expected closed bars | 96 | 48 | 24 |
| Observed unique bars | 12 | 12 | 12 |
| Internal missing | 79 | 34 | 12 |
| Leading unobserved | 5 | 2 | 0 |
| Total unobserved | 84 | 36 | 12 |
| Coverage | 12.5% | 25% | 50% |

All 12 source run IDs in #21 were matched against Actions and independently verified as completed, successful main-branch scheduled captures. The same check confirms all 21 source IDs in #20 are successful main-branch scheduled captures.

The #21 schedule-health audit reports 12 observed scheduled runs, 12 successes, zero failures/incomplete, 192 configured cron opportunities and a 6.25% observed-run/opportunity ratio. Exact missed cron slots are not verified. The next daily audit #22 is due 2026-12-02 23:28Z (2026-12-03 07:28 Manila), so it is not overdue.

### Older mixed-event provenance and hypothetical trades

Reports #7–#17 are historical mixed-event windows, not pure scheduled-only evidence. Five source IDs were independently confirmed as successful main-branch **push** captures: 44895884495, 44956151280, 44959978832, 44966844586 and 46232902907. They must not be represented as scheduled successes. Strict reports #20 and #21 remain schedule-only as verified above.

Across the rolling reports there are six DATA_GAP candidates, one legacy OPEN after only two observed bars, and one legacy SL without causal entry metadata. The #20 1h SHORT is causally entered at the first later observed open (59,668 USDC) but has only one forward bar and ends DATA_GAP; it has no verified exit. The legacy SL is noncausal and excluded from valid resolved performance. There are **zero valid resolved causal outcomes**. Rolling reports overlap and are not independent samples.

The assumed cost remains 7 bps one-way per side on entry plus exit notional. It is illustrative, not measured spread, slippage, funding or actual fills. Latest flags remain false for original Viprasol verification, Discord eligibility, automatic trading, verified profitability and permission to claim profitability. Neither a two-bar OPEN nor zero trades is evidence of profitability.

## Independent Classic Macro-Off reproduction

Original Library Pine identity remains 64,246 bytes, SHA-256 `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`. An independent raw-candle implementation of the repository's research formulas reproduces #255's compact Classic Macro-Off scores:

| Timeframe | Bull | Bear | New EMA9/21 crossover |
|---|---:|---:|---|
| 15m | 5/7 | 0/7 | None |
| 30m | 3/7 | 2/7 | None |
| 1h | 2/7 | 3/7 | None |

ADR14 = 3,115.142857 USDC; current UTC-day range use = 39.580849%, below the 100% exhaustion threshold.

| Timeframe | ATR14 | ATR14 × 1.5 |
|---|---:|---:|
| 15m | 181.856663 | 272.784994 |
| 30m | 289.516543 | 434.274814 |
| 1h | 467.093543 | 700.640314 |

No new crossover occurred, so no entry or risk ladder was produced. Keep the requested configuration unchanged: EMA9/21 closed-bar crossover, seven factors/minimum 5/7, ADR14, ATR14×1.5 and 1R/2R/3R with breakeven after TP1. This independently reproduces the repository's research formulas, not TradingView Pine parity.

Remaining numerical parity blockers: VWAP/session anchor, lower-timeframe `request.security` merge, DMI/ADX and ATR initialization, ADR daily-session boundaries, the +0.297805 USDC saved 15m stop discrepancy and missing authenticated contiguous TradingView exports including zero-signal bars. Macro-On eight-factor and experimental BTC-only Lab remain separate. No original source settings were changed.

## Historical failure review and safe repair disposition

- [#46536798032](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46536798032) was a historical PR failure in `test_excludes_capture_timestamp_outside_24h_window` (expected zero records, got one). Current main's collector rejects records unless `after < capturedAtUtc <= now`; the regression test remains in the suite, and current main CI #46891959564 passes all 319 tests.
- [#46147683092](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46147683092) was an older push-triggered historical backtest failure due to `NameError: Counter`. Current main `research/backtest_real_btc_snapshot.py` imports Counter. The dedicated historical-backtest workflow was not rerun in this audit, so its end-to-end historical API/artifact path is not newly certified.
- [#44897739711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897739711) was the known daily-audit push artifact-storage redirect HTTP 401, not a scheduled failure; current collector has a scoped HTTPS host allowlist and strips the GitHub bearer token on cross-host artifact redirects.

No current deterministic source/test failure justified a new production-code repair. This PR is documentation-only.

## Pages, permissions and safety

- `docs/index.html` remains blob `1a12b4ba4811fa44beef7041a2b76fc1c63c054e`; `docs/app.js` remains `a356480ba9ff88df11e950ce9c06ae407ff57661`. The public Pages chart was not changed.
- Main reports `protected=false`; rulesets endpoint is empty. Branch-protection GET returns HTTP 403 Resource not accessible by integration, so administrator-capable access remains required to verify/configure protection.
- No paid feed, secret, live Discord alert, wallet order, automatic trading or profitability claim was introduced.

## Disposition

The latest raw artifacts and daily audit archives are intact, and Classic Macro-Off calculations reproduce the stored #255 evidence. The collector is still failing the 15-minute objective despite no recorded scheduled job failures. Do not tune the strategy to compensate for missing observations. Require continuous prospective coverage and independent TradingView per-bar evidence before claiming parity or profitability.
