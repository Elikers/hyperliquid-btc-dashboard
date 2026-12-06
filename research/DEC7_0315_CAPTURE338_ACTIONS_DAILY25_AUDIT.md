# December 7, 2026 — Capture #338 and refreshed Actions audit

Audited at 2026-12-07 03:15 Manila (19:15 UTC). Main before this documentation update: `c8b63b30e3d96b8a3af6bcbec39f4896f545a30f`. Previous documentation correction PR #183 was merged as `c8b63b30e3d96b8a3af6bcbec39f4896f545a30f`; its exact-head offline-tests check [#47682053378](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47682053378) passed.

## Complete Actions inventory
Fetched all 10 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`, deduplicated by run ID: **988 unique executions**. Events: **391 schedule, 290 push, 305 pull_request, 2 workflow_dispatch**. **15 failures**: 8 push and 7 pull_request; **0 scheduled failures**. Successful main/event=schedule workflows: **332 Capture BTC research candles**, 15 BTC paper research daily audits, 15 historical-only audits, 15 single-liquidity historical Lab runs and 14 prospective liquidity Lab ledger runs.

The two-observation smoke [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a Nov 21 **push** run, not scheduled evidence. First genuine scheduled capture remains [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). Failed [#44897739711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897739711) is **push**, not schedule.

## Latest scheduled capture #338
[Run #338 / 47684468512](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47684468512), event=schedule, branch main, created 2026-12-06 18:18:50Z (Dec 7 02:18:50 Manila), SHA `769ed9a1d45441a4c5483896b288bfa169d6bc50`. All 16 job steps passed, including research-code verification, closed candle collection, seven-factor evaluation, Classic forward evidence, separate Lab observation, historical-only archive and four uploads.

Four downloaded archives passed ZIP CRC and JSON parsing; archive SHA-256 exactly matched GitHub artifact metadata:
- Raw candles ID 16002266916, 154,074 B, `42bc9b963abcc9ea66b57cbf9b6d8384a06a97e4b69da99bc9a6ff5ce4f097ac`.
- Historical-only ID 16001698110, 4,839 B, `dab33ac0e354bb78298aead50c08d34d23325afdb68d5533ccb3dda0a3689fde`.
- Liquidity Lab ID 16001668245, 724 B, `e0fb6a458c0d8f13d2b7b40556e6fb0b678658aeb6ccd1cc7f888c5a27d10b26`.
- Classic evidence ID 16001533530, 929 B, `2dfd946cc6f90caa55c3909e91415459a5d75349ffee8653dee4355a00861113`.

Raw closed candles 15m/30m/1h = **2,600/1,300/650**; zero duplicate timestamps, interval gaps, invalid OHLCV or negative volume. Independent 15m-to-30m/hour aggregation found one unmatched boundary group in each larger timeframe and zero OHLCV mismatches among matched groups. Classic, Lab and historical embedded SHA-256 values independently recomputed and matched. Historical recovery is marked historical-only and excluded from forward observations. All research/authorization flags remain false.

Classic Macro-Off #338: bull/bear 15m 4/2, 30m 6/0, 1h 6/0; ADR14 3,940.0714 USDC, utilization 111.5716%. No raw EMA9/21 crossover; blocked by weekend, ADR exhaustion and no new crossover. No hypothetical direction or risk ladder. Preserve EMA9/21, 5/7 of seven factors, ADR14, ATR14×1.5 and 1R/2R/3R. Original Pine parity remains unverified. Macro-On eight-factor and BTC-only experimental Lab remain separate.

## Capture cadence
Across 331 intervals between 332 successful main/event=schedule captures: minimum **38.05m**, median **59.03m**, P90 **102.20m**, P95 **129.05m**, maximum **164.67m**. All 331 exceeded 15 minutes; 151 exceeded 60 minutes. Latest #337→#338 run-creation gap: **51m09s**. These are run-creation intervals, not exact missed-cron-slot counts. No later capture was present in the complete inventory at the 03:15 Manila cutoff. The 15-minute objective remains unmet; configured cron is best-effort.

## Daily paper audit #25
Latest genuine scheduled daily audit remains [#25 / 47585731885](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47585731885), event=schedule, main, success. Artifact `btc-paper-audit-47585731885`, ID 15959838887, 2,959 B; freshly downloaded ZIP passed CRC and JSON parsing; SHA-256 `b06d423f37c12f078789c9f16f8f3225581263388901c51c49289fad3e17dfe5` matched metadata.

- Read records 25; duplicate observations 2.
- Ledger unique bars 15m/30m/1h: 25/25/23; ledger missingClosedBars 67/21/1.
- Coverage expected/observed/missing: 96/25/71 (15m), 48/25/23 (30m), 24/22/2 (1h); coverage internal gaps 67/21/0. Hourly ledger and coverage scopes differ; coverage's two missing hourly bars are leading/trailing, not internal.
- Hypothetical candidates 0; open 0; closed 0; resolved 0; trades empty. Sparse observations and zero trades are not profitability evidence.
- Illustrative cost: 7 bps one-way per side on entry plus exit notional, not measured execution. First later observed candle-open entry; pre-observation opens excluded; uninterrupted bars required for resolution; stop-first same-bar handling; adverse stop-gap pricing; TP1 moves stop to breakeven on later bars.
- Performance, original-source and authorization flags remain false.

Daily workflow cron is `28 23 * * *` UTC = **07:28 Manila**. Daily #26 was not yet due at 03:15 Manila on Dec 7; no absence/failure is claimed. Check only after the scheduled time and classify by event=schedule.

## Source/parity and safeguards
Current workflow files and Classic source/test modules were reviewed. Capture #338's complete job passed. No deterministic source/test defect identified. Original Pine parity remains unverified pending authenticated reference exports and resolution of VWAP/session anchoring, ADR boundaries, higher-timeframe RSI merge, DMI/ADX initialization and ATR warmup. No strategy inputs were tuned.

No production code, capture/daily cron, Pages chart, credentials or trading permissions changed. No paid feeds, secrets, live Discord trade alerts, wallet orders, automatic trading or profitability claims.