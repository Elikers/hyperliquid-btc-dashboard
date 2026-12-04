# December 4, 2026 — Capture #272 and full Actions audit

Audit cutoff: 2026-12-04 08:53:59 Asia/Manila (00:53:59 UTC). Repository: Elikers/hyperliquid-btc-dashboard.

## Repository and Actions

- Main resolves to signed commit `d458ddf1de95236e078b848e6da6a1c5119f9ce2`. Read PROJECT_STATE.md, DECISIONS.md, HANDOFF.md and research/VERIFICATION_STATUS.md before live inspection.
- Retrieved all eight pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100`, deduplicated by run ID: 788 runs; 314 schedule, 268 push, 204 pull_request, 2 workflow_dispatch.
- Fifteen historical failures: 8 push and 7 pull_request; zero recorded scheduled failures. Target successful main/event=schedule counts: 267 Capture BTC research candles and 12 BTC paper research daily audits.
- Other scheduled workflows in the inventory include 12 BTC single liquidity entry-swap historical Lab runs, 12 BTC historical-only archive audits and 11 BTC prospective liquidity Lab paper-ledger runs. Do not conflate them with the target daily audit.
- Provenance anchors: #44898036259 (Nov 21) is a push smoke, not a scheduled audit; #44897289838 is the first genuine scheduled capture; failed #44897739711 is a push failure, not schedule.
- Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC, best-effort. Daily audit cron is `28 23 * * *` UTC.

## Latest capture #272

- [Run #47236983455](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47236983455): main / event=schedule / success, created 2026-12-04 00:32:20Z and completed 00:33:45Z, on the exact main SHA above.
- Job #144718567903 completed all 16 steps successfully. Log confirms compileall and 319 research tests passed in 0.611s; actual capture step then logged 2,600/1,300/650 checked closed bars. A preceding test-fixture stdout line printed zero bars, but it belongs to the unittest step, not the capture step.
- Four artifacts freshly downloaded and independently verified:
  - raw candles ID 15789441781, 152,857 bytes, SHA-256 `6249a36114b047f76810d27029d7ba08ac69a94397dbdef3668e8d6161c47177`
  - historical-only ID 15788999509, 4,928 bytes, SHA-256 `b3884d641c904582d902b61c94dcecd9bbd6a5e93d619f887bcabc208bfc6e3f`
  - Classic forward ID 15789591297, 967 bytes, SHA-256 `171ce07738d662de1ac17c78e455a364759be876a7094a2e74983c25956c8277`
  - Liquidity Lab ID 15789084012, 720 bytes, SHA-256 `f03b4f8246bcac372cda26b1dec000e5f35a3652fe73bbcafa0ac0b06a6cc399`
- Raw, historical, Classic and Lab ZIPs all passed CRC; independently computed SHA-256 matched GitHub artifact metadata 4/4. All JSON members parsed. Raw candle counts: 15m/30m/1h = 2,600/1,300/650; duplicate timestamps 0, interval-step gaps 0, invalid OHLCV 0. Cross-timeframe reconstruction: 1,300 complete 30m groups and 649 complete 1h groups plus one partial boundary, zero mismatches.
- Classic compact record SHA-256 matches its embedded record checksum. Scores (bull/bear): 15m 4/1, 30m 4/2, 1h 1/5. No EMA9/21 crossover and no hypothetical direction or risk ladder. Blockers: outside EU/US session and no new EMA cross on 15m/30m; 1h also ADR exhausted. ADR14 values: 3,485.785714 USDC (15m/30m) and 3,047.142857 USDC (1h); 1h utilization 288.9264%, 15m/30m 25.5896%.
- Macro-On eight-factor remains separate and blocked by unverified NQ1! provenance; BTC-only Lab remains separate and experimental. No source settings changed.

## Cadence

- 267 successful scheduled capture runs yield 266 consecutive intervals. Min 38.867m, median 59.217m, P90 111.833m, P95 132.383m, max 164.667m; 266/266 intervals exceed 15m, 122 exceed 60m. Latest #271→#272 interval is 104.017m.
- At cutoff #272 was about 21m39s old. These are run-creation intervals, not exact missed-cron-slot attribution. The 15-minute collection objective remains unmet despite zero recorded scheduled failures.

## Daily paper audit

- Latest genuine scheduled daily audit remains #22 [run #47010463293](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47010463293). No daily #23 run appears in the complete Actions inventory at cutoff. Its configured opportunity was 2026-12-03 23:28Z (Dec 4 07:28 Manila), about 85m before cutoff. This is a delayed/missing execution record, not a failed scheduled run; no scheduled failure conclusion is recorded.
- Daily #22 artifact ID 15675045120, `btc-paper-audit-47010463293`, 2,679 bytes, freshly downloaded. ZIP CRC passed; SHA-256 matches GitHub metadata: `094210c7339b24e20dc136c168c8e359dacff2815d2765d3b2187476af17201b`. JSON parsed.
- Daily #22: 11 read records, zero duplicate observations; expected 96/48/24 closed bars, observed 11/11/11; internal missing 75/33/11, total unobserved 85/37/13; coverage 11.46%/22.92%/45.83%. Zero hypothetical candidates, open trades, closed trades or resolved outcomes; all performanceSufficient flags false.
- Illustrative fee assumption is 7 bps one-way per side, not measured fills. Entry is first later observed candle open; pre-observation bars are excluded; uninterrupted bars required for resolution; stop-first ambiguity and adverse stop-gap assumptions; gaps become DATA_GAP. No profitability inference from sparse bars or zero trades.

## Source, parity and disposition

- Inspected capture/daily workflow definitions and Classic modules including `capture_public_btc.py`, `classic_macro_off.py`, `factors.py`, `classic_decision.py`, `adr_gate.py`, `risk_ladder.py` and Pine parity gate. Macro-Off remains EMA9/21 crossover, seven factors with minimum 5/7, ADR14, ATR14 x1.5 and 1R/2R/3R. Source comments and evidence flags correctly keep computed Pine equivalence unverified.
- Exact VWAP/session anchoring, higher-timeframe request.security merge and ATR initialization remain unresolved. Macro-On eight-factor and experimental Lab remain separate. No deterministic production source/test defect justified a code change.
- Main branch protection is disabled (`protected=false`, required checks not enforced); recorded as repository-hardening risk, not changed without explicit admin approval.
- No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claim introduced. Public Pages/dashboard and source settings remain unchanged.
