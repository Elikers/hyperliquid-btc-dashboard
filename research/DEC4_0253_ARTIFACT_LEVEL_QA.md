# Artifact-level QA refresh — 2026-12-04 02:53 Manila

## Scope and repository
- Re-read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md` and `research/VERIFICATION_STATUS.md` before live inspection.
- Main remains `d458ddf1de95236e078b848e6da6a1c5119f9ce2`.
- PR #157 head `e53146c0d74d37ac34476a05cda5b53950f78b76` remains open and mergeable; its latest research-check CI run [#47171517112](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47171517112) passed. No merge was performed.

## Complete Actions inventory
- Retrieved all eight pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100`: 777 total runs.
- Events: 310 schedule, 268 push, 197 pull_request, 2 workflow_dispatch.
- 15 historical failures: 8 push and 7 pull_request; zero scheduled failures.
- Genuine main/event=schedule successful targets: 263 capture runs and 12 daily paper-audit runs.
- Historical provenance: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke (two observations), not scheduled; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first scheduled capture; #44897739711 is a failed push, not scheduled.

## Latest scheduled capture #268
- [Run #47158798638](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47158798638): main / event=schedule / success; created 2026-12-03 17:07:48Z, completed 17:08:05Z, main SHA `d458ddf1de95236e078b848e6da6a1c5119f9ce2`.
- No #269 exists in the complete run inventory at 2026-12-03 18:53Z cutoff. #268 is approximately 105 minutes old at cutoff.
- #267→#268 run-creation interval: 119.55 minutes.
- Across 262 intervals between 263 successful scheduled captures: min 38.867m, median 59.033m, P90 104.300m, P95 131.517m, max 164.667m; 262/262 exceed 15m and 118 exceed 60m. These are observed run-creation intervals, not proof of exact missed cron slots. The 15-minute collection target remains unmet.
- Capture cron in source remains `7,12,22,27,37,42,52,57 * * * *` UTC (best-effort). Workflow is read-only, tests before capture, uploads historical-only, Classic and Lab outputs separately, and has no trading execution.

## Independent artifact download and integrity
Downloaded all four #268 artifacts plus the latest genuine scheduled daily JSON artifact #22. Each ZIP passed `ZipFile.testzip()`; full ZIP SHA-256 matched GitHub artifact metadata; JSON members parsed.
- Raw candles artifact ID 15752611507, 152,595 bytes: `b2533547ad9a114a396b26b7adce1415ac40765295d39ce4b5dc5b29d10a5139`.
- Historical-only artifact ID 15752901353, 4,848 bytes: `4edbaf35f191a73aeeabe4773f4d0e5eac64ea8c8171414e38e3f899b67c9b76`.
- Classic forward artifact ID 15752093246, 912 bytes: `741a14a844236017e8418f508c3bccd0bf521b534f766c0f72bbd175c1f71bab`.
- Liquidity Lab artifact ID 15752396553, 707 bytes: `612ec03f4d4041c906ed1a34f98d45ba0b27e0bffc0fa2486f9dfc2dab1e9a9f`.
- Daily #22 artifact ID 15675045120, 2,679 bytes: `094210c7339b24e20dc136c168c8e359dacff2815d2765d3b2187476af17201b`.

## Raw candles
- Closed bars: 15m/30m/1h = 2,600/1,300/650, timestamps unique; zero internal step gaps; zero invalid OHLCV.
- Independent reconstruction from 15m to 30m/1h: 1,300 and 650 groups respectively, zero OHLCV/volume mismatches.
- This is a bounded historical snapshot, not 2,600 independent prospective observations.

## Daily paper audit #22
- Latest genuine scheduled daily remains [run #47010463293](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47010463293), artifact `btc-paper-audit-47010463293`; daily #23 is not due at this cutoff (cron `28 23 * * *` UTC; next opportunity 2026-12-03 23:28Z / Dec 4 07:28 Manila).
- Window: 2026-12-02 01:18:39Z to 2026-12-03 01:18:39Z; 11 unique read records, zero duplicates.
- Expected/observed: 15m 96/11 (85 unobserved; 75 internal; 11.46% coverage); 30m 48/11 (37 unobserved; 33 internal; 22.92%); 1h 24/11 (13 unobserved; 11 internal; 45.83%).
- Zero hypothetical candidates, zero open trades, zero closed trades, zero resolved outcomes. `originalViprasolVerified`, `profitableStrategyVerified`, `profitabilityClaimAllowed`, Discord and automatic-trading flags are false.
- 7 bps one-way cost per side is illustrative, not measured spread/slippage/fills. Causal ledger assumptions require later observed entry bars, stop-first intrabar resolution and DATA_GAP for interrupted paths. Sparse coverage and zero trades are not evidence of profitability or lack thereof.
- Rolling reports overlap and must not be summed as independent trades.

## Classic Macro-Off and separate models
- Capture #268 compact record: EMA9/21 new crossover null on all three timeframes; seven-factor bull/bear 15m 5/1, 30m 3/3, 1h 2/4. ADR14 3,047.142857 USDC; UTC-day ADR utilization 288.9264%. All timeframes blocked by ADR_EXHAUSTED and NO_NEW_EMA_CROSS; no entry or 1R/2R/3R ladder.
- Source remains macro OFF seven-factor path with minimum 5/7, ADR14 and ATR14×1.5 risk ladder; no parity certification. Independent Pine full-bar gate requires externally sourced TradingView reference rows with provenance. No reference data is fabricated.
- Macro-On eight-factor remains separate and blocked by unverified NQ1!/TradingView provenance. BTC-only Lab remains isolated; its ADR gate is disabled pending daily-data audit. No source settings changed.

## Safety and next checkpoints
- No production code/test defect identified; no source change justified.
- No paid feeds, secrets, live Discord trade alerts, wallet orders or automatic trading.
- Next evidence: capture #269; daily #23 after its scheduled opportunity; continue independent full-bar Macro-Off comparison when genuine TradingView reference export exists.
