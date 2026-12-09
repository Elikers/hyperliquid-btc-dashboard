# December 9, 2026 — 15:59 Manila Actions and artifact audit

Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Audit cutoff: 2026-12-09 15:59:50 Manila (07:59:50 UTC). This is a documentation-only evidence refresh on PR #203; production main remains unchanged.

## Actions API inventory

Fetched all 12 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`; GitHub reported 1,167 total and all 1,167 were returned. Event counts: 457 schedule, 401 pull_request, 307 push, 2 workflow_dispatch. Outcomes: 1,152 success and 15 failure. Failures split into 7 pull_request and 8 push; no scheduled failures. Failures are historical non-scheduled research/test, backtest, artifact retrieval and early Pages setup failures; no current scheduled capture/daily-audit failure is present.

There are 386 successful main/event=schedule `Capture BTC research candles` executions, from #2 through #392, including first genuine scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). Across 385 consecutive intervals: minimum 38.05m, median 59.75m, P90 95.90m, P95 122.05m, maximum 164.67m; 385/385 exceed 15m and 186 exceed 60m. Latest #392 [run 48244354520](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48244354520) was created 2026-12-09 06:31:02 UTC / 14:31:02 Manila. At cutoff it was 88m48s old; no #393 was in the complete inventory. The 15-minute objective is not met; GitHub cron is best-effort.

Reference classification: [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first actual scheduled capture. [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push-triggered daily-audit smoke and is not scheduled evidence. Push, pull_request and workflow_dispatch runs are excluded from prospective schedule counts.

## Capture #392 actual artifacts

The run completed successfully on main, event=schedule, SHA above. Downloaded the four actual ZIP archives and independently checked ZIP CRC, JSON parsing and SHA-256 against GitHub artifact metadata; all passed:

- Raw candle archive artifact 16254868319, 154,096 B, SHA-256 `c4dffa12300636ff4d0e00516c63bf35e974a3097634a4a30033dc77910ac702`.
- Historical-only artifact 16255287320, 4,659 B, SHA-256 `17aeaea299696780f6c49e1e920d8b986274e9fda567b7edfb33761064ae7f67`.
- Liquidity Lab artifact 16256021626, 715 B, SHA-256 `d07bf77484ecee0a868bedd119468c0ebb5275843a725e41011fc01e9bb8eb6f`.
- Compact Classic paper evidence artifact 16255097719, 911 B, SHA-256 `425f97b818f75ee396b9f034f45ad73269ed7e560d7ae90f335ada86364f2f24`.

Raw closed candles: 15m/30m/1h = 2,600/1,300/650; unique, ordered timestamps; zero interval gaps, duplicates or invalid OHLCV after numeric-string conversion. Embedded independent cross-timeframe reconstruction reports 1,300 complete 30m groups and 649 complete + one partial 1h group, zero OHLCV mismatches. Historical-only archive explicitly says `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`.

Classic Macro-Off observation: 15m/30m/1h bull 5/7, bear 0/7; no new EMA crossover and no hypothetical entry/risk ladder. ADR14 3,916.14 USDC, usedPercent 25.9694%. Pine session/VWAP, lower-timeframe merge and ATR parity remain uncertified. Macro-On eight-factor remains provenance-blocked; BTC-only Lab remains separate.

## Scheduled daily paper audit

The complete Actions inventory contains 18 successful main/event=schedule daily audits (#7–#28 excluding push-triggered #14, #16, #18 and #19); no failed scheduled daily-audit run. Latest is #28 [run 48195253198](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48195253198).

Downloaded actual `btc-paper-audit-48195253198` artifact 16232692305 (3,350 B). ZIP CRC passed, JSON parsed, SHA-256 `c1480afa51f6f5b5c7180dce6a3f96ba6c8f0b2895ae644290cb0789236cc59f` matched GitHub metadata.

JSON: 22 read records, zero duplicate observations. 24h unique observed bars 15m/30m/1h = 22/22/22 of 96/48/24; missing 74/26/2; coverage 22.92%/45.83%/91.67%. Ledger-specific missing counts 69/24/1. Hypothetical candidates: 15m LONG unresolved DATA_GAP (one forward bar), 1h SHORT resolved SL (two forward bars), 30m none. SHORT gross -1.0000R; illustrative net -1.0732236R. The 7 bps one-way-per-side fee is an assumption, not measured execution cost. Trade replay remains causal, excludes pre-observation opens, deduplicates observations, applies stop-first same-bar handling and treats later gaps as unresolved. `performanceSufficient=false` across timeframes; originalViprasolVerified, discordEligible, automaticTrading and profitableStrategyVerified all false. Zero trades or a tiny sample is not profitability evidence.

Schedule-health JSON reports 22 observed scheduled runs against 192 configured opportunities in the rolling audit window, zero observed failures/incomplete runs, max creation gap 86.58m, and explicitly says exact missed cron slots are not verified. The opportunity ratio is not proof of exact missed invocations, especially across cron changes.

## Source, workflow and safeguards

Current main workflows: capture cron `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron `28 23 * * *` UTC. Capture remains best-effort, not a 15-minute SLA. Classic Macro-Off remains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor provenance gate and experimental BTC-only Lab remain separate.

No deterministic current-main source/test defect was established; no production code, workflow, Pages, source settings, secrets, Discord alerts, wallet orders or trading permissions changed.

## CI and follow-up

PR #203 exact head `be13d3653470a6ba9cffe6ab8e2e3d844e422624` passed [Verify research safety #48249091262](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48249091262). PR remains open/unmerged. Next: inspect capture #393 and daily #29 when present; continue independent original Pine parity and investigate a dependable 15-minute collector. Original Viprasol parity and profitability remain unverified.


## Full 18-archive daily batch verification (15:59 follow-through)

Retrieved the artifact metadata and downloaded the actual `btc-paper-audit-*` ZIP for every one of the 18 successful scheduled daily runs (#7–#13, #15, #17, #20–#28; push-triggered #14/#16/#18/#19 excluded). All 18 archives passed ZIP CRC, JSON parsing and locally computed SHA-256 comparison against the respective GitHub artifact digest. All 18 JSONs use 7.0 bps one-way-per-side illustrative costs; all 18 set originalViprasolVerified, discordEligible, automaticTrading and profitableStrategyVerified false, and all timeframe performanceSufficient flags false.

Across these overlapping 24-hour snapshots: 385 read-record appearances, 25 duplicate-observation appearances, and 12 hypothetical trade-record appearances (not 12 independent trades). Rolling missing-bar appearances sum to 1,234 (15m), 435 (30m), and 53 (1h); these are repeated overlapping-window counts, not unique missing bars. The trade records include DATA_GAP unresolved cases, two SL outcomes and one OPEN case across the snapshots. The latest #28 details are stated above. The 18 archives are retained as separate snapshots; do not aggregate them into an independent performance sample.
