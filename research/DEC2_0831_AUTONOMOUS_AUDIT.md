# ELIKERS BTC Dashboard — December 2, 2026 08:31 Manila audit

## Executive status

- Audited the complete 651-run GitHub Actions inventory (all seven pages of the Actions runs API), current main source, four project documents, latest capture artifacts, and all ten scheduled daily-audit JSON artifacts.
- Current main at the audit cutoff: e15edc6cc4ec65d8a4f7c98198b2bb6011158cc1 (signed/verified). PR #119 is merged. Main CI run #46775577355 passed, including 319 research tests.
- This follow-up changes documentation only. No production strategy, capture workflow, daily-audit workflow, Pine source setting, or Pages chart file was changed.
- Consequential collection status: capture #249 is the latest genuine scheduled capture and is 73.70 minutes old at the 00:31:57 UTC cutoff; capture #250 is absent. Daily audit #20 is the latest genuine scheduled daily audit; daily audit #21, due at 23:28 UTC on Dec 1, is absent and 63.95 minutes overdue.
- Research-only status remains unchanged: profitability is unproven, original Pine parity is not certified, Discord eligibility is false, and automatic trading is false.

## Required project documents and decisions

Read PROJECT_STATE.md, DECISIONS.md, HANDOFF.md, and research/VERIFICATION_STATUS.md from current main before auditing. No existing decision was changed. The Macro-Off override remains separate from the original source's Macro-On default, and the experimental BTC-only Lab remains isolated.

## Current main, CI, and Pages

- Current main commit: e15edc6cc4ec65d8a4f7c98198b2bb6011158cc1; GitHub commit verification reports verified.
- PR #119: https://github.com/Elikers/hyperliquid-btc-dashboard/pull/119 (merged).
- Main CI #46775577355: completed successfully; 319 tests passed. The formerly failing test test_excludes_capture_timestamp_outside_24h_window now passes on main.
- Historical PR failure #46536798032 was a pull_request execution on a feature branch. Its fixture asserted zero artifacts but observed one because the fixture capture timestamp was outside the 24-hour window. It was not a scheduled failure; current main has the explicit capture-timestamp window filter and the test passes.
- Pages source blobs are unchanged: docs/index.html = 1a12b4ba4811fa44beef7041a2b76fc1c63c054e; docs/app.js = a356480ba9ff88df11e950ce9c06ae407ff57661.
- Main branch metadata reports protected=false. The branch-protection detail endpoint is not accessible to the integration (HTTP 403); owner/admin configuration remains required.

## Complete Actions inventory and event classification

The Actions API inventory contained 651 runs across all seven pages:

- Events: 231 push, 135 pull_request, 283 schedule, 2 workflow_dispatch.
- Conclusions: 636 success, 15 failure; no incomplete runs were present at the cutoff.
- Historical failures: 8 push and 7 pull_request; zero schedule failures.
- Capture BTC research candles: 249 total workflow executions, including 244 main-branch event=schedule successful runs and 5 push executions. All 244 scheduled runs completed successfully.
- BTC paper research daily audit: 20 total executions, including 10 event=schedule successful runs and 10 push executions. All 10 scheduled runs completed successfully.
- The successful November 21 smoke run #44898036259 is event=push, not a scheduled daily audit.
- The first scheduled capture #44897289838 is event=schedule and is correctly counted as the first scheduled capture.

Historical failed run IDs (all non-scheduled):
- push: #46147683092, #44963599180, #44897739711, #44894718022, #44893501442, #44893487622, #44890019678, #44890002483.
- pull_request: #46536798032, #44961487475, #44956803305, #44956743245, #44956075345, #44954306734, #44895687785.
- #44897739711 is a push-triggered daily-audit failure; it is not evidence of a failed scheduled daily execution.

## 15-minute capture audit

Latest scheduled capture: #249, https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46768405789

- Event: schedule; branch: main; run started 2026-12-01 23:18:00 UTC; snapshot: 2026-12-01 23:18:14.931 UTC; completed successfully at 23:18:22 UTC.
- All 16 capture steps passed; the pre-sampling suite passed 319 tests.
- At 2026-12-02 00:31:57 UTC, the snapshot age was 73.70 minutes. No scheduled capture #250 existed.
- Ten configured cron timestamps occurred after #249 (23:22, 23:27, 23:37, 23:42, 23:52, 23:57, 00:07, 00:12, 00:22, 00:27 UTC) without a corresponding newer capture run visible in the inventory. This is a run-record observation only; exact missed-slot attribution and GitHub scheduling root cause are not verified.
- Across 243 intervals between the 244 successful scheduled captures: minimum 38.87m, median 57.90m, P90 84.45m, P95 95.90m, maximum 150.03m; 243/243 intervals exceed 15m, 99 exceed 60m, 17 exceed 90m, and 6 exceed 120m.
- The configured cron has two best-effort opportunities after each 15-minute boundary. Successful workflow execution does not establish a reliable 15-minute observation stream.

