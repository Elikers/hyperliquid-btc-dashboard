# December 9, 2026 — 20:59 Manila autonomous QA

## Production and inventory
Production main is `759bf4d563b9e8b079cff65b416ad4d3a75213e1`, unchanged. Read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md`, and `research/VERIFICATION_STATUS.md` from main before inspecting current workflows and source.

Fetched all 12 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: **1,182/1,182 unique runs**. Events: **460 schedule, 413 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,167 success, 15 failure**. All 15 failures are non-scheduled: 7 pull_request and 8 push; no scheduled failures in the complete returned inventory. Push/pull_request/workflow_dispatch executions are excluded from scheduled evidence.

Historical references: [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture. [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a November 21 **push** daily-audit smoke with only two observations, not scheduled evidence.

## Capture cadence
There are **389 successful main/event=schedule** `Capture BTC research candles` executions, #2–#395. Across 388 adjacent intervals: minimum **38.05m**, median **59.78m**, P90 **101.58m**, P95 **125.72m**, maximum **164.67m**; **388/388** exceed 15 minutes and **189** exceed 60 minutes. Latest #394→#395 interval is **96.57m**. Capture #395 [run 48297426402](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48297426402) was created 2026-12-09 12:02:07 UTC / 20:02:07 Manila; at the 20:59:51 Manila cutoff it was about 57m44s old and no #396 was in the complete inventory. The configured cron `7,12,22,27,37,42,52,57 * * * *` UTC is best-effort and does not provide a 15-minute collection service.

## Capture #395 actual artifacts
Run #395 is main/event=schedule, completed success; all 16 capture job steps succeeded, including compile/unit verification, candle collection, evaluation and uploads. Downloaded all four actual ZIPs. ZIP CRC passed, JSON parsed, and locally computed SHA-256 matched GitHub artifact metadata:

| Artifact | ID | Size | SHA-256 |
|---|---:|---:|---|
| Raw candles | 16280816495 | 154,100 B | `f515cf14cb540675468710549bf10cbce23e3ae215543861bdd6ec124698c4fb` |
| Historical-only | 16281031397 | 4,684 B | `4d90e8394debbec757ee77645c6419a7cb736d8ee5bc8d299b7cb6453ed025ab` |
| Liquidity Lab | 16280856546 | 712 B | `f37cba354252eba14e0c073215bc6ce1e42b044869ac5ae72f3d6e3db83fba18` |
| Compact Classic evidence | 16281061323 | 889 B | `b553d37c56e90e96b67729ed646d2e8fc37825efa561f4097ed93291295be76b` |

Raw closed candles: 15m/30m/1h **2,600/1,300/650**, each ordered with unique timestamps, zero interval gaps and zero invalid OHLCV/negative volume (numeric-string values parsed before validation). Historical-only recovery is separately marked and excluded from prospective observations.

Classic Macro-Off #395 evidence: bull/bear scores 15m **5/1**, 30m **6/0**, 1h **5/0**, threshold **5/7**. All have `rawCrossover=null`, `hypotheticalDirection=null`, reason `NO_NEW_EMA_CROSS`; no candidate or risk ladder. ADR14 **3,916.142857 USDC**, utilization **61.7189%** (UTC Hyperliquid day scope; Pine daily-session parity not certified). Original Viprasol verification, Discord eligibility and automatic trading remain false.

## Scheduled daily paper audits and artifacts
The full Actions inventory contains **18 successful main/event=schedule** `BTC paper research daily audit` runs: #7–#13, #15, #17, #20–#28. Run-number gaps #14, #16, #18 and #19 were push-triggered and are excluded. No scheduled daily-audit failure appears in the inventory. Latest is [#28 / 48195253198](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48195253198); #29 is not present at cutoff (daily cron `28 23 * * *` UTC).

Downloaded all **18 actual** `btc-paper-audit-*` ZIPs for those scheduled runs. Every archive passed ZIP CRC, JSON parsing and locally computed SHA-256 comparison with its GitHub artifact digest (18/18). Across overlapping rolling 24-hour snapshots (appearances, not unique samples): **385 read-record appearances**, **25 duplicate-observation appearances**, **12 trade-record appearances**: 9 DATA_GAP, 2 SL and 1 OPEN. Missing-bar appearances sum to **1,234 (15m), 435 (30m), 54 (1h)**. These overlapping-window totals are not unique missing bars or independent trades.

Daily #28 actual archive (artifact **16232692305**, 3,350 B) SHA-256 `c1480afa51f6f5b5c7180dce6a3f96ba6c8f0b2895ae644290cb0789236cc59f` passed CRC and digest checks. JSON reports **22 read records**, **0 duplicate observations**; 24h coverage 15m **22/96** (74 missing; 22.92%), 30m **22/48** (26 missing; 45.83%), 1h **22/24** (2 missing; 91.67%). One 15m LONG remains unresolved `DATA_GAP` after one forward bar; one 1h SHORT resolved `SL` after two forward bars (-1R gross, illustrative -1.0732236R net); no 30m candidate. Fee hypothesis is **7 bps one-way per side**, not measured execution. All performance-sufficiency, profitability, original-source verification, Discord and automatic-trading flags remain false. Two-bar outcomes, zero trades, or rolling snapshots do not establish profitability.

## Source, safeguards and next work
Inspected main `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, `research/classic_macro_off.py` and `research/classic_decision.py`. Preserve Classic Macro-Off EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor with NQ1! provenance gate remains separate; BTC-only Lab remains experimental. Independent original Pine parity remains unverified: VWAP/session anchoring, HTF RSI/security merge, DMI/ADX initialization, ATR warmup and exact risk-ladder equivalence remain open.

No deterministic current-main source/test failure was found; capture #395's pre-sampling compile/unit tests passed. No production code, cron, Pages, source settings, secrets, Discord alerts, wallet orders or trading permissions changed. No paid feeds or live trading were introduced.

Next: inspect #396 and its actual archives; inspect daily #29 after its genuine schedule; continue investigating reliable 15-minute collection and independent Viprasol Classic Macro-Off parity. Research-only remains mandatory; do not claim profitability.
