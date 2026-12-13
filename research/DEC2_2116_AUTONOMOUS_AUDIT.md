# Autonomous BTC research audit — 2026-12-02 21:16 Manila / 13:16:21 UTC

## Scope and provenance

Read PROJECT_STATE.md, DECISIONS.md, HANDOFF.md and research/VERIFICATION_STATUS.md before live inspection. Rechecked the current main commit, the two scheduled workflows, capture/evaluation/ledger/parity source, Pages files, all seven pages of the requested Actions endpoint, job logs, the original Library Pine v6 source, and downloaded artifacts. Original Pine source: 64,246 bytes, SHA-256 00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de.

## Main and current CI

- Main at audit start: 80998202912dc82d32bd6273fa7f4ec2b24a0dcd, parent 932b6f98c04c9211f3d482adfcbe2c408e0182ff; GitHub commit verification is true/valid.
- Main safety CI #46872911710 is a successful event=push run on that SHA, not a scheduled candle capture. The latest scheduled capture #255 independently ran the same compile/test gate and its job log confirms 319 tests passed.
- PR #135 is merged. No deterministic production-source or test failure was found that justifies a code change. This audit therefore changes documentation only.

## Full Actions inventory and event classification

The exact requested endpoint /actions/runs?per_page=100 was refreshed and all seven pages were read: 697 runs total; 293 schedule, 248 push, 154 pull_request, 2 workflow_dispatch. There are 682 successes and 15 historical failures; all 15 are non-scheduled (8 push, 7 pull_request).

