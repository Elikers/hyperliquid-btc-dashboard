# December 11, 2026 — 12:59 Manila capture and daily audit

## Scope and provenance
Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. All four durable docs were read before source and Actions inspection. Full Actions API snapshot: 1,284 runs, 494 schedule / 481 pull_request / 307 push / 2 dispatch; 1,269 successes / 15 failures. Failures are 7 pull_request and 8 push; none scheduled. #44898036259 is a November 21 push smoke, not schedule evidence. #44897289838 is first genuine scheduled capture.

## 15-minute capture audit
At 12:59 Manila cutoff, successful main/event=schedule captures #2–#421 = 415 runs and 414 intervals. Min 38.05m, median 60.43m, P90 103.83m, P95 125.15m, max 164.67m. 414/414 intervals exceed 15m; 214 exceed 60m. Latest #420→#421 = 102.35m. A #422 schedule run is also present in the API snapshot, but its created_at is 13:00:23 Manila, 32 seconds after the declared 12:59:51 cutoff; it is treated as post-cutoff and not included in the as-of-cutoff count.

## Capture #421 artifacts
[Run #421](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48704766710) completed successfully on main/event=schedule. 16/16 job steps passed. Four actual ZIPs downloaded, CRC passed, JSON parsed, SHA-256 matched GitHub:
- Raw 154,249 B: `190fcf4415d5ab5fc2ce1d74cd9dbdb4917fa83608a13c7df69bb103a1bf0b8f`.
- Historical 4,811 B: `95c173b28335a1f7023265103e3d7d07c65715c58d76117c8c1f2916c87f3628`.
- Lab 723 B: `247b47d90234b1e345c25a2d33a84268cc08bd9a2d4c9602d45211086dcc1613`.
- Compact evidence 943 B: `876c6fe4f1a19a6ffbe79d4afecb1ed96f78338776149d70ce162abee1bf6346`.
Raw bars 15m/30m/1h = 2,600/1,300/650; all unique, ordered and continuous, zero invalid OHLCV. Macro-Off 15m 0/7, 30m 1/5, 1h 0/6; no EMA crossover, candidate or ladder. ADR14 4,124.3571 USDC.

## Daily #30
[Run #30](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48682079731) is genuine schedule/main/success. Actual 2,717 B archive passed CRC/JSON/SHA-256; digest `6c789692491693b8e8fa502e18e7492559c23761acafe05a1fa731c0d269fac1`. 15 read records, 0 duplicates, unique bars 15/15/15. Coverage: 15m 15/96 (81 missing), 30m 15/48 (33 missing), 1h 15/24 (9 missing). Ledger missing counters 78/32/9 due to different boundaries. Candidates/open/closed/resolved 0/0/0/0. Illustrative fee 7 bps one-way per side. All performance/profitability flags false. Twenty genuine scheduled daily audits #7–#30; push runs #14/#16/#18/#19 excluded.

## Post-cutoff #422 artifact check
[Run #422](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48717416050) is completed schedule/main/success but created 13:00:23 Manila, after stated cutoff. Four actual ZIPs all passed CRC and SHA-256 comparison:
- Raw 154,108 B: `185c067bb75f34da6b65c0b480585511c77cfb42592d342f964df3af9b736297`.
- Historical 4,790 B: `22a6d276620cdf286611e1b9c809d1678891d21534e18dcfdca6ad91bea432e1`.
- Lab 713 B: `ad797664f1273bf7864b78f272e1b45de857601059bcf471e5704e3b6da65c04`.
- Compact evidence 903 B: `89fa0ea4ace1c5dc831f6040079a047ebafb28485a9b2281857ec903262e86dc`.
Raw arrays again 2,600/1,300/650 unique continuous bars, zero invalid OHLCV. Macro-Off 15m/30m/1h scores 0/6, 0/6, 0/6; no crossover/trade; ADR14 4,124.3571 USDC.

## Source and safety
Capture workflow remains best-effort cron `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit `28 23 * * *` UTC. Source inspected: `classic_macro_off.py`, `classic_decision.py`, `factors.py`, `adr_gate.py`, `risk_ladder.py`, `pine_parity_gate.py`. Classic Macro-Off is EMA9/21, 7 factors, minimum 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental BTC Lab remain separate. Pine parity is not certified; outstanding checks include VWAP/session anchoring, HTF RSI merge, DMI/ADX initialization and ATR warmup. No deterministic production test defect was found. No production code, cron, Pages, strategy settings or permissions changed. Research-only: no paid feeds, secrets, live Discord alerts, wallet orders or auto-trading. Zero trades/sparse bars do not establish profitability.
