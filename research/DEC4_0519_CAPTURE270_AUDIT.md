# Autonomous audit — capture #270 and complete Actions inventory

**Audit cutoff:** 2026-12-04 05:19 Manila / 2026-12-03 21:19:36 UTC

## Repository and workflow provenance

- Current main: `d458ddf1de95236e078b848e6da6a1c5119f9ce2`; branch metadata reports a valid signed commit. Main branch protection is disabled (`protected=false`), a configuration risk recorded but not changed.
- Read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md` and `research/VERIFICATION_STATUS.md` before inspecting live GitHub state.
- Retrieved all eight pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100`: 782 unique runs; 312 schedule, 268 push, 200 pull_request, 2 workflow_dispatch.
- Historical failed runs: 8 push and 7 pull_request; zero scheduled failures. These are repository-wide event counts, not only target-workflow counts.
- Successful main/event=schedule target runs: 265 capture executions and 12 daily paper audits.
- Provenance controls retained: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke, not scheduled; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture. Failed #44897739711 is push.

## Latest capture #270

- [Run #47203349323](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47203349323): workflow `Capture BTC research candles`, main / event=schedule / completed-success, run #270, head SHA `d458ddf1de95236e078b848e6da6a1c5119f9ce2`, created 2026-12-03 21:08:00Z, completed 21:08:21Z.
- Job #144600712421: all 16 reported steps successful. The pre-sampling test command ran 319 tests in 0.619s; result OK.
- Four artifacts downloaded as actual ZIPs. Each ZIP CRC passed, each JSON member parsed, and computed SHA-256 matched GitHub artifact metadata:
  - Raw candles ID 15772198300, 152,706 bytes, `623ae3c98fc8633bee553301161d9a97ba6356415a38cce081eec86b68a57c2c`.
  - Historical-only ID 15772728028, 4,918 bytes, `ae335a7bf502464c2a344bb274501922dac299200bfc3acc34cf9d1d41a164f0`.
  - Classic forward evidence ID 15772612969, 916 bytes, `c6e8d55684cc3decba82ea18034e501f5b47b6fec1c4e17bdc2ed587d482ac14`.
  - Liquidity Lab ID 15772827855, 719 bytes, `0aa8f334c1fd2142a148f7a25947c13e666b19b2dac9fc6da3b86c96e3428a59`.
- Both embedded compact-record SHA-256 values independently recomputed and matched.
- Raw closed candle counts 15m/30m/1h = 2,600/1,300/650; zero duplicate timestamps, interval-step gaps, invalid OHLC or negative volume. All JSON members parsed. Historical-only recovery is explicitly excluded from prospective observations.

## Capture cadence

- Latest #269→#270 run-creation interval: 122.05 minutes. At cutoff #270 was 11m36s old; #271 was not yet present.
- Across 264 intervals between 265 genuine scheduled capture successes: min 38.867m, median 59.183m, P90 111.833m, P95 132.383m, max 164.667m; 264/264 exceed 15m and 120 exceed 60m.
- These are observed run-creation intervals, not proof of exact missed cron slots. GitHub Actions schedule is best-effort. The 15-minute capture objective remains unmet despite zero recorded scheduled failures.

## Daily paper audit #22

- Latest genuine scheduled daily run remains [#47010463293](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47010463293); daily #23 is not due until 2026-12-03 23:28Z / 2026-12-04 07:28 Manila.
- Re-downloaded archive ID 15675045120, 2,679 bytes; ZIP CRC passed, JSON parsed, SHA-256 matched GitHub metadata: `094210c7339b24e20dc136c168c8e359dacff2815d2765d3b2187476af17201b`.
- 11 read records, zero duplicate observations. Expected closed bars 96/48/24 (15m/30m/1h); observed unique 11/11/11; internal missing 75/33/11; leading missing 7/3/1 and trailing missing 3/1/1; total unobserved 85/37/13; coverage 11.46%/22.92%/45.83%.
- Hypothetical candidates 0; open 0; closed 0; resolved 0; all `performanceSufficient=false`; trades array empty. Six historical DATA_GAP records and one OPEN record after only two forward bars across rolling reports are not resolved outcomes; rolling reports overlap and must not be summed as independent trades.
- Fee assumption: 7 bps one-way per side, illustrative only, not measured execution costs. No trades or sparse observations are not evidence of profitability or lack thereof. Original-source, Discord, automatic-trading and profitability flags remain false.

## Classic Macro-Off and model separation

- Capture #270 compact Classic record checksum independently matches. Macro-Off is `VIPRASOL_CLASSIC_MACRO_OFF`, 7-factor denominator, threshold 5, EMA9/21 crossover gate, ADR14 and ATR14×1.5 risk framework. Compact scores: 15m bull/bear 2/4; 30m 2/4; 1h 1/6. No new EMA crossover; all timeframes blocked by `ADR_EXHAUSTED` and `NO_NEW_EMA_CROSS`; no hypothetical direction or 1R/2R/3R ladder.
- ADR14 = 3,047.142857 USDC; reported UTC-day range utilization = 288.926395%.
- Source review: `research/classic_macro_off.py`, `factors.py`, `adr_gate.py`, `risk_ladder.py`, `forward_paper_ledger.py`, artifact collector and both workflow YAML files. Research code explicitly says Pine VWAP/day-session, lower-timeframe request.security merging, ATR initialization and exact TradingView parity remain unverified. No deterministic code/test defect justified production edits.
- Macro-On eight-factor remains separate; do not replace NQ1! with a proxy. BTC-only experimental Lab remains isolated. Original settings, Pages chart and read-only research permissions unchanged.

## PR and CI

- PR #157 remains open and targets main; its latest reviewed head is `e92c57199749ab89e7030cf57a2ee090d024f76b`. PR verification run [#47188035825](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47188035825) passed. This PR is documentation-only; it has not been merged.
- Main is still `d458ddf1de95236e078b848e6da6a1c5119f9ce2`. No production source, cron, workflow, Pine setting or Pages asset changed in this audit.
- No paid feeds, secrets, live Discord trading alerts, wallet orders, automatic trading or profitability claims introduced.

## Next checkpoints

1. Capture #271 and actual closed-candle continuity; keep cadence classified as unmet until proven.
2. Daily #23 only after its scheduled 23:28Z opportunity.
3. Keep PR #157 unmerged until its documentation checks are green and reviewed.
4. Continue independent full-bar Classic Macro-Off parity; do not conflate it with Macro-On or Lab.
