# December 9, 2026 — 07:18 Manila audit (capture #386 / daily #27)

Audit cutoff: 2026-12-09 07:18:04 Manila (2026-12-08 23:18:04 UTC).
Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`.
Documentation branch: `docs/dec8-0331-postmerge-audit`.
PR #203 is open, unmerged. Its exact head `849ce05f73f3928a8bcf597e259722ebe617013f` passed Verify research safety PR run [#48170557061](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48170557061).

## Required documents and source

Read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md`, and `research/VERIFICATION_STATUS.md` from main before inspection. Inspected current main `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, `research/classic_macro_off.py`, and `research/classic_decision.py`.

Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC and explicitly best-effort. Daily audit cron remains `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor remains separate and gated by unverified NQ1! provenance. BTC-only Lab remains experimental and separate.

## Full requested Actions API inventory

Fetched all ten pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub `total_count=1,134`; 1,000 unique runs were returned and inspected, leaving 134 outside the requested first-1,000 window. Returned-window event counts: 432 schedule, 357 pull_request, 211 push. Outcomes: 997 success, 3 failure.

All three returned-window failures are non-scheduled:
- PR research-safety run #269, [#46536798032](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46536798032).
- Push historical-backtest runs #5 and #2, [#46147683092](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46147683092) and [#44963599180](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44963599180).
- Zero scheduled failures in the returned window.

There are 365 successful main-branch `event=schedule` captures in the returned window, run #19 through #386. Across 364 consecutive intervals: minimum 38.05m, median 59.90m, P90 100.32m, P95 125.72m, maximum 164.67m; 364/364 exceed 15 minutes and 180 exceed 60 minutes. Recent intervals #378→#379 through #385→#386 are 59.45, 63.17, 59.25, 56.02, 62.37, 49.63, 54.68 and 58.83 minutes. The target is unmet; these Actions schedules are not a 15-minute collector. The first genuine scheduled capture is [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838), confirmed `event=schedule`. The November 21 daily-audit smoke [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is `event=push`, successful, and must not be counted as scheduled evidence.

## Capture #386

[Run #386 / 48178438728](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48178438728) is a completed successful main/event=schedule execution on production main SHA above, created 2026-12-08 22:37:55 UTC (Dec 9, 06:37:55 Manila). All 16 capture job steps succeeded, including compile/unit tests, candle collection, evaluations and four artifact uploads. Previous #385 was 58.83 minutes earlier. At cutoff #386 was about 40 minutes old; no newer capture appeared in the first-1,000 inventory.

Downloaded all four actual capture archives and independently checked ZIP CRC, JSON parsing and SHA-256 against GitHub artifact metadata:
- Raw candles artifact 16226171554, 154,293 B, SHA-256 `0bcf7a589e117f197a3beb46e4b92ffa9aa4974c54538cef3ec3367831ce6639`.
- Historical-only artifact 16224448821, 4,759 B, SHA-256 `c6d475c316ccd79cce4513652db90bcbcc44a8950c19754e1c2f07efeac6f1a7`.
- Liquidity Lab artifact 16224324081, 715 B, SHA-256 `22e0a1c5cebd3fb260932b03ea795648c58c4fa463d4bbed0fd96a469962f85e`.
- Classic evidence artifact 16224209087, 929 B, SHA-256 `43213a55c8b151e307bd0bcb3817c2e571d0cce727ea73d105eb09fcf0a81c2b`.

Raw closed bars: 15m/30m/1h = 2,600/1,300/650. All timestamps unique, ordered and interval-contiguous; zero invalid OHLCV, negative volume or gaps. Independent aggregation of 15m candles reconstructed 1,300 complete 30m bars and 649 complete 1h bars plus one partial boundary, with zero OHLCV mismatches. Historical archive explicitly has `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`; excluded from prospective evidence.

Classic evidence #386: no new EMA9/21 crossover in 15m/30m/1h. Bull scores 4/7, 5/7, 5/7; bear scores 1/7, 0/7, 0/7. ADR14 3,948.2857 USDC; utilization 49.8951%. No new hypothetical entry/risk ladder. `originalViprasolVerified=false`, `discordEligible=false`, `automaticTrading=false`.

## Scheduled daily paper audit #27

The full returned inventory contains 17 successful main/event=schedule daily audits, #7–#27. Four intervening run numbers #14/#16/#18/#19 are not counted because they were push runs. No failed scheduled daily audit appeared in the returned window. Daily #28 is scheduled for 2026-12-08 23:28 UTC / Dec 9 07:28 Manila and had not yet run at this 07:18 Manila cutoff.

[Daily #27 / 47951893541](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47951893541) is a real successful main/event=schedule execution. Downloaded actual `btc-paper-audit-47951893541` artifact 16119761513 (3,237 B). ZIP CRC passed, JSON parsed, computed SHA-256 `3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0` matched GitHub metadata.

Daily JSON:
- Read records: 20; duplicate observations: 1.
- Unique bars: 15m 20, 30m 20, 1h 19.
- Missing bars: 15m 71, 30m 26, 1h 5.
- Hypothetical trades: 2 LONG candidates; 2 unresolved/open; 0 closed/resolved.
- 15m candidate has 1 forward bar; 30m candidate has 2. Both outcomes are `DATA_GAP`; neither has exit price, realized R or measured result.
- Illustrative fee hypothesis: 7 bps one-way per side, not observed execution cost.
- `performanceSufficient=false` for all three timeframes; original Viprasol, profitable strategy, Discord and automatic trading flags remain false.

Schedule subreport records 20 observed scheduled captures against 192 configured opportunities in its 24h window (10.42% run/opportunity ratio), largest run-creation gap 105.63 minutes. Exact missed cron slots are explicitly not verified; the report warns that its current-cron opportunity denominator may mislead across cron changes. Coverage is not continuous. Do not infer profitability from two trades, two observed bars, zero trades, or successful workflow completion.

## Safety / next work

No deterministic production defect was established; no production source, cron, Pages chart, strategy settings, secrets, Discord alerts, wallet orders or trading permissions changed. Continue independent original Pine parity work: VWAP/session anchoring, HTF RSI/security merge, DMI/ADX initialization, ATR14 warmup, and exact risk-ladder parity. Do not call parity or profitability verified. Keep Macro-On and Lab separate.



## Historical non-scheduled failure triage

Inspected the failed-job logs for all three failures in the returned 1,000-run inventory:
- PR research-safety #269 (Nov 30) failed `test_excludes_capture_timestamp_outside_24h_window`: expected zero records, got one. Current `collect_forward_artifacts.py` parses each payload's `capturedAtUtc` and rejects timestamps outside the requested window before appending to records. The regression test remains present. The latest scheduled capture #386 and scheduled daily audit #27 both passed their full research compile/unit-test gates. This historical failure is not currently reproduced.
- Push historical backtest #5 (Nov 28) failed with `NameError: Counter is not defined`. Current `backtest_real_btc_snapshot.py` explicitly imports `Counter` from `collections`; current capture/daily gates pass. The historical failure is not currently reproduced.
- Push historical backtest #2 (Nov 21) failed because the command received a literal trailing backslash as an unrecognized argument. Current `.github/workflows/btc-backtest-forward.yml` has valid shell line continuations and the command is properly separated. The historical failure is not currently reproduced.

These failures were push/pull_request only, not scheduled production capture or daily-audit failures. No additional source edit was warranted. The new documentation-only PR commits passed exact-head `offline-tests` check #48185592521 on commit `61053dce4a6a46c13ee0af9ae118298908dcff59`; PR #203 remains open and unmerged.
