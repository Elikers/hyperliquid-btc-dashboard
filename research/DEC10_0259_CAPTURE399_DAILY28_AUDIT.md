## Additional verification — all 18 scheduled daily JSON archives

After the initial #28 review, all **18** genuine scheduled daily-audit artifacts were fetched from GitHub, downloaded as ZIPs and independently validated. Run set: **#7–#13, #15, #17, #20–#28**. Every archive had exactly one `daily_forward_audit.json`; all **18/18** passed ZIP CRC, JSON parsing, GitHub byte-size comparison and SHA-256 digest comparison. No scheduled audit archive was missing, expired or corrupt.

Across the 18 overlapping 24-hour reports (counts are appearances, not independent observations): **385 read records**, **25 duplicate observations**, missing-bar appearances **1,234 / 435 / 54** for 15m/30m/1h. Aggregated JSON records **12 hypothetical candidates**, **10 unresolved** (9 `DATA_GAP` and 1 `OPEN`) and **2 resolved**, both `SL`; no TP outcome. Each report uses the same illustrative **7 bps one-way per side** fee assumption. Every report keeps `profitableStrategyVerified=false` and `profitabilityClaimAllowed=false`. The aggregate must not be interpreted as 18 independent samples or as a profitability estimate.

# December 10, 2026 — 02:59 Manila autonomous audit

Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. This entry supersedes the older December 9 22:59 commit-scoped inventory note below; historical entries are retained.

## Complete Actions API inventory

Fetched all 12 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reports **1,194** runs; all **1,194 unique** run IDs were retrieved. Events: **464 schedule, 421 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,179 success, 15 failure**. The 15 failures are all non-scheduled: **7 pull_request, 8 push, 0 schedule**. No scheduled failure appears in the complete returned inventory.

There are **393 successful main/event=schedule** `Capture BTC research candles` executions, beginning with first genuine scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) and latest #399. Across **392** intervals: minimum **38.05m**, median **59.87m**, P90 **101.58m**, P95 **125.72m**, maximum **164.67m**; **392/392** exceed 15 minutes and **193** exceed 60 minutes. Latest capture #399 [48372687450](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48372687450) was created 2026-12-09 18:20:49 UTC / 2026-12-10 02:20:49 Manila. At the 02:59 Manila cutoff it was about 39 minutes old; no #400 was in the complete inventory. The 15-minute objective remains unmet; GitHub cron is best-effort.

November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a **push** smoke (two observations), not scheduled evidence. Push and pull_request runs are excluded from scheduled capture counts.

## Capture #399 actual archive verification

Run #399 is completed **success**, `event=schedule`, main branch, production SHA above. All 16 job steps succeeded, including compileall/unit tests, closed public candle collection, seven-factor evaluation and artifact uploads.

Downloaded all four actual ZIP archives. All ZIP CRC checks passed, JSON parsed, actual byte sizes matched, and computed SHA-256 matched GitHub artifact metadata:

- Raw candles `btc-research-candles-48372687450`, artifact **16316293532**, **154,175 B**, SHA-256 `1660667efd4e82ba2ccb5908f07b79ae175f4d27b739af3cbbbc4b47e7dc2657`.
- Historical-only `btc-historical-candles-48372687450`, artifact **16316153604**, **4,707 B**, SHA-256 `8af6b53c4d448764bafe461c2d4882a11643422b5f10a1c78fe531705808c6b6`.
- Liquidity Lab `btc-liquidity-forward-48372687450`, artifact **16315933712**, **724 B**, SHA-256 `6481e9d0d52b51339c66c7ba11de5db01aa3da94e49b46e9cfd0768c61bb482f`.
- Compact paper evidence `btc-paper-evidence-48372687450`, artifact **16316733054**, **925 B**, SHA-256 `45f44a02905d6e974e641e2c8fbe53506d1c90697bff214f45d3b33f9c09d606`.

Raw closed candle counts: 15m/30m/1h **2,600/1,300/650**. Each series is timestamp-ordered, unique, has zero interval gaps and zero invalid OHLCV/negative volume. The historical-only archive is separate and is not prospective forward evidence.

Classic Macro-Off #399 evidence: 15m bull/bear **5/1**, 30m **6/0**, 1h **7/0**; no new EMA9/21 crossover. ADR14 **3,916.14 USDC**, utilization **107.3761%**. ADR exhaustion and no-new-cross gates blocked all entries. No risk ladder was generated. Original Viprasol verification, Discord eligibility and automatic trading remain false.

## Scheduled daily paper audits

The complete Actions inventory contains **18 successful main/event=schedule** `BTC paper research daily audit` runs: #7–#13, #15, #17, #20–#28. Four run numbers in the apparent sequence (#14, #16, #18, #19) are not scheduled evidence; they were push-triggered. The November 21 push smoke [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is also not a scheduled daily audit. No scheduled daily-audit failure appears in the inventory.

Latest actual scheduled daily audit remains #28 [48195253198](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48195253198). Downloaded its actual `btc-paper-audit-48195253198` ZIP, artifact **16232692305**, **3,350 B**; ZIP CRC, JSON parse, byte size and SHA-256 all passed. Digest: `c1480afa51f6f5b5c7180dce6a3f96ba6c8f0b2895ae644290cb0789236cc59f`.

Daily #28 JSON: **22 read records**, **0 duplicate observations**. Ledger missing bars 15m/30m/1h **69/24/1**. Separate 24h coverage: 15m **22/96 (22.92%)**, 30m **22/48 (45.83%)**, 1h **22/24 (91.67%)**, with **74/26/2** unobserved bars. The ledger missing counts and coverage-window missing counts differ by design and must not be conflated.

Two hypothetical candidates: 15m LONG remains unresolved `DATA_GAP` after one forward bar; 1h SHORT resolved at stop loss after two forward bars (**-1R gross, -1.0732236R illustrative net**); no 30m candidate. Assumed cost is **7 bps one-way per side**, not measured execution. All `performanceSufficient`, `profitableStrategyVerified`, `originalViprasolVerified`, Discord and automatic-trading flags remain false. A two-bar resolution, zero other trades, or sparse observations are not profitability evidence.

Daily #29 is not yet due at this cutoff; workflow cron is 23:28 UTC / 07:28 Manila.

## Source, parity and safeguards

Read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md` and `research/VERIFICATION_STATUS.md` from main before this refresh. Inspected both operational workflow files and `research/classic_macro_off.py`, `classic_decision.py`, `adr_gate.py`, `risk_ladder.py` and `forward_observation.py`.

Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC and is explicitly best-effort. Daily audit cron remains `28 23 * * *` UTC. Classic Macro-Off remains separate: EMA9/21 crossover, seven factors, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On remains an independent eight-factor configuration with NQ1! provenance gate; BTC-only experimental Lab remains isolated. Original Pine parity is still unverified, including VWAP/session boundaries, HTF RSI merge, DMI/ADX initialization, ATR warmup and risk-ladder equivalence.

No deterministic production source/test defect was reproduced. No production code, cron, Pages, source settings, credentials, Discord alerts, wallet orders or trading permissions changed. Research-only safeguards remain intact; no paid feeds or secrets were introduced. Profitability is unverified.
