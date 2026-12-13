# Autonomous BTC dashboard audit — 2026-12-02 10:06 Manila / 02:06:19 UTC

## Scope and provenance

Re-read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md` and `research/VERIFICATION_STATUS.md` before inspecting main, source, workflows and the exact GitHub Actions runs API. Audit base main is `e27565ec02b69a5112a666d3c4007e2206afa835`; GitHub reports its commit signature verified/valid. No code, workflow, source setting, Pages file, alert, wallet or trading permission was changed.

The exact Actions inventory contained 657 workflow runs. Among the target workflows, every main-branch scheduled execution is completed and successful:

| Workflow | Genuine main `event=schedule` | Failed | Incomplete |
|---|---:|---:|---:|
| Capture BTC research candles | 245 | 0 | 0 |
| BTC paper research daily audit | 11 | 0 | 0 |

There are 15 completed failures across all workflows: 8 push and 7 pull_request, none scheduled. Historical reference [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a successful **push** smoke, not a scheduled daily audit. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

## Capture #250

[GitHub run #46783627024](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46783627024) is main-branch `event=schedule`, completed successfully. It started 2026-12-02 01:00:12Z, completed 01:00:28Z, and froze the common observation timestamp at **01:00:20.079Z**. All 16 job steps succeeded. The job log confirms `python -m compileall -q research`, **319 tests passed**, and the three paper-only candle closes were aligned at 1796173199999.

At the 02:06:19Z cutoff, the snapshot was **65.98 minutes old**. #251 was not yet present; the next configured schedule opportunity at minute :07 had not yet arrived. The latest run-start gap, #249 at 23:18:00Z to #250 at 01:00:12Z, was **102.20 minutes**.

Across 245 genuine scheduled captures (244 adjacent intervals):

| Interval statistic | Minutes |
|---|---:|
| Minimum | 38.87 |
| Median | 57.90 |
| P90 | 84.45 |
| P95 | 95.90 |
| Maximum | 150.03 |
| Intervals >15m | 244/244 |
| Intervals >60m | 100 |
| Intervals >90m | 18 |
| Intervals >120m | 6 |

This fails the intended 15-minute observation cadence. These are observed run-start intervals; they do not establish the exact number of missed cron slots.

### Four #250 archives

All four downloads passed ZIP CRC and their SHA-256 values exactly matched GitHub artifact metadata. Embedded JSON digests for forward, Lab and historical records were independently recomputed and matched.

| Artifact | GitHub ID | ZIP bytes | SHA-256 |
|---|---:|---:|---|
| `btc-research-candles-46783627024` | 15557164543 | 152,393 | `a9a02b1889b3c787ac70221f294363c836dc757f34f24963a1b6f891a4226b2b` |
| `btc-paper-evidence-46783627024` | 15559110445 | 900 | `a73a01ab22b655b8fb582599debacb7604ac18381e5ab0cd0b9c2d78b1f048ea` |
| `btc-liquidity-forward-46783627024` | 15558845932 | 708 | `534d1d57b2e03d90bbc408656ddf8cce605c72b59c9193e9bf9646e3ae23e42c` |
| `btc-historical-candles-46783627024` | 15558945033 | 4,756 | `d1a1259f87ff70810807bd8c647e4a9007fc83a288742bffb96e9b423481a4ef` |

The combined research-candles ZIP contains eight expected files: status, 15m/30m/1h candle JSON, forward observation, historical-only archive, Lab observation and research candidates. All parse successfully.

Raw candle integrity:

| Timeframe | Closed bars | Duplicate timestamps | Internal gaps | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2,600 | 0 | 0 | 0 |
| 30m | 1,300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

Each series is strictly sorted and consecutive. The 15m→30m reconstruction matched all 1,300 groups; 15m→1h matched all 650 groups; there were zero OHLCV mismatches. The last candle closed at 2026-12-02 00:59:59.999Z. These are historical lookback candles, not prospective forward sample size.

Forward observation timestamp is 01:00:20.079Z and model label is `VIPRASOL_CLASSIC_MACRO_OFF`. Its original-source, Discord and automatic-trading flags are false. The separate Lab record is prospectively observed but remains isolated and research-only. The historical archive explicitly sets `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`.

## Daily paper audit #21

The previously absent #21 has now arrived:

[GitHub run #46783924807](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46783924807) is a successful main-branch `event=schedule` execution. It started 2026-12-02 01:02:14Z and completed 01:02:39Z. Its configured cron is `28 23 * * *`; the run began about **94 minutes 14 seconds after** the 2026-12-01 23:28Z schedule time. Treat this as a delayed successful scheduled run, not a missing run or failure. Its job also passed compileall and **319 tests**.

Artifact `btc-paper-audit-46783924807`, ID **15557529030**, is 2,656 ZIP bytes (11,296 uncompressed JSON bytes). ZIP CRC passed, JSON parsed, and SHA-256 `1d8675853619898c19d31277687a0b1baccacf73c1bbf76e498405deb7c50d37` matched GitHub metadata.

### Source allowlist and sample size

The 24-hour measurement window is 2026-12-01 01:02:23.278Z through 2026-12-02 01:02:23.278Z. The report contains **12 source records**. All 12 source IDs were independently matched to completed successful main-branch `event=schedule` capture runs:

`46783627024, 46768405789, 46750300093, 46726807425, 46705261404, 46683967940, 46658598298, 46638778085, 46616103473, 46594061677, 46577290579, 46562840889`.

The report states `successfulScheduledRunAllowlistCount=200`, `nonScheduledArtifactsExcluded=true`, and `truncatedAtArtifactLimit=false`. There are **zero duplicate observations**. No push, pull_request or manual runs entered this report's prospective source ledger.

### Closed-bar coverage

| Timeframe | Expected | Observed unique | Unobserved | Leading | Internal | Trailing |
|---|---:|---:|---:|---:|---:|---:|
| 15m | 96 | 12 | 84 | 5 | 79 | 0 |
| 30m | 48 | 12 | 36 | 2 | 34 | 0 |
| 1h | 24 | 12 | 12 | 0 | 12 | 0 |

Coverage is 12.5% / 25% / 50%, respectively. Continuous coverage is false on every timeframe.

### Schedule reliability and post-rollout pilot

The report records 12 observed scheduled runs, 12 completed successes, zero completed failures and zero incomplete. It compares these with 192 configured opportunities under the current eight-slot-per-hour cron, giving a 6.25% run/opportunity ratio. Run-creation gaps in minutes:

`119.02, 134.87, 150.03, 136.62, 118.23, 131.52, 106.53, 111.83, 125.15, 103.83, 102.20`.

Largest gap is 150.03m; most recent is 102.20m. `exactMissedCronSlotsVerified=false`. The report warns that applying the current cron expression to the full 24h window may mislead if cron changed during the window.

The post-rollout pilot now has a full measurement window and 12/12 successful scheduled runs with verifiable forward artifacts; missing forward artifacts: zero. Its status is `READY_FOR_MANUAL_EVIDENCE_REVIEW`, while `doesNotClaimImprovedReliability=true`. Sparse closed-bar coverage and the 6.25% run/opportunity ratio mean this is not evidence that the redundant schedule solved cadence.

### Hypothetical trades, fees and flags

The JSON `trades` array is empty. For each timeframe, hypothetical candidates, resolved trades, unresolved trades and awaiting-causal-entry counts are all zero. Gross/net R aggregates are zero because no qualifying causal candidate was observed. **This is not a profitable result or a performance sample.**

The assumed cost is **7 bps one-way per side**, applied to entry plus exit notional in the ledger model. It is explicitly illustrative, not measured spread, slippage, funding or execution cost. Overlapping candidates are not a portfolio equity model.

All flags remain false: `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified` and `profitabilityClaimAllowed`. `sourceRunsMayBeDelayed=true`.

## Independent Classic Macro-Off reproduction

Re-materialized the original Library Pine v6 source `Pasted text(20261120-173911).txt`: **64,246 bytes**, SHA-256 `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`. The hash is unchanged.

The source defaults `macroFactorOnInput=true`; the requested Classic Macro-Off research run explicitly selects false, giving seven technical factors with a 5/7 threshold. Preserved settings: EMA9/21 closed-bar crossover; BTC-only guard; RSI14 confirmation on 15m; ADR14 and 100% exhaustion block; ATR14×1.5 stop; 1R/2R/3R; breakeven after TP1; New York Europe 03:00–12:00 and US 08:00–17:00 windows; weekend block. Macro-On eight-factor and BTC-only experimental Lab remain separate.

Independent recomputation from #250 raw candles matched the stored scores:

| Timeframe | Bull | Bear | New EMA9/21 crossover | Session |
|---|---:|---:|---|---|
| 15m | 2/7 | 4/7 | None | Off-hours |
| 30m | 1/7 | 4/7 | None | Off-hours |
| 1h | 1/7 | 4/7 | None | Off-hours |

No candidate or risk ladder exists.

| Measure | 15m | 30m | 1h |
|---|---:|---:|---:|
| Wilder ATR14 | 217.822489 | 319.432875 | 499.800642 |
| ATR14×1.5 | 326.733734 | 479.149313 | 749.700963 |

ADR14 is **3,115.142857 USDC** and current UTC-day range usage is **10.0477%**. This reproduces the repository's research implementation, not certified TradingView parity. VWAP anchoring, lower-timeframe `request.security` merging, DMI/ADX initialization, ATR initialization and ADR session boundaries still need independent TradingView reference evidence.

## Main, dashboard and blockers

- Current audit base main is signed and verified. Capture and daily-audit workflow YAMLs remain unchanged: capture cron `7,12,22,27,37,42,52,57 * * * *`; daily audit cron `28 23 * * *`.
- `docs/index.html` SHA remains `1a12b4ba4811fa44beef7041a2b76fc1c63c054e`; `docs/app.js` SHA remains `a356480ba9ff88df11e950ce9c06ae407ff57661`. Public chart remains unchanged: https://elikers.github.io/hyperliquid-btc-dashboard/
- Main branch `protected=false`; rulesets endpoint is empty. Repository metadata reports admin permission, but this GitHub connection receives HTTP 403 for branch-protection administration. No protection changes were made.
- No new code/test failure was found. Both #250 and #21 ran all 319 research tests successfully. No production code or workflow change was justified.
- No paid feed, secret, live Discord trading alert, wallet order, automatic trading or profitability claim was introduced.

## Next steps

1. Monitor #251 and later real schedule runs; record actual intervals and candle coverage, not assumed cron slots.
2. Keep the 15m/30m/1h prospective ledger scheduled-only; retain event provenance checks.
3. Manually review the completed post-rollout pilot evidence without promoting its status to a reliability claim.
4. Continue independent original Pine parity work and preserve Macro-Off, Macro-On and Lab separation.
5. Obtain branch protection through an admin-capable GitHub connection.

