# Capture #319 and daily paper audit #25 — 2026-12-06 08:23 Manila

## Actions inventory

All ten pages of the repository Actions API returned 927 unique runs: 371 schedule, 276 push, 278 pull_request, 2 workflow_dispatch. Fifteen failures are 8 push and 7 pull_request; zero scheduled failures. Successful main/event=schedule counts: 313 captures and 15 daily audits. Provenance references: push smoke [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259), first scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838), failed push [#44897739711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897739711).

## Capture #319

[Run #47587074451](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47587074451) is main/event=schedule/success on main SHA `122942843c58ab0a48b1a5ad4f7c86c6912e8fd7`. All 16 steps passed.

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 15960354531 | 154,056 | `bf1488e80c9dc2434d1961cd5ebc1d4723d1d190737e850e2adc05c4ca90f456` |
| Historical-only | 15960753895 | 4,899 | `13b4aff299acb93f15f068d06525af0c32baaff73c7bc73bf02b4ce4d32c278f` |
| Classic evidence | 15960254732 | 980 | `8b14b6bd58b469840c175e7d94dcd31f003f7776ffcdbab68e39907316066923` |
| Liquidity Lab | 15960738704 | 729 | `905408c226f7b7da56a7e315661cf41306f69e701436b866dd525c3f10bbc411` |

All four archives passed ZIP CRC, JSON parsing and GitHub artifact SHA-256 checks. Embedded forward checksums matched. Raw 15m/30m/1h counts 2,600/1,300/650; zero duplicate timestamps, internal gaps or invalid OHLCV. Independent 15m aggregation: 1,299 complete 30m groups + one partial, 649 complete 1h groups + one partial; zero mismatches.

## Capture cadence

Across 312 intervals between 313 successful scheduled main captures: min 38.05m, median 59.58m, P90 104.02m, P95 131.52m, max 164.67m; all 312 exceeded 15m and 147 exceeded 60m. #318→#319 49.98m. Configured eight best-effort UTC opportunities/hour do not deliver a 15m service.

## Daily #25

[Run #47585731885](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47585731885) is main/event=schedule/success. Artifact ID 15959838887, 2,959 bytes, SHA-256 `b06d423f37c12f078789c9f16f8f3225581263388901c51c49289fad3e17dfe5`; ZIP CRC and JSON parse passed.

- 25 read records; 2 duplicate observations.
- Unique closed bars 15m/30m/1h: 25/25/23.
- Full-window missing bars: 71/23/2 of 96/48/24 expected; internal missing: 67/21/0. Artifact `evidence.missingClosedBars` separately reports 67/21/1; do not conflate field definitions.
- No candidates, open trades, closed trades or resolved outcomes; empty trades array.
- Illustrative fees 7 bps one-way per side; not measured.
- All performance/profitability/authorization flags false.
- Rolling schedule subreport: 192 configured opportunities, 25 observed runs, 25 successes, zero failures/incomplete, largest gap 91.57m, 13.02% run/opportunity ratio.

## Classic Macro-Off

Scores bull/bear: 15m 2/4, 30m 1/4, 1h 1/5; threshold 5/7. No EMA9/21 crossover. ADR14 3,940.07 USDC and 9.64% used for 15m UTC date; 3,988 USDC and 128.86% for 30m/1h prior UTC date. Blocked by outside session, weekend and no new crossover; 30m/1h also ADR exhausted. No risk ladder.

Keep original EMA9/21, 5/7 seven factors, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor (NQ1! unverified) and experimental BTC-only Lab remain separate. Pine VWAP/session, confirmation RSI merge, DMI/ADX, ATR initialization and ADR session parity remain unverified.

No paid feeds, secrets, Discord alerts, wallet orders, auto-trading or profitability claims. Zero trades and the two-observation push smoke are not profitability evidence.
