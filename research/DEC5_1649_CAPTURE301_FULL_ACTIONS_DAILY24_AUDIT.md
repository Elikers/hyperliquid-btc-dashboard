# December 5 16:49 Manila — full Actions, capture #301 and daily #24 audit

Audit cutoff: 2026-12-05 16:49 Manila / 08:49 UTC. Repository: https://github.com/Elikers/hyperliquid-btc-dashboard.

## Repository and Actions inventory
- Read PROJECT_STATE.md, DECISIONS.md, HANDOFF.md and research/VERIFICATION_STATUS.md on main before live inspection.
- Main remains d458ddf1de95236e078b848e6da6a1c5119f9ce2 (signed/verified on the GitHub branch response); no production changes made.
- Retrieved all 9 pages of GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100: 872 unique runs; events: 350 schedule, 268 push, 252 pull_request, 2 workflow_dispatch. 857 success, 15 failure.
- All 15 failures are non-scheduled: 8 push and 7 pull_request; zero scheduled failures in the returned full inventory.
- Genuine main/event=schedule/success: 295 Capture BTC research candles and 14 BTC paper research daily audit runs.
- Historical provenance: #44898036259 is the Nov 21 push smoke with two observations only; #44897289838 is the first genuine scheduled capture. #44897739711 is a failed push daily audit, not a scheduled failure.

## Capture #301
- Run https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47499245963: run number 301, main, event=schedule, success, created 2026-12-05T08:28:05Z, head SHA d458ddf1de95236e078b848e6da6a1c5119f9ce2.
- All 16 job steps succeeded. Job log confirms 319 tests passed in 0.412s.
- Raw artifact ID 15924081987, 153,661 bytes, SHA-256 e9a49d0a5d8f7a790b322c00be4c19a9479c461c9cd6223a36e5abd23d20283d.
- Compact Classic paper artifact ID 15923927214, 931 bytes, SHA-256 fc655f0e593811eed7532160d1bfba9f55abdc3241dac7b41325f147c0e663e3.
- Liquidity Lab artifact ID 15923458901, 719 bytes, SHA-256 2ef4d9bd990c9c8a9bf3958a9a61e413db87a67780974cf64e806d018995117b.
- Historical-only artifact ID 15923314753, 4,971 bytes, SHA-256 ec94a60524df1f27ef187a1b0d9e9019878255c2846dad88a9223962cc905ad5.
- All four ZIP archives were downloaded, ZIP CRC-tested, JSON-parsed and their SHA-256 values independently matched GitHub artifact metadata.
- Raw candles: 15m/30m/1h = 2,600/1,300/650. Independently checked duplicate timestamps=0, interval gaps=0, invalid OHLCV=0. Workflow log confirms 1,299 complete 30m and 649 complete 1h reconstruction groups, zero mismatches; one latest incomplete group per aggregate timeframe is expected from capture timing.
- Latest Classic observation: bull/bear 5/0 (15m), 3/3 (30m), 1/5 (1h); no EMA9/21 new crossover. ADR14=3,988 USDC; UTC-day utilization=71.7402%. No candidate, no hypothetical direction, no risk ladder. Classic source settings remain unchanged.
- Liquidity Lab is separate and experimental; its observation has no candidate. Historical-only recovery is not forward evidence.

## Capture cadence
- 295 successful scheduled capture runs produce 294 run-creation intervals: min 38.87m, median 59.80m, P90 106.53m, P95 132.38m, max 164.67m. All 294 exceed 15m; 142 exceed 60m. Latest #300→#301 interval=75.77m.
- Configured cron remains 7,12,22,27,37,42,52,57 * * * * UTC (best-effort). Actual 15-minute observation objective remains unmet. Run-creation gaps do not prove exact missed cron slots.

## Daily paper audit #24
- Run https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47453259950: run #24, main/event=schedule/success, created 2026-12-05T00:17:18Z.
- Artifact btc-paper-audit-47453259950, ID 15903032136, 2,866 bytes, SHA-256 74c7d26c94b241be84ada6b839e63c4ea2f51ee31be6011d57ae6b62fe14d7b6. Downloaded, ZIP CRC passed, JSON parsed and digest matched.
- Read records=21, duplicate observations=0, candidates=0, trades=[] (no open or closed hypothetical trades). Timeframe coverage: 15m 21/96 observed, 75 missing (72 internal, 3 trailing), 21.875%; 30m 21/48, 27 missing (26 internal, 1 trailing), 43.75%; 1h 20/24, 4 missing (1 leading, 2 internal, 1 trailing), 83.33%.
- All performanceSufficient flags false. Fee assumption=7 bps one-way per side, illustrative rather than measured execution. originalViprasolVerified, discordEligible, automaticTrading, profitableStrategyVerified and profitabilityClaimAllowed all false.
- Daily #25 is not yet due at this cutoff; scheduled cron is 23:28 UTC on Dec 5 / 07:28 Manila Dec 6.

