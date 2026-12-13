# December 6, 2026 — Capture #333 and refreshed full Actions audit

Audited at 2026-12-06 22:31 Manila (14:31 UTC). Current main: `39c47acbabc2653debf2a04163f2211d713bf058`. The latest main-branch research-safety CI [#47659786637](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47659786637) passed.

## Complete Actions inventory

Fetched all 10 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`, deduplicated by run ID: **975 unique executions**. Events: **386 schedule, 288 push, 299 pull_request, 2 workflow_dispatch**. **15 failures**: 8 push and 7 pull_request; **0 scheduled failures**. Successful main/event=schedule workflows: **327 Capture BTC research candles** and **15 BTC paper research daily audit**.

The two-observation smoke [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a Nov 21 **push** run, not a scheduled audit. First genuine scheduled capture remains [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838); failed [#44897739711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897739711) is **push**, not schedule. Push/pull_request results are excluded from scheduled-success counts.

## Latest genuine scheduled capture #333

[Run #333 / 47660304959](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47660304959), event=schedule, branch main, created 2026-12-06 14:20:57Z (22:20:57 Manila), source SHA `39c47acbabc2653debf2a04163f2211d713bf058`. All 16 capture job steps passed: research-code compile/unit verification, closed candle collection, seven-factor evaluation, compact Classic evidence, separate Lab observation, historical-only archive and four uploads.

Four artifact archives were downloaded and independently checked; ZIP CRC passed, JSON parsed and archive SHA-256 matched GitHub artifact metadata:
- Raw candles ID 15991913782, 154,036 B, SHA-256 `03120e0ebc1523f59a4fb591a00362112dcda3298a9cd5427212eb325a0d5cb5`.
- Classic forward evidence ID 15991699695, 929 B, SHA-256 `f4cd06b8b23c48fb4d43de615b447ccebc0705f81ea1d97b696621b5c4ff6ac9`.
- Historical-only candles ID 15991644354, 4,855 B, SHA-256 `bae9105d56d7bc70c63ff3b8ca02b3e5ace522641403125723e8fff17c91a9cd`.
- Liquidity Lab ID 15992615008, 724 B, SHA-256 `793dadd680f2186845f716546c2680d808f8f8d11a1956be946fe5ce9fff51c7`.

Raw closed candles 15m/30m/1h = **2,600/1,300/650**; zero duplicate timestamps, interval gaps, invalid OHLCV or negative volume. The Classic forward observation's embedded record SHA-256 independently recomputed and matched. All authorization and original-source verification flags remain false. Historical recovery is explicitly separate from forward observations.

Classic Macro-Off #333: bull/bear 15m 6/0, 30m 6/1, 1h 6/1; ADR14 **3,940.0714 USDC**, UTC-day utilization **111.5716%**. No new EMA9/21 crossover; all timeframes blocked by WEEKEND, ADR_EXHAUSTED and NO_NEW_EMA_CROSS. No hypothetical direction or risk ladder.

## Capture cadence

Across 326 intervals between 327 successful main/event=schedule captures: minimum **38.05m**, median **59.20m**, P90 **103.83m**, P95 **129.05m**, maximum **164.67m**. All 326 intervals exceeded 15 minutes; 151 exceeded 60 minutes. Latest #332→#333 run-creation gap: **55m36s**. These are run-creation intervals, not exact missed cron-slot counts. Configured cron remains `7,12,22,27,37,42,52,57 * * * *` UTC and is best-effort; the 15-minute objective remains unmet.

## Latest daily paper audit #25

[Scheduled run #25 / 47585731885](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47585731885), event=schedule, main, success. Artifact `btc-paper-audit-47585731885`, ID 15959838887, 2,959 B; freshly downloaded ZIP passed CRC and JSON parsing; SHA-256 `b06d423f37c12f078789c9f16f8f3225581263388901c51c49289fad3e17dfe5` matched metadata.

- Read records 25; duplicate observations 2.
- Ledger unique bars 15m/30m/1h: 25/25/23.
- Ledger missingClosedBars: 67/21/1.
- Coverage expected/observed/missing: 96/25/71 (15m), 48/25/23 (30m), 24/22/2 (1h). Coverage internal gaps 67/21/0; hourly leading/trailing gaps 1+1. Ledger and coverage counts have different scopes; see the JSON's window definition.
- Candidates 0, open 0, closed 0, resolved 0, unresolved 0, awaiting causal entry 0; `trades=[]`. This sparse zero-trade sample is not profitability evidence.
- Illustrative cost assumption: 7 bps one-way per side on entry plus exit notional, not measured execution. Causal first later candle-open entry; pre-observation opens excluded; uninterrupted bars required for resolution; stop-first same-bar handling; adverse stop-gap pricing; TP1 moves stop to breakeven on later bars.
- `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified`, and `profitabilityClaimAllowed` are false.
- Daily #26 is configured for 2026-12-06 15:28 UTC / 23:28 Manila and had not run at the 22:31 Manila cutoff.

## Source, parity and safeguards

Re-read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md`, `research/VERIFICATION_STATUS.md`, capture/audit workflows and current Classic source modules. Main research-safety CI passed. Macro-Off source remains EMA9/21 closed-bar crossover, 7 factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Exact original Pine parity remains blocked by authenticated reference exports and unresolved TradingView VWAP/session/ADR anchoring, higher-timeframe RSI merge, DMI/ADX initialization and ATR warmup/seed. No deterministic source/test defect was found; capture #333 tests and current-main CI passed.

Preserve Macro-On eight-factor separately (NQ1! provenance unverified) and BTC-only experimental Lab separately. No production code, schedule, Pages chart, strategy settings, credentials or permissions changed. No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claims introduced.

