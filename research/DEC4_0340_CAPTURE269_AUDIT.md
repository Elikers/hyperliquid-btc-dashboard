# Autonomous QA — capture #269 and complete Actions inventory

**Audit cutoff:** 2026-12-04 03:40:54 Asia/Manila (2026-12-03 19:40:54 UTC)

## Repository and Actions
- Main SHA: `d458ddf1de95236e078b848e6da6a1c5119f9ce2`. Main post-merge CI #47142194648 succeeded. Existing documentation PR #157 CI #47179226842 succeeded; PR #157 remains open and mergeable, not merged.
- Retrieved all eight pages of the exact Actions API endpoint (779 runs): 311 schedule, 268 push, 198 pull_request, 2 workflow_dispatch. Fifteen historical failures: 8 push and 7 pull_request; zero scheduled failures in this inventory.
- Genuine successful main/event=schedule runs: 264 Capture BTC research candles and 12 BTC paper research daily audits.
- Provenance: #44898036259 (2026-11-21) is a push smoke, not scheduled; #44897289838 is the first genuine scheduled capture; #44897739711 is a failed push, not scheduled.

## Capture #269
- [Run #47181201763](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47181201763): run #269, main/event=schedule/success, created 2026-12-03 19:05:57Z, completed 19:06:12Z, head SHA main `d458ddf1de95236e078b848e6da6a1c5119f9ce2`. All 16 job steps succeeded, including the pre-sampling compile/test gate, closed-candle collection, Classic evaluation, compact evidence, isolated Lab evidence and artifact uploads.
- Downloaded all four ZIP archives using the connected GitHub artifact download, ran ZIP CRC checks, recomputed SHA-256, and matched GitHub artifact metadata:
  - Raw `btc-research-candles-47181201763`, artifact 15762249503, 152,667 bytes, `5e441922c8ab74827933de3de857b47c7cc076aba5da76962ce30699eee99add`.
  - Historical-only artifact 15762334446, 4,900 bytes, `2287a61f5471c3adff276273fbdabb0e17bede011dece8ffce2cb1ca3b0ce463`.
  - Classic compact evidence artifact 15762568873, 913 bytes, `05c93e1d11f8db832f7e7e1333b2432d5288e9dc819244e96634047f9851787c`.
  - Liquidity Lab artifact 15761864735, 715 bytes, `60f36825461afa341b5dfd037d07213a7db13d0b40fc5eb63f0f20b28263da30`.
- All ZIP CRC checks passed and all four SHA-256 digests matched GitHub metadata. Every JSON member parsed. Raw closed candles: 15m/30m/1h = 2,600/1,300/650; zero duplicate timestamps, interval gaps or invalid OHLCV. Independent 15m aggregation reproduced all 1,300 30m and 650 1h groups with zero OHLCV/volume mismatches.
- Compact Classic checksum independently matched. Macro-Off scores: 15m bull/bear 0/6; 30m 1/5; 1h 0/7. No new EMA9/21 crossover. ADR14 3,047.142857 USDC; current UTC-day range usage 288.926395%. All three timeframes blocked by `ADR_EXHAUSTED` and `NO_NEW_EMA_CROSS`; no direction or 1R/2R/3R ladder. BTC-only Lab also had no crossover/candidate. These are research implementation observations, not certified TradingView parity.
- Latest #268→#269 run-creation interval: 118.15 minutes. At cutoff #269 was 34m42s old; #270 was absent.

## Cadence across all successful scheduled captures
- 264 successful scheduled captures produce 263 intervals: minimum 38.867m, median 59.183m, P90 110.967m, P95 132.383m, maximum 164.667m. All 263/263 exceed 15 minutes; 119 exceed 60 minutes.
- This confirms the 15-minute collection objective remains unmet. Run-creation intervals do not prove exact missed cron slots; GitHub Actions cron is best-effort. No scheduled failures were recorded in the retrieved inventory.

## Daily paper audit
- Latest genuine scheduled daily audit remains #22 [run #47010463293](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47010463293); daily #23 is due 2026-12-03 23:28 UTC / 2026-12-04 07:28 Manila, so it is not overdue at this cutoff.
- Downloaded daily artifact 15675045120 (`btc-paper-audit-47010463293`), 2,679 bytes. ZIP CRC passed, SHA-256 matched GitHub metadata (`094210c7339b24e20dc136c168c8e359dacff2815d2765d3b2187476af17201b`), and JSON parsed.
- 11 read records; zero duplicate observations. Expected/observed closed bars: 15m 96/11, 30m 48/11, 1h 24/11. Internal missing bars: 75/33/11; total unobserved including leading/trailing edges: 85/37/13; coverage: 11.46%/22.92%/45.83%.
- Zero hypothetical candidates, open trades, closed trades or resolved outcomes. All performance-sufficiency flags false. Illustrative cost assumption: 7 bps one-way per side, not measured execution cost. Rolling report records overlap; DATA_GAP, an OPEN record after two bars, and a legacy noncausal SL are not valid resolved outcomes. Zero trades and sparse observations prove neither profitability nor lack of profitability.
- The daily workflow is scheduled at 23:28 UTC and uses read-only Actions access. The current run inventory contains 12 successful main/schedule daily runs (#7–#13, #15, #17, #20–#22); no daily #23 yet.

## Strategy/source and safeguards
- Inspected `research/classic_macro_off.py`, the capture workflow and daily audit workflow. Macro-Off remains source-supported `macroFactorOnInput=false`, EMA9/21 new-cross gating, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R ladder. Implementation still explicitly sets `originalViprasolVerified=false`; VWAP/session, Pine `request.security`, ATR/warmup and ADR boundary parity remain unverified.
- Macro-On eight-factor remains separate and blocked by unverified NQ1!/TradingView provenance. BTC-only Lab remains separately experimental. No source settings, Pages assets or cron changed. No deterministic source/test defect justified a code repair.
- Research-only restrictions preserved: no paid feeds, secrets, live Discord trade alerts, wallet orders, automatic trading or profitability claims.

## Next checks
1. Verify #270 and closed-bar continuity.
2. Verify daily #23 after its 23:28 UTC scheduled opportunity.
3. Continue independent full-bar Classic Macro-Off parity; do not claim exact Pine parity until source/session/security behavior is evidenced.
4. Resolve the collection reliability architecture separately; do not represent GitHub cron as a guaranteed 15-minute collector.
