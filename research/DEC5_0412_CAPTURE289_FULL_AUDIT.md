# Connected GitHub QA — 2026-12-05 04:12 Manila / 2026-12-04 20:12 UTC

## Repository and Actions inventory
- Read PROJECT_STATE.md, DECISIONS.md, HANDOFF.md and research/VERIFICATION_STATUS.md before inspection. Current main is d458ddf1de95236e078b848e6da6a1c5119f9ce2; signed commit from Dec 3 15:44:29Z. Main has not advanced since the prior recorded state.
- Retrieved all nine pages of GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100: 841 runs total — 334 schedule, 268 push, 237 pull_request, 2 workflow_dispatch.
- 15 historical failed executions: 8 push and 7 pull_request; zero schedule failures across all workflows in this inventory. The failed #44897739711 is push, not schedule.
- Main/event=schedule target runs: 283 successful Capture BTC research candles and 13 successful BTC paper research daily audit. No failed or incomplete target schedule executions were present.
- November 21 provenance: #44898036259 is a push smoke (two observations), not schedule; #44897289838 is the first genuine scheduled capture.
- Capture cron remains 7,12,22,27,37,42,52,57 UTC; daily audit cron remains 28 23 * * * UTC. GitHub cron is best-effort.

## Latest genuine capture #289
- Run #47413070078: main / schedule / success; created 2026-12-04 19:54:07Z; head SHA d458ddf1de95236e078b848e6da6a1c5119f9ce2. All 16 job steps succeeded, including compile/test gate, closed public candle collection, Classic evaluation and all four uploads.
- All four artifacts were downloaded. ZIP CRC passed and SHA-256 matched GitHub artifact metadata:
  - raw candles ID 15883590157, 153,233 bytes, bafbb0964a582eada085a5ead896dd078e040b92669bdbfd8e06d961f2d8f4d6
  - compact Classic forward ID 15883570244, 955 bytes, 9fd74e7f918a6ea0493cc4a1232648b705d2f14b664f515c32b1042669b136fd
  - historical-only ID 15883400581, 4,917 bytes, b3fbee7f333cc9afd209ab4a24a6f13e71177e9331e78887b675ff4e535eabf0
  - separate Liquidity Lab ID 15883140755, 739 bytes, 3730d55bd8ba9829840a10a71818824b8a73617cd3955c1f91718bce6f00f27c
- Raw candles: 15m/30m/1h = 2,600/1,300/650. Independently parsed; zero duplicate timestamps, interval gaps or invalid OHLCV. Historical archive contains 96/48/24 bars, no duplicates, and remains explicitly historical-only. Compact record checksum and research-only flags are present; no trading or Discord permission.
- Capture #288→#289 run-creation gap: 68.30 minutes. Across 282 intervals between 283 successful scheduled captures: minimum 38.87m, median 59.75m, P90 110.97m, P95 132.38m, maximum 164.67m; all 282/282 exceed 15m and 136 exceed 60m. These are run-creation intervals, not exact missed-cron-slot attribution. At 20:12Z, #290 was not yet present; next configured opportunity is 20:22Z.

## Classic Macro-Off and separate tracks
- The #289 forward artifact identifies VIPRASOL_CLASSIC_MACRO_OFF. EMA9/21 new crossover is absent on all three timeframes. Bull/bear scores: 15m 0/6, 30m 1/5, 1h 0/7; threshold 5/7.
- ADR14 is 3,485.785714 USDC. 15m utilization is 136.5259%; the evaluator blocks all three timeframes with ADR_EXHAUSTED and NO_NEW_EMA_CROSS. No hypothetical direction or ATR14×1.5 / 1R/2R/3R ladder is emitted.
- Classic Macro-Off implementation was inspected in research/classic_macro_off.py, adr_gate.py, risk_ladder.py and factors.py. It preserves macroFactorOnInput=false, seven-factor scoring and minimum 5/7; exact Pine VWAP/session, ATR initialization and lower-timeframe merge parity remain uncertified.
- Separate research_candidates.json remains an eight-factor Macro-On track with NQ1_MACRO_UNVERIFIED and NO_NEW_EMA_CROSS blockers; it is not the Macro-Off output. BTC-only Lab remains a separate experimental model. No strategy setting changed.

## Latest daily paper audit #23
- Run #47244174542 is main / schedule / success. Artifact btc-paper-audit-47244174542 ID 15792981569, 2,672 bytes; downloaded, ZIP CRC passed, SHA-256 matches GitHub metadata: 999e4408666a72a70eb33c515201ce7760287eb0e22fd383228e6447b2b5caba.
- JSON has 11 read records, zero duplicate observations. Expected bars 96/48/24; unique observed 11/11/11; internal missing 76/33/11; leading missing 5/2/1; trailing missing 4/2/1; coverage 11.46%/22.92%/45.83%.
- Hypothetical candidates 0; open 0; closed 0; resolved 0; no outcomes; performanceSufficient=false on all timeframes. Trade list is empty. 7 bps one-way per-side cost remains illustrative, not measured execution.
- All originalViprasolVerified, discordEligible, automaticTrading, profitableStrategyVerified and profitabilityClaimAllowed flags remain false. Zero trades and sparse coverage are not profitability evidence. Daily #24 next scheduled opportunity is 2026-12-04 23:28Z / Dec 5 07:28 Manila, not yet due at cutoff.
- The previous 13 daily archives (#7–#13, #15, #17, #20–#23) remain covered by prior independent CRC/SHA/JSON review; rolling windows overlap and must not be added as independent trades.

## Source and workflow review
- Inspected .github/workflows/btc-forward-capture.yml and btc-paper-audit.yml, plus classic_macro_off.py, forward_paper_ledger.py, schedule_reliability.py, adr_gate.py and risk_ladder.py.
- Capture workflow runs compileall and the full research unittest suite before sampling; #289 job completed all 16 steps successfully. No deterministic production defect or test failure justified a code change.
- No paid feeds, secrets, live Discord trading alerts, wallet orders or automatic trading were introduced. Public Pages chart and source settings remain unchanged.

## PR / CI
- PR #158 remains open and unmerged, head b8efd7b9299b268916027b313cb6b8b031d65d86 at the pre-update inspection. Latest prior CI #47403380940 passed. This report and documentation refresh are committed on the existing PR branch; their new CI must complete before merge.