### Capture #249 artifact integrity

All four archives were downloaded independently. ZIP CRC tests passed and local SHA-256 matched the GitHub artifact digest for every archive. All embedded forward/Lab/historical JSON digests independently recomputed correctly.

| Artifact | GitHub artifact ID | Bytes | SHA-256 |
|---|---:|---:|---|
| btc-research-candles-46768405789 | 15551670947 | 152,486 | 2f474e82a2fadb189d0f1199f70aea99f3f0c35c1e1e74773ff2f1075d9428ae |
| btc-liquidity-forward-46768405789 | 15551561109 | 722 | 59340678305ad8c7c80d7b081951e06393ea5335204eb70daedaaca46c3e7d89 |
| btc-historical-candles-46768405789 | 15549104769 | 4,766 | 409e507a708e737957d81ce4c64b07c3316743cd22de47da0eb06639175b128f |
| btc-paper-evidence-46768405789 | 15548809998 | 930 | 7841590952527c4bded30bc5eb33487e1f8f6b06bea18b6ba6f7d49923f9ffb0 |

Raw closed-candle integrity:

| Timeframe | Historical bars | Duplicates | Internal gaps | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2,600 | 0 | 0 | 0 |
| 30m | 1,300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

Independent 15m-to-higher-timeframe reconstruction matched 1,299 complete 30m groups and 649 complete 1h groups, with zero OHLCV mismatches. The leading partial higher-timeframe group is excluded. These are historical lookback candles, not prospective forward observations.

## Daily paper-audit executions and artifact integrity

The ten genuine scheduled daily-audit executions are run numbers #7, #8, #9, #10, #11, #12, #13, #15, #17, and #20. Each produced one btc-paper-audit-* ZIP containing daily_forward_audit.json. All ten ZIP CRC tests passed, all ten local SHA-256 values matched GitHub artifact digests, and all archives remain unexpired.

| Daily run | Artifact ID | Records | Duplicate observations | Missing ledger bars 15m/30m/1h | Hypothetical observations |
|---:|---:|---:|---:|---:|---|
| #7 | 14729919613 | 19 | 6 | 33/9/0 | none |
| #8 | 14779148578 | 29 | 7 | 66/20/0 | none |
| #9 | 14875024558 | 22 | 0 | 70/24/2 | 1 DATA_GAP |
| #10 | 14975899439 | 23 | 0 | 71/24/1 | 2 DATA_GAP |
| #11 | 15074552333 | 23 | 1 | 71/24/2 | 2 DATA_GAP; 1 legacy OPEN after 2 bars |
| #12 | 15161958107 | 23 | 0 | 70/24/1 | none |
| #13 | 15239147281 | 23 | 0 | 70/24/1 | 1 legacy SL, excluded as noncausal |
| #15 | 15287296240 | 27 | 3 | 67/21/0 | none |
| #17 | 15335563707 | 27 | 3 | 66/20/0 | none |
| #20 | 15437895611 | 21 | 0 | 74/27/3 | 1 causal DATA_GAP |

### Evidence provenance correction

