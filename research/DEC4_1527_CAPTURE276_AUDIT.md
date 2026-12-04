# Connected GitHub audit — capture #276 and daily #23
**Audit cutoff:** 2026-12-04 15:27 Asia/Manila (07:27 UTC)  
**Main:** `d458ddf1de95236e078b848e6da6a1c5119f9ce2`

## Actions inventory and provenance
Retrieved all nine pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100` (805 entries; 805 unique run IDs).
- Events: 322 schedule, 268 push, 213 pull_request, 2 workflow_dispatch.
- Failures: 8 push and 7 pull_request; zero scheduled failures in this inventory.
- Genuine successful scheduled target runs: 271 Capture BTC research candles; 13 BTC paper research daily audit.
- Historical provenance: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is the Nov 21 push smoke (not scheduled; only two observations); [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture. [#44897739711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897739711) is a failed push daily-audit run, not a scheduled failure. Push and pull_request success are not counted as scheduled success.

## Capture #276
[Run #47280913474](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47280913474) is main / event=schedule / success, run number 276, created 2026-12-04 06:23:14Z and completed 06:23:39Z. All 16 job steps succeeded, including pre-sampling compile/test gate, closed public candle collection, seven-factor research evaluation and artifact uploads.
Four artifacts were downloaded. ZIP CRC and independently computed SHA-256 matched GitHub artifact metadata:
| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| `btc-research-candles-47280913474` | 15815386783 | 152,953 | `a59ab3b287fb8e92abcdd2689185b85634e06dab2703819df668acab67d84857` |
| `btc-liquidity-forward-47280913474` | 15815217241 | 721 | `3c1ddfa3fe3cb727fa2f183de6ee97c4f57c46530c4d4fc412813b539fb2fb0d` |
| `btc-paper-evidence-47280913474` | 15815207289 | 919 | `7f39e6a0b6994aa821d6b7faa0a91df082c608f94e1812d10dd3d785c7415853` |
| `btc-historical-candles-47280913474` | 15814852830 | 4,960 | `49dea57d13cb5a5b3b035327e9dbeee0a16a3c49cd2e9ea9090486a867a48f2b` |

All archive members parsed as JSON where applicable. Raw closed candles: 15m/30m/1h = 2,600/1,300/650. Each timeframe had zero duplicate timestamps, interval gaps or invalid OHLCV. Independent aggregation of 15m candles reproduced 1,299 complete 30m groups and 649 complete 1h groups, with one partial/nonoverlap boundary in each and zero OHLCV/trade-count mismatches. Historical-only recovery remains excluded from prospective evidence.

## Capture cadence
Across 271 successful main/event=schedule capture runs, 270 run-creation intervals: minimum 38.867m, median 59.400m, P90 111.833m, P95 132.983m, maximum 164.667m. All 270 exceed the 15-minute objective; 126 exceed 60 minutes. Latest #275→#276 interval: 67.400m. At cutoff #276 was 63m46s old and #277 was not yet present. These are run-creation intervals, not exact attribution of missed cron slots. Workflow cron remains best-effort `7,12,22,27,37,42,52,57 * * * *` UTC.

## Daily paper audit #23
[Run #47244174542](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47244174542) is genuine main/event=schedule/success, created 2026-12-04 01:31:15Z and completed 01:31:38Z. It was delayed 123m15s relative to the configured 23:28Z opportunity, not failed.
Artifact `btc-paper-audit-47244174542`, ID 15792981569, 2,672 bytes, was downloaded. ZIP CRC passed; SHA-256 `999e4408666a72a70eb33c515201ce7760287eb0e22fd383228e6447b2b5caba` matched GitHub metadata; `daily_forward_audit.json` parsed.
- Read records 11; duplicate observations 0.
- Expected/observed closed bars: 15m 96/11, 30m 48/11, 1h 24/11.
- Internal missing bars: 76/33/11; leading: 5/2/1; trailing: 4/2/1; total unobserved: 85/37/13; coverage 11.46%/22.92%/45.83%.
- Hypothetical candidates 0; open 0; closed 0; resolved 0; unresolved 0. All three `performanceSufficient` flags false.
- Fee hypothesis 7 bps one-way per side is illustrative, not measured fills. Ledger assumes first later observed candle open for causal entry, requires uninterrupted subsequent bars, and uses conservative stop-first treatment for same-bar stop/target ambiguity. Overlapping candidates are not a portfolio equity model.
- `originalViprasolVerified`, `discordEligible`, `automaticTrading` and `profitableStrategyVerified` are false. Sparse observations and zero trades are not profitability evidence.
Daily #24 is not due until 2026-12-04 23:28Z / Dec 5 07:28 Manila.

## Classic Macro-Off source review
Reviewed `classic_macro_off.py`, `factors.py`, `adr_gate.py`, `risk_ladder.py` and the capture workflow. Capture #276 evidence: bull/bear scores 1/5 (15m), 0/5 (30m), 1/5 (1h), denominator 7 and threshold 5; no new EMA9/21 crossover, no hypothetical direction and no risk ladder. ADR14 = 3,485.785714 USDC, 64.9782% utilized. All three timeframes blocked by `OUTSIDE_EU_US_SESSION` and `NO_NEW_EMA_CROSS`.
Preserved settings: EMA9/21 crossover, 5/7 of seven factors, ADR14, ATR14 × 1.5, 1R/2R/3R. Source supports `macroFactorOnInput=false`, but exact Pine parity is not certified: UTC-day VWAP/session anchoring, lower-timeframe `request.security` merging and ATR initialization remain open. Macro-On eight-factor remains separate; BTC-only Lab remains experimental and separate. No source defect justified a strategy edit.

## Disposition
- No production code, workflow, cron, Pages asset or source setting changed; no deterministic code/test failure found.
- PR #157 remains open/unmerged. Its prior CI [#47279257319](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47279257319) passed for the earlier documentation revision; this #276 update requires a fresh CI run.
- No paid feeds, secrets, live Discord trading alerts, wallet orders or automatic trading introduced. No profitability claim is supported.
