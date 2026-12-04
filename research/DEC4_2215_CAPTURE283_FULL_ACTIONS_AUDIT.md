# December 4, 2026 22:15 Manila — Capture #283 full Actions audit

## Provenance and inventory
Main SHA: `d458ddf1de95236e078b848e6da6a1c5119f9ce2`.
The repository-wide Actions endpoint was fetched and paginated across nine pages (822 unique runs): 328 schedule, 268 push, 224 pull_request, 2 workflow_dispatch. Fifteen failures: eight push and seven pull_request; zero scheduled failures. Target workflow successes: 277 scheduled captures and 13 scheduled daily paper audits.

Historical references: #44898036259 is a November 21 push smoke with only two observations; #44897289838 is the first genuine scheduled capture. #44897739711 is a failed push. Push and pull_request executions are not scheduled evidence.

## Capture #283
[Run #47347156214](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47347156214), main/event=schedule/success, created 2026-12-04 13:47:00 UTC, completed 13:47:14 UTC. All 16 job steps passed.

All four artifacts were downloaded. Each ZIP passed CRC and each independently calculated SHA-256 matched GitHub artifact metadata:
- Raw candles, 153,038 bytes: `55b17ec16da410238d01d1178c02b7ad0f0871d498177a1a3dd109def04ba938`
- Historical-only, 4,905 bytes: `bc449e70607d0f730286e236738d7d2e520577fe6ad1903008a831a55c9cdedf`
- Classic forward, 937 bytes: `d1f8ab1b56baced2dc3c1387a8fc9c69f5fe1ea48dad719c4b98164998c486ad`
- Liquidity Lab, 735 bytes: `79389fe83f6d8d33b3c26094db5a8995344883123a74d82bec670925c4572ccf`

Classic and Lab embedded record checksums independently matched. Raw closed candle counts: 15m 2,600; 30m 1,300; 1h 650. Each timeframe has zero duplicate timestamps, non-step intervals or invalid OHLCV. Historical-only data is not prospective evidence.

## Cadence
All 276 intervals between 277 successful scheduled captures exceed 15 minutes: min 38.867m, median 59.75m, P90 111.833m, P95 132.983m, max 164.667m; 132 intervals exceed 60m. Latest #282 to #283 is 82.317m. These are run-creation intervals, not proof of exact missed cron slots. #284 was not present at 14:15 UTC; the 14:12 opportunity had passed only three minutes earlier, so classify as delayed/unobserved, not failed.

## Daily paper audit #23
[Run #47244174542](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47244174542), genuine main/event=schedule/success. Artifact `btc-paper-audit-47244174542`, 2,672 bytes, ZIP CRC passed, SHA-256 matched GitHub metadata: `999e4408666a72a70eb33c515201ce7760287eb0e22fd383228e6447b2b5caba`. JSON parsed.

11 read records; zero duplicate observations. Expected closed bars 96/48/24, observed 11/11/11. Total unobserved 85/37/13, comprising leading 5/2/1, internal 76/33/11 and trailing 4/2/1. Coverage 11.46%/22.92%/45.83%. Candidates/open/closed/resolved trades all zero; all performanceSufficient flags false. Fee hypothesis 7 bps per side, not measured. No profitability inference.

Daily #24 due 2026-12-04 23:28 UTC / 2026-12-05 07:28 Manila, not yet due at audit cutoff.

## Classic Macro-Off
Compact record checksum verified. Bull/bear scores: 15m 6/0, 30m 4/1, 1h 5/2. No EMA9/21 crossover. ADR14 3,485.785714 USDC; UTC-day ADR utilization 101.583984%. All frames blocked by ADR_EXHAUSTED and NO_NEW_EMA_CROSS. No entry or risk ladder.

Preserved source configuration: EMA9/21, seven factors/minimum 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Inspected Classic factor, ADR, ATR/risk and causal ledger source. UTC VWAP/session anchoring, Pine HTF merging and ATR initialization parity remain uncertified. Macro-On eight-factor and experimental BTC-only Lab remain separate.

No deterministic source/test defect justified production changes. No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claim introduced.