The nine older reports (#7–#17) contain 216 distinct source capture IDs, of which five are push-triggered rather than scheduled: #44895884495, #44956151280, #44959978832, #44966844586, and #46232902907. All five were independently matched to successful event=push runs. Those older reports must not be described as strictly scheduled-only source evidence.

The collector correction in PR #90 filters source evidence to completed successful main-branch event=schedule capture runs and applies the capture timestamp window. The latest report #20 sets nonScheduledArtifactsExcluded=true, uses a 200-run successful scheduled allowlist, and has 21 source run IDs. All 21 IDs were independently matched to successful main-branch event=schedule runs.

### Latest strict report #20

Run #20: https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46543203541  
Artifact: 15437895611, 3,173 bytes, SHA-256 302012a00c86be1f9c19e022b7127a2e43172a71231b08374f824c0a4b3e463b.

- Window: 2026-11-30 00:12:12.599 UTC through 2026-12-01 00:12:12.599 UTC.
- Source records: 21; duplicate observations: 0; all 21 source run IDs are successful scheduled captures.
- Ledger missingBars: 74/27/3 for 15m/30m/1h.
- Closed-candle coverage: 20/96 (20.83%) on 15m, 20/48 (41.67%) on 30m, and 20/24 (83.33%) on 1h. Full-window unobserved bars: 76/28/4; continuous coverage is false for every timeframe.
- The report records 192 configured cron opportunities and 21 observed scheduled captures (10.94% ratio). Its own flags warn that the current cron is projected across the whole window, exact missed cron slots are not verified, and schedule-run count does not prove candle coverage. Do not treat the ratio as an exact missed-slot count.
- One causal hourly SHORT remains unresolved: executable entry 59,668 USDC; stop 60,437.852989; targets 58,898.147011 / 58,128.294021 / 57,358.441032; one forward bar observed; outcome DATA_GAP; no exit price.
- Across the overlapping reports there are six unique DATA_GAP candidates, one legacy OPEN after two bars, and one legacy SL without causal-entry proof. There are zero valid resolved causal outcomes. Overlapping reports are not independent trade samples.

### Fees and safety flags

The paper ledger assumes 7 bps one-way per side on entry plus exit notional. This is illustrative, not measured spread, slippage, funding, or execution. The ledger is not a portfolio equity model.

Report #20 keeps originalViprasolVerified=false, discordEligible=false, automaticTrading=false, profitableStrategyVerified=false, profitabilityClaimAllowed=false, and hasEnoughSamplesForProfitClaim=false. A two-bar OPEN, one-bar DATA_GAP, zero trades, or historical lookback bars cannot establish profitability.

### Missing daily audit #21

The daily workflow is configured for 23:28 UTC. At 00:31:57 UTC on December 2, no scheduled run #21 or btc-paper-audit-#21 artifact existed; it was 63.95 minutes past its scheduled time. This is a missing scheduled run record, not a recorded failed execution. Do not substitute push or manual runs for the required schedule event.

## Independent original Viprasol Classic Macro-Off reproduction

The original 64,246-byte Pine v6 source identity remains SHA-256 00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de. The original source defaults macroFactorOnInput=true; Classic Macro-Off is an explicit supported override to false, not a mutation of the source. The separate Macro-On eight-factor output and experimental BTC-only Lab remain unchanged.

Classic Macro-Off settings preserved:
- EMA9/21 closed-bar crossover.
- Seven technical factors, minimum 5/7; macro factor excluded.
- 15m RSI14 confirmation.
- ADR14 from 14 completed days, 100% exhaustion threshold.
- ATR14 × 1.5 stop; 1R/2R/3R targets; breakeven after TP1.
- Original New York session windows and weekend filter.

An independent calculation from the downloaded #249 closed candles reproduced the archived Macro-Off values:

| Timeframe | Bull | Bear | New EMA crossover | ATR14 | ATR × 1.5 |
|---|---:|---:|---|---:|---:|
| 15m | 0/7 | 7/7 | none | 229.516248 | 344.274372 |
| 30m | 0/7 | 6/7 | none | 334.507802 | 501.761703 |
| 1h | 1/7 | 4/7 | none | 520.336839 | 780.505259 |

ADR14 = 3,106.357143 USDC; current UTC-day range usage = 72.335533%. The 15m/30m/1h bar opens were 18:00, 17:30, and 17:00 New York time respectively, all outside the configured Europe/US entry windows. No new EMA crossover occurred; no hypothetical entry or risk ladder was generated.

This verifies independent reproduction of the current research implementation, not certified TradingView parity. Remaining parity blockers: Pine VWAP/session anchoring, lower-timeframe request.security merge semantics, DMI/ADX initialization, ATR warmup/initialization, ADR daily-session boundaries, and authenticated contiguous TradingView reference exports including zero-signal bars.

## Disposition and next priorities

1. Continue monitoring for genuine scheduled capture #250; measure actual run-start intervals and never infer exact missed cron slots without run-level evidence.
2. Investigate missing scheduled daily audit #21; require event=schedule and a real btc-paper-audit JSON artifact.
3. Continue independent original Pine parity without changing source settings; keep Macro-Off, Macro-On, and Lab separate.
4. Preserve the docs/ Pages chart and all source settings.
5. Owner/admin action remains required for branch protection: main currently reports protected=false; the integration cannot read branch-protection details (HTTP 403).

No production-code repair was justified: current main CI passes 319 tests, the historical PR fixture failure is corrected on main, and there is no scheduled failed execution to patch. No paid feeds, secrets, live Discord trading alerts, wallet orders, automatic trading, or profitability claims were introduced.
