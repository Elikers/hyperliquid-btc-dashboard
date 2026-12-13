# December 5, 2026 — Capture #304 and complete Actions audit

**Audit cutoff:** 2026-12-05 20:16 Manila / 12:16 UTC  
**Main SHA:** `d458ddf1de95236e078b848e6da6a1c5119f9ce2`

## Actions inventory and provenance

Retrieved all nine populated pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100`, deduplicated by run ID: **884 runs** (353 schedule, 268 push, 261 pull_request, 2 workflow_dispatch). There are 15 historical failures: 8 push and 7 pull_request; no scheduled failures in this inventory.

- Capture BTC research candles: 298 successful main/event=schedule runs.
- BTC paper research daily audit: 14 successful main/event=schedule runs.
- November 21 #44898036259 is a push smoke; first scheduled capture #44897289838 is distinct.

## Capture #304

[Run #47514615984](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47514615984) is main/event=schedule/success. All 16 steps succeeded. The job log confirms 319 tests passed in 0.613s.

Four artifacts were downloaded and independently checked:

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw research candles | 15930297137 | 153,774 | `403507380477b23efc561d17f4ddfed8fb26bc5a0696d2d07a1d0297a0dbfdcb` |
| Historical-only candles | 15930112545 | 4,980 | `ca71e9664b5b0084bdd12d07988c19f4842d5222feb3b470a360ce8dae1ee25b` |
| Classic forward evidence | 15930072660 | 931 | `e119babe2bd63a9a730ec2fa72183ae4c94528999fd297a834b96c22d8647eaa` |
| Liquidity Lab | 15930481802 | 729 | `166e739e6f1c4778162fd218700d11659b3df36d075ef012be8eb560cd5056be` |

All four ZIP archives passed CRC, SHA-256 matched GitHub artifact metadata, and all JSON members parsed.

Raw closed candles: 2,600/1,300/650 for 15m/30m/1h. Independent checks found zero duplicate timestamps, gaps or invalid OHLCV. Cross-timeframe reconstruction passed with 1,299 complete 30m and 649 complete 1h groups, zero mismatches, one partial/non-overlapping group per aggregate timeframe.

## Collection cadence

Across 297 intervals between 298 successful scheduled captures:

- Minimum 38.87m; median 59.80m; P90 106.53m; P95 132.38m; maximum 164.67m.
- 297/297 intervals exceed 15m; 144 exceed 60m.
- Latest #303→#304 interval: 56.95m.
- Latest observed #304 was created 11:28:10Z; no #305 appeared in the 12:16Z inventory.

Configured cron is `7,12,22,27,37,42,52,57 * * * *` UTC, best effort. These are run-creation gaps, not exact missed cron-slot counts. The 15-minute target remains unmet.

## Scheduled daily paper audit

All 14 genuine successful main/event=schedule archives (#7–#13, #15, #17, #20–#24) were freshly downloaded. All 14/14 passed ZIP CRC, SHA-256 metadata comparison and JSON parsing.

Latest daily #24 [run #47453259950](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47453259950):

| Timeframe | Expected | Observed | Missing | Coverage |
|---|---:|---:|---:|---:|
| 15m | 96 | 21 | 75 | 21.88% |
| 30m | 48 | 21 | 27 | 43.75% |
| 1h | 24 | 20 | 4 | 83.33% |

21 read records, zero duplicates, zero candidates, zero open trades, zero closed trades and zero resolved outcomes. The fee assumption is 7 bps one-way per side, illustrative rather than measured. All performance-sufficiency, original-parity, Discord, automatic-trading and profitability flags are false.

Across the 14 overlapping rolling reports: 20 duplicate observations within reports; six DATA_GAP records; one OPEN record (only two forward bars); one legacy SL without verified causal-entry metadata; zero verified resolved causal outcomes. Do not sum overlapping windows as independent samples.

## Classic Macro-Off and model separation

Capture #304 Macro-Off scores:

| Timeframe | Bull | Bear | New EMA9/21 cross |
|---|---:|---:|---|
| 15m | 0/7 | 6/7 | None |
| 30m | 2/7 | 5/7 | None |
| 1h | 1/7 | 6/7 | None |

ADR14 = 3,988 USDC; UTC-day ADR utilization = 100.8776%. All timeframes were blocked by WEEKEND, ADR_EXHAUSTED and NO_NEW_EMA_CROSS. No hypothetical entry or 1R/2R/3R ladder was emitted.

The capture's separate Macro-On eight-factor object is blocked by unverified NQ1!/TradingView provenance. BTC-only Lab remains separate. The source-supported Classic Macro-Off settings remain EMA9/21, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Exact Pine VWAP/session alignment, lower-timeframe merging and ATR parity remain unverified.

## Disposition

No production source/test defect was found: 319 tests pass. Main source, workflows, cron, Pages assets and strategy settings were not changed. Daily #25 is not yet due (2026-12-05 23:28Z / Dec 6 07:28 Manila).

No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claims were introduced.
