# December 10, 2026 — 09:03 Manila: capture #405 and daily #29

This is a documentation-only QA checkpoint for `Elikers/hyperliquid-btc-dashboard`.



# December 10, 2026 — 09:03 Manila audit refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Fresh inventory cutoff: 2026-12-10 09:03 Manila (01:03 UTC). This update is documentation-only on PR #204 branch `audit/dec9-2259-capture396-daily28`; no production files or workflows were changed.

## Complete Actions inventory

Fetched all 13 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: **1,219/1,219 unique runs**. Events: **473 schedule, 437 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,204 success, 15 failure**. All 15 failures are non-scheduled (7 pull_request, 8 push); zero scheduled failures. First genuine scheduled capture remains [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke, excluded from schedule evidence.

There are **399 successful main/event=schedule** capture runs, #2–#405, across **398** intervals: minimum **38.05m**, median **59.92m**, P90 **101.58m**, P95 **125.72m**, maximum **164.67m**; **398/398** exceed 15m and **198** exceed 60m. Latest #404→#405 is **70m01s**. The 15-minute objective remains unmet; GitHub cron is best-effort.

## Capture #405 actual artifacts

[Scheduled run #405](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48444963330) completed success on main, `event=schedule`, production SHA, at 2026-12-10 01:02:12 UTC / 09:02:12 Manila. Downloaded all four ZIPs; each passed CRC, JSON parse, exact size and SHA-256 comparison to GitHub artifact metadata:

- Raw candles artifact 16353317472, **154,207 B**, SHA-256 `e287b94ba1b56a67fc661d869b35fab4d1c06492c988ee7983e8e05f06260e82`.
- Historical-only artifact 16353047941, **4,780 B**, SHA-256 `3b983411c18c457cabc8f4c2871cebce8af1527b274f7622c00c0371a41526c1`.
- Liquidity Lab artifact 16353107933, **706 B**, SHA-256 `8a7659803e0e4d52f2bdb39bf049a8b82e58c89660a17213f9c3be646fbfecef`.
- Classic evidence artifact 16353447452, **902 B**, SHA-256 `0d39a16e775d2216205e62253a10718bb441eed1bbe142245efc75717f249906`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**, each with ordered unique timestamps, zero interval gaps and zero invalid OHLCV. Historical archive remains explicitly `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`.

Classic Macro-Off #405: 15m bull/bear **0/5**, 30m **1/5**, 1h **2/4**; ADR14 **3,982.50 USDC**, utilization **17.8782%**. No new EMA crossover; all frames blocked by `OUTSIDE_EU_US_SESSION` and `NO_NEW_EMA_CROSS`. No hypothetical direction or risk ladder. Pine parity remains unverified.

## Scheduled daily audit #29

[Daily #29](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48440157938) is a genuine main/event=schedule success at 2026-12-10 00:29:19 UTC / 08:29:19 Manila. Its actual `btc-paper-audit-48440157938` archive (artifact **16351732326**, **2,801 B**) passed CRC, JSON parse, exact size and SHA-256 verification; digest `29f860b73dc98a538117e16b64ed441d647f9727ceb2ab1d4925df4a581b0924` matches GitHub metadata.

JSON: **17 read records, 0 duplicate observations**; unique observed bars 15m/30m/1h **17/17/16**; ledger missing bars **77/30/7**. Separate 24h coverage is **17/96 (17.71%)**, **17/48 (35.42%)**, **16/24 (66.67%)**, with **79/31/8** unobserved bars. Hypothetical candidates/open/closed/resolved **0/0/0/0**, trades array empty. The report has 17 scheduled capture records, 17 successes, zero failures/not-completed; configured cron opportunities 192, run/opportunity ratio 8.85%, and largest observed creation gap 127.12m. This ratio uses current cron across the window and is explicitly approximate; exact missed slots are not verified. Fee assumption is **7 bps one-way per side**, not measured execution cost. All performance, original-source, Discord and automatic-trading flags remain false. Zero trades and sparse bars are not profitability evidence.

## Source and safeguards

Re-read main capture and daily workflow definitions. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit remains `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor NQ1! provenance gating and experimental BTC Lab remain separate. No deterministic source/test defect was established. No production source, schedule, Pages, strategy settings, secrets, paid feeds, Discord alerts, wallet orders or trading permissions changed. Original Pine parity and profitability remain unverified.
