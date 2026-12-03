# Autonomous BTC dashboard audit — 2026-12-03 14:35 Manila

## Repository and Actions

Main is `3c071c6faa9dccb2d853bd789adced550a5209bc` (GitHub signature valid); PR #151 merged. PR #152 remains open and mergeable. Main branch protection is disabled (`protected=false`).

The Actions API was paginated across eight pages: 753 runs (305 schedule, 264 push, 182 pull_request, 2 dispatch). Fifteen historical failures: 8 push and 7 PR; zero scheduled failures. Target workflows: 258 successful main/schedule captures and 12 successful main/schedule daily audits. Capture push successes: 5; daily push successes: 9 and push failures: 1. A push/PR success is never counted as scheduled evidence.

November 21 references: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is push smoke (two observations only); [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is first genuine scheduled capture; [#44897739711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897739711) is failed push.

## Capture #263 and cadence

[Run #47041517496](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47041517496) is main / schedule / success, created 05:17:43Z and completed 05:18:07Z. No #264 by 06:35:52Z; #263 is 77.75 minutes old. Ten cron opportunities elapsed since #263; five 15m closes have elapsed after the newest sampled bar close (05:14:59.999Z). The next cron opportunity is 06:37Z. Absence is a severe freshness gap, not by itself a classified scheduled failure.

Across 257 intervals: min 38.867m, median 59.000m, P90 101.583m, P95 128.317m, max 157.000m; 257/257 exceed 15m and 113 exceed 60m. Latest interval #262→#263 is 129.05m. Exact missed cron slots are not proven.

All four #263 archives were downloaded and passed ZIP CRC plus SHA-256 comparison with GitHub metadata:

| Archive | Artifact ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 15688338945 | 152,258 | `66d156d97f5cf45213fc66722ec73321cc71b7c8abd68aa8dd4baa9c08aba9b7` |
| Classic forward | 15687654827 | 932 | `f783f2e9f68bed1ec6e8c972f86f3dfedf0631269c71ffe7a3fb78ce5ef5cd42` |
| Historical only | 15688765256 | 4,683 | `95acb082ba5420065a1c8b1f0faa8495269dcd584f229bc478a27b6bcc88b0d9` |
| Liquidity Lab | 15688358991 | 724 | `e5d848bd8e70f7db5c410396df34241d5058716173f00284fa3f6fcd8cac1c6f` |

Raw bars 15m/30m/1h: 2,600/1,300/650. Zero duplicate timestamps, internal step gaps or invalid OHLCV. Independent 15m aggregation matched 1,299 complete 30m and 649 complete 1h groups with zero OHLCV/trade-count mismatches; two boundary groups in each higher timeframe were partial and excluded. Historical lookback is not prospective sample size.

## Daily paper audit archives

All 12 scheduled reports (#7–#13, #15, #17, #20–#22) were downloaded, CRC checked, SHA-256 matched against GitHub metadata and JSON parsed. No truncated archive. Latest is daily #22 [run #47010463293], a genuine main/schedule success. #23 is due 23:28Z Dec 3 / 07:28 Manila Dec 4; not overdue.

| Run | Reads | Duplicates | Missing bars 15m/30m/1h | Trade records |
|---:|---:|---:|---:|---:|
| #7 | 19 | 6 | 33/9/0 | 0 |
| #8 | 29 | 7 | 66/20/0 | 0 |
| #9 | 22 | 0 | 70/24/2 | 1 |
| #10 | 23 | 0 | 71/24/1 | 2 |
| #11 | 23 | 1 | 71/24/2 | 3 |
| #12 | 23 | 0 | 70/24/1 | 0 |
| #13 | 23 | 0 | 70/24/1 | 1 |
| #15 | 27 | 3 | 67/21/0 | 0 |
| #17 | 27 | 3 | 66/20/0 | 0 |
| #20 | 21 | 0 | 74/27/3 | 1 |
| #21 | 12 | 0 | 79/34/12 | 0 |
| #22 | 11 | 0 | 75/33/11 | 0 |

Across overlapping reports there are eight payload trade records: six DATA_GAP, one OPEN after only two forward bars, and one legacy SL without causal-entry metadata. Reports overlap and must not be summed as independent trades. There are no valid resolved causal outcomes and no sufficient sample. All reports use illustrative 7 bps one-way-per-side cost, not measured fills. All source-verification, Discord, automatic-trading and profitability flags remain false.

Daily #22 detail: 11 unique observed bars per timeframe versus 96/48/24 expected; internal missing 75/33/11; coverage 11.46%/22.92%/45.83%; zero candidates/open/closed/resolved trades; performanceSufficient=false.

## Classic Macro-Off independent reproduction

From #263 raw bars: bull 0/7, bear 6/7 on 15m, 30m and 1h; no EMA9/21 crossover. ADR14 = 3,047.142857 USDC; current UTC-day range 1,149 USDC = 37.707454% ADR. Independently recomputed Wilder ATR14: 202.374133 / 295.528277 / 448.732514; ATR×1.5: 303.561199 / 443.292415 / 673.098770 USDC (15m/30m/1h). No entry or risk ladder.

Original Macro-Off rules remain EMA9/21 closed-bar crossover, seven factors with 5/7 minimum, ADR14, ATR14×1.5, 1R/2R/3R and breakeven after TP1. Macro-On eight-factor and BTC-only experimental Lab remain separate. No original Pine settings changed. Exact Pine parity remains unverified (VWAP anchor, lower-timeframe security merge, indicator warmup and session boundaries).

## Disposition

Inspected capture/daily workflows and Classic factor, decision, ADR and risk modules. No deterministic source/test defect justified a production edit. The public Pages chart and strategy settings remain untouched. No paid feeds, secrets, live alerts, wallet orders, automatic trading or profitability claims were introduced.
