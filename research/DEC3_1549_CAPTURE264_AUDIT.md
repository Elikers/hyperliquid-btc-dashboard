# December 3 15:49 Manila — scheduled capture #264 audit

Audit cutoff: 2026-12-03 15:49:04 Asia/Manila (07:49:04 UTC). Repository main at cutoff: `3c071c6faa9dccb2d853bd789adced550a5209bc` (valid GitHub signature). Existing documentation PR #152 is used; no competing PR was created.

## Actions provenance and inventory

The requested Actions API was paginated across all eight pages: 756 total runs (306 schedule, 264 push, 184 pull_request, 2 workflow_dispatch). Fifteen historical failures: eight push and seven pull_request; zero scheduled failures. Target workflows: 259 successful main/event=schedule capture runs and 12 successful main/event=schedule daily paper audits. Capture also has five push runs; daily audit has ten push runs. Event provenance is mandatory.

November 21 anchors: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke with two observations only; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture; [#44897739711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897739711) is a failed push, not a scheduled failure.

## Latest capture #264

[#47060098479](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47060098479) is main/event=schedule/success, run #264, created 2026-12-03 07:42:09Z and completed 07:42:27Z. Its sole capture job completed successfully; all 16 steps succeeded, including compile/tests before sampling, public closed-candle collection, seven-factor evaluation, compact paper evidence, isolated Lab observation, historical-only archive and all four uploads. It ran from main SHA `3c071c6faa9dccb2d853bd789adced550a5209bc`.

#263→#264 run-creation interval: 144.433 minutes. Across 259 successful scheduled capture runs / 258 intervals: minimum 38.867m, median 59.033m, P90 102.2m, P95 129.05m, maximum 157m; 258/258 intervals exceed 15m and 114 exceed 60m. This confirms the 15-minute objective remains unmet. These are run-creation gaps, not verified counts of missed cron slots. At cutoff #264 was 6m37s old; its latest sampled 15m close was 07:29:59.999Z, so the 07:44:59.999Z 15m close occurred after this capture. Cron remains best-effort.

## Capture #264 candle integrity and artifacts

Downloaded all four artifacts, ran ZIP CRC checks, and independently SHA-256 hashed the complete ZIP bytes. All four matched GitHub artifact digests:

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 15696018457 | 152,435 | `8f4b00c04a6149e2d5d57dd056cf6d77a97d6d833321d76eb602846e23a1f2ac` |
| Historical-only | 15697436384 | 4,732 | `b320a54edae8205223fe6fece03097ebe576f8ea27106c43ca3b84efba873c8e` |
| Classic forward | 15697427447 | 955 | `300ab4e7c9f43fbdb6f6e1b6e41be1b11d50d886bb87b870792eefefd90cd547` |
| Liquidity Lab forward | 15697108059 | 723 | `082618809942e4e91335c0be3d9e19f968d6c9029fda4071441b3d314b417240` |

Raw snapshot contains 2,600/1,300/650 closed candles (15m/30m/1h), zero duplicate timestamps, zero interval-step gaps and zero invalid OHLCV. Coverage spans 2026-11-06 01:30Z through 2026-12-03 07:29:59.999Z for 15m/30m, with the 1h series beginning 01:00Z. Independently reconstructing from 15m bars matched all 1,300 complete 30m groups and 649 complete 1h groups; one 1h boundary group is partial, and there were zero mismatches.

The raw bundle's `research_candidates.json` is explicitly blocked by unverified NQ1!/TradingView parity; it is the separate eight-factor Macro-On path (factorTotal 8), not Classic Macro-Off. The compact `forward_observation.json` is the separate seven-factor Classic Macro-Off record: bull/bear scores 0/7–7/7 on 15m, 0/7–7/7 on 30m, and 1/7–5/7 on 1h. All three have no raw EMA9/21 crossover, no candidate and no risk ladder. ADR14 is 3,047.142857 USDC; current UTC-day range utilization is 119.6859% on 15m/30m and 117.7825% on 1h, so ADR_EXHAUSTED blocks them. All are also outside the configured EU/US session. Source verification, Discord eligibility and automatic trading remain false.

Historical-only recovery is explicitly marked historicalOnly and recoveredCandlesAreForwardObservations=false. Lab observation is marked prospective, but all candidates are null and it remains separate from Classic. No forward profitability evidence is inferred from the 2,600-bar lookback.

## Daily paper audit

Latest genuine scheduled daily audit remains #22 [run #47010463293](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47010463293), main/event=schedule/success. Its artifact #15675045120 (2,679 bytes) was re-downloaded, ZIP CRC passed, and ZIP SHA-256 matched GitHub metadata: `094210c7339b24e20dc136c168c8e359dacff2815d2765d3b2187476af17201b`. Its JSON payload SHA-256 is `0fbc1ac2b60408d462c6c5a7bbd506e0efabdabf32dde21f2e5f851ae035dbfe`.

Report window 2026-12-02 01:18:39Z through 2026-12-03 01:18:39Z: 11 reads, zero duplicate observations. Expected/observed/missing internal bars: 15m 96/11/75; 30m 48/11/33; 1h 24/11/11. Total unobserved 85/37/13; coverage 11.46%/22.92%/45.83%. Zero hypothetical candidates, open trades, closed trades or resolved outcomes. `performanceSufficient=false` for all timeframes. Fee assumption remains illustrative 7 bps one-way per side applied to entry plus exit notional, not measured fills. All original-source, Discord, automatic-trading and profitability flags false.

Rolling reports overlap and are not independent samples. Previously verified legacy records include six DATA_GAP entries, one OPEN after only two observed bars, and one SL without causal-entry metadata; none is a valid resolved causal outcome. The two-bar push smoke and zero-trade reports are not profitability evidence. Daily #23 is scheduled for 2026-12-03 23:28Z / Dec 4 07:28 Manila and is not due at this cutoff.

## Classic parity and safety

Current source `research/classic_macro_off.py` preserves the source-supported Macro-Off design: EMA9/21 bar-close crossover, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R ladder with breakeven after TP1. Capture #264 compact record has no cross or trade candidate, so no risk ladder exists to validate. Exact Pine parity remains unverified (VWAP/session anchoring, lower-timeframe security merge, indicator initialization and ADR/session boundaries). Preserve separate eight-factor Macro-On and BTC-only experimental Lab. Existing Pine settings and read-only docs/Pages chart remain unchanged.

No deterministic code/test failure was found; no production source change was justified. Main branch is still reported `protected=false`; this governance setting was not changed. No paid feed, secret, live Discord alert, wallet order, automatic trading or profitability claim was introduced.
