# December 11, 2026 — 01:59 Manila audit: capture #414 and daily #29

## Scope and provenance

Read main-branch `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md`, and `research/VERIFICATION_STATUS.md` before reviewing current main, workflows, source and Actions. Main is `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. The four status documents on main still carry the December 8 02:58 audit checkpoint; this update is documentation-only on existing PR #204. No production source or settings were changed.

Fetched all 13 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: **1,249/1,249 unique runs**. Event counts: 483 schedule, 457 pull_request, 307 push, 2 workflow_dispatch. Outcomes: 1,234 success and 15 failure. All 15 failures are non-scheduled: 7 pull_request and 8 push; zero schedule failures in this inventory.

The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) daily-audit smoke is a **push** execution, not scheduled evidence. The first genuine scheduled capture remains [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838).

## Scheduled capture cadence

There are **408 successful main/event=schedule** `Capture BTC research candles` runs, #2 through #414. Across 407 consecutive intervals: minimum **38.05m**, median **60.17m**, P90 **104.30m**, P95 **125.72m**, maximum **164.67m**; **407/407** exceed 15 minutes and **207** exceed 60 minutes. Recent intervals: #411→#412 **109.02m**, #412→#413 **104.37m**, #413→#414 **90.10m**. The 15-minute objective remains unmet. These are observed run-creation gaps, not proof of exact missed cron slots or recorded workflow failures.

## Capture #414 actual artifacts

[Run #414 / 48601682362](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48601682362) completed successfully on main, event=schedule, production SHA above, created **2026-12-11 01:14:55 Manila**. All substantive job steps passed: checkout, Python setup, compile/unit tests, collection, seven-factor evaluation, paper evidence, isolated Lab observation, historical archive and all uploads.

Downloaded all four actual ZIPs. Each passed ZIP CRC, JSON parsing where applicable, exact size and SHA-256 comparison with GitHub artifact metadata:

- Raw candles `btc-research-candles-48601682362`, artifact **16431866490**, **154,076 B**, SHA-256 `ef858c4b0d5f7208b13d0c1744999355dd742d442c59887fe1a03aaa36e5e425`.
- Historical-only `btc-historical-candles-48601682362`, artifact **16432156271**, **4,820 B**, SHA-256 `452b19f99808de70822bd7f356114840ce3e9fc1265d3cfb45a0695302e09c4a`.
- Liquidity Lab `btc-liquidity-forward-48601682362`, artifact **16431651985**, **704 B**, SHA-256 `f97586330d9166efd274b0f605f17bc29f969aaaeeba4fb82de9393342ed272c`.
- Compact Classic evidence `btc-paper-evidence-48601682362`, artifact **16431532074**, **874 B**, SHA-256 `332f512a4fb1271b246f5421dfce26197459384bd357b162181b9ed59867bfd5`.

Raw closed bars: 15m **2,599**, 30m **1,300**, 1h **650**. All three series have unique ordered timestamps, zero interval gaps among observed bars, and zero invalid OHLCV/negative-volume records. Cross-timeframe reconstruction: 1,299 complete 30m groups and 649 complete 1h groups plus one partial boundary; zero OHLC mismatches. The one fewer 15m bar than the earlier 2,600-bar archive is recorded rather than normalized away. Historical-only recovery remains explicitly excluded from prospective observations.

Capture #414 Classic Macro-Off evidence: bull/bear 15m **0/5**, 30m **0/6**, 1h **0/6**; no new EMA9/21 crossover, no candidate and no risk ladder. ADR14 **3,982.50 USDC**, utilization **81.7326%**. Macro-On remains separately blocked by unverified NQ1! provenance; BTC-only Lab remains experimental.

## Scheduled daily paper audit #29

[Run #29 / 48440157938](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48440157938) is a successful main/event=schedule daily audit. The actual `btc-paper-audit-48440157938` archive, artifact **16351732326**, **2,801 B**, was downloaded and checked: ZIP CRC passed, JSON parsed, SHA-256 `29f860b73dc98a538117e16b64ed441d647f9727ceb2ab1d4925df4a581b0924` matches GitHub metadata.

The 24-hour window contains **17 read records**, **0 duplicate observations**. Unique closed bars / expected / missing: 15m **17/96/79** (17.71% coverage), 30m **17/48/31** (35.42%), 1h **16/24/8** (66.67%). Ledger-specific missing counts are 77/30/7 because ledger and coverage counters use different inclusion boundaries. Continuous coverage is false for all three timeframes.

Hypothetical candidates/open/closed/resolved/awaiting-entry are **0/0/0/0/0**; trades array empty. Fee hypothesis remains **7 bps one-way per side**, illustrative and not measured execution cost. Replay assumptions include deduplication, causal later-candle-open entry, stop-first same-bar resolution, adverse stop-gap pricing, later-bar TP1 breakeven and DATA_GAP quarantine. All performance-sufficiency, original-parity, Discord, automatic-trading and profitability flags remain false. Zero trades and sparse observations do not establish profitability.

The inventory contains 19 successful main/event=schedule daily-audit runs (#7–#29); push-triggered run numbers are excluded. Daily #30 is not yet due at this cutoff (scheduled 2026-12-11 07:28 Manila).

## Source, safeguards and next checkpoint

Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC and is best-effort; daily audit cron remains `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Pine parity remains unverified: UTC VWAP/session anchoring, lower-timeframe `request.security` merge, DMI/ADX initialization and ATR warmup remain open. Macro-On's eight-factor/NQ1! provenance gate and experimental Lab remain separate.

No deterministic production code/test failure was found in the inspected successful run. No source, workflow, cron, Pages, strategy setting, credential, Discord alert, wallet or trading permission changed. No paid feed or secret was introduced.

Next: verify capture #415 and its four artifacts; verify daily #30 after its actual scheduled run; continue independent original Pine parity and no-cost collection-architecture research. Profitability and original Viprasol parity remain unverified.
