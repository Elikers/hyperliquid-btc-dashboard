# December 8, 2026 — 15:32 Manila live audit addendum

## Repository and provenance

Default branch `main` is at `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (commit message: refresh Dec 8 capture 360 audit). Both capture and daily-audit workflows are active. The required `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md`, and `research/VERIFICATION_STATUS.md` were read. The operational documents currently begin with the 14:47 Manila refresh; this addendum is the newer artifact-level evidence record attached to PR #203.

## Actions API

Fetched all ten pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reports 1,098 total runs; 1,000 unique returned runs were inspected and 98 fall outside this window. Event counts: 421 schedule, 351 pull_request, 228 push. Outcomes: 992 success, 8 failure. All eight failures are non-scheduled: six pull_request and two push; zero scheduled failures in the returned window.

There are 354 successful `Capture BTC research candles` runs on main with `event=schedule` in the returned window. Across 353 consecutive intervals: minimum 38.05 minutes, median 59.80 minutes, maximum 164.67 minutes; 353/353 exceed 15 minutes and 172 exceed 60 minutes. Latest is capture #371 [run 48004101422](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48004101422), created 2026-12-08 06:40:03 UTC (14:40:03 Manila). At the 15:32 Manila cutoff it was 52m old; no #372 appeared in the first 1,000 returned runs. The 15-minute target remains unmet; GitHub cron is best-effort.

Provenance remains strict: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) (Nov 21) is a push-triggered daily-audit smoke with two observations, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture. Push and pull_request executions are excluded from prospective scheduled evidence.

## Capture #371 actual archives

Run #371 is main/schedule/success. All 16 job steps passed, including research-code verification before sampling, candle collection, seven-factor evaluation and artifact uploads. Downloaded all four actual ZIPs; `ZipFile.testzip()` returned no CRC errors, all JSON members parsed, and independently computed SHA-256 matched GitHub artifact metadata:

- Raw candles, artifact 16143030498, 154,278 B, SHA-256 `9221daef606c648a2dd881209c5c28d173120f146874d9bb478e4037df955634`.
- Liquidity Lab, artifact 16142442057, 719 B, SHA-256 `4f918987f184a77f5bbe75274842acb63109a008a62576775ac3458fffff31be`.
- Historical-only, artifact 16142327366, 4,811 B, SHA-256 `7acfc35dd75f5bce3ff9c1e5499f1bc4c7553d7fc77d57f9e12be97978821329`.
- Compact Classic evidence, artifact 16141429718, 932 B, SHA-256 `1e4ab164a99291374a621e5dbe7df3d896a6d2dcb314dc0ae80cc15736fde7ac`.

Raw closed candles: 15m/30m/1h = 2,600/1,300/650. Each timeframe had zero duplicate timestamps, zero interval gaps, zero invalid OHLCV and sorted timestamps. Cross-timeframe reconstruction in research_candidates.json passed: 1,300 complete 30m groups; 649 complete 1h groups plus one partial boundary; zero mismatches. Historical recovery remains separately flagged historical-only and excluded from prospective observations.

## Classic Macro-Off #371 observation

The compact forward evidence reports:
- 15m: bull 5/7, bear 0/7, no new EMA9/21 cross; blocked by outside session and no new cross.
- 30m: bull 5/7, bear 0/7, raw LONG crossover; blocked by outside session, so no hypothetical direction or risk ladder.
- 1h: bull 4/7, bear 1/7, no new cross; blocked by outside session and no new cross.
- ADR14 3,948.2857 USDC; utilization 30.7982%.

Macro-Off denominator and threshold are 7 and 5. Original Viprasol parity remains false. The separate eight-factor Macro-On output remains NQ1! provenance-gated; BTC-only Lab remains experimental. No strategy settings changed.

## Daily paper audit #27

Latest genuine scheduled main-branch audit is [#27 / 47951893541](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47951893541), event=schedule, conclusion=success. All nine job steps passed. Actual `btc-paper-audit-47951893541` artifact 16119761513 (3,237 B) was downloaded; ZIP CRC passed, JSON parsed, and SHA-256 `3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0` matched GitHub metadata.

- 20 read records; one duplicate observation.
- 24h unique coverage: 15m 20/96 (76 missing; 20.83%), 30m 20/48 (28 missing; 41.67%), 1h 19/24 (5 missing; 79.17%). Ledger-specific missing bars are 71/26/5 because the replay ledger and 24h coverage counters use different observation accounting.
- Hypothetical candidates: 2, both LONG; 15m has one forward bar and 30m has two. Both outcomes remain DATA_GAP, unresolved 1 each, resolved 0. No exit price, gross R or net R exists.
- Illustrative fee assumption: 7 bps one-way per side, not measured execution cost.
- All timeframe performanceSufficient flags false; originalViprasolVerified, discordEligible, automaticTrading, profitableStrategyVerified and profitabilityClaimAllowed all false.
- The audit's own schedule-health block records 192 configured cron opportunities, 20 observed scheduled runs, 20 successes, zero failures and zero incomplete runs (10.42% run/opportunity ratio). This does not prove 15-minute collection reliability.

The Actions inventory contains 17 genuine successful scheduled daily audits (#7–#27); push-triggered daily runs #14, #16, #18 and #19 are excluded. No scheduled daily-audit failure appears in the returned window. Daily #28 was not present by the cutoff.

## Engineering and safety

Source review confirms the capture cron is best-effort and the current Macro-Off implementation remains separate from Macro-On and Lab. The Classic Macro-Off configuration remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14 x1.5 and 1R/2R/3R. Pine parity still needs independent confirmation of VWAP/session anchoring, HTF RSI/security merge, DMI/ADX initialization and ATR warmup. No deterministic production defect was established, so no source, schedule, Pages or settings change was made.

PR #203's prior exact-head CI [#48005418138](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48005418138) passed for head `889487af6be6a85562cdb5d5f57643b06f2ca062`. This new audit addendum will require its own CI run. PR remains open and unmerged; main is unchanged.

No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading were introduced. Profitability and original Viprasol parity remain unverified.
