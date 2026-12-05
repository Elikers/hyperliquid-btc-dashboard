# December 4, 2026 — Full Actions inventory and capture #284 audit

Audit cutoff: 2026-12-04 23:39:49 Manila (15:39:49 UTC). Repository: Elikers/hyperliquid-btc-dashboard.

## Repository

Main SHA: `d458ddf1de95236e078b848e6da6a1c5119f9ce2`. Required documents read: PROJECT_STATE.md, DECISIONS.md, HANDOFF.md, research/VERIFICATION_STATUS.md. Source inspection covered Classic Macro-Off, factors, ADR gate, risk ladder and both relevant workflow YAML files.

## Complete Actions inventory

All nine pages of the requested API endpoint were retrieved and deduplicated: 825 runs (329 schedule, 268 push, 226 pull_request, 2 workflow_dispatch). Fifteen failures: eight push and seven pull_request; zero scheduled failures. There are 278 successful main/event=schedule Capture BTC research candles runs and 13 successful main/event=schedule BTC paper research daily audit runs.

Historical provenance: #44898036259 (Nov 21) is a push smoke with two observations, not scheduled; #44897289838 is the first genuine scheduled capture; #44897739711 is a failed push, not a scheduled failure.

## Capture #284

Run [#47358395064](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47358395064) is main/event=schedule/success. All 16 job steps succeeded; 319 tests passed. Four downloaded ZIP archives passed CRC and GitHub SHA-256 digest comparison:

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| Raw candles | 153,036 | `acfd44c2efd907df688bf619e886d1bdfd4f8526719724cb70651aa39c1e4846` |
| Historical-only | 4,899 | `9e46061dda6248f096dd49ba7e872814f850e9516d0a1fd5ab9d39b13c62f523` |
| Liquidity Lab | 732 | `1e31c1d0a30dbe3e0645694a94eb2340cfc16dd21bc1350b3f9486ed6d6f84a1` |
| Classic forward | 937 | `5c34beadbc0174cedaa1499fa9e9f5f3c5d9aa32271d109d44d9e383e3d80687` |

The daily #23 JSON ZIP (2,672 bytes) also passed CRC and SHA-256: `999e4408666a72a70eb33c515201ce7760287eb0e22fd383228e6447b2b5caba`.

Raw candles: 2,600/1,300/650 for 15m/30m/1h; zero duplicate timestamps, internal step gaps or invalid OHLCV. Independent timestamp-bucketed 15m aggregation matched 1,299 complete 30m and 649 complete 1h bars with zero mismatches; incomplete leading boundaries were excluded.

## Capture cadence

Across 278 successful scheduled captures, 277 run-creation intervals: min 38.867m, median 59.750m, P90 111.833m, P95 132.983m, max 164.667m. All 277 exceed 15m; 133 exceed 60m. Latest #283→#284 interval: 64.45m. These are run-creation gaps, not exact missed-cron-slot attribution. The 15-minute collection objective remains unmet.

At cutoff, #285 was not visible about 2m49s after the 23:37 Manila-equivalent UTC opportunity; daily #24 was not visible about 11m49s after its 23:28 UTC opportunity. Both are delayed/unobserved, not failed executions.

## Daily paper audit #23

Genuine main/event=schedule/success [#47244174542](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47244174542). JSON contains 11 read/unique observations and zero duplicates. Expected/observed closed bars: 96/48/24 versus 11/11/11. Leading missing 5/2/1, internal missing 76/33/11, trailing missing 4/2/1; total unobserved 85/37/13. Coverage 11.46%/22.92%/45.83%. Zero candidates, open trades, closed trades or resolved outcomes. All performanceSufficient flags false. Fee hypothesis: 7 bps one-way per side, illustrative, not measured fills. No profitability inference is permitted.

## Classic Macro-Off

Capture #284 scores (bull/bear): 2/4 on 15m, 3/3 on 30m, 4/2 on 1h. No new EMA9/21 crossover. ADR14 3,485.785714 USDC; UTC-day ADR utilization 101.583984%. All frames blocked by ADR_EXHAUSTED and NO_NEW_EMA_CROSS; no hypothetical entry or ladder. Original configuration unchanged: EMA9/21, 7 factors/minimum 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Pine VWAP/session, HTF merging and ATR parity remain unverified. Macro-On eight-factor and experimental BTC-only Lab remain separate.

## Disposition

No deterministic source/test defect justified a production repair. No source, workflow, cron, Pages asset, original settings or trading permissions changed. No paid feeds, secrets, live Discord trading alerts, wallet orders or automatic trading. Profitability remains unverified.


## All 13 scheduled daily paper JSON artifacts

All 13 genuine scheduled daily-audit artifacts (#7–#13, #15, #17, #20–#23) were downloaded. All 13 ZIP CRC checks passed, their calculated SHA-256 hashes matched GitHub artifact metadata, and every JSON payload parsed. Every report assumes 7 bps one-way per side, illustrative only. All performanceSufficient flags remain false.

| Daily | Reads | Duplicates | Missing 15m/30m/1h | Trade ledger |
|---:|---:|---:|---:|---|
| #7 | 19 | 6 | 33/9/0 | none |
| #8 | 29 | 7 | 66/20/0 | none |
| #9 | 22 | 0 | 70/24/2 | 1 DATA_GAP |
| #10 | 23 | 0 | 71/24/1 | 2 DATA_GAP |
| #11 | 23 | 1 | 71/24/2 | 2 DATA_GAP + 1 OPEN (2 bars) |
| #12 | 23 | 0 | 70/24/1 | none |
| #13 | 23 | 0 | 70/24/1 | legacy SL without causal-entry metadata |
| #15 | 27 | 3 | 67/21/0 | none |
| #17 | 27 | 3 | 66/20/0 | none |
| #20 | 21 | 0 | 74/27/3 | 1 DATA_GAP |
| #21 | 12 | 0 | 79/34/12 | none |
| #22 | 11 | 0 | 75/33/11 | none |
| #23 | 11 | 0 | 76/33/11 | none |

The windows overlap, so duplicate observations are not independent samples. DATA_GAP and OPEN records are unresolved; the legacy SL is not causally admissible. There are no valid resolved causal outcomes in this archive set. All original-source, Discord, automatic-trading and profitability flags remain false.