- Capture BTC research candles: 250/250 completed successful main-branch event=schedule runs, plus 5 successful push runs; zero capture failures/incomplete runs.
- BTC paper research daily audit: 11/11 completed successful main-branch event=schedule runs, plus 10 push runs (9 success, 1 failure); zero scheduled daily-audit failures/incomplete runs.
- Historical reference [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a successful 2026-11-21 event=push daily-audit smoke, not a scheduled audit. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.
- Historical daily-audit push failure [#44897739711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897739711) failed only at artifact collection after an HTTP 302 redirect to artifact storage returned HTTP 401. Its compile/test step passed (186 tests at that older commit). It is not a scheduled failure. The following push smoke #44898036259 succeeded.
- The nine pre-strict-provenance daily reports (#7–#17) contain 216 distinct source capture IDs: 211 successful main schedule runs and five successful main push runs. The five push IDs are 44895884495, 44956151280, 44959978832, 44966844586 and 46232902907. Do not treat those older reports as strict schedule-only evidence.
- Strict reports #20 and #21 are clean: all 21/21 and 12/12 source run IDs respectively were independently matched against the Actions API as completed successful main-branch schedule captures.

## Capture #255 and collection cadence

Latest capture [#255 / run #46882146784](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46882146784) is a genuine main-branch event=schedule success on the current main SHA:
- Started 2026-12-02 12:32:38Z; frozen capture timestamp 12:32:45.674Z; completed 12:32:57Z.
- All 16 substantive job steps succeeded; pre-sampling compile/test gate passed 319 tests.
- At 13:16:21Z, run-start age was 43m43s and snapshot age 43m35.326s. #256 was absent after the 13:12Z configured opportunity; 13:22Z was the next configured opportunity. This is an observed gap, not proof of an exact missed dispatch.
- The #254→#255 start interval was 138.95 minutes. Across 249 adjacent successful scheduled-capture intervals: minimum 38.87m, median 58.45m, p90 87.72m, p95 118.23m, maximum 150.03m; 249/249 exceed 15m, 105 exceed 60m, 23 exceed 90m and 11 exceed 120m. The configured eight opportunities/hour remain best-effort, not a guaranteed 15-minute service.

## Capture #255 artifact integrity and candle checks

All four actual capture artifacts were downloaded. Every ZIP CRC passed and the downloaded ZIP SHA-256 matched GitHub artifact metadata:

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw research bundle | 15602652797 | 152,404 | 37d4d55739cb96ee336d12df5e94893878cbdc5ebe346961002e87cb1f418f25 |
| Historical-only candles | 15603765581 | 4,746 | 41f3a6d12aac8322ff1e4146c0d2a0b07f495837136ed805146f0889ed9fa9dd |
| Liquidity Lab forward | 15603510886 | 720 | 2edcc45d64cce431b30b0c2a64333839dfb16de39f2ce208c34934371be8b2dd |
| Classic compact forward | 15601584002 | 909 | eb5681f72ae1ae0629c191481e6e967d2df59e087ce141f5fe02de0c61b5855a |

The forward-record and Lab-record embedded SHA-256 digests independently recomputed correctly. The historical archive explicitly has historicalOnly=true and recoveredCandlesAreForwardObservations=false.

Raw closed-candle checks:

| Timeframe | Bars | Duplicate timestamps | Non-step gaps | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2,600 | 0 | 0 | 0 |
| 30m | 1,300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

Independent reconstruction from 15m produced 1,300 complete 30m groups and 649 complete 1h groups, with zero OHLCV mismatches; one leading 1h boundary group is partial because the bounded lookback starts mid-hour. No internal gaps or duplicate timestamps exist in the returned timeframe series. The historical-only archive contains 96/48/24 candles and is not prospective evidence. The compact Classic forward artifact has only one newly observed closed bar per timeframe, not a continuous forward sample.

## Daily paper audit — all eleven scheduled JSON archives

All eleven genuine scheduled daily artifacts (#7, #8, #9, #10, #11, #12, #13, #15, #17, #20, #21) were downloaded. All 11 ZIP CRC checks and all 11 SHA-256 comparisons with GitHub artifact metadata passed.

| Daily report | Records | Duplicate observations | Missing 15m / 30m / 1h ledger bars |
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

Latest report [#21 / run #46783924807](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46783924807):
- 12 source records, zero duplicate observations; all 12 source run IDs verify as successful main-branch schedule captures.
- 24h closed-bar coverage: 12/96 (15m), 12/48 (30m), 12/24 (1h) = 12.5%, 25%, 50%.
- Internal missing ledger bars are 79/34/12. The separate coverage object counts total unobserved bars including leading history: 84/36/12 (five leading 15m and two leading 30m bars, plus internal gaps).
- Zero candidates, zero open, zero closed, zero unresolved and zero resolved causal outcomes.
- Schedule-health window: 12 observed scheduled runs, 12 successes, 0 failures, 0 incomplete, 192 configured cron opportunities under the current cron, 6.25% observed-run/opportunity ratio; exact missed cron slots are explicitly unverified.
- Daily #22 is not yet due: workflow cron is 23:28 UTC on 2026-12-02 (2026-12-03 07:28 Manila). Do not infer a missing/failed daily run before that time.

Across the rolling reports there are eight unique candidate events: six DATA_GAP, one legacy OPEN after only two observed bars, and one legacy SL with entryTimeCausal unset and no causal entry price. That SL is not a valid resolved outcome. The #20 causal 1h SHORT entered at the first later observed open but has only one forward bar and remains DATA_GAP. There are zero valid resolved causal outcomes. Rolling windows overlap; do not sum report counts as independent trades.

Ledger assumptions remain: first observation of a closed bar wins; duplicate observations are deduplicated; bars opened before first observation are excluded; entry is the first later observed candle open; gaps become DATA_GAP; stop-first intrabar handling is conservative; TP1 moves the stop to breakeven on later bars. The 7 bps one-way-per-side cost is illustrative on entry plus exit notional, not measured spread, slippage, funding or fills.

All safety/performance flags remain false: originalViprasolVerified, discordEligible, automaticTrading, profitableStrategyVerified, profitabilityClaimAllowed and hasEnoughSamplesForProfitClaim. Neither the two-bar OPEN nor zero trades proves profitability.

## Independent Classic Macro-Off reproduction from #255 raw candles

The original Library Pine v6 source was re-materialized and re-hashed: 64,246 bytes, SHA-256 00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de. Macro-Off is an explicit override of the Pine source's Macro-On default.

An independently coded calculation from the downloaded raw candles reproduced the compact forward record exactly:

| Timeframe | Bull factors | Bear factors | New EMA9/21 cross |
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

The latest bars open at 07:15, 07:00 and 06:00 America/New_York on Wednesday, all inside the source's Europe window (03:00–12:00); weekend/session gates pass. No EMA crossover occurred, so no candidate or hypothetical 1R/2R/3R risk ladder was emitted. The scores match the forward artifact, but this is reproduction of the repository's research formulas, not certified TradingView parity.

Keep Classic Macro-Off at EMA9/21, seven factors/minimum 5/7, ADR14, ATR14×1.5 and 1R/2R/3R with breakeven after TP1. Keep Macro-On eight-factor separate and the BTC-only Liquidity Lab experimental and separate. Outstanding numerical parity blockers: VWAP session anchoring, lower-timeframe request.security merge semantics, DMI/ADX and ATR initialization, ADR daily-session boundaries, the +0.297805 USDC saved 15m stop discrepancy, and missing authenticated contiguous TradingView 15m/30m/1h exports including zero-signal bars. No source settings were changed.

## Pages, permissions and safety

- docs/index.html remains blob 1a12b4ba4811fa44beef7041a2b76fc1c63c054e; docs/app.js remains a356480ba9ff88df11e950ce9c06ae407ff57661. No Pages chart files changed.
- Rulesets endpoint returns an empty list. Branch-protection GET remains HTTP 403 Resource not accessible by integration, despite repository metadata reporting admin=true; the connected integration cannot verify/configure protection through this endpoint.
- No paid feed, secret, live Discord alert, wallet order, automatic trading or profitability claim was introduced.

## Disposition

No deterministic source/test failure justified a production repair. Capture #255 passed all checks and 319 tests. Do not change strategy parameters to compensate for missing observations; the collection service must first produce a continuous prospective dataset. Preserve the current public chart, original Pine settings, Macro-Off/Macro-On separation and isolated Lab.

