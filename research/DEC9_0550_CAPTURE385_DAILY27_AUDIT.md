# December 9, 2026 — 05:50 Manila audit: capture #385 and daily audit #27

This is a research-only evidence report. Production main is `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Documentation updates are proposed on PR #203 only.

## Actions inventory

All ten pages of the 100-run GitHub Actions API were fetched. GitHub total_count is 1,132; 1,000 unique runs were inspected and 132 are outside the returned window. Events: 431 schedule, 357 pull_request, 212 push. Outcomes: 997 success, 3 failure. Failures: Verify research safety PR #269; historical research backtest push #5 and #2. No scheduled failure appears in the inspected window.

There are 364 successful main/event=schedule capture runs in the inspected window. The first returned is run #19; the first-ever scheduled capture #44897289838 is older than the returned window. Across 363 in-window intervals: min 38.05m, median 59.91m, P90 100.32m, P95 125.72m, max 164.67m; 363/363 exceed 15m, 180 exceed 60m. The 15-minute objective remains unmet. November 21 #44898036259 is a push smoke with two observations, not scheduled evidence.

## Capture #385

[GitHub run #385](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48167602110) completed successfully on main/event=schedule, created 2026-12-09 05:39:05 Manila. All 16 job steps succeeded. #384→#385 was 54m41s. At 05:50:12 Manila, #385 was 11m07s old; #386 was not yet present.

All four actual archives passed ZIP CRC, JSON parsing and SHA-256 metadata verification:

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 16219463732 | 154,311 | 8221c2a1599c2fd327da03e8e2cb0775bd30953d46791f8246ca7d5e7e9402a3 |
| Historical-only | 16219523779 | 4,761 | 05be11375c56d7797e637f4c6c0df92149e344f821eb54cc6dc070fe0b70d2f4 |
| Liquidity Lab | 16221685606 | 718 | 476acf1f255adcda2212732eb7c5d035dc2f16cf0fb386fac23361e998a9be8d |
| Classic evidence | 16219818784 | 937 | fea6e0f550e3f48efe0442a70da284f2dddebfed087ac1fbcdf4df1dce05d4d2 |

Raw candle counts 15m/30m/1h: 2,600/1,300/650. All timestamps ordered with zero duplicates and interval gaps. Cross-timeframe reconstruction: 1,300 complete 30m groups, 649 complete 1h groups plus one partial boundary, zero mismatches. Historical-only recovery is explicitly excluded from prospective evidence.

Classic Macro-Off: 15m bull/bear 5/1, 30m 5/0, no new EMA9/21 cross on either; 1h 4/1 with a raw LONG cross but insufficient 5/7 confluence. ADR14 3,948.2857 USDC, utilization 49.8951%. No hypothetical Classic entry. Macro-On eight-factor remains separately blocked by NQ1! provenance; BTC-only Lab remains experimental.

## Daily audit #27

[GitHub run #27](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47951893541) is genuine main/event=schedule success. Actual JSON ZIP artifact 16119761513 (3,237 bytes) passed CRC, parse and SHA-256 metadata check: 3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0.

- 20 read records; 1 duplicate.
- Unique bars 15m/30m/1h: 20/20/19.
- 24h expected 96/48/24; missing 76/28/5; coverage 20.83% / 41.67% / 79.17%.
- Ledger-specific missing 71/26/5 (different window).
- Two hypothetical LONG candidates; both DATA_GAP and unresolved: 15m one forward bar, 30m two; zero closed/resolved.
- Illustrative fee 7 bps one-way per side; not measured execution.
- Schedule diagnostic: 192 configured opportunities, 20 observed successful scheduled captures, zero observed scheduled failures, largest run-creation gap 105.63m; exact missed cron slots not verified.
- All sufficiency, profitability, source-verification, Discord and automatic-trading flags false.

There are 17 successful main/event=schedule daily audits (#7–#27); push/manual events are excluded. Daily #28 is not yet due at this cutoff.

## Preservation

Classic Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Pine parity is unverified. Macro-On eight-factor and experimental Lab remain separate. No production code, schedules, Pages, source settings, secrets, paid feeds, Discord alerts, wallet orders or automatic trading were changed.
