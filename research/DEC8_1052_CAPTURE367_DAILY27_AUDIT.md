# December 8, 2026 — 10:52 Manila audit report

Repository: Elikers/hyperliquid-btc-dashboard
Main: 759bf4d563b9e8b079cff65b416ad4d3a75213e1
Audit cutoff: 2026-12-08 10:52 Manila / 02:52 UTC

## Summary

- Actions API: total_count 1,084; 1,000 unique runs inspected, 84 outside returned window.
- Events: 426 schedule, 343 pull_request, 231 push.
- Outcomes: 992 success, 8 failure. All 8 failures non-scheduled (6 PR, 2 push); zero scheduled failures in returned window.
- Successful main/event=schedule captures in returned window: 360 (#3–#367); first genuine scheduled capture #44897289838 predates this returned window.
- 359/359 intervals in returned capture sample exceeded 15 minutes: min 38.05m, median 59.40m, P90 101.58m, P95 128.32m, max 164.67m; 170 exceeded 60m.
- Latest capture #367: 47971643443, created 10:32:26 Manila; #366→#367 77m50s. At cutoff it was 19m56s old; #368 not present.
- Scheduled daily audits: 17 successful (#7–#27); no failed scheduled daily audits in returned window.

## Capture #367 artifacts

Run: https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47971643443

All four actual ZIPs downloaded. CRC and JSON parsing passed; SHA-256 matched GitHub artifact metadata.

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 16128059007 | 154217 | 9c3157b74c523916fea81cf0278172d5bb934f24502e04de36b18dcff18daad7 |
| Historical-only | 16128571072 | 4819 | 8af13610c691715af268fd1f2600bdffd0881228e012dcb1e97c0aa265b2f5be |
| Liquidity Lab | 16128312988 | 727 | 62f829463418308dbc4c992bbb4365092a807baf2bb83dbb9d63c5c603acd175 |
| Classic evidence | 16128202016 | 925 | 85220f7d70eb432aa14e050fe973343320f1e8d0a8732f0be2b4fd2f459eb7ad |

Raw closed candle counts 15m/30m/1h: 2,600/1,300/650. Unique ordered timestamps, zero interval gaps, zero invalid OHLCV and negative volume. Historical archive is explicitly marked historical-only and excluded from prospective observations.

Classic Macro-Off #367: each timeframe bull/bear 1/4; no new crossover. ADR14 3,948.2857 USDC, utilization 20.8445%. No candidate/risk ladder. Source verification, Discord and automatic trading false.

## Daily audit #27

Run: https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47951893541

Artifact ID 16119761513, 3,237 bytes. CRC, JSON parsing and SHA-256 passed. Digest: 3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0.

20 read records, 1 duplicate. Unique 24h bars 15m/30m/1h: 20/96, 20/48, 19/24. Missing 76/28/5; coverage 20.83%, 41.67%, 79.17%. Ledger missing 71/26/5.

Two hypothetical LONG candidates (15m and 30m) are both unresolved DATA_GAP; 1 and 2 forward bars observed respectively. Open/unresolved 2, closed/resolved 0, realized R unavailable. Illustrative fees 7 bps one-way per side. Replay is causal, uses later candle-open entries, stop-first same-bar handling, adverse stop-gap pricing, TP1-to-BE on later bars and stops resolution at data gaps. All performance sufficiency/profitability flags false.

## Historical smoke provenance

Daily audit #44898036259 is event=push, not schedule. Artifact 14704572593, 1,004 bytes, CRC/JSON/SHA-256 verified (13753408abba1b3c671cbaeac2fb4919b2158744d6184dca7df2c2637dd1fa58). It contains only two read records/two bars per timeframe, zero candidates/resolved trades and false sample-sufficiency flags. It is only a smoke test. First scheduled capture is #44897289838.

## Source / strategy / CI

Current workflows inspected: capture cron 7,12,22,27,37,42,52,57 UTC (best-effort); daily audit cron 23:28 UTC. Inspected classic_macro_off.py and classic_decision.py. Classic Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab stay separate.

PR #203 prior head b6f7df73ec1384224c11392b3536ae075c3951c3 has successful exact-head offline-tests check #47965043239. New docs commit requires fresh CI. PR remains open, not merged. No production code, scheduler, Pages, settings, credentials, Discord or wallet permissions changed. Original Pine parity and profitability unverified.
