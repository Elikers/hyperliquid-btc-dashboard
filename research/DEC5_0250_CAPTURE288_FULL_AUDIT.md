# Capture #288 — Full Actions and artifact audit

**Audit cutoff:** 2026-12-05 02:50 Manila / 2026-12-04 18:50 UTC  
**Repository:** Elikers/hyperliquid-btc-dashboard  
**Main SHA:** `d458ddf1de95236e078b848e6da6a1c5119f9ce2`

## Actions provenance

All nine pages of the repository Actions endpoint returned 835 unique runs: 333 schedule, 268 push, 232 pull_request, 2 workflow_dispatch. Fifteen historical failures were 8 push and 7 pull_request; no scheduled failure appeared. Target successful main/schedule counts were 282 captures and 13 daily audits. The November 21 two-observation run #44898036259 is a push smoke, not schedule; #44897289838 is the first scheduled capture; failed #44897739711 is push.

## Capture #288

[Run #47401160562](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47401160562) was main/event=schedule/success on main SHA above. All 16 steps passed; logs report 319 tests in 0.625s.

Artifacts downloaded and checked:
| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 15878340714 | 153176 | d6cd5d078d84a5a4b098ce2989169de166f1dbd12086f8b4547c3d556725cd6e |
| Compact Classic | 15877821048 | 953 | c0c87369bcf0fdf2c183e1a453d03ffd6601e246685495331a73dc82d98c05cf |
| Liquidity Lab | 15877616228 | 738 | 398f83f44d28742717849672f26ddb8cac3329c8696a37404cf1da84dfcf229a |
| Historical-only | 15875713921 | 4904 | fe7277885acf737f7ea6880d2cf484bf108b9d620b5555adcde1ebf67afd9da8 |

All ZIP CRC checks passed. Raw archive contains eight members; JSON parsed. Compact Classic/Lab embedded record digests were independently recomputed. (Use GitHub artifact metadata as canonical digest; do not treat artifact size as evidence of market-data quality.)

Candle checks:
- 15m/30m/1h: 2,600/1,300/650 bars.
- Zero duplicate timestamps, non-step intervals or invalid OHLCV.
- 1,299 complete 30m and 649 complete 1h groups independently reconstructed from 15m; zero OHLCV/volume mismatches.

## Full capture cadence

Across 281 intervals between 282 successful main/schedule captures: min 38.867m, median 59.750m, P90 110.967m, P95 132.383m, max 164.667m; 281/281 exceed 15m and 135 exceed 60m. #287→#288 was 60.667m. This establishes poor observed run cadence, not exact missed cron slots. Cron remains best-effort.

## Daily paper archives — all 13

All 13 successful main/schedule daily artifacts (#7–#13, #15, #17, #20–#23) were downloaded. Every archive passed ZIP CRC, GitHub artifact SHA-256 and JSON parsing.

| Run | Reads | Duplicates | Missing bars 15m/30m/1h | Ledger records |
|---:|---:|---:|---:|---|
| #7 | 19 | 6 | 33/9/0 | none |
| #8 | 29 | 7 | 66/20/0 | none |
| #9 | 22 | 0 | 70/24/2 | 1 DATA_GAP |
| #10 | 23 | 0 | 71/24/1 | 2 DATA_GAP |
| #11 | 23 | 1 | 71/24/2 | 2 DATA_GAP + 1 OPEN |
| #12 | 23 | 0 | 70/24/1 | none |
| #13 | 23 | 0 | 70/24/1 | 1 legacy SL without causal entry |
| #15 | 27 | 3 | 67/21/0 | none |
| #17 | 27 | 3 | 66/20/0 | none |
| #20 | 21 | 0 | 74/27/3 | 1 DATA_GAP |
| #21 | 12 | 0 | 79/34/12 | none |
| #22 | 11 | 0 | 75/33/11 | none |
| #23 | 11 | 0 | 76/33/11 | none |

Six DATA_GAP records, one OPEN record after only two forward bars, one legacy noncausal SL, zero valid resolved causal outcomes. Every report's fee hypothesis is 7 bps per side, not measured execution. All performance sufficiency and source/Discord/automatic/profitability flags are false. Rolling windows overlap; do not sum as independent samples.

Daily #23: expected 96/48/24 bars; observed 11/11/11; total unobserved 85/37/13; internal missing 76/33/11; coverage 11.46%/22.92%/45.83%. Zero candidates/open/closed/resolved trades. Daily #24 is due Dec 5 07:28 Manila; not yet due at cutoff.

## Classic Macro-Off

#288 scores: 15m 0/7 bull, 5/7 bear; 30m 0/7 bull, 6/7 bear; 1h 1/7 bull, 5/7 bear. No new EMA9/21 crossover. ADR14 3,485.785714 USDC; UTC-day usage 123.3581% on 15m/30m and 102.0430% on 1h. All blocked by ADR_EXHAUSTED and NO_NEW_EMA_CROSS; no hypothetical direction/risk ladder.

Preserved configuration: EMA9/21, 5/7 of seven factors, ADR14, ATR14×1.5, 1R/2R/3R. Remaining Pine parity gaps: VWAP/session anchoring, request.security merge semantics, DMI/ATR initialization, daily-session ADR. Macro-On eight-factor and experimental BTC-only Lab stay separate.

## Disposition

No source defect requiring a production edit was established. Main source, cron, public Pages and all trading safeguards remain unchanged. No paid data, secrets, live Discord alerts, wallet orders, automatic trading or profitability assertion.