## Classic Macro-Off parity and safeguards
- Source inspected: classic_macro_off.py, classic_decision.py, adr_gate.py, risk_ladder.py, and both workflow YAML files.
- Research configuration remains EMA9/21 crossover; seven factors, minimum 5/7; ADR14; ATR14 x1.5; 1R/2R/3R.
- Current code supports macro OFF as source-supported setting, but exact Pine factor calculation, VWAP/session anchoring, lower-timeframe security merge and ATR seed parity are not certified. originalViprasolVerified remains false.
- Macro-On eight-factor remains distinct and unverified for NQ1!/TradingView provenance; BTC-only Liquidity Lab remains separately experimental.
- No deterministic source/test failure found that justifies a code change. No source, cron, Pages assets or strategy settings changed. No paid feed, secret, live Discord signal, wallet order, automatic trading or profitability claim introduced.

## Next actions
1. Continue capture cadence monitoring; do not label GitHub schedule as guaranteed 15m sampling.
2. Verify daily #25 only after its actual scheduled run.
3. Continue independent Macro-Off Pine parity research without changing the baseline or merging Macro-On/Lab.
4. Keep research-only authorization flags false.


## Complete scheduled daily artifact reconciliation (all 14 runs)
All 14 genuine main/event=schedule/success daily runs (#7–#13, #15, #17, #20–#24) were enumerated from the complete Actions inventory. Their 14 matching btc-paper-audit-* ZIP archives were downloaded, ZIP CRC-tested, JSON-parsed, and SHA-256 compared with GitHub artifact metadata: 14/14 passed; none expired at audit time.

| Daily run | Read records | Duplicate observations | Missing 15m/30m/1h | Trade records |
|---:|---:|---:|---:|---:|
| #7 | 19 | 6 | 33/9/0 | 0 |
| #8 | 29 | 7 | 66/20/0 | 0 |
| #9 | 22 | 0 | 70/24/2 | 1 DATA_GAP |
| #10 | 23 | 0 | 71/24/1 | 2 DATA_GAP |
| #11 | 23 | 1 | 71/24/2 | 2 DATA_GAP + 1 OPEN |
| #12 | 23 | 0 | 70/24/1 | 0 |
| #13 | 23 | 0 | 70/24/1 | 1 legacy SL |
| #15 | 27 | 3 | 67/21/0 | 0 |
| #17 | 27 | 3 | 66/20/0 | 0 |
| #20 | 21 | 0 | 74/27/3 | 1 DATA_GAP |
| #21 | 12 | 0 | 79/34/12 | 0 |
| #22 | 11 | 0 | 75/33/11 | 0 |
| #23 | 11 | 0 | 76/33/11 | 0 |
| #24 | 21 | 0 | 72/26/3 internal-missing counts | 0 |

Notes:
- Missing counts in this table are the per-timeframe `byTimeframe.missingBars` values (internal gaps); the 24h coverage object also includes leading/trailing missing bars. For daily #24, total expected-but-unobserved is 75/27/4 (15m/30m/1h), comprising internal/trailing/leading as recorded in the JSON.
- Across all 14 archives there are duplicate observations in older reports (#7, #8, #11, #15, #17). Later collector deduplication is reflected by zero duplicates in #20–#24. Rolling 24h windows overlap; never sum read records or trades across daily reports as independent samples.
- Trade ledger across reports: six DATA_GAP records (no valid resolved outcome), one OPEN after two forward bars (#11), and one legacy SL (#13) without causal-entry metadata; the latter is not accepted as a verified causal outcome. #20 is also DATA_GAP after one forward bar despite causal-entry metadata. There are zero verified resolved causal outcomes across these artifacts.
- All timeframe `performanceSufficient` flags are false in every report. All 14 use the illustrative 7 bps one-way-per-side fee assumption, not measured fills. All keep originalViprasolVerified, discordEligible, automaticTrading and profitability claim flags false.
