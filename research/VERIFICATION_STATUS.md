# Verification status — December 11, 2026, 04:59 Manila

Latest detailed evidence: [capture #416 / daily audit #29](DEC11_0459_CAPTURE416_DAILY29_AUDIT.md). Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`.

## CI / Actions evidence

- Full inventory: 1,253 unique; 1,238 success, 15 failure; 485 schedule, 459 pull_request, 307 push, 2 dispatch. Failures: 7 pull_request, 8 push, zero schedule.
- Latest genuine scheduled capture #416: [run 48637407970](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48637407970). Four actual archives passed ZIP CRC, JSON parsing, byte-size and SHA-256 metadata verification.
- Raw closed bars 15m/30m/1h: 2,600/1,300/650; unique, ordered, no interval gaps, invalid OHLCV or negative volume.
- 410 successful scheduled captures (#2–#416); all 409 intervals exceed 15m, median 60.25m, max 164.67m. Collection target unmet.
- Latest scheduled daily audit #29: actual JSON verified; 17 read records, zero duplicates; 24h coverage 17/96, 17/48, 16/24; 79/31/8 unobserved bars; zero candidates/open/closed/resolved; 7 bps per-side illustrative fee; performanceSufficient false.
- Daily #30 not yet present at cutoff; expected 07:28 Manila Dec 11.

## Strategy verification

Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Capture #416 had no new crossover; ADR14 3,982.50 USDC, utilization 81.7326%. Macro-On eight-factor and experimental BTC Lab remain separate. Original Viprasol Pine parity remains **unverified**: VWAP/session anchoring, HTF RSI/security merge, DMI/ADX initialization, ATR warmup and independent reference comparisons remain outstanding.

## Safety

No production source/workflow/cron/Pages/settings changes. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Sparse samples and zero trades are not profitability evidence.

---

# Verification status — December 11, 2026, 02:59 Manila

Latest detailed evidence: [capture #415 / daily audits #28–#29](DEC11_0259_CAPTURE415_DAILY29_AUDIT.md). Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`.

## CI / Actions evidence

- Complete Actions inventory: 1,251 unique runs; 1,236 success, 15 failure. Events: 484 schedule, 458 pull_request, 307 push, 2 dispatch. Failures: 7 pull_request and 8 push; zero schedule failures.
- Latest capture #415 is a successful main/event=schedule run. All 16 job steps passed.
- Four actual capture #415 ZIPs downloaded; ZIP CRC, JSON parsing, sizes and SHA-256 metadata all matched.
- Raw closed bars: 15m 2,600, 30m 1,300, 1h 650; zero duplicate timestamps, out-of-order timestamps, observed interval gaps or invalid OHLCV.
- 409 successful scheduled captures (#2–#415); all 408 intervals exceed 15 minutes. Median 60.25m, maximum 164.67m. Collection target unmet.
- Daily #29 actual JSON: 17 records, zero duplicate observations; coverage 17/96, 17/48, 16/24; missing 77/30/7; zero candidates/open/closed/resolved. 7 bps per-side illustrative fee; performance flags false.
- Daily #28 actual JSON: 22 records, zero duplicates; missing 69/24/1. One 15m DATA_GAP and one resolved 1h SHORT SL, gross -1R, illustrative net -1.0732R. No performance sufficiency.

## Strategy verification

Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Capture #415 had no new crossover; ADR14 3,982.50 USDC, utilization 81.7326%. Original Viprasol parity remains **unverified**: UTC VWAP/session anchoring, lower-timeframe `request.security` merge, DMI/ADX initialization, ATR warmup and signal-level comparisons require independent original-source references.

Macro-On eight-factor/NQ1! provenance gate remains separate. Experimental BTC-only Lab remains separate. No profitability claim is authorized.

## Safety / limitations

No deterministic production source/test defect was established. No production source, workflow, scheduler, Pages, strategy setting, secret, Discord alert, wallet or trading permission changed. No paid feed or secret was introduced. Sparse observations, zero trades and the single hypothetical stop do not establish profitability.

Next: verify capture #416 and daily #30 when actually run; continue no-cost collection reliability and independent Pine parity research.
