# December 11, 2026 — 06:59 Manila live QA checkpoint

Main verified: `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (commit authored 2026-12-07 19:32:02 UTC). Read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md`, and `research/VERIFICATION_STATUS.md` from main before inspection. This update is on the existing documentation-only PR #205 branch; main and Pages remain unchanged.

## Complete Actions inventory

Fetched all 13 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`; GitHub reported **1,266 total** and all **1,266 unique** runs were inspected after the documentation PR checks were enqueued. Events: **487 schedule, 470 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,251 success, 15 failure**. All 15 failures are non-scheduled: **7 pull_request and 8 push**; **0 scheduled failures** in the complete inventory. Failure families: seven PR-triggered `Verify research safety`; three push-triggered `Verify research safety`; two push-triggered historical backtests; one push-triggered daily audit; and two push-triggered Pages deployments. Representative logs identify: PR #269 / run 46536798032 failed one boundary-window unit test (`test_excludes_capture_timestamp_outside_24h_window`, expected 0 artifacts, got 1); push backtest #5 / run 46147683092 failed with a missing `Counter` import; push backtest #2 / run 44963599180 passed historical replay but its following CLI invocation received a stray literal backslash argument; push daily audit #1 / run 44897739711 failed artifact collection with HTTP 401. These are non-scheduled historical failures; current main's scheduled capture #418 passed its compile/unit-test step.

There are **412 successful main/event=schedule** `Capture BTC research candles` runs, from first genuine scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) through #418. Across **411 consecutive intervals**, minimum **38.05m**, median **60.28m**, maximum **164.67m**; **411/411** exceed 15 minutes and **211** exceed 60 minutes. Latest #417→#418 is **74.80m**. The 15-minute target remains unmet despite no scheduled execution failures. November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a **push** smoke, not scheduled evidence.

## Capture #418 — actual artifact verification

[Run #418 / 48667259079](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48667259079) is completed success on main, `event=schedule`, SHA above, created 2026-12-10 22:55:17 UTC / December 11 06:55:17 Manila. All substantive capture steps passed, including compile/unit tests, collection, evaluation, evidence generation and four uploads.

Downloaded all four actual capture ZIPs and checked CRC, JSON parsing, exact byte size and SHA-256 against GitHub artifact metadata; all passed:

- Raw candles artifact **16465037330**, **154,295 B**, SHA-256 `404854f7c500c6531b4f579f756c16db8e63af5f7a651af65e9b6f4c8f68b9c6`.
- Historical-only artifact **16465007389**, **4,839 B**, SHA-256 `4714fbf0b61ce7ed56760a9d74c7e6fd4bafa1c26bc4a0cd015631d2506bfc0e`.
- Liquidity Lab artifact **16464788118**, **735 B**, SHA-256 `25d788ee48874fa3df2e01dc454206bd7dbf8ee14ce29e321935fe6a39a44b1b`.
- Compact forward evidence artifact **16465985536**, **956 B**, SHA-256 `2fe2d470084242d2dcfcbf72617008adee1ac9ebfd9fe1b8772ea28baf100335`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**; each timeframe has unique ordered timestamps, zero interval gaps and zero invalid OHLCV/negative volume. Cross-timeframe reconstruction was independently aligned by candle-open timestamps: 1,299 complete 30m groups and 649 complete 1h groups, with two partial boundary groups per timeframe and zero OHLCV mismatches. Partial boundaries reflect the finite capture window, not internal gaps. Historical-only recovery is explicitly excluded from forward observations.

Classic Macro-Off #418: 15m bull/bear **0/7**, 30m **1/5**, 1h **0/6**; no new EMA9/21 crossover on any timeframe. ADR14 **3,982.50 USDC**; utilization 15m **88.26%**, 30m/1h **81.73%**. No hypothetical direction or risk ladder. The baseline remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Original Pine parity remains unverified; Macro-On eight-factor and BTC-only Lab remain separate.

## Scheduled daily paper audit

The complete Actions inventory contains **19 successful main/event=schedule** daily audits, #7–#29. Run numbers #14, #16, #18 and #19 are absent from this scheduled set because they were push-triggered; push/pull_request/manual executions are excluded. No scheduled daily-audit failure appears. Daily #30 was not yet due at the 06:59 Manila cutoff; configured schedule is 07:28 Manila.

Downloaded the actual #29 `btc-paper-audit-48440157938` ZIP (artifact **16351732326**, **2,801 B**). CRC, JSON parsing and SHA-256 matched metadata: `29f860b73dc98a538117e16b64ed441d647f9727ceb2ab1d4925df4a581b0924`.

JSON: **17 read records**, **0 duplicate observations**. Explicit 24h closed coverage: 15m **17/96** (79 unobserved; 17.71%), 30m **17/48** (31 unobserved; 35.42%), 1h **16/24** (8 unobserved; 66.67%). Ledger missing counters are 77/30/7 due to their distinct inclusion boundary; both representations are preserved. Hypothetical candidates/open/closed/resolved **0/0/0/0**; trades array empty. Illustrative fees **7 bps per side**, not measured execution. All `performanceSufficient`, `profitableStrategyVerified` and `profitabilityClaimAllowed` flags are false. Zero trades and sparse coverage are not profitability evidence.

The daily artifact reports 17 successful scheduled runs versus 192 opportunities under the current cron in its 24h window; largest run-creation gap **127.12m**. It explicitly warns the cron comparison spans configuration history and exact missed slots are unverified.

## Source and safety

Inspected both active workflow definitions and `research/classic_macro_off.py` / `research/classic_decision.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC and daily audit cron `28 23 * * *` UTC. Classic Macro-Off and the separate Macro-On eight-factor provenance gate remain unchanged. No reproducible production code/test defect was found; no production source, scheduler, Pages, settings, secrets, Discord, wallet or trading permissions changed. PR #205's exact-head offline syntax, market-data/parity and no-live-alert checks passed on the previous head; this new documentation commit will trigger fresh CI. Profitability and original Viprasol parity remain unverified.

---

Detailed evidence checkpoint for scheduled capture #418 and daily audit #29. The five downloaded ZIP archives are retained only in the audit runtime; their metadata digests and exact sizes are recorded above. No cross-timeframe aggregation is claimed because timeframe timestamp origins are offset.