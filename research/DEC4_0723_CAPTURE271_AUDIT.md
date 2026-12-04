# Autonomous QA — capture #271 and complete Actions inventory

**Audit cutoff:** 2026-12-04 07:23:37 Asia/Manila (2026-12-03 23:23:37 UTC)

## Repository and Actions

Current main: `d458ddf1de95236e078b848e6da6a1c5119f9ce2`.

All eight nonempty pages of the exact Actions API endpoint were retrieved and deduplicated: 785 runs (313 schedule, 268 push, 202 pull_request, 2 workflow_dispatch). Fifteen historical failures: 8 push, 7 pull_request, zero schedule. Target successful main/event=schedule counts: 266 captures and 12 daily audits. Push and pull_request runs are not counted as scheduled success.

November 21 references: #44898036259 is a two-observation push smoke, not scheduled; #44897289838 is the first genuine scheduled capture; failed #44897739711 is push.

## Capture #271

[Run #47221170014](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47221170014) is main/event=schedule/success, created 22:48:19Z and completed 22:48:38Z Dec 3. All 16 reported steps succeeded, including compile/test gate and all four uploads.

Four actual archives downloaded; ZIP CRC passed and SHA-256 matched GitHub metadata:

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 15780328090 | 152,874 | a4e132074dbf3101f01aec2237b3c184a96dc0ba4a3dec967717b77252ca27ee |
| Historical-only | 15780328079 | 4,928 | 1263e5ad3875e69d9e1a7acc796f6d1c1d241b6225cc9ddc38e772b915920c48 |
| Classic forward | 15781112645 | 967 | b56b26dd1b7732ecf740960249de1b1195720ce6d81662490fb894236fdab975 |
| Liquidity Lab | 15782002903 | 736 | f2f7eb427d92b02dacce730665143df4e4ed477b98fc875fe904538135d917df |

All JSON parsed. Raw closed candles: 2,600/1,300/650 (15m/30m/1h), zero duplicate timestamps, step gaps or invalid OHLCV. Cross-timeframe reconstruction passed with 1,299 complete 30m and 649 complete 1h groups, one partial/non-overlap group per timeframe, zero mismatches. Historical-only 96/48/24 bars are recovery data, excluded from forward evidence.

## Capture cadence

Across 266 successful scheduled captures (265 intervals): minimum 38.867m, median 59.200m, P90 111.833m, P95 132.383m, maximum 164.667m. All 265 intervals exceed 15m; 121 exceed 60m. Latest #270→#271 gap is 100.317m. These are run-creation intervals, not exact missed cron-slot proof. At cutoff #271 was about 35m old and #272 absent. The 15-minute target remains unmet.

## Daily paper audit

Latest genuine scheduled daily remains #22 [run #47010463293](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47010463293). #23 is due 23:28Z Dec 3 / 07:28 Manila Dec 4, 4m23s after cutoff; it is not overdue.

Daily #22 archive ID 15675045120 was freshly downloaded; ZIP CRC and SHA-256 matched (2,679 bytes; `094210c7339b24e20dc136c168c8e359dacff2815d2765d3b2187476af17201b`). JSON:
- 11 read records; zero duplicate observations.
- Expected bars 96/48/24; observed 11/11/11.
- Internal missing 75/33/11; total unobserved 85/37/13.
- Coverage 11.46%/22.92%/45.83%.
- Zero candidates, open trades, closed trades or resolved outcomes; all performance sufficiency flags false.
- Fee assumption 7 bps one-way per side is illustrative, not measured.
- Two-bar OPEN records and zero trades are not evidence of profitability or lack thereof.

## Classic Macro-Off and model separation

#271 Classic forward record checksum matches. Seven-factor bull/bear scores: 15m 6/0, 30m 5/1, 1h 4/3. No EMA9/21 crossover. ADR14 3,047.142857 USDC; UTC-day utilization 288.9264%. No hypothetical direction or 1R/2R/3R ladder; blockers include ADR_EXHAUSTED and NO_NEW_EMA_CROSS, with OUTSIDE_EU_US_SESSION on 15m/30m.

Source settings remain EMA9/21, 5/7, ADR14, ATR14 x1.5 and 1R/2R/3R. Exact TradingView VWAP/session anchoring, request.security merge and ATR initialization remain unverified. The eight-factor Macro-On record remains separately NQ1 provenance-blocked; BTC-only experimental Lab remains isolated with no candidates.

## CI and disposition

PR #157 remains open/mergeable. Current head `05f406277512311a51f756fd71c83617de9be1a3` passed CI #47213393841. This documentation refresh requires CI on the new revision. No deterministic source/test defect was found; no production changes were justified.

No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claims.
