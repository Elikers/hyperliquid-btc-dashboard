# Capture #315 — full Actions and artifact audit

Audit cutoff: 2026-12-06 05:18 Manila / 2026-12-05 21:18:26 UTC  
Main SHA: `ca40a8317cfef5e21934911863d568d2e93ef68a`

## Actions inventory

All 10 pages of the repository Actions runs endpoint were retrieved: 913 unique runs (364 schedule, 274 push, 273 pull_request, 2 workflow_dispatch). Fifteen failures are classified: eight push and seven pull_request; none were scheduled failures. Target scheduled successes: 309 captures and 14 daily paper audits.

November 21 references: daily smoke #44898036259 was push-only and contained two observations; first scheduled capture #44897289838 is the correct scheduled provenance. Failed #44897739711 was also push-only.

## Capture #315

[Run #47569987604](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47569987604) is main/event=schedule/success, all 16 steps successful.

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 15954090786 | 153,811 | `cb331ad463562836ae5a2d23cc368eccde03b8f004bc65ec614561a0cc2afd18` |
| Historical-only | 15953871351 | 4,904 | `2274f20cc6acad9aea001df38cc3d24f952f62264d03d18c492bfd300c1b1c8e` |
| Classic evidence | 15954125483 | 901 | `7c7e65789d0b6d42efc4ae839ba82e7a200e8f19699fb29c687d843dbdd8ecbb` |
| Liquidity Lab | 15954230608 | 708 | `fac18f0abe62f17b3870c457f744d2d5f0ba9fc51344601daf85eba3658b7726` |

All four ZIP CRCs passed; all JSON members parsed; archive hashes matched GitHub artifact digests. Both forward-record embedded checksums matched independently.

Raw 15m/30m/1h counts are 2,600/1,300/650. Duplicate timestamps: zero. Internal interval gaps: zero. Invalid OHLCV: zero. Independently aggregating the 15m source reconstructed all 1,300 30m and 650 1h bars with zero OHLCV or trade-count mismatches.

## Cadence

Across 308 intervals between 309 successful main/schedule captures: min 38.867m, median 59.750m, P90 104.300m, P95 131.517m, max 164.667m. All 308 intervals exceeded 15 minutes; 147 exceeded 60 minutes. Latest #314→#315 was 49.950m. Run-creation intervals are not exact missed-cron-slot evidence. The eight-opportunity/hour cron is best-effort; the 15-minute objective is unmet.

## Daily paper audit

Latest genuine scheduled daily is #24 [run #47453259950](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47453259950). #25 is scheduled 2026-12-05 23:28Z / Dec 6 07:28 Manila and was not yet due.

Artifact `btc-paper-audit-47453259950`, ID 15903032136, 2,866 bytes, was freshly downloaded. ZIP CRC passed, JSON parsed, and SHA-256 matched GitHub metadata: `74c7d26c94b241be84ada6b839e63c4ea2f51ee31be6011d57ae6b62fe14d7b6`.

| Metric | 15m | 30m | 1h |
|---|---:|---:|---:|
| Expected bars | 96 | 48 | 24 |
| Observed unique | 21 | 21 | 20 |
| Full-window missing | 75 | 27 | 4 |
| Internal missing | 72 | 26 | 2 |

Read records: 21; duplicate observations: 0; candidates/open/closed/resolved trades: 0. Across 14 scheduled daily archives previously verified, the known records include six DATA_GAP, one OPEN after only two forward bars, and one legacy SL without verified causal entry/fill metadata. Overlapping 24h reports are not independent samples. Fees are an illustrative 7 bps one-way per side. All performance and profitability authorization flags remain false.

## Classic Macro-Off

#315 seven-factor bull/bear scores: 15m 0/5, 30m 1/5, 1h 1/5. No new EMA9/21 crossover. ADR14 3,988 USDC; UTC-day utilization 128.8616%. WEEKEND, ADR_EXHAUSTED and NO_NEW_EMA_CROSS blocked all timeframes; no hypothetical direction or risk ladder.

Source settings remain EMA9/21, Macro-Off seven factors at 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Exact Pine parity is not certified: VWAP anchor/session, confirmation RSI security merge, DMI/ADX and ATR initialization, and ADR session boundaries remain open. Macro-On eight-factor and BTC-only Lab remain separate. No source change was justified.

No paid feeds, secrets, live alerts, wallet orders, automatic trading, Pages changes or profitability claims.
