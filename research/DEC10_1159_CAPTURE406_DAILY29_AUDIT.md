# December 10, 2026 — 11:59 Manila audit refresh

Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Fresh cutoff: 2026-12-10 11:59:51 Manila (03:59:51 UTC). All 13 pages of the requested Actions endpoint were fetched: **1,224/1,224 unique runs**. Event counts: **474 schedule, 441 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,209 success, 15 failure**. All 15 failures are non-scheduled: **7 pull_request and 8 push; zero scheduled failures**.

## Scheduled capture cadence

There are **400 successful main/event=schedule** `Capture BTC research candles` runs, #2–#406, beginning with first genuine scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a **push** smoke and is excluded from scheduled evidence. Across 399 consecutive scheduled intervals: minimum **38.05m**, median **59.92m**, P90 **102.20m**, P95 **125.72m**, maximum **164.67m**; **399/399 exceed 15m**, **199 exceed 60m**. Latest #405→#406 interval: **113m22s**.

Latest run is [capture #406 / 48460376484](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48460376484), created 2026-12-10 02:55:34 UTC / 10:55:34 Manila, successful on main with all 16 steps successful. At cutoff #407 was not present; #406 was 64m17s old. This is a collection gap, not a failed execution. Workflow source still has best-effort cron `7,12,22,27,37,42,52,57 * * * *` UTC and no 15-minute service guarantee.

Capture #406 artifact metadata was freshly checked: four non-expired artifacts exist—raw candles ID **16361611165** (154,294 B), historical-only ID **16361431662** (4,815 B), Classic evidence ID **16361036511** (930 B), and Liquidity Lab ID **16360991621** (734 B). The prior 10:59 audit independently downloaded and checked these same four ZIPs (CRC, JSON, byte size and SHA-256). This 11:59 connector pass rechecked metadata and job steps but could not re-download binary ZIP payloads through the connected GitHub fetch interface; do not describe a second byte-level verification as performed in this pass. Prior candle validation for #406: 15m/30m/1h 2,600/1,300/650 ordered unique historical bars, zero duplicate timestamps, interval gaps or invalid OHLCV. These historical arrays are not forward sample size.

## Daily paper audit

There are **19 successful main/event=schedule** `BTC paper research daily audit` runs (#7–#13, #15, #17, #20–#29); push-triggered #14/#16/#18/#19 and November 21 push smoke #44898036259 are not counted. No scheduled daily-audit failure appears in the complete returned inventory. Latest is [daily #29 / 48440157938](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48440157938), successful schedule on main at 2026-12-10 00:29:19 UTC / 08:29:19 Manila.

Its actual `btc-paper-audit-48440157938` artifact is present and non-expired (artifact ID **16351732326**, **2,801 B**). Previous 10:59 independent verification recorded ZIP CRC, JSON parse, exact size and SHA-256 success: `29f860b73dc98a538117e16b64ed441d647f9727ceb2ab1d4925df4a581b0924`. This pass reconfirmed metadata, not a fresh binary download.

Daily #29 JSON findings from the prior actual-archive inspection: 17 read records, zero duplicate observations; 24h unique observed bars 17/17/16 for 15m/30m/1h against 96/48/24 expected, coverage **17.71% / 35.42% / 66.67%**, with 79/31/8 missing in the separate coverage-window calculation. Ledger-specific missing counts are 77/30/7. Hypothetical candidates/open/closed/resolved: **0/0/0/0**. Illustrative fee assumption: **7 bps per side**, not measured fills. Zero trades and this sparse sample are not evidence of profitability. All safety/performance authorization flags remain false.

## Source and parity review

Rechecked main workflow definitions and `research/classic_macro_off.py`, `classic_decision.py`, `adr_gate.py`, and `risk_ladder.py`. Classic Macro-Off remains EMA9/21, 7 factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On remains separate eight-factor with NQ1! provenance gate; experimental BTC Lab remains isolated. Main capture workflow verifies compileall and all `research/test_*.py` before sampling; capture #406's verification and collection steps succeeded. No reproducible source/test failure was established, so no production code change was justified.

PR #204 remains open/unmerged, branch `audit/dec9-2259-capture396-daily28`, head `7d0cc1da262593c20b106ef1d0891c84cf4f5cd0`. Exact-head research-safety CI [#48461123874](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48461123874) completed successfully. Main and Pages remain unchanged. No paid feed, secret, live Discord alert, wallet order or automatic trading was introduced. Original Pine parity and profitability remain unverified.

Next: monitor #407 and daily #30; investigate a reliable no-cost 15m collector without changing production cadence or strategy; continue independent Pine parity work.