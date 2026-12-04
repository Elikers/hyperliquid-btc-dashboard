# Autonomous GitHub QA — 2026-12-04 10:28 Manila / 02:28 UTC

## Repository and Actions inventory

- Current main remains `d458ddf1de95236e078b848e6da6a1c5119f9ce2`.
- Read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md` and `research/VERIFICATION_STATUS.md` before inspecting current workflows, source and Actions.
- Retrieved all eight pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100`, deduplicated by run ID: 792 runs total; 317 schedule, 268 push, 205 pull_request, 2 workflow_dispatch.
- Fifteen failures: 8 push and 7 pull_request; zero scheduled failures in the full inventory.
- Genuine main/event=schedule/success counts: 267 Capture BTC research candles runs and 13 BTC paper research daily audit runs. The capture workflow also has five push runs; daily audit has ten push runs. Do not mix event types.
- Historical provenance: #44898036259 (2026-11-21) is a push smoke with two observations, not scheduled; #44897289838 is the first genuine scheduled capture; failed #44897739711 is a push failure, not a scheduled failure.

## Latest scheduled capture #272

- [Run #47236983455](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47236983455): main / schedule / success, created 2026-12-04 00:32:20Z, completed 00:33:45Z, main SHA above. All 16 job steps succeeded, including the 319-test gate, capture, research evaluation and artifact uploads.
- Downloaded the actual four capture archives and independently checked ZIP CRC and SHA-256 against GitHub artifact metadata:
  - raw candles ID 15789441781, 152,857 bytes, `6249a36114b047f76810d27029d7ba08ac69a94397dbdef3668e8d6161c47177`
  - historical-only ID 15788999509, 4,928 bytes, `b3884d641c904582d902b61c94dcecd9bbd6a5e93d619f887bcabc208bfc6e3f`
  - Classic forward ID 15789591297, 967 bytes, `171ce07738d662de1ac17c78e455a364759be876a7094a2e74983c25956c8277`
  - Liquidity Lab ID 15789084012, 720 bytes, `f03b4f8246bcac372cda26b1dec000e5f35a3652fe73bbcafa0ac0b06a6cc399`
- All four ZIP CRC checks passed; all archive SHA-256 values match GitHub metadata; JSON members parsed. Raw closed candles: 15m/30m/1h = 2,600/1,300/650; zero duplicate timestamps, interval gaps or invalid OHLCV. Independently reconstructed 1,300 complete 30m groups and 649 complete 1h groups plus one partial boundary from 15m; zero OHLCV/volume mismatches.
- Capture #272 forward record checksum and candle-integrity flag passed. Classic Macro-Off: bull/bear 4/1 (15m), 4/2 (30m), 1/5 (1h); no EMA9/21 crossover or candidate. ADR14: 3,485.785714 USDC (15m/30m), 3,047.142857 USDC (1h); 1h UTC-day ADR usage 288.9264%. 1h blocked by ADR_EXHAUSTED; all timeframes also have OUTSIDE_EU_US_SESSION and NO_NEW_EMA_CROSS. No 1R/2R/3R ladder.
- The next configured capture cron opportunity after the 10:28 Manila cutoff is 02:37Z / 10:37 Manila; #273 is not yet due at cutoff.

## Capture cadence

- Across 267 genuine scheduled captures, 266 run-creation intervals: min 38.867m, median 59.208m, P90 111.833m, P95 132.383m, max 164.667m; 266/266 exceed 15m and 122 exceed 60m. Latest #271→#272 interval 104.017m.
- These are observed run-creation gaps, not a verified count of individual missed cron slots. The configured schedule remains best-effort, not a guaranteed 15-minute collector.

## Daily paper audit #23 — delayed but successful

- [Run #47244174542](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47244174542): main / schedule / success, created 2026-12-04 01:31:15Z, completed 01:31:38Z. This corrects the prior 08:53 Manila note that #23 was still absent. The configured daily cron is 23:28Z on Dec 3; actual creation was 123.25 minutes after that scheduled time. This is a delayed successful scheduled run, not a failed run.
- Downloaded `btc-paper-audit-47244174542`, artifact ID 15792981569, 2,672 bytes. ZIP CRC passed; SHA-256 `999e4408666a72a70eb33c515201ce7760287eb0e22fd383228e6447b2b5caba` matches GitHub artifact metadata; JSON parsed.
- JSON kind `research_only_forward_paper_replay_v2_causal_open`: 11 read records, zero duplicate observations. Expected/observed unique closed bars: 96/11 (15m), 48/11 (30m), 24/11 (1h). Total unobserved: 85/37/13; internal missing: 76/33/11; leading missing: 5/2/1; trailing missing: 4/2/1. Coverage: 11.46% / 22.92% / 45.83%.
- Zero hypothetical candidates, open/unresolved trades, closed/resolved trades or outcomes in all timeframes. All `performanceSufficient` flags false. No trade sample is available; zero trades are not evidence of profitability or unprofitability.
- Fee assumption: 7 bps one-way per side, explicitly illustrative and not measured execution costs. Ledger assumptions use first observed closed-bar capture, exclude bars opened before observation from executable entry, enter at first later observed candle open, require uninterrupted future bars, classify stop-first when stop and target touch in one candle, and treat gaps as DATA_GAP. Overlapping candidates are not a portfolio equity model.
- The JSON's rolling 24h schedule audit records 11 scheduled capture runs, 11 successes, zero failures/incomplete, 192 configured cron opportunities, and 11 observed run creations (5.73% ratio); gap list max 164.67m. It explicitly says exact missed cron slots are not verified and current-cron opportunity count can mislead across cron changes.

## Source and parity

- Inspected current `.github/workflows/btc-forward-capture.yml` and `.github/workflows/btc-paper-audit.yml`: capture cron `7,12,22,27,37,42,52,57 * * * *`; daily cron `28 23 * * *`. Both use read-only permissions; paper audit uses Actions read for artifact collection.
- Inspected `research/classic_macro_off.py`, `research/factors.py`, `research/adr_gate.py`, `research/risk_ladder.py`, and `research/pine_parity_gate.py`. Original Classic Macro-Off configuration remains EMA9/21 new crossover, seven factors/minimum 5/7, ADR14, ATR14×1.5, 1R/2R/3R. `macroFactorOnInput=false` is source-supported, but computed Pine parity remains unverified.
- Exact parity blockers remain UTC Hyperliquid vs Pine VWAP/session anchoring, lower-timeframe `request.security` merge, ATR initialization/series equivalence, and lack of authenticated independent full-bar original Pine exports. Macro-On eight-factor remains separate and NQ1!/TradingView provenance unverified; BTC-only Lab remains separate and experimental. No settings changed.
- No deterministic production code/test failure justified a source edit. No production workflow, Pages asset, trading permission or original setting changed.

## Safety and next checkpoints

- Research-only: no paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified` and `profitabilityClaimAllowed` remain false.
- Next checks: #273 after the 02:37Z opportunity; observe future capture continuity; verify PR #157's CI after this documentation refresh; continue independent Classic Macro-Off full-bar parity research.
