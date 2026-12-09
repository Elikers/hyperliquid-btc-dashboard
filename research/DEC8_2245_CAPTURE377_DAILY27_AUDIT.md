
# December 8, 2026 — 22:45 Manila audit

Repository: https://github.com/Elikers/hyperliquid-btc-dashboard

## Verdict

Capture #377 and scheduled daily audit #27 are verified successful main-branch schedule executions. Five actual ZIP archives were downloaded; all ZIP CRC checks passed, JSON parsed, and ZIP SHA-256 values matched GitHub artifact metadata. No current scheduled failure was found. The 15-minute objective remains unmet, and paper evidence is insufficient for profitability claims.

## Main and PR

- Main: 759bf4d563b9e8b079cff65b416ad4d3a75213e1.
- PR #203: open, unmerged; docs branch docs/dec8-0331-postmerge-audit.
- Previous PR head: 31af8233a6898af529956614bff23d40c51a4974; exact-head CI #48080909709 passed.
- This audit is documentation-only; no main/source/workflow/Pages/settings change.

## Actions API

Ten pages returned 1,115 total; newest 1,000 inspected. Events: 424 schedule, 355 pull_request, 221 push. Outcomes: 995 success, 5 failures (3 PR, 2 push, 0 scheduled). Five historical failures: #46536798032 offline parity tests; #44961487475 scheduled-only coverage test assertion 0 vs 1; #44956803305 artifact pagination cap test; #46147683092 historical backtest Counter NameError; #44963599180 CLI trailing-backslash argument. Capture #377 compileall/unit-test gate passed.

## Capture cadence

357 successful main/event=schedule capture runs in the inspected window; 356 consecutive intervals: min 38.05m, median 60.10m, P90 101.58m, P95 128.32m, max 164.67m. All 356 exceeded 15m; 178 exceeded 60m. Latest #376→#377 interval 76m45s. Capture #377 / 48075433492 created 21:55:21 Manila. First genuine scheduled capture #44897289838 is outside newest 1,000. Daily-audit smoke #44898036259 is push, not schedule, and only two observations.

## Capture #377 artifacts

| Artifact | ID | Bytes | ZIP SHA-256 |
|---|---:|---:|---|
| Raw candles | 16174306213 | 154,280 | b6a9ce393c4beca8c570d2dbe22d8f04f2a05890909ffe0242468149cf3162e2 |
| Historical-only | 16172963583 | 4,785 | 3463d719cab061ea72934a92ee3f0c3ee05d97a01133ad56a7123884b5454e70 |
| Liquidity Lab | 16173188440 | 733 | 0b5da1e3edba579abb79be61562504947f31f350d4af2d01346ca0bc5c9ebe62 |
| Compact forward evidence | 16172539154 | 920 | b7a311a8fe4d8c827f0cae4764d13dabd4cd32c6a05bbef2c9800f15ad16394b |

Raw closed bars 15m/30m/1h = 2,600/1,300/650; zero duplicate timestamps, interval gaps or invalid OHLCV. Cross-timeframe reconstruction: 1,299 complete 30m groups and 649 complete 1h groups, one partial boundary each, zero mismatches.

Classic Macro-Off: 15m 5/1, 30m 2/3, 1h 4/1 bull/bear factors; no new EMA9/21 crossover. ADR14 3,948.2857 USDC; utilization 41.0051%. No new hypothetical trade. Preserve EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R; Macro-On eight-factor and experimental Lab remain separate.

## Daily audit #27

Run #47951893541, actual scheduled success. Artifact 16119761513, 3,237 B; ZIP SHA-256 3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0; CRC and JSON passed.

20 read records, 1 duplicate. 24h observed/missing: 15m 20/96 (76 missing), 30m 20/48 (28 missing), 1h 19/24 (5 missing); coverage 20.83%, 41.67%, 79.17%. Ledger missing 71/26/5. Two hypothetical LONGs open/unresolved DATA_GAP (15m one forward bar; 30m two); zero closed, zero realized R. Illustrative fees 7 bps one-way per side. All performance-sufficiency/profitability flags false. Embedded schedule comparison 20/192 (10.42%), largest run-creation gap 105.63m; not an exact missed-slot count. 17 successful scheduled daily audits #7–#27; six push-triggered daily workflow successes excluded. Daily #28 not yet due (23:28 UTC / 07:28 Manila).

## Safety and next work

No paid feeds, secrets, Discord alerts, wallet orders, automatic trading, or source/settings changes. Pine parity unverified: VWAP/session, HTF RSI merge, DMI/ADX, ATR warmup, risk-ladder parity. Next: verify next scheduled capture and daily #28 when due; continue research-only independent parity. No profitability claim.
