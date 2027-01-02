# December 24, 2026 — GitHub-connected autonomous audit

Cutoff: current complete Actions API inventory retrieval. Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (last commit 2026-12-07 19:32:02 UTC). All four required main documents were read before source/workflow inspection: PROJECT_STATE.md, DECISIONS.md, HANDOFF.md, research/VERIFICATION_STATUS.md.

## Complete Actions inventory

Fetched all 20 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: GitHub total_count=1,920; 1,920 returned, 1,920 unique. Events: schedule 719, pull_request 892, push 307, workflow_dispatch 2. Outcomes: 1,905 success, 15 failure. All 15 failures are non-scheduled: 7 pull_request and 8 push; zero scheduled failures. Historical failures include two push failures for Pages deployment, one push daily-audit failure, two push historical-backtest failures, and other research-safety failures. Do not conflate these with schedule success.

Reference provenance: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is the 2026-11-21 push smoke, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

## Capture cadence

588 successful main/event=schedule captures (#2–#594), 587 intervals. Min 27.13m; median 61.78m; P90 119.55m; P95 171.00m; max 584.30m. All 587/587 intervals exceed 15m; 324 exceed 60m. Latest capture #594 / 51529949670 created 2026-12-24 06:48:42 UTC (14:48:42 Manila). Latest gaps: #587→588 318.43m; #588→589 251.93m; #589→590 365.37m; #590→591 457.73m; #591→592 334.20m; #592→593 250.65m; #593→594 363.75m. No #595 in the complete inventory. Cron remains eight best-effort opportunities/hour; observed cadence is inadequate for 15m capture.

## Capture #594 artifact verification

Downloaded all four actual ZIPs; all CRC checks passed and SHA-256 matched GitHub artifact metadata. Raw archive `btc-research-candles-51529949670` artifact 17743849678, 153,270 bytes, SHA-256 `8f57f87e80f10d00d9b7c32af44565ae9cacb974f5625cbb9368242de00a74de`. Historical-only artifact 17745451625, 4,601 bytes, SHA-256 `dedc357992858f91ea87dfc24b9b79a1a932fd68280dfac8dbe45094ef97196f`. Compact evidence artifact 17745451641, 948 bytes, SHA-256 `9599772a7e358c8036378b0dab22f4ed8aab0a6db2d2182fbfcad35eddb1d045`. Liquidity Lab artifact 17745071871, 731 bytes, SHA-256 `02846ce102f78c8d121efcc7137e248a3973eb9f7d0394ac0908335ad42f9b9d`.

Raw closed candles: 15m/30m/1h 2,600/1,300/650; zero duplicate timestamps, out-of-order timestamps, interval gaps or invalid OHLCV. Historical archive is explicitly historical-only and never forward evidence. Capture job's compileall, unit tests, collection, evaluation and all uploads succeeded.

## Latest Classic Macro-Off observation #594

The compact forward evidence has 15m/30m/1h bull scores 6/7, 7/7, 6/7; bear scores all 0; no new EMA crossover in any timeframe. ADR14=2,419.0714 USDC. All three are blocked by `OUTSIDE_EU_US_SESSION` and `NO_NEW_EMA_CROSS`; hypotheticalDirection and risk ladders are null. Thus even 7/7 does not authorize entry without fresh crossover/session gates. Original Pine parity remains unverified. Preserve EMA9/21, 5/7 of seven factors, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate.

## Daily paper audit #43

33 successful main/event=schedule daily audits (#7–#43); no scheduled daily-audit failure. Latest #43 / 51500880489 created 2026-12-24 03:29:59 UTC (11:29:59 Manila), about 4h02 after nominal 23:28 UTC cron. It collected four scheduled source runs (#590–#593) within its 24h window; #594 occurred after its cutoff and is not included.

Downloaded actual `btc-paper-audit-51500880489`, artifact 17733556035, 2,810 bytes, SHA-256 `56acdb6f179e6a01e21e9a35dd018c85f4856ee9f4224d77e37da8fad1161d9a`. ZIP CRC and JSON parsing passed.

JSON: 4 read records; 0 duplicate observations. Observed unique closed bars: 15m/30m/1h 4/4/4. Expected 96/48/24; unobserved 92/44/20; coverage 4.17%/8.33%/16.67%; internal missing bars 67/32/14; continuous coverage false. One causal hypothetical 30m LONG remains OPEN, one forward bar observed, no target touched, no exit, zero closed/resolved trades. Entry 47,052; stop 46,628.6414; targets 47,475.3586 / 47,898.7172 / 48,322.0758. Illustrative fee assumption 7 bps one-way per side, not measured execution cost. All performanceSufficient flags false; originalViprasolVerified, discordEligible, automaticTrading, profitableStrategyVerified and profitabilityClaimAllowed false. Zero trades or one open trade is not performance evidence.

## Workflows, safety and next actions

Main capture workflow cron: `7,12,22,27,37,42,52,57 * * * *` UTC; timeout 5 minutes; read-only contents permission; compileall + unittest before capture. Daily audit cron: `28 23 * * *` UTC; contents/actions read-only; compileall + unittest; 24h artifact collection. No deterministic source/test failure was established. No production source, workflow, schedule, Pages, strategy settings, secrets, Discord alert, wallet permission or live trading changed.

Open documentation PR [#209](https://github.com/Elikers/hyperliquid-btc-dashboard/pull/209), branch `audit/2026-12-20-capture576-daily39`, base main. Previous exact-head CI run #51571133007 passed; verify new exact-head CI after this documentation update. Production main remains unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability remains unverified.
