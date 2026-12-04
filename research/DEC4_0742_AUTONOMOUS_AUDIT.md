# Autonomous QA — December 4, 2026, 07:42 Manila

## Scope and repository
Read all four durable project documents before inspecting live GitHub. Main is `d458ddf1de95236e078b848e6da6a1c5119f9ce2` (valid GitHub signature). PR #157 remains open; latest CI #47227297912 succeeded.

## Actions inventory
Eight pages of the exact Actions API were retrieved: 786 runs (313 schedule, 268 push, 203 pull_request, 2 workflow_dispatch). Fifteen failures: eight push, seven pull_request, zero schedule. Genuine main/schedule successes: 266 capture runs and 12 daily paper audits. Historical provenance: #44898036259 is a push smoke with two observations; #44897289838 is first scheduled capture; #44897739711 is failed push.

## Capture #271
[Run #47221170014](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47221170014) is main/event=schedule/success, created 22:48:19Z and completed 22:48:38Z on main. All 16 job steps passed. No #272 visible by 23:42Z.

Cadence over 265 intervals: min 38.867m, median 59.200m, P90 111.833m, P95 132.383m, max 164.667m; 265/265 >15m, 121 >60m. Latest #270→#271 was 100.317m. These run-creation intervals do not identify exact missed cron slots.

## Artifact integrity
Downloaded all four capture #271 archives and daily #22 archive. All five ZIP CRC checks passed, all five SHA-256 hashes matched GitHub metadata, and JSON members parsed.

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 15780328090 | 152874 | a4e132074dbf3101f01aec2237b3c184a96dc0ba4a3dec967717b77252ca27ee |
| Historical-only | 15780328079 | 4928 | 1263e5ad3875e69d9e1a7acc796f6d1c1d241b6225cc9ddc38e772b915920c48 |
| Classic forward | 15781112645 | 967 | b56b26dd1b7732ecf740960249de1b1195720ce6d81662490fb894236fdab975 |
| Liquidity Lab | 15782002903 | 736 | f2f7eb427d92b02dacce730665143df4e4ed477b98fc875fe904538135d917df |
| Daily #22 | 15675045120 | 2679 | 094210c7339b24e20dc136c168c8e359dacff2815d2765d3b2187476af17201b |

Raw candles: 2,600/1,300/650 bars for 15m/30m/1h; zero duplicate timestamps, interval gaps or invalid OHLCV. Cross-timeframe reconstruction: 1,299 complete 30m and 649 complete 1h groups, zero mismatches. Historical-only recovery excluded from prospective evidence.

## Daily paper audit #22
[Run #47010463293](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47010463293). JSON: 11 read records, zero duplicate observations; expected bars 96/48/24, observed 11/11/11; internal missing 75/33/11; coverage 11.46%/22.92%/45.83%. Zero hypothetical candidates, open/closed trades or resolved outcomes; all performance-sufficiency flags false. Illustrative fee assumption 7 bps one-way per side. No profitability conclusion is justified.

Daily #23 was scheduled 23:28Z but absent from the API at 23:42Z; classify as delayed/not yet observed, not a recorded failure.

## Classic Macro-Off
Original research settings unchanged: EMA9/21 new crossover, 7 factors with 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Capture #271 scores: 15m 6/7 bull, 30m 5/7 bull, 1h 4/7 bull; no new EMA crossover. No hypothetical entry. Macro-On eight-factor and experimental BTC-only Lab remain separate. Pine parity unverified: VWAP/session, lower-timeframe security merge and ATR parity.

No deterministic source/test failure justified production edits. No paid feeds, secrets, live alerts, wallet orders, automatic trading or profitability claims.
