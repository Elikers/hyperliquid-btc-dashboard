# Autonomous BTC Dashboard QA — 2026-12-03 04:21 Manila / 20:21:21 UTC

## Executive disposition

- Current `main`: `c96cfb14205d267a6142c5f048857f3591d2395f`; GitHub commit API reports a valid verified signature. Latest genuine scheduled capture is still #258. No #259 was visible in the refreshed Actions inventory after the 20:22Z configured opportunity.
- At the 20:21:21Z audit cutoff, #258 had completed 96m12s earlier. Its latest closed 15m bar ended 18:29:59.999Z; seven subsequent 15m closes had elapsed by 20:15Z without a newer capture. This is an observed data-collection gap; do not infer an exact count of missed cron deliveries.
- The current inventory contains 714 Actions runs: 296 schedule, 254 push, 162 pull_request, 2 workflow_dispatch. Fifteen historical failures are non-scheduled only (8 push, 7 pull_request); there are zero scheduled failures.
- The open documentation-only PR #142 had a passing prior-head PR check [#46950521405](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46950521405): 319 tests passed and the no-live-alert guard passed. This audit's documentation update requires a fresh check before merge.
- No production source, workflow, cron, original Pine settings, Pages asset or trading permission was changed.

## Required project files and current source

Read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md` and `research/VERIFICATION_STATUS.md` before inspecting current source and Actions. Reviewed current main capture/daily workflows and the Classic path: `research/classic_macro_off.py`, `classic_decision.py`, `factors.py`, `adr_gate.py`, `risk_ladder.py`, `forward_observation.py`, `forward_paper_ledger.py`, `historical_candle_archive.py` and `liquidity_forward_observation.py`.

The current main branch is `c96cfb14205d267a6142c5f048857f3591d2395f`. The original Viprasol Library Pine v6 source was re-materialized: 64,246 bytes, SHA-256 `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`.

## Actions event provenance

The exact `actions/runs?per_page=100` inventory was fetched across all eight populated pages.

| Event | Runs |
|---|---:|
| schedule | 296 |
| push | 254 |
| pull_request | 162 |
| workflow_dispatch | 2 |
| **Total** | **714** |

- `Capture BTC research candles`: 253 successful main-branch `event=schedule` executions plus 5 successful push executions; zero scheduled failures.
- `BTC paper research daily audit`: 11 successful main-branch scheduled executions plus 9 successful push executions and 1 failed push execution; zero scheduled failures.
- The 15 failures in the full inventory are 8 push and 7 pull_request. The failed daily run #44897739711 is a push, not a scheduled execution.
- [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is the November 21 push smoke. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture. Do not conflate these events.

## 15-minute capture cadence

Latest genuine scheduled capture: [#258 / run #46943561158](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46943561158).

- Event `schedule`, branch `main`, started 18:44:45Z, completed 18:45:09Z on December 2.
- All 16 job steps succeeded. The job log reports `Ran 319 tests in 0.384s` and `OK`.
- No #259 appeared in the refreshed inventory after the 20:22Z configured opportunity. At the 20:21:21Z cutoff, the completion age was 96m12s; the next configured opportunity at that cutoff was 20:22Z.
- Across 252 adjacent successful scheduled-capture intervals: minimum 38.867m, median 58.758m, nearest-rank P90 90.15m, P95 119.067m, maximum 150.033m; 252/252 exceed 15m, 108 exceed 60m, 26 exceed 90m and 12 exceed 120m. #257→#258 was 110.967m.
- The configured cron remains `7,12,22,27,37,42,52,57 * * * *` (eight best-effort opportunities/hour). Do not infer exact missed cron slots from run-creation gaps. No workflow schedule change is justified by this audit.

## Capture #258 archive integrity

Downloaded all four archives. ZIP CRC and SHA-256 matched GitHub artifact metadata 4/4. Embedded JSON digests also recompute correctly.

| Artifact | ID | Size | SHA-256 |
|---|---:|---:|---|
| Raw research candles | 15640765204 | 152,164 B | `81b4ae9a67c9dc49c201e689a8f3bf97b21545608b8a1730c90112b102454f23` |
| Compact Classic forward | 15640496883 | 892 B | `706415207c9aa9d0b9d6815f8cb9988e7e0c6e0e0c2d6802d07dede9d74b12f7` |
| Historical-only candles | 15640352875 | 4,684 B | `e08dbdfe16ab7058ad72d05baafd0d9214118e80183b472fbbc95a18fe2cbab2` |
| Liquidity Lab forward | 15640337971 | 715 B | `f08a444c6bf378cd1707c668fcb17531957c95a10c4b988b08a9ae54da1d25ed` |

Raw closed-candle validation:

| Timeframe | Bars | Duplicate timestamps | Internal gaps | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2,600 | 0 | 0 | 0 |
| 30m | 1,300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

Independent aggregation from the 15m candles matched all 1,300 30m bars and 649 complete 1h bars with zero OHLCV mismatches. One leading hourly group is partial because of bounded-lookback alignment. The historical-only archive has 96/48/24 bars and is never counted as prospective evidence.

## Daily paper audit — eleven scheduled JSON archives

All eleven `btc-paper-audit-*` archives (#7–#13, #15, #17, #20, #21) were downloaded. Every ZIP CRC and GitHub artifact SHA-256 matched 11/11. Each archive contains one `daily_forward_audit.json`.

| Daily report | Run ID | Artifact ID | Records | Duplicates | Internal missing 15m/30m/1h |
|---:|---:|---:|---:|---:|---|
| #7 | 44964265413 | 14729919613 | 19 | 6 | 33/9/0 |
| #8 | 45086242420 | 14779148578 | 29 | 7 | 66/20/0 |
| #9 | 45294870463 | 14875024558 | 22 | 0 | 70/24/2 |
| #10 | 45515555131 | 14975899439 | 23 | 0 | 71/24/1 |
| #11 | 45726652713 | 15074552333 | 23 | 1 | 71/24/2 |
| #12 | 45915791456 | 15161958107 | 23 | 0 | 70/24/1 |
| #13 | 46086453006 | 15239147281 | 23 | 0 | 70/24/1 |
| #15 | 46204558396 | 15287296240 | 27 | 3 | 67/21/0 |
| #17 | 46327090734 | 15335563707 | 27 | 3 | 66/20/0 |
| #20 | 46543203541 | 15437895611 | 21 | 0 | 74/27/3 |
| #21 | 46783924807 | 15557529030 | 12 | 0 | 79/34/12 |

Latest daily #21:
- Expected/observed closed bars: 15m 96/12, 30m 48/12, 1h 24/12.
- Internal missing: 79/34/12; total unobserved including leading edge: 84/36/12.
- Coverage: 12.5% / 25% / 50%.
- Zero candidates, open trades, closed trades or resolved causal outcomes.

Trade chronology across rolling reports:
- Six DATA_GAP candidates: one in #9, two in #10, two in #11, one in #20.
- One legacy 1h OPEN in #11 after only two forward bars; not a resolved outcome.
- One legacy 1h SHORT SL in #13 after one bar, but it has no causal-entry metadata; exclude it from causal performance.
- One causal 1h SHORT in #20 has `entryTimeCausal=true`, excludes one pre-observation open, then has one forward bar before DATA_GAP. It is unresolved.
- There are zero valid resolved causal outcomes.

All 33 source IDs in strict reports #20 and #21 were independently matched against the current inventory: 21/21 and 12/12 are completed successful main-branch schedule captures. Older rolling reports include five push sources (`44895884495`, `44956151280`, `44959978832`, `44966844586`, `46232902907`); exclude them from scheduled-only counts. The prior full 249-ID provenance audit remains 244 scheduled plus five push.

The 7 bps one-way-per-side fee is illustrative, applied to entry plus exit notional; it is not measured spread, slippage or funding. All `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified` and `profitabilityClaimAllowed` flags remain false.

## November 21 push smoke artifact

Downloaded [push smoke #44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259), artifact 14704572593. ZIP CRC passed and SHA-256 matches GitHub metadata: `13753408abba1b3c671cbaeac2fb4919b2158744d6184dca7df2c2637dd1fa58`.

It contains only two records: scheduled source #44897289838 and push source #44895884495; zero candidates/trades and `hasEnoughSamplesForProfitClaim=false`. Two observations and zero trades are not profitability evidence.

## Independent original Viprasol Classic Macro-Off reproduction

The original Pine input defaults Macro-On (`macroFactorOnInput=true`); Classic Macro-Off explicitly sets it false. With the macro factor off, Pine uses seven technical factors and `minScoreEff=min(5,7)=5`. Original settings confirmed from the Library source:

- EMA9/EMA21 crossover, bar-close confirmation enabled.
- Seven factors: VWAP, RSI, MACD, EMA alignment, ADX, volume, 15m confirmation RSI; minimum 5/7.
- Session filter on: Europe 03:00–12:00 and US 08:00–17:00, America/New_York; weekends blocked.
- ADR14 from completed daily ranges, block at 100% of ADR.
- ATR14 × 1.5; three targets at 1R/2R/3R; breakeven after TP1.

Independent calculations from #258 raw candles:

| Timeframe | Bull | Bear | New EMA9/21 crossover |
|---|---:|---:|---|
| 15m | 0/7 | 5/7 | none |
| 30m | 0/7 | 5/7 | none |
| 1h | 0/7 | 6/7 | none |

ADR14 = 3,115.142857 USDC; current UTC-day range usage = 49.307530%. ATR14×1.5 = 360.473729 / 504.647385 / 708.595328 USDC (15m/30m/1h). No new crossover, so no entry or risk ladder was emitted.

Source review confirms the current code is explicitly research-only. `factors.py` uses UTC-day VWAP; Pine `ta.vwap(hlc3)` anchoring and lower-timeframe `request.security` merge are not certified. `adr_gate.py` uses complete UTC days; exchange/Pine daily-session parity remains unverified. ADX/ATR warm-up and historical initialization also remain parity blockers. Macro-On eight-factor and experimental BTC-only Lab remain separate and unchanged. No source settings were modified.

## Historical failures and permissions

All 15 current historical failures are non-scheduled (8 push, 7 pull_request). Previously triaged:
- #46536798032: timestamp-window regression; current bounded timestamp filter and regression test pass.
- #46147683092: old missing `Counter` import in backtest; current import and regression coverage are present.
- #44963599180: old shell continuation error; current workflow command is corrected.
- #44897739711: old artifact redirect HTTP 401; current safe redirect handler strips the GitHub bearer token on allowlisted HTTPS cross-host redirects.

The dedicated historical backtest workflow has not been rerun end-to-end after its fixes. No current deterministic production-code failure justified a source repair.

Branch protection:
- Main branch API reports `protected=false`.
- Rulesets endpoint returns an empty list.
- Branch-protection GET returns HTTP 403 `Resource not accessible by integration`, although repository metadata reports admin permission. The connected GitHub integration lacks the branch-protection endpoint scope; this is a permission limitation, not proof that the owner lacks repository admin rights.

Pages blobs are unchanged: `docs/index.html` `1a12b4ba4811fa44beef7041a2b76fc1c63c054e`; `docs/app.js` `a356480ba9ff88df11e950ce9c06ae407ff57661`.

No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or unverified profitability claims were introduced.


## Post-merge verification — 2026-12-03 04:33 Manila / 20:33:05 UTC

- PR #142 [Research: Dec 3 capture #258 collection-gap audit](https://github.com/Elikers/hyperliquid-btc-dashboard/pull/142) was merged by squash at 20:32:56Z as commit `f848f44d43fcfb28eeabab82e8444d262875f521` (parent `c96cfb14205d267a6142c5f048857f3591d2395f`). GitHub commit verification reports `verified=true`, reason `valid`.
- Fresh PR check [#46964451322](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46964451322) passed 319 tests and the no-live-alert guard. Post-merge main push CI [#46964554712](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46964554712) also passed 319 tests and the no-live-alert guard.
- A post-merge Actions refresh still shows capture #258 as the latest main/event=schedule execution; no #259 is visible. This confirms the collection gap remains after PR/CI, not a failed code/test run. Daily #22 is not due until 23:28Z / 07:28 Manila.
- This follow-up changes documentation only. No capture workflow, cron, strategy source, original Pine setting, Pages asset or trading permission changed.

