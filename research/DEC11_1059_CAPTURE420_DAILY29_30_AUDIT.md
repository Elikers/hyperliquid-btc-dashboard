# December 11, 2026 — 10:59 Manila audit checkpoint

Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (commit dated 2026-12-07 19:32:02 UTC). All four required documents were read from main before this audit. Updates are confined to documentation PR #205; main, Pages and production source are unchanged.

## Complete Actions inventory

Fetched all 13 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reported **1,277 total**, all **1,277 unique** inspected. Events: **492 schedule, 476 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,262 success, 15 failure**. All 15 failures are non-scheduled: **7 pull_request, 8 push, 0 schedule**. The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke, not scheduled evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

There are **414 successful main/event=schedule** `Capture BTC research candles` executions, #2–#420. Across **413** consecutive intervals: minimum **38.05m**, median **60.43m**, P90 **103.83m**, maximum **164.67m**; **413/413** exceed 15 minutes and **213** exceed 60 minutes. Latest #419→#420 is **95.97m**. Capture #420 was created 2026-12-11 01:35:56 UTC / 09:35:56 Manila; no #421 was present by 10:59 Manila. The configured cron is still best-effort and does not meet the 15-minute collection objective.

## Capture #420 — actual artifact verification

[Run #420 / 48691447630](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48691447630) completed successfully on main, event=schedule, SHA above, created 2026-12-11 09:35:56 Manila. All 16 job steps passed, including compileall, unit tests, candle collection, evaluation and artifact uploads.

Downloaded all four actual ZIP archives. All ZIP CRC checks passed, JSON parsed, and computed SHA-256 matched GitHub artifact metadata:

- Raw `btc-research-candles-48691447630`, artifact **16476118224**, **154,197 B**, SHA-256 `754042bb864616bd803e56bc31db241d6d4424d6c40e0a4c1d6df21819e57853`.
- Historical-only `btc-historical-candles-48691447630`, **16476399842**, **4,795 B**, SHA-256 `ead0244af70fc423fb28e09d0524911b788674139f046bd65c81e9f9521b629f`.
- Liquidity Lab `btc-liquidity-forward-48691447630`, **16475893570**, **719 B**, SHA-256 `144fba4537a41ce1dd8c19b9df6e1e3adc20350852cd81ebcfe5dc12debc3c17`.
- Compact evidence `btc-paper-evidence-48691447630`, **16476158021**, **935 B**, SHA-256 `ba99d7728b46cefc6b41dbea164c0a7f2bd3ff409e6be111b5ddd5eb2888f3a6`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**; each has unique ordered timestamps, zero interval gaps and zero invalid OHLCV/negative volume. Cross-timeframe reconstruction: **1,300** complete 30m groups, **649** complete 1h groups plus one partial boundary, zero mismatches. Historical-only archive is explicitly excluded from prospective observations.

## Scheduled daily paper audits #29 and #30

Both are genuine successful main/event=schedule executions:
- [Daily #29 / 48440157938](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48440157938), created 2026-12-10 08:29:19 Manila. Actual `btc-paper-audit-48440157938`, artifact **16351732326**, **2,801 B**, CRC passed, JSON parsed, SHA-256 `29f860b73dc98a538117e16b64ed441d647f9727ceb2ab1d4925df4a581b0924` matched GitHub metadata.
- [Daily #30 / 48682079731](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48682079731), created 2026-12-11 08:29:58 Manila. Actual `btc-paper-audit-48682079731`, artifact **16473215272**, **2,717 B**, CRC passed, JSON parsed, SHA-256 `6c789692491693b8e8fa502e18e7492559c23761acafe05a1fa731c0d269fac1` matched GitHub metadata.

The complete Actions inventory contains **20** successful main/event=schedule daily audits (#7–#30 excluding #14, #16, #18 and #19, which are not scheduled executions). Do not infer a missing daily run from run-number gaps without checking event provenance.

Daily #29: 17 read records, 0 duplicate observations. 24h unique coverage 15m/30m/1h **17/96, 17/48, 16/24**; coverage **17.71%, 35.42%, 66.67%**; missing **79/31/8**. Ledger-specific missing counters are **77/30/7** because their inclusion boundaries differ.

Daily #30: 15 read records, 0 duplicate observations. 24h unique coverage **15/96, 15/48, 15/24**; coverage **15.63%, 31.25%, 62.50%**; missing **81/33/9**. Ledger-specific missing counters are **78/32/9**.

Both ledgers have **zero hypothetical candidates, zero open, zero closed and zero resolved trades**. Illustrative one-way fee assumption is **7 bps per side**, not measured execution. All performance-sufficiency, original-parity, Discord, automatic-trading and profitability flags are false. Daily #29 records 17 successful scheduled runs in its 24h window and max run-creation gap 127.12m; daily #30 records 15 successes and max gap 140.98m. Exact missed cron slots are not verified. Sparse observations and zero trades are not profitability evidence.

## Classic Macro-Off #420 observation and source review

The compact evidence is explicitly `VIPRASOL_CLASSIC_MACRO_OFF`, source-supported `macroFactorOnInput=false`, denominator **7**, threshold **5**:
- 15m bull/bear **2/4**; 30m **2/4**; 1h **3/3**.
- No EMA9/21 crossover on any timeframe; no hypothetical direction or risk ladder.
- ADR14 **4,124.36 USDC**; utilization 15m **17.31%**, 30m **17.31%**, 1h **16.20%**.

Source inspection confirms Macro-Off is separately computed in `research/classic_macro_off.py`; the eight-factor Macro-On decision remains separately gated on unverified NQ1! provenance. The BTC-only Lab is separately labeled experimental. No strategy source or settings changed. Remaining independent Pine parity work: VWAP/session anchoring, higher-timeframe RSI/barmerge, DMI/ADX initialization, ATR warmup and reference-output comparisons. The capture's compileall and unit-test step passed; no deterministic source/test failure was established that justified a code repair.

## Scope

No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading, production main changes or Pages changes. Classic settings remain EMA9/21, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Original Viprasol parity and profitability remain unverified.
