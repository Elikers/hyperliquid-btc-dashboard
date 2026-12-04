# ELIKERS BTC Dashboard — Capture #282 and full Actions audit

**Audit cutoff:** December 4, 2026, 21:09:30 Manila (13:09:30 UTC)  
**Main:** `d458ddf1de95236e078b848e6da6a1c5119f9ce2`  
**Latest capture:** [#282 / run 47333984930](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47333984930)  
**Latest daily audit:** [#23 / run 47244174542](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47244174542)

## Repository and provenance

The four required project documents were read before live inspection: PROJECT_STATE.md, DECISIONS.md, HANDOFF.md and research/VERIFICATION_STATUS.md. Main is unchanged.

All nine nonempty pages of the requested Actions API were retrieved and deduplicated: **820 unique runs** — 327 schedule, 268 push, 223 pull_request and 2 workflow_dispatch. There are 15 historical failures: 8 push and 7 pull_request; no scheduled failures. The target workflows have 276 successful main/event=schedule capture runs and 13 successful main/event=schedule daily audits.

November 21 anchors:
- [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke daily audit with only two observations, not schedule.
- [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.
- [#44897739711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897739711) is a failed push, not a scheduled failure.

Capture run number #280 is absent from the retained listing; no failed scheduled #280 record was found. Do not infer why it is absent.

## Capture #282

Run #47333984930 is main/event=schedule/success. Created 12:24:41Z, completed 12:25:00Z. All 16 steps succeeded. The job log confirms **319 tests passed in 0.515 seconds** and actual candle collection of 2,600/1,300/650 checked closed bars for 15m/30m/1h.

### Artifact integrity

All four capture ZIPs and the daily #23 JSON ZIP were downloaded. All five ZIP CRC checks passed; all independently computed SHA-256 hashes matched GitHub metadata; JSON members parsed.

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 15840492649 | 152,993 | `e6b8c8fdbd27fac47859ed8c9a94912ef2c699baaccfdda7d7e1cf75109dc4e5` |
| Historical-only | 15840607561 | 4,905 | `a3c7be35e803cb756b1ef608c20dcb91b1017c13e57bc11080a9a3b6ea8c2803` |
| Classic forward | 15840832402 | 922 | `640d7510cbbe75c0372d5e183350677582a321f8689d4b06181df11419782dd0` |
| Liquidity Lab | 15841471133 | 725 | `2c3a4ac352c0f7f2dce1d776653c63fcada578c24f35c0192059ff9a3515de87` |
| Daily #23 JSON | 15792981569 | 2,672 | `999e4408666a72a70eb33c515201ce7760287eb0e22fd383228e6447b2b5caba` |

Candle integrity:

| Timeframe | Bars | Duplicates | Non-step intervals | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2,600 | 0 | 0 | 0 |
| 30m | 1,300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

Cross-timeframe reconstruction passed: 1,299 complete 30m groups and 649 complete 1h groups, one partial/non-overlap boundary each, zero mismatches. Historical-only recovery is not forward evidence.

## Actions failures and cadence

The 15 failures are non-scheduled only: eight push and seven pull_request. There are zero recorded scheduled failures for the two target workflows.

Across 276 genuine scheduled capture successes, all 275 run-creation intervals exceed 15 minutes:
- Minimum 38.867 min
- Median 59.667 min
- P90 111.833 min
- P95 132.983 min
- Maximum 164.667 min
- 131 intervals exceed 60 min

Latest #281→#282 gap: 72.6 minutes. The configured eight-per-hour cron is best-effort; these run-creation intervals do not prove exact missed cron slots. At cutoff #282 was 44m49s old by creation time. #283 was not yet visible 2m30s after the :07 UTC opportunity; this is delayed/unobserved, not a recorded failure.

## Daily paper audit #23

Run #47244174542 is main/event=schedule/success, created 01:31:15Z and completed 01:31:38Z, 123m15s after its 23:28Z cron opportunity.

The actual JSON artifact was downloaded and verified:
- 11 read records; 0 duplicate observations.
- Expected/observed bars: 96/11 (15m), 48/11 (30m), 24/11 (1h).
- Internal missing: 76/33/11.
- Leading missing: 5/2/1; trailing missing: 4/2/1.
- Total unobserved: 85/37/13.
- Coverage: 11.46%/22.92%/45.83%.
- Hypothetical candidates: 0; open: 0; closed: 0; resolved: 0.
- All performanceSufficient flags false.
- Fee assumption: 7 bps per side, illustrative, not measured fills.

Its 24-hour schedule audit reports 11 scheduled successes, zero failures/incomplete, largest run-creation gap 164.67 minutes. The 192 configured opportunities use the current cron across the entire window and can mislead across cron changes; exact missed slots are not verified. Daily #24 is due Dec 4 23:28Z / Dec 5 07:28 Manila.

Zero trades or two observed bars are not evidence of profitability or unprofitability.

## Viprasol Classic Macro-Off parity

The source keeps Macro-Off separate with EMA9/21, seven factors, minimum 5/7, ADR14 and ATR14×1.5 with 1R/2R/3R targets.

Capture #282:
- No new EMA9/21 crossover.
- Bull/bear: 3/2 (15m), 1/4 (30m), 1/5 (1h).
- ADR14: 3,485.785714 USDC.
- UTC-day ADR utilization: 101.583984% on all three frames.
- All blocked by ADR_EXHAUSTED and NO_NEW_EMA_CROSS.
- No hypothetical entry or risk ladder.

The original Pine's UTC/session VWAP anchoring, higher-timeframe merge behavior and ATR initialization remain unverified. Macro-On eight-factor/NQ1! remains separate and unverified. BTC-only Liquidity Lab remains isolated and experimental.

## PR and engineering disposition

PR #157 remains open and unmerged. Previous head `7921eddba134aaabcf1cdef6d7bff911f54dac77` passed pull_request CI #47334333866 (319 tests). The #282 documentation update will trigger fresh CI.

No deterministic production defect justified a source edit. No production code, workflow, cron, Pages asset, source setting or trading permission changed. No paid feed, secret, live Discord alert, wallet order or automatic trading introduced. Profitability remains unverified.

## Next checkpoints

1. Verify capture #283 and future cadence.
2. Inspect daily #24 after its scheduled opportunity.
3. Verify CI for the refreshed PR #157.
4. Continue independent Pine parity research without altering original settings.
