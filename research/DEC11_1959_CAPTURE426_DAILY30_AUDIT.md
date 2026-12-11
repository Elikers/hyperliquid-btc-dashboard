# December 11, 2026 — 19:59 Manila: capture #426 and daily audit #30

This is a documentation-only verification record for PR #205. Production main SHA: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`.

## Actions inventory

All 13 pages of the repository Actions API returned 1,297 unique runs: 499 schedule, 489 pull_request, 307 push, 2 workflow_dispatch; 1,282 success and 15 failures. All failures were non-scheduled (7 PR, 8 push). First genuine scheduled capture #44897289838; November 21 push smoke #44898036259 excluded.

420 successful main/schedule capture runs through #426. Missing successful run numbers #16, #18, #21, #196, #280. All 419 consecutive intervals exceeded 15 minutes: min 38.05m, median 60.75m, P90 104.02m, P95 125.15m, max 164.67m; 219 exceeded 60m. Latest gap #425→#426 91.92m.

## Capture #426

[GitHub run #48777119997](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48777119997), main/event=schedule/success, created 2026-12-11 11:52:35 UTC. All substantive job steps passed.

| Archive | Artifact ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 16518437695 | 154,172 | `8b7954bc445f9f2aa1226c8b386cd47cb9e9bcd94da7eaf6f0526b04a78722ad` |
| Historical-only | 16518497460 | 4,724 | `21d59adb0e80034c86c0304d03030963df55b3720dd28fc2f027a08c19c0a28b` |
| Liquidity Lab | 16518342860 | 732 | `c46b22bd5531b10351e0147300acca1ebcf3a8560329bf1928fde25bf575a9ec` |
| Classic evidence | 16518217846 | 923 | `5dd0b80aec9e28a519fb1179b56e4ed2b98a4c169f64acd65b1d641225118d16` |

All four ZIP CRCs passed, JSON parsed, and local archive digests matched GitHub metadata. Raw bars 15m/30m/1h = 2,600/1,300/650; zero duplicates, interval gaps or invalid OHLCV. Cross-timeframe reconstruction: 1,299 complete 30m groups and 649 complete 1h groups, one partial boundary each, zero mismatches. Historical recovery remains explicitly non-prospective.

Classic Macro-Off bull/bear: 15m 5/0, 30m 6/1, 1h 4/2; 7-factor denominator, 5/7 threshold; no new EMA9/21 crossover or hypothetical risk ladder. ADR14 4,124.3571 USDC, utilization 31.1564%. Macro-On and BTC-only Lab remain separate; original Pine parity false.

## Daily audit #30

[Scheduled run #48682079731](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48682079731), artifact 16473215272, 2,717 bytes. ZIP CRC/JSON passed; SHA-256 matched GitHub: `6c789692491693b8e8fa502e18e7492559c23761acafe05a1fa731c0d269fac1`.

15 read records, 0 duplicate observations. Coverage 15m 15/96 (81 missing), 30m 15/48 (33 missing), 1h 15/24 (9 missing); ledger missing counters 78/32/9. Candidates/open/closed/resolved 0/0/0/0. Illustrative 7 bps per side. All performance/profitability/original-parity/Discord/automatic-trading flags false. Schedule health: 15/192 configured opportunities (7.8125%), largest run-creation gap 140.98m; exact missed slots not verified. Daily #31 not yet due.

## Boundaries

Capture cron remains best-effort; 15-minute objective unmet. No production source, Pages, schedule, strategy settings, secrets, alerts, wallet or automatic trading changes. Profitability and original Viprasol parity remain unverified.
