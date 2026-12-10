# Verification status — December 11, 2026, 01:59 Manila

Latest detailed evidence: [capture #414 / daily audit #29](DEC11_0159_CAPTURE414_DAILY29_AUDIT.md). Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`.

## CI / Actions evidence

- Repository Actions inventory: 1,249 unique runs; 1,234 success, 15 failure. Failures are 7 pull_request and 8 push; zero schedule failures in this inventory.
- Latest capture #414 is a successful main/event=schedule run. All substantive job steps passed.
- Four capture #414 ZIP artifacts were downloaded; ZIP CRC, JSON parsing, sizes and SHA-256 metadata all matched.
- Raw observed closed bars: 15m 2,599, 30m 1,300, 1h 650; no duplicates, out-of-order timestamps, interval gaps among observed bars or invalid OHLCV. Cross-timeframe reconstruction: 1,299 complete 30m groups, 649 complete 1h groups plus one partial boundary, zero mismatches.
- 408 successful scheduled captures (#2–#414); all 407 intervals exceed 15 minutes. Median 60.17m, maximum 164.67m. Collection target unmet.
- Daily #29 is a successful main/event=schedule run. Actual audit ZIP CRC and SHA-256 verified; JSON: 17 records, zero duplicate observations, 15m/30m/1h coverage 17/96, 17/48, 16/24. Zero candidates/open/closed/resolved trades. Illustrative fee assumption 7 bps per side; performance-sufficiency and profitability flags false.

## Strategy verification

Classic Macro-Off configuration is preserved: EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. No new crossover in capture #414. Original Viprasol parity remains **unverified**: UTC VWAP/session anchoring, lower-timeframe `request.security` merge, DMI/ADX initialization and ATR warmup require independent source comparisons.

Macro-On's eight-factor/NQ1! provenance gate remains separate. Experimental BTC-only Lab remains separate. No profitability claim is authorized.

## Safety / limitations

No deterministic production code/test defect was found in the inspected successful run. No production source, workflow, scheduler, Pages, strategy setting, secret, Discord alert, wallet or trading permission changed. No paid feed or secret was introduced. Zero trades and sparse samples are not profitability evidence.

Next: verify capture #415 and daily #30 when actually run; continue no-cost collection reliability and independent Pine parity research.
