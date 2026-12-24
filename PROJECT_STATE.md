# PROJECT_STATE — December 25, 2026 audit

## Production baseline
- Repository: https://github.com/Elikers/hyperliquid-btc-dashboard
- Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (unchanged; Pages must remain working).
- Documentation PR: [#209](https://github.com/Elikers/hyperliquid-btc-dashboard/pull/209), branch `audit/2026-12-20-capture576-daily39`, open and unmerged.
- Latest exact-head PR safety CI: [#51666292202](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51666292202), event=pull_request, all offline tests and safety checks passed for head `f2617efcce2322355f222c9a546ae5934d6d40e7`.
- The earlier long-form QA log is preserved in repository history and prior QA reports. This file is the current compact handoff state.

## Actions inventory (complete API pagination)
Fetched all 20 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100` (page 1–20): **1,937 unique runs**, equal to GitHub total_count.
- Events: **721 schedule, 907 pull_request, 307 push, 2 workflow_dispatch**.
- Outcomes: **1,922 success, 15 failure**.
- All 15 failures are non-scheduled: 7 pull_request and 8 push; zero scheduled failures in the returned complete inventory.
- [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259), Nov 21, is a **push** smoke, not scheduled evidence; its audit artifact contains only 2 observations and zero candidates. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

## Capture workflow
- Workflow: `.github/workflows/btc-forward-capture.yml`; cron `7,12,22,27,37,42,52,57 * * * *` UTC; best-effort GitHub Actions, not a 15-minute service.
- Successful main/event=schedule captures: **590**, run #2 through #596; 589 intervals.
- Gap distribution (minutes): min **27.13**, median **61.93**, P90 **119.93**, P95 **181.95**, max **584.30**. All 589/589 intervals exceed 15 minutes; 326 exceed 60 minutes.
- Latest: [#596 / 51659292892](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51659292892), main/event=schedule, success, created 2026-12-24 20:12:09 UTC. No later capture in the complete inventory.
- Four #596 artifacts were downloaded and independently verified. ZIP CRC and JSON parsing passed; archive SHA-256 matched GitHub artifact digest:
  - Raw candles, ID 17797074258, 153,200 B, `2c1bbea6b29c54835e80b7811a82ba3c5594301f1290b5934884e6b6ca30240a`.
  - Compact evidence, ID 17798521224, 910 B, `926e1d6f541fc76909285abf6d2c0927d49555daef86965ed9f6954a7c6458b1`.
  - Historical-only, ID 17797654570, 4,704 B, `7ed44c5e108bcc5efe2f3878eb32332d896668a75d98edbf40552e3802969efa`.
  - Liquidity Lab, ID 17797968337, 705 B, `7896a1099f4c8ce57761633d04be6bc71b1367ff7bbaea6afc9dd8c7c15182b3`.
- Raw 15m/30m/1h bars: **2,600 / 1,300 / 650**. Ordered unique timestamps, zero interval gaps, zero invalid OHLCV/negative volume. Historical-only archive remains excluded from prospective evidence.
- #596 Macro-Off output: ADR14 **2,419.0714 USDC**, utilization **125.2547%**. Scores: 15m bull/bear 0/6, 30m 1/5, 1h 3/3. All blocked by `ADR_EXHAUSTED` and `NO_NEW_EMA_CROSS`; no hypothetical direction or risk ladder.

## Daily paper audit
- Workflow: `.github/workflows/btc-paper-audit.yml`; cron `28 23 * * *` UTC.
- **33 successful main/event=schedule** daily audits (#7–#43); no scheduled failure. Latest [#43 / 51500880489](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51500880489).
- Actual `btc-paper-audit-51500880489` archive, artifact ID 17733556035, 2,810 B; ZIP CRC and JSON passed; SHA-256 matched digest `56acdb6f179e6a01e21e9a35dd018c85f4856ee9f4224d77e37da8fad1161d9a`.
- Read records **4**, duplicate observations **0**. 24h expected/observed/missing: 15m **96/4/92**, 30m **48/4/44**, 1h **24/4/20**; coverage **4.17% / 8.33% / 16.67%**. Internal missing bars **67/32/14**; continuous coverage false.
- Ledger: one hypothetical 30m LONG **OPEN**, entry 47,052; stop 46,628.6414; targets 47,475.3586 / 47,898.7172 / 48,322.0758; one forward bar, no target hit, no exit, zero resolved trades. 15m/1h candidates zero.
- Cost assumption: **7 bps one-way per side**, illustrative only, not measured fills. `performanceSufficient`, `originalViprasolVerified`, `profitableStrategyVerified`, `discordEligible`, `automaticTrading`, and `profitabilityClaimAllowed` all false.
- Two observations in the Nov 21 push smoke, four records in daily #43, or zero closed trades are not evidence of profitability.

## Strategy boundaries and safeguards
- Independent original Viprasol Classic Macro-Off research: EMA9/21 crossover; 7 factors, minimum 5/7; ADR14; ATR14 × 1.5; 1R/2R/3R.
- Macro-On eight-factor remains separate and gated by verified NQ1! provenance. BTC-only experimental Lab remains separate.
- Original Pine parity is **unverified**: VWAP/session and ADR anchoring, lower-timeframe security alignment, DMI/ADX initialization and ATR warmup remain open.
- No production source, scheduler, Pages chart, settings, permissions or trading workflow changed in this audit.
- No paid feeds, secrets, live Discord trade alerts, wallet orders, automatic trading or profitability claims.

## Next actions
1. Investigate the large gap between GitHub schedule opportunities and actual capture starts; cron is best-effort and all observed intervals miss 15 minutes.
2. Verify the next genuine scheduled capture and daily audit, including actual archive contents and provenance.
3. Continue independent Classic Macro-Off parity tests without modifying the Macro-On or Lab paths.
4. Require long, continuous, causal, fee-aware prospective evidence before performance claims.
