# December 9, 2026 — 00:14 Manila audit

## Scope
Read the four required durable documents first, then fetched the 10-page Actions API inventory, current main commit, workflow definitions, Classic Macro-Off/decision/parity source, PR #203 state, run jobs and actual artifact archives. All checks are read-only except documentation updates on the existing PR branch.



# December 9, 2026 — 00:14 Manila scheduled audit refresh

Main at audit: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Audit cutoff: 2026-12-09 00:14:16 Manila (2026-12-08 16:14:16 UTC). Re-read PROJECT_STATE.md, DECISIONS.md, HANDOFF.md and research/VERIFICATION_STATUS.md before inspecting live GitHub state. DECISIONS.md unchanged.

## Actions inventory and cadence

Fetched all 10 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reports **1,118 total runs**; newest **1,000 unique runs** inspected (older 118 outside returned window). Events in inspected window: **426 schedule, 354 pull_request, 220 push**. Outcomes: **996 success, 4 failure**; failures are non-scheduled (**2 pull_request, 2 push**), with no scheduled failures in this window.

There are **359 successful main/event=schedule** `Capture BTC research candles` runs in the inspected window, through [#379](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48099206994). Across 358 consecutive intervals: minimum **38.05m**, median **59.90m**, P90 **101.58m**, P95 **128.32m**, maximum **164.67m**; **358/358** exceed 15 minutes and **178** exceed 60 minutes. Latest #378→#379 gap **59.45m**. #379 was created 2026-12-08 15:53:58 UTC / 23:53:58 Manila; at cutoff it was **20m18s** old. The 15-minute objective remains unmet despite no scheduled failures in the inspected window.

The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push-triggered smoke with two observations, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture. Push and pull_request executions are excluded from scheduled success counts.

## Capture #379 actual artifacts

[Capture #379](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48099206994) is main/event=schedule/success on the unchanged main SHA. All 16 job steps completed successfully, including compileall/unit tests, candle collection, evaluation and artifact uploads. Downloaded all four actual ZIPs; each ZIP CRC passed, JSON parsed, and SHA-256 matched the GitHub artifact digest:

- Raw candles artifact **16184572770**, **154,303 B**, SHA-256 `9be5b3e9d4ac5bc1f842de2f85d3dff59b091e907f7567c078d2c3f75e3c6c67`.
- Historical-only artifact **16185307737**, **4,757 B**, SHA-256 `e1213158a3e1a62ca213c66a82c635e42b524f2cd351251497db530770b4f1b8`.
- Liquidity Lab artifact **16184502685**, **735 B**, SHA-256 `d493e9d7bd54983672561740a960af2cb14034c892e1590b8e6d9250033141c3`.
- Compact Classic evidence artifact **16186146043**, **942 B**, SHA-256 `3c28f4f83b6e5843cd37b07c031a04040739058c49d21511f80ec0f0d8887d2f`.

Raw closed bars 15m/30m/1h: **2,600/1,300/650**, all ordered and unique, zero interval gaps and zero invalid OHLCV. Cross-timeframe alignment remains clean in the stored capture. Historical-only archive explicitly sets `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`; do not count it as prospective evidence.

## Classic Macro-Off #379

Latest compact evidence: 15m bull/bear **0/6**, 30m **0/6**, 1h **1/5**; no raw EMA9/21 crossover and no hypothetical entry or risk ladder. ADR14 **3,948.2857 USDC**; ADR utilization 15m **42.5501%**, 30m **41.6637%**, 1h **41.0051%**. Keep source-supported Classic Macro-Off settings unchanged: EMA9/21 crossover, seven factors, minimum 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor remains separate and provenance-gated; BTC-only Lab remains experimental. Original Pine parity remains unverified.

## Daily paper audit #27

The latest completed genuine scheduled daily audit remains [#27](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47951893541); #28 is not due at cutoff (configured 23:28 UTC / 07:28 Manila on Dec 9). Downloaded actual `btc-paper-audit-47951893541`, artifact **16119761513**, **3,237 B**, CRC passed, JSON parsed, SHA-256 `3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0` matches GitHub metadata. Run is main/event=schedule/success; all audit job steps passed.

JSON read **20 records**, with **1 duplicate observation**. Unique 24h coverage: 15m **20/96** (76 missing), 30m **20/48** (28 missing), 1h **19/24** (5 missing); ledger-specific missing bars **71/26/5**. Candidates: **2**, both LONG and unresolved `DATA_GAP`; 15m has **1** forward bar, 30m **2**, and neither has an exit price, resolved status or realized R. 1h has no candidate. Fee hypothesis remains **7 bps one-way per side**, illustrative only; entry is causal later-candle-open, stop-first same-bar resolution, adverse stop-gap pricing and later-bar TP1-to-breakeven are documented assumptions. All `performanceSufficient=false`, `profitableStrategyVerified=false`, `profitabilityClaimAllowed=false`, `originalViprasolVerified=false`, Discord and automatic trading flags false. No profitability inference from two incomplete trades or zero closed outcomes.

Daily #7–#27 are **17 successful genuine scheduled audits** in the inspected window. The push smoke #44898036259 is not included. Daily #28 remains pending its scheduled time.

## Source, CI and safety

Inspected main `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, `research/classic_macro_off.py`, `research/classic_decision.py` and `research/pine_parity_gate.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron remains `28 23 * * *` UTC. No deterministic current production source/test defect was established; no production source, cron, Pages, settings, permissions or secrets changed. Outstanding Pine parity includes VWAP/session anchoring, HTF RSI/security merge, DMI/ADX initialization, ATR14 warmup and independently sourced original TradingView reference bars. No paid feeds, live Discord alerts, wallet orders or automatic trading.

PR #203 remains open and unmerged. Its prior head `5174ed3ba94e9fd8efba21b180b1fa3979d02ed2` had successful exact-head research-safety run [#48086115802](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48086115802) with event=pull_request. This new documentation commit requires its own CI; pull_request CI is not scheduled capture evidence.


## Verified references
- Main: https://github.com/Elikers/hyperliquid-btc-dashboard/commit/759bf4d563b9e8b079cff65b416ad4d3a75213e1
- Capture #379: https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48099206994
- Daily audit #27: https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47951893541
- First scheduled capture: https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838
- November 21 push smoke (not schedule): https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259
- PR #203: https://github.com/Elikers/hyperliquid-btc-dashboard/pull/203
