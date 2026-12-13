# December 11, 2026 — 09:59 Manila audit: capture #420 and daily #30

## December 11, 2026 — 09:59 Manila follow-up: capture #420 and daily #30

Fresh complete Actions inventory: all **1,276/1,276** runs returned across 13 API pages were inspected (no pagination remainder). Events: **492 schedule, 475 pull_request, 307 push, 2 workflow_dispatch**. Conclusions: **1,261 success, 15 failure**. All 15 failures remain non-scheduled (7 pull_request, 8 push); no scheduled failure appears in this inventory.

There are now **414 successful main/event=schedule** capture runs, #2–#420. Latest [capture #420](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48691447630) completed on main at SHA `759bf4d563b9e8b079cff65b416ad4d3a75213e1`, created 2026-12-11 01:35:56 UTC (09:35:56 Manila). #419→#420 was **95m58s**, further confirming the 15-minute objective is unmet. Push/pull_request/manual runs remain excluded. The first genuine schedule is [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838); [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a November 21 push smoke, not schedule evidence.

### Capture #420 actual archives

Downloaded all four actual artifact ZIPs; each passed ZIP CRC and JSON parsing, and local SHA-256 matched GitHub artifact metadata:

- Raw candles, artifact **16476118224**, **154,197 B**, SHA-256 `754042bb864616bd803e56bc31db241d6d4424d6c40e0a4c1d6df21819e57853`.
- Historical-only, artifact **16476399842**, **4,795 B**, SHA-256 `ead0244af70fc423fb28e09d0524911b788674139f046bd65c81e9f9521b629f`.
- Liquidity Lab, artifact **16475893570**, **719 B**, SHA-256 `144fba4537a41ce1dd8c19b9df6e1e3adc20350852cd81ebcfe5dc12debc3c17`.
- Compact Classic evidence, artifact **16476158021**, **935 B**, SHA-256 `ba99d7728b46cefc6b41dbea164c0a7f2bd3ff409e6be111b5ddd5eb2888f3a6`.

Raw closed bars: 15m/30m/1h **2,600/1,300/650**. After parsing source numeric strings, all timestamps are unique and ordered, with zero interval gaps and zero invalid OHLCV/negative-volume records. Historical archive contains 96/48/24 bars and marks `historicalOnly=true`, `recoveredCandlesAreForwardObservations=false`.

Classic Macro-Off #420 evidence: 15m bull/bear **2/4**, 30m **2/4**, 1h **3/3**; threshold **5/7**. No new EMA9/21 crossover; all timeframes block on `NO_NEW_EMA_CROSS` and `OUTSIDE_EU_US_SESSION`. ADR14 **4,124.36 USDC**; utilization 15m/30m **17.31%**, 1h **16.20%**. No hypothetical direction or risk ladder. This is not original Pine parity or profitability evidence.

### Daily paper audit #30 actual JSON

[Scheduled daily #30](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48682079731) is a successful **main/event=schedule** execution (created 2026-12-11 00:29:58 UTC / 08:29:58 Manila). Its actual `btc-paper-audit-48682079731` artifact **16473215272**, **2,717 B**, passed ZIP CRC, JSON parsing and SHA-256 verification: `6c789692491693b8e8fa502e18e7492559c23761acafe05a1fa731c0d269fac1`.

The JSON records **15 read records**, **0 duplicate observations**. 24h coverage: 15m **15/96 (15.625%; 81 unobserved)**, 30m **15/48 (31.25%; 33 unobserved)**, 1h **15/24 (62.5%; 9 unobserved)**. Ledger-specific missing counters are 78/32/9; they differ from coverage counters due to distinct inclusion boundaries. Hypothetical candidates/open/closed/resolved: **0/0/0/0**. Illustrative fee hypothesis: **7 bps one-way per side**, not measured execution. All `performanceSufficient`, original parity, profitability, Discord and automatic-trading flags remain false. Its schedule window records 15 successful runs, zero observed failures/incomplete runs, largest run-creation gap **140.98 minutes**; it explicitly warns the current cron is projected across a period containing cron changes, and exact missed slots are unverified.

### Source and safeguards

Main workflow remains best-effort cron `7,12,22,27,37,42,52,57 * * * *`; daily audit cron is `28 23 * * *` UTC. Main SHA and production Pages remain unchanged. Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor/NQ1! provenance gating and experimental BTC Lab remain separate. Pine session/VWAP, HTF RSI merging, DMI/ADX initialization and ATR warmup parity remain unverified. No production source, settings, scheduler, secrets, paid feeds, live Discord alerts, wallet orders or automatic trading changed.
