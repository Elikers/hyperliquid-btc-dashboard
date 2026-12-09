# December 9, 2026 — 02:36 Manila autonomous audit

Main SHA: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Documentation-only update proposed on PR #203; production source, scheduler, Pages and settings remain unchanged.

## Required project documents and source

Read current-main `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md`, and `research/VERIFICATION_STATUS.md` before inspecting source. Stable constraints in DECISIONS remain intact. Main workflow source: `.github/workflows/btc-forward-capture.yml` uses UTC cron `7,12,22,27,37,42,52,57 * * * *`; `.github/workflows/btc-paper-audit.yml` uses `28 23 * * *`. Both are best-effort GitHub schedules, not a 15-minute service. Capture compiles and runs all research unit tests before sampling. Daily audit reads GitHub artifacts and uploads a read-only JSON. Classic Macro-Off retains 7-factor scoring and a 5/7 threshold; Macro-On's 8th NQ1! factor remains provenance-gated in a separate decision path. BTC-only Lab remains experimental.

## Actions API inventory

Fetched all ten pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reported **1123** runs; **1000 unique** newest runs were inspected, leaving **123** outside the returned window. Event counts: **427 schedule**, **356 pull_request**, **217 push**. Outcomes: **996 success**, **4 failure**. Failures are non-scheduled: Verify research safety #269 (pull_request, 46536798032); BTC historical research backtest and forward audit #5 (push, 46147683092); BTC historical research backtest and forward audit #2 (push, 44963599180); Verify research safety #97 (pull_request, 44961487475). No scheduled failure appears in this inventory.

There are **360** successful main/event=schedule captures in the inspected window. Across **359** consecutive intervals: minimum **38.05m**, median **59.92m**, P90 **101.58m**, P95 **128.32m**, maximum **164.67m**; **359/359** exceed 15 minutes and **179** exceed 60 minutes. Latest #380→#381 gap **59.25m**.

Latest scheduled capture [#381](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48124231960) (run ID 48124231960) is a completed main/event=schedule success at 2026-12-08T17:56:23Z UTC (Dec 9, 01:56:23 Manila). At the 2026-12-09 02:36 Manila cutoff, no later capture was present in the inspected inventory. The first genuine scheduled capture remains [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke with only two observations, not schedule evidence. Push/pull_request are excluded from prospective evidence.

## Capture #381 artifact verification

Downloaded all four actual ZIP archives from GitHub. ZIP CRC tests passed and computed SHA-256 matched artifact metadata:

- Raw candles: **154,291 B**, SHA-256 `1e64269559fddf77e822296733bcb9115cf7d804288a1fdd5d55f1423b13040d`.
- Historical-only: **4,775 B**, SHA-256 `1b72f72088ab8deac8cd81e7ed52a781235d47cb639599936eb8642dbc0251df`.
- Compact paper evidence: **918 B**, SHA-256 `d889e65a086aec187923e1ee760a277c98bbf4f10d63b29292ebed928451ba22`.
- Liquidity Lab: **733 B**, SHA-256 `b9c99f7c0acac2cffa0054fc72c2fa83d9147ad2cce51ffe4dd99c814d9bb6e4`.

Raw candle JSON parsed. 15m/30m/1h counts **2,600/1,300/650**; timestamps unique and exactly spaced at 15/30/60 minutes; OHLCV valid with no negative volume. Historical recovery remains explicitly historical-only. Capture job's 16 steps, including compile/unit tests, collection, evaluation and all artifact uploads, succeeded.

Classic Macro-Off #381: 15m bull/bear 2/5, 30m 1/5, 1h 0/6; threshold 5/7; no new EMA9/21 crossover on any timeframe. ADR14 **3,948.2857 USDC**, utilization **49.8951%**. No new candidate or risk ladder. This is not Pine parity certification.

## Daily paper audit #27 — actual artifact

Latest successful main/event=schedule daily run remains [#27 / 47951893541](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47951893541); #28 is not yet due at cutoff (configured 23:28 UTC / Dec 10 07:28 Manila). Downloaded actual `btc-paper-audit-47951893541` ZIP: **3,237 B**, CRC passed, JSON parsed, SHA-256 matched GitHub metadata: `3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0`.

The JSON contains **20 read records**, **1 duplicate observation**. 24h coverage: 15m **20/96** (76 missing; 20.83%), 30m **20/48** (28 missing; 41.67%), 1h **19/24** (5 missing; 79.17%). Ledger-specific missing bars **71/26/5**. Hypothetical candidates **2**, open/unresolved **2**, closed/resolved **0**; both LONG candidates remain `DATA_GAP` (15m one forward bar; 30m two forward bars), with no verified exit or realized R. One-way fee assumption **7 bps per side**, illustrative and not measured. Stop-first same-bar, adverse stop-gap, causal next-observed-open entry and TP1 breakeven assumptions remain documented. All `performanceSufficient`, `profitableStrategyVerified`, `profitabilityClaimAllowed` flags false.

There are **17** successful main/event=schedule daily audits (#7–#27) in the returned inventory; push/manual runs excluded. The current 24h collector reports 20 sampled scheduled captures against 192 configured cron opportunities (10.42% ratio), but explicitly does not prove exact missed slots or continuous coverage.

## Verification and boundaries

PR #203 exact-head check for `08d3f401c4f7447edf2fdd2276159b61aaecfaf6`: [offline-tests passed](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48117874921), event=pull_request. This is documentation PR CI, not production scheduled evidence. Main capture #381 job passed.

No deterministic production code/test defect was established, so no production repair was justified. No production source, schedule, Pages chart, strategy settings, secrets, paid feeds, live Discord alerts, wallet orders or automatic trading changed. Classic Macro-Off parity still requires independent VWAP/session, HTF RSI merge, DMI/ADX, ATR14 warmup and 1R/2R/3R validation. Macro-On and Lab remain separate. Original Viprasol verification and profitability remain false.
