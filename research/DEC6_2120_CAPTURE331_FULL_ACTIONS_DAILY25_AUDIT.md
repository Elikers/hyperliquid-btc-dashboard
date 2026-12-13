# December 6, 2026 — Capture #331 and complete Actions audit
Audited at 2026-12-06 21:20 Manila (13:20 UTC). Main: `3841ed13853a239d6528bef475c807aca31387f9`.

## Actions inventory and provenance
Fetched all 10 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`, deduplicated by run ID: **967 total**; events: 384 schedule, 286 push, 295 pull_request, 2 workflow_dispatch. **15 failures**: 8 push and 7 pull_request; **0 schedule failures**. Successful main/event=schedule runs: **325 Capture BTC research candles** and **15 BTC paper research daily audit**. The successful capture count is not the workflow run_number: latest is run #331, because some numbered executions were push/manual/non-scheduled. Baseline provenance: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a Nov 21 **push** daily-audit smoke with two observed bars only; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture. Failed [#44897739711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897739711) is a **push** failure, not a scheduled failure.

## Historical failed executions (all 15; none scheduled)

- Pull request: [#46536798032](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46536798032), [#44961487475](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44961487475), [#44956803305](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44956803305), [#44956743245](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44956743245), [#44956075345](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44956075345), [#44954306734](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44954306734), [#44895687785](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44895687785).
- Push: [#46147683092](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46147683092), [#44963599180](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44963599180), [#44897739711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897739711), [#44894718022](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44894718022), [#44893501442](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44893501442), [#44893487622](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44893487622), [#44890019678](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44890019678), [#44890002483](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44890002483).

All 15 are historical non-schedule failures (7 pull_request, 8 push). The relevant daily-audit push smoke [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) succeeded and is not one of these failures. No scheduled failure appears in the complete 967-run inventory.

## Current main and CI
Current main commit `3841ed13853a239d6528bef475c807aca31387f9`. Its research-safety CI [#47642880177](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47642880177) completed successfully. Current-commit event=schedule lookup returned successful captures #330 and #331; no newer capture was present at the audit cutoff.

## Latest scheduled capture #331
[Run #47648264740](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47648264740), run_number 331, event=schedule, branch main, SHA above, created 2026-12-06 12:15:50Z (20:15:50 Manila). All 16 steps succeeded, including compileall, full research unit tests, closed candle collection, seven-factor evaluation, Classic evidence, separate Lab observation, historical-only archive and four uploads.

Four downloaded ZIPs passed ZIP CRC, JSON parsing and independent SHA-256 comparison with GitHub artifact metadata:
- Raw candles artifact 15987276178, 153,958 B, SHA-256 `21ac1ced82b5d3b738b29bdcfed676abff8753216fd4d9e8df5196bca4fdedcd`.
- Historical-only artifact 15986977032, 4,846 B, SHA-256 `def2dce75c36fba64d9e12ade2b9d1b26a6c6b6136eb55780dc0e79f57417233`.
- Liquidity Lab artifact 15986647948, 726 B, SHA-256 `bde408751afe3a9a555ce64c1d0c9a9dd345613702af44135dab0e49725d1f4d`.
- Classic forward evidence artifact 15986199398, 925 B, SHA-256 `8bd70e9011ac4e99bfbe616ea63e0e280c02d00e1c97de2fc3aae00e066671b0`.
Classic and Lab embedded recordSha256 values independently recomputed and matched.

Raw candles: 15m/30m/1h = 2,600/1,300/650; zero duplicate timestamps, interval gaps, invalid OHLCV or negative volume. Independent aggregation from 15m reproduced 1,299 complete 30m groups and 649 complete 1h groups with zero OHLCV mismatches; one partial/non-overlapping boundary is excluded in each timeframe.

Classic Macro-Off #331: bull/bear 15m 7/0, 30m 5/1, 1h 6/0; ADR14 3,940.0714 USDC and UTC-day utilization 62.9176%. No new EMA9/21 crossover; all frames blocked by WEEKEND and NO_NEW_EMA_CROSS. No hypothetical direction or risk ladder.

## Capture cadence
Across 324 intervals between 325 genuine successful scheduled captures: minimum 38.05m, median 59.20m, P90 103.83m, P95 129.05m, maximum 164.67m. All 324 intervals exceeded 15 minutes; 150 exceeded 60 minutes. Latest #330→#331 run-creation gap is 49m53s. These are run-creation gaps, not exact missed-cron-slot counts. Configured cron remains `7,12,22,27,37,42,52,57 * * * *` UTC and is best-effort; 15-minute capture objective remains unmet.

## Daily paper audit #25
Latest genuine scheduled main audit remains [#25 / run 47585731885](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47585731885), event=schedule, success. Artifact `btc-paper-audit-47585731885`, ID 15959838887, 2,959 B; downloaded ZIP passed CRC and JSON parsing; SHA-256 `b06d423f37c12f078789c9f16f8f3225581263388901c51c49289fad3e17dfe5` matched GitHub metadata.

Window coverage (Dec 5 00:03:59Z–Dec 6 00:03:59Z): expected/observed/missing bars 96/25/71 (15m), 48/25/23 (30m), 24/22/2 (1h). Internal missing 67/21/0; leading/trailing missing 1+3, 0+2, 1+1. Evidence has 25 read records, 2 duplicate observations, and ledger unique bars 25/25/23. Hypothetical candidates 0; open 0; closed 0; resolved 0; trades array empty. All performance sufficiency and profitability flags false. The ledger's hourly internal-gap count is 1 while the coverage report's full-window missing count is 2 because the latter includes leading/trailing boundaries. Illustrative cost assumption is 7 bps one-way per side on entry and exit notional, not measured execution. Entry is first later observed candle open; uninterrupted bars required for resolution; stop wins same-bar stop/target; adverse stop-gap pricing; TP1 moves stop to breakeven on later bars. Zero trades and sparse samples are not profitability evidence. Daily #26 cron is 23:28 Manila (15:28 UTC) and had not yet run at the 21:20 Manila cutoff.

## Classic Macro-Off parity and boundaries
Inspected current `classic_macro_off.py`, `classic_decision.py`, `factors.py`, `adr_gate.py`, `atr_reference_alignment.py`, `pine_parity_gate.py`, parity matrix and tests. Preserve EMA9/21 closed-bar crossover, 7 factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Current Macro-Off research implementation does not require NQ1! and remains explicitly `originalViprasolVerified=false`. Unresolved source parity includes TradingView VWAP anchor/session and ADR daily boundaries, 15m `request.security` merge behavior, DMI/ADX and ATR warmup/initialization, and authenticated contiguous TradingView 15m/30m/1h exports including zero-signal bars; screenshot ATR stop discrepancy also remains documented. No inputs were tuned. Macro-On eight-factor (NQ1! provenance unverified) and BTC-only experimental Lab remain separate.

No deterministic source/test defect was identified; all capture steps and current-main CI passed. No production code, workflow, cron, Pages assets, settings, credentials or trading permissions changed. No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claims introduced.

