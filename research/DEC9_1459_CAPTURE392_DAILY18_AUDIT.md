# December 9, 2026 — 14:59 Manila: capture #392 and scheduled daily-audit archive audit

## Scope and provenance

Read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md` and `research/VERIFICATION_STATUS.md` from production main before source inspection. Production main SHA: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`.

Fetched all 12 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: GitHub total 1,166 and 1,166 unique records inspected. Event counts: 457 schedule, 400 pull_request, 307 push, 2 workflow_dispatch. Conclusions: 1,151 success and 15 failure. All 15 failures are non-scheduled (7 pull_request, 8 push); no scheduled failure appears in the full returned history.

## Capture cadence

There are 386 successful main-branch, `event=schedule` runs of **Capture BTC research candles**, from first genuine scheduled run [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) (workflow run number 2) through #392. All 385 consecutive intervals exceed 15 minutes: minimum 38.05m, median 59.75m, P90 96.32m, P95 125.15m, maximum 164.67m; 186 exceed 60m. Latest #391→#392 gap is 96m19s.

Latest [capture #392 / run 48244354520](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48244354520) completed successfully on main with `event=schedule`, SHA above, created 2026-12-09 06:31:02 UTC / 14:31:02 Manila. All 16 job steps succeeded. The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a **push** daily-audit smoke, not scheduled evidence. Push and pull_request successes are excluded from prospective counts.

## Capture #392 actual archives

Downloaded all four actual ZIP archives. All ZIP CRC checks passed; JSON parsed; computed SHA-256 matched GitHub artifact metadata:

- Raw candles `btc-research-candles-48244354520`, artifact 16254868319, 154,096 B, SHA-256 `c4dffa12300636ff4d0e00516c63bf35e974a3097634a4a30033dc77910ac702`.
- Historical-only `btc-historical-candles-48244354520`, artifact 16255287320, 4,659 B, SHA-256 `17aeaea299696780f6c49e1e920d8b986274e9fda567b7edfb33761064ae7f67`.
- Liquidity Lab `btc-liquidity-forward-48244354520`, artifact 16256021626, 715 B, SHA-256 `d07bf77484ecee0a868bedd119468c0ebb5275843a725e41011fc01e9bb8eb6f`.
- Compact paper evidence `btc-paper-evidence-48244354520`, artifact 16255097719, 911 B, SHA-256 `425f97b818f75ee396b9f034f45ad73269ed7e560d7ae90f335ada86364f2f24`.

Raw closed candle counts: 15m/30m/1h = 2,600/1,300/650. Each timeframe has unique strictly ordered timestamps, zero interval gaps, zero invalid OHLCV and zero negative volume. Independent reconstruction from 15m produced 1,300 complete 30m matches and 649 complete 1h matches plus one partial 1h boundary, with zero OHLCV mismatches. Historical-only candles remain excluded from prospective observations.

The capture artifact records Classic Macro-Off bull score 5/7 and bear 0/7 for all three timeframes, no raw crossover and no hypothetical direction. ADR14 is 3,916.142857 USDC, 25.9694% used. Reasons include outside EU/US session and no new EMA cross. This is a research observation, not a trade.

## Scheduled daily paper audit

There are 18 successful main-branch, `event=schedule` **BTC paper research daily audit** runs in the full inventory: #7–#13, #15, #17, #20–#28. The numerical gaps #14, #16, #18 and #19 are push-triggered runs, not scheduled executions. No scheduled daily-audit failure appears in the full inventory.

Downloaded all 18 actual `btc-paper-audit-*` archives. **18/18** passed ZIP CRC, JSON parsing and SHA-256 comparison against GitHub artifact metadata. The archive IDs/digests are recorded in the run's audit evidence and can be reproduced from the workflow artifact API. Latest [daily #28 / run 48195253198](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48195253198) contains a 3,350-byte ZIP, digest `c1480afa51f6f5b5c7180dce6a3f96ba6c8f0b2895ae644290cb0789236cc59f`.

Daily #28 JSON:
- Read records: 22; duplicate observations: 0.
- 24-hour coverage 15m/30m/1h: 22/96, 22/48, 22/24 (22.92%, 45.83%, 91.67%); missing 74/26/2.
- Ledger-specific missing bars: 69/24/1.
- 15m LONG: one candidate, unresolved `DATA_GAP`, one forward bar, no realized R.
- 1h SHORT: one candidate, resolved `SL`, two forward bars, -1.0000R gross and -1.0732236R illustrative net.
- 30m: no candidate.
- One-way fee assumption: 7 bps per side, illustrative, not measured execution.
- `performanceSufficient=false` for every timeframe; `profitableStrategyVerified=false`, `profitabilityClaimAllowed=false`, `originalViprasolVerified=false`, `discordEligible=false`, `automaticTrading=false`.

The 18 reports are rolling 24-hour snapshots and overlap. Candidate and record appearances across snapshots are not independent samples. Two observed forward bars, zero trades, or a small number of resolved hypothetical outcomes cannot establish profitability.

## Source and safeguards

Reviewed main:
- `.github/workflows/btc-forward-capture.yml`
- `.github/workflows/btc-paper-audit.yml`
- `research/classic_macro_off.py`
- `research/classic_decision.py`

Capture cron remains best-effort `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron remains `28 23 * * *` UTC. Actual capture cadence is approximately hourly and does not satisfy a 15-minute collector requirement.

Classic Macro-Off remains EMA9/21 crossover, seven factors, minimum 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Source code explicitly does not claim exact Pine parity: VWAP/session anchoring, higher-timeframe RSI/security merge, DMI/ADX initialization and ATR warmup still need independent verification. Macro-On eight-factor remains separately gated by NQ1! provenance; BTC-only Lab remains experimental and isolated.

No deterministic current-main code/test failure was reproduced. No production source, workflow schedule, Pages chart, strategy settings or permissions were changed. PR #203 remains open and unmerged. Its previous exact head `78c3f6e43652959d5da65e0a4718f4309615f090` passed research-safety CI in [run #48240534799](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48240534799); this new documentation head requires fresh CI.

No paid feeds, secrets, live Discord trade alerts, wallet orders or automatic trading. Original Viprasol Pine parity and profitability remain unverified.
