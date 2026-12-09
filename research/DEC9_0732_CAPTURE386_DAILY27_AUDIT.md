# December 9, 2026 — 07:32 Manila audit (capture #386 / daily #27)

Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Audit cutoff: 2026-12-09 07:32 Manila (2026-12-08 23:32 UTC). The four required main documents were read before inspecting current source and Actions.

## Repository-wide Actions inventory

Fetched all ten pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reports **1,136** runs; **1,000 unique** runs inspected, 136 outside this newest window. Event counts: **432 schedule, 359 pull_request, 209 push**. Conclusions: **997 success, 3 failure**. The three failures are non-scheduled: one PR Verify research safety failure (#46536798032), two push historical research backtest failures (#46147683092, #44963599180); no scheduled failure appears in the inspected window.

There are **365 successful main/event=schedule** `Capture BTC research candles` executions in this window (run numbers #19–#386; first-ever scheduled run #2 [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) predates this 1,000-run window). Across 364 consecutive intervals: minimum **38.05m**, median **59.87m**, P90 **100.32m**, P95 **125.72m**, maximum **164.67m**; **364/364** exceed 15 minutes and **180** exceed 60 minutes. Latest #385→#386 interval is **58m50s**. The configured GitHub cron is not delivering a 15-minute collection service.

The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a **push** smoke with only two observations, not scheduled evidence. Push and pull_request executions are excluded from prospective scheduled capture counts.

## Capture #386 — actual artifacts

[Run #386 / 48178438728](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48178438728) is completed success, **main/event=schedule**, main SHA above, created **2026-12-08 22:37:55 UTC / Dec 9 06:37:55 Manila**. Its capture job and all 16 steps succeeded, including compile/unit safety, closed-candle collection, Classic/Lab evaluation and four uploads.

All four actual ZIP archives were downloaded. ZIP CRC passed, JSON parsed, and local SHA-256 matched GitHub artifact metadata:
- Raw `btc-research-candles-48178438728`, artifact **16226171554**, **154,293 B**, SHA-256 `0bcf7a589e117f197a3beb46e4b92ffa9aa4974c54538cef3ec3367831ce6639`.
- Historical-only `btc-historical-candles-48178438728`, artifact **16224448821**, **4,759 B**, SHA-256 `c6d475c316ccd79cce4513652db90bcbcc44a8950c19754e1c2f07efeac6f1a7`.
- Liquidity Lab `btc-liquidity-forward-48178438728`, artifact **16224324081**, **715 B**, SHA-256 `22e0a1c5cebd3fb260932b03ea795648c58c4fa463d4bbed0fd96a469962f85e`.
- Compact Classic evidence `btc-paper-evidence-48178438728`, artifact **16224209087**, **929 B**, SHA-256 `43213a55c8b151e307bd0bcb3817c2e571d0cce727ea73d105eb09fcf0a81c2b`.

Raw closed candles 15m/30m/1h: **2,600/1,300/650**. Independent checks: zero duplicate timestamps, out-of-order timestamps, interval gaps, invalid OHLC or negative volume. Reconstructed from 15m: **1,300 complete 30m groups and 649 complete 1h groups plus one partial boundary; zero OHLCV mismatches**. Historical archive is explicitly historical-only and excluded from prospective observations.

Classic Macro-Off #386: 15m bull/bear **4/1**, 30m **5/0**, 1h **5/0**; no new EMA9/21 crossover on any timeframe. ADR14 **3,948.2857 USDC**, utilization **49.8951%**. No new hypothetical direction or risk ladder. The seven-factor/5-of-7, EMA9/21, ADR14, ATR14×1.5, 1R/2R/3R settings remain unchanged. Original Pine parity remains false; Macro-On eight-factor and BTC-only Lab remain separate.

## Scheduled daily paper audit

The 1,000-run inventory contains **17 successful main/event=schedule** daily audits, #7–#13, #15, #17, and #20–#27. The numerical gaps are not silently counted as scheduled runs. Latest is [daily #27 / 47951893541](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47951893541); daily #28 (cron 23:28 UTC / 07:28 Manila) was not yet present at the 07:32 Manila cutoff.

Downloaded actual `btc-paper-audit-47951893541`, artifact **16119761513**, **3,237 B**. ZIP CRC passed, JSON parsed, SHA-256 `3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0` matched GitHub metadata.

JSON: **20 read records**, **1 duplicate observation**. Unique 24h closed bars: 15m **20/96** (76 missing; 20.83%), 30m **20/48** (28 missing; 41.67%), 1h **19/24** (5 missing; 79.17%). Ledger-specific missing counts are **71/26/5**; these differ from the 24h coverage window. Hypothetical candidates/open/closed/resolved: **2/2/0/0**. One 15m LONG has one forward bar; one 30m LONG has two; both are unresolved `DATA_GAP`, with no verified exit or realized R. Fee hypothesis is **7 bps one-way per side**, illustrative, not measured execution. `performanceSufficient=false` for every timeframe; originalViprasolVerified, profitableStrategyVerified, Discord, automaticTrading and profitabilityClaimAllowed remain false. Zero closed trades and this sparse sample are not profitability evidence.

Daily audit's own schedule report records 20 observed successful captures against 192 configured opportunities in its 24h window, with largest observed run-creation gap **105.63 minutes**. The report explicitly warns that the configured-opportunity ratio can be misleading across cron changes and exact missed cron slots are not verified.

## Source, CI and safety

Re-read main `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, `research/classic_macro_off.py`, `research/classic_decision.py` and `research/pine_parity_gate.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron remains `28 23 * * *` UTC. Capture #386's compile and research unit-test gate passed. No deterministic current-main source/test defect was established, so no speculative source repair was made.

PR #203 remains open and unmerged; its head is still `dd8d725d2b457aa046cc25c61874ec470cb9125c`, with latest recorded CI #48185709592 successful for that older head. This audit's documentation update will create a new head and requires its own exact-head CI verification.

No production source, cron, Pages chart, strategy settings, permissions or secrets changed. No paid feeds, live Discord alerts, wallet orders or automatic trading. Original Viprasol parity and profitability remain unverified.


## Historical failure-log triage (2026-12-09 07:32 Manila)

The three failures in the newest 1,000-run inventory were inspected at job-log level:
- PR #46536798032, Verify research safety: one test expected an out-of-window capture artifact to be excluded but observed artifactCount=1 (318 tests, one failure). Current main retains the regression test and capture #386's full compile/unit-test gate passed; no current-main reproduction was observed.
- Push #46147683092, historical backtest: 315 unit tests passed, then the replay command failed with `NameError: Counter is not defined`. Current main imports `Counter` in `research/backtest_real_btc_snapshot.py`; capture #386's full test gate passed.
- Push #44963599180, historical backtest: tests passed and the first replay completed, but the following CLI received a literal trailing backslash and rejected it. Current main `.github/workflows/btc-backtest-forward.yml` has the corrected multiline command; capture #386's current-main test gate passed.

These are historical non-scheduled failures. No current scheduled run failed in the inspected window. No speculative code change was needed.
