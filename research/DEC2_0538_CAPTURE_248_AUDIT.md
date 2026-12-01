# Scheduled capture #248 — follow-up QA, 2026-12-02 05:38 Manila

**Cutoff:** 2026-12-01 21:38:01 UTC / 2026-12-02 05:38:01 Asia/Manila.

## Repository and Actions

- Current main after PR #116: `38f3fa0fd33c855206c2b5847c94864aa0a2252c`, signature verified.
- [PR #116](https://github.com/Elikers/hyperliquid-btc-dashboard/pull/116) merged at 21:36:58 UTC. PR CI [#46750738155](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46750738155) and post-merge main CI [#46750822336](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46750822336) succeeded; post-merge log confirms **319 tests**, syntax and no-live-alert checks.
- Refreshed seven-page Actions inventory: **644 total runs**; genuine main scheduled captures **243 success / 0 failed / 0 incomplete**; genuine scheduled daily audits **10 success / 0 failed / 0 incomplete**. Historical failures remain 8 push + 7 pull_request, none scheduled.
- #44898036259 is still a push smoke; #44897289838 is still the first real scheduled capture.

## Capture #248

[Run #248 / #46750300093](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46750300093) is a genuine `event=schedule`, `main` run on `cfe0badcc47394dc8ef8899b815c5560d9e2dc34`. It started 21:34:10 UTC, completed 21:34:31 UTC, and captured at **21:34:16.131 UTC**. All 16 steps passed; pre-sampling CI log confirms **319 tests passed**.

At cutoff, the #248 snapshot was **3.75 minutes old**. This is a fresh new observation, but the #247→#248 run-start gap was **125.15 minutes**; it does not fix the 15-minute cadence failure. No #249 existed at cutoff.

Updated 242 adjacent scheduled-capture intervals:

| Metric | Minutes |
|---|---:|
| Minimum | 38.87 |
| Median | 57.90 |
| P90 | 84.32 |
| P95 | 93.03 |
| Maximum | 150.03 |
| Intervals over 15m | 242/242 |
| Over 60m / 90m / 120m | 98 / 16 / 6 |

## #248 archive integrity

All four artifacts were downloaded. ZIP CRC tests passed; downloaded SHA-256 matched the GitHub artifact digest:

| Artifact | ID | SHA-256 |
|---|---:|---|
| Compact Classic forward | 15542572015 | `aba3e32f7c422ca738de8b4a5456d054d9610dd251d315291c6a764b4d680a56` |
| Liquidity Lab forward | 15541908159 | `ffeaeed103639eaa3841ba165f3c2596160626f679eb94d57d211b06085f0956` |
| Raw research candles | 15541758353 | `262fb15b88b693afce3fee44f13ead7c3a9dffe163e7471d7624fcca2a945144` |
| Historical-only recovery | 15541573450 | `fcda2e249a788f391afeba9e42e4303a74521d22c0b1cf6f77e9c8dc2aad35db` |

Candle quality:

| Timeframe | Bars | Duplicates | Internal gaps | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2,600 | 0 | 0 | 0 |
| 30m | 1,300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

Independent cross-timeframe reconstruction passed: **1,300/1,300 complete 30m groups**, **649 complete 1h groups**, zero OHLCV mismatches; one leading partial 1h group was excluded. The embedded forward and Lab record hashes independently recomputed and matched. Historical recovery is explicitly marked `historicalOnly=true`, `forward=false`, with 96/48/24 bars (15m/30m/1h).

## Classic Macro-Off calculation from #248

Source identity/settings are unchanged. The independent seven-factor results are:

| Timeframe | Bull | Bear | New EMA9/21 crossover | Candidate |
|---|---:|---:|---|---|
| 15m | 0/7 | 5/7 | None | None |
| 30m | 0/7 | 5/7 | None | None |
| 1h | 2/7 | 3/7 | None | None |

All three frames report `NO_NEW_EMA_CROSS`; no hypothetical entry or risk ladder was created.

- ADR14: **3,106.3571 USDC**; current UTC-day range use **72.3355%**.
- ATR14 15m/30m/1h: **220.549230 / 333.047068 / 514.929115**.
- ATR×1.5: **330.823845 / 499.570602 / 772.393673**.

These are independent calculations of the research implementation, not TradingView parity certification. Macro-Off seven-factor, Macro-On eight-factor and experimental Lab remain separate. Original Pine source/settings, workflow, and Pages chart were not modified.

## Daily audit and safety

No new daily-audit schedule execution existed at cutoff. Latest remains genuine scheduled report #20 [#46543203541](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46543203541); #21 is due 2026-12-02 07:28 Manila (2026-12-01 23:28 UTC). The ten prior scheduled JSON archives remain CRC/SHA verified. Latest #20 has 21 records, zero duplicate observations, 74/27/3 missing ledger bars, 20/96, 20/48, 20/24 strict 24h coverage, and one causal 1h SHORT with one forward bar and `DATA_GAP`; no resolved causal outcome. Illustrative fees remain 7 bps one-way per side. All profitability, source-verification, Discord and automatic-trading flags remain false.

Branch protection remains an admin blocker: `main.protected=false`, no rulesets, and the protection endpoint returns HTTP 403 `Resource not accessible by integration`. No production-code repair was indicated; no paid feeds, secrets, live alerts, wallet orders, automatic trading or profitability claim were introduced.
