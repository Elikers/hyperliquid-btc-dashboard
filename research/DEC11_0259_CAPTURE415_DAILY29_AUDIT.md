# December 11, 2026 — 02:59 Manila audit refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Audit read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md`, and `research/VERIFICATION_STATUS.md` on main before inspecting workflows, Classic Macro-Off source and Actions. This report is committed to the existing documentation PR branch only; production main and Pages are unchanged.

## Complete Actions inventory

Fetched all 13 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub total_count and deduplicated returned runs both equal **1,251**. Events: **484 schedule, 458 pull_request, 307 push, 2 workflow_dispatch**. Conclusions: **1,236 success, 15 failure**. Failures: **7 pull_request and 8 push; zero schedule failures** in this complete returned inventory.

Historical provenance remains explicit: [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first actual scheduled capture. [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a November 21 **push** daily-audit smoke, not a scheduled execution. Push and pull_request successes are excluded from scheduled evidence.

## Capture #415 and actual artifacts

[Capture #415 / run 48620045452](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48620045452) is a successful **main/event=schedule** run on production SHA `759bf4d563b9e8b079cff65b416ad4d3a75213e1`, created 2026-12-10 18:45:50 UTC / **2026-12-11 02:45:50 Manila**. All 16 job steps passed, including compilation, unit tests, collection, evaluation and uploads.

Downloaded all four actual ZIPs. Each passed ZIP CRC and JSON parsing; byte size and calculated SHA-256 match GitHub artifact metadata:

- Raw candles `btc-research-candles-48620045452`, artifact **16439538825**, **154,211 B**, SHA-256 `a09c3ef6317566ea03d0e453bc26b19ba3b9aceab30ab67b64e9b6361938fbd3`.
- Historical-only `btc-historical-candles-48620045452`, artifact **16439458952**, **4,847 B**, SHA-256 `0f2632233d79462944a136995a785f0fd453682afbea11f87cc5689e4137a0ec`.
- Liquidity Lab `btc-liquidity-forward-48620045452`, artifact **16441150944**, **726 B**, SHA-256 `827c1303540eb2a05483748a837fd4f1eb1f9e7a552f4060a637f97fd48ac623`.
- Compact Classic evidence `btc-paper-evidence-48620045452`, artifact **16441101079**, **904 B**, SHA-256 `e34d6d8e9c1057c89b9363dbd63a94c05fae5c67d6e36c9ad0fc67e342c5c9af`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**. Each timeframe has unique strictly ordered timestamps, zero interval gaps between observed bars and zero invalid OHLCV/negative volume. Historical-only recovery remains explicitly excluded from prospective observations.

Classic Macro-Off #415 evidence: 15m bull/bear **1/4**, 30m **0/6**, 1h **0/6**; no new EMA9/21 crossover and no hypothetical direction/risk ladder. ADR14 **3,982.50 USDC**, utilization **81.7326%**. The UTC Hyperliquid day/session is not certified as Pine session parity.

## Scheduled capture cadence

There are **409 successful main/event=schedule** capture runs, #2–#415. Across **408** consecutive intervals: minimum **38.05m**, median **60.25m**, P90 **104.30m**, P95 **125.72m**, maximum **164.67m**; **408/408** exceed 15 minutes and **208** exceed 60 minutes. Latest #414→#415 interval is **90m55s**. At the 02:59 Manila cutoff #415 was about 14 minutes old; #416 was not yet present. No scheduled capture failures appear in the full Actions inventory, but the 15-minute collection objective remains unmet. GitHub cron is best-effort and is not a dependable 15-minute service.

## Actual scheduled daily audit artifacts

There are **19 successful main/event=schedule** daily audits, #7–#29. Four run numbers in the sequence (#14, #16, #18, #19) are push-triggered and are excluded. The November 21 push smoke #44898036259 is also excluded.

Latest daily audit remains [#29 / 48440157938](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48440157938). Downloaded actual artifact `btc-paper-audit-48440157938`, ID **16351732326**, **2,801 B**; ZIP CRC and JSON parsing passed, SHA-256 **29f860b73dc98a538117e16b64ed441d647f9727ceb2ab1d4925df4a581b0924** matches GitHub metadata. JSON: **17 read records**, **0 duplicate observations**; 15m/30m/1h unique coverage **17/96, 17/48, 16/24** (17.71%, 35.42%, 66.67%); missing closed bars **77/30/7**. Hypothetical candidates/open/closed/resolved **0/0/0/0**; trades array empty. Fee assumption **7 bps one-way per side**, illustrative only. All performance-sufficiency/profitability flags false.

Also re-downloaded prior actual scheduled [daily #28 / 48195253198](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48195253198), artifact `btc-paper-audit-48195253198`, ID **16232692305**, **3,350 B**; ZIP CRC/JSON passed and SHA-256 **c1480afa51f6f5b5c7180dce6a3f96ba6c8f0b2895ae644290cb0789236cc59f** matches metadata. It reports **22 read records**, **0 duplicates**; missing bars 15m/30m/1h **69/24/1**. Hypothetical outcomes: 15m one LONG quarantined as **DATA_GAP** (unresolved, no R result); 1h one causally entered SHORT closed at **SL**, gross **-1.00R**, illustrative net **-1.0732236R**; 30m none. Fee assumption 7 bps per side. All `performanceSufficient=false`. This is a hypothetical replay outcome, not a live trade.

Daily #30 has not run at this cutoff; configured schedule is 23:28 UTC / **07:28 Manila**. Do not count it until a genuine event=schedule run and actual JSON artifact exist.

## Source, parity and safeguards

Re-read current main `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, `research/classic_macro_off.py` and `research/classic_decision.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit remains `28 23 * * *` UTC. Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor/NQ1! provenance gate and experimental BTC-only Lab remain separate.

Independent original Pine parity remains unverified: VWAP/session anchoring, lower-timeframe `request.security` merge, DMI/ADX initialization, ATR warmup and signal-by-signal comparison need original reference exports. No deterministic production source/test failure was established; no production code, workflows, scheduler, Pages, source settings, paid feed, secret, Discord alert, wallet order or trading permission changed. Sparse coverage, zero trades and one hypothetical stop do not establish profitability.
