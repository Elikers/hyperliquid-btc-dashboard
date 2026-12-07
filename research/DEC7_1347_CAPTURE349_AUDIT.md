# December 7, 2026 — Capture #349 verification (13:47 Manila)

## December 7, 2026 — Capture #349 and current scheduled audit (13:47 Manila)

Main at audit: `f4e8fcc516f9264222a4b078e2839b9bff480ad1`. The exact-commit Actions lookup for main returned a successful `event=schedule` Capture BTC research candles run [#349 / 47752858276](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47752858276), run number 349, plus a separate successful scheduled BTC single liquidity entry-swap historical Lab run #18. The capture job's 16 substantive steps all completed successfully, including research verification, closed-candle collection, seven-factor evaluation, Classic evidence, separate Lab observation, historical-only archive and four artifact uploads. The same commit's `push` lookup returned Verify research safety [#47752377228](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47752377228), completed successfully; this push run is not scheduled capture evidence. No failed run appeared in the current-main commit-scoped schedule/push result. This is not a fresh repository-wide paginated Actions inventory.

Capture #349 source SHA is `f4e8fcc516f9264222a4b078e2839b9bff480ad1`, main branch, event=schedule, conclusion=success. Its actual four ZIP artifacts were downloaded, CRC-tested, JSON-parsed and SHA-256 compared with GitHub artifact metadata:
- Raw `btc-research-candles-47752858276`, ID 16030811118, **154,196 B**, `48c34d61b93f024e53d103f4192c32fadb94be6c79e8b01a74235badb9f1e27b`.
- Classic `btc-paper-evidence-47752858276`, ID 16030751363, **939 B**, `28e2f98f4f1d5f8c089ff0099294be9837134c3d2b05563d4b04dfdf0d41b5fa`.
- Lab `btc-liquidity-forward-47752858276`, ID 16030706393, **730 B**, `d98b89e36ce5f5fa011fa37fda97e60d6d628f925390e4cc5cffdb6bda815ae1`.
- Historical-only `btc-historical-candles-47752858276`, ID 16030836166, **4,824 B**, `f48b3e02f540a56a4b662f544c633e7254a35db5063dc9dcfbcd1b0eff860a93`.

All four ZIP CRC checks passed; every archive hash matched its GitHub SHA-256 digest; all JSON members parsed. Raw closed candle counts 15m/30m/1h are **2,600/1,300/650**. Independent checks found zero duplicate timestamps, zero interval gaps, zero invalid OHLCV/negative volume. Reconstruction from 15m candles yielded 1,299 complete 30m groups plus one partial/non-overlap, and 649 complete 1h groups plus one partial/non-overlap; zero OHLCV mismatches. Historical archive explicitly sets historicalOnly=true and recoveredCandlesAreForwardObservations=false. Lab remains prospective research-only, futureOutcomeKnown=false, originalViprasolVerified=false, discordEligible=false and automaticTrading=false.

Capture #348 observation timestamp was 2026-12-07 03:49:30.545Z; #349 was 04:57:56.089Z, a **68m25.544s** observation interval. At the 13:47 Manila cutoff, #349 was about 49m old and no #350 was returned for the current main commit. This reinforces that the best-effort GitHub Actions schedule does not meet the 15-minute collection objective; do not infer exact missed cron slots from this single interval.

Classic Macro-Off #349 evidence: bull/bear 15m **6/0**, 30m **6/0**, 1h **5/0**; seven-factor denominator and 5/7 threshold. ADR14 **4,046.4286 USDC**, reported utilization **40.3071%** for each timeframe in this capture. No new EMA9/21 crossover; all frames blocked by outside EU/US session, weekend and no-new-cross. No hypothetical direction or risk ladder. Preserve EMA9/21, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Original Pine parity remains unverified; Macro-On eight-factor and BTC-only Lab remain separate.

Daily paper audit #26 [47720147425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47720147425) remains the latest completed genuine main/event=schedule daily audit; #27 is not due until 2026-12-08 07:28 Manila (2026-12-07 23:28Z). Its actual artifact ID 16017022981, **2,977 B**, was re-downloaded again; ZIP CRC and JSON parsing passed and SHA-256 `18d371c631b3cbcdd7f9fa902444c59a049913e1d00b806c87ee1a222fb0a6dc` matched metadata. It reports 26 read records, 2 duplicate observations; unique ledger bars 26/26/24, ledger missing 67/21/0; separate 24h coverage 15m 26/96 (70 missing), 30m 25/48 (23 missing), 1h 23/24 (1 missing). Hypothetical candidates/open/closed/resolved all **0**; `trades=[]`; performanceSufficient=false. Fee hypothesis remains illustrative 7 bps one-way per side, not measured. No profitability inference is valid.

Historical provenance remains explicit: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is the Nov 21 push smoke with only two observations, not scheduled evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture. No deterministic production code/test failure was established. No production settings, cron, Pages, credentials, paid feeds, live Discord alerts, wallet orders or automatic trading changed. No profitability claim is supported.

## Verification notes

- Exact-commit schedule lookup: Capture #349 succeeded; separate scheduled Lab run #18 succeeded.
- Exact-commit push lookup: research-safety run #47752377228 succeeded. It is a push event, not scheduled capture evidence.
- Capture job steps: all 16 substantive steps succeeded.
- Capture artifact integrity: 4/4 ZIP CRC, JSON parsing and SHA-256 metadata checks passed.
- Daily audit #26: actual JSON artifact independently re-downloaded and verified; daily #27 is not due yet.
- No production repair was warranted. The measurable unresolved issue is the 68m25.544s interval between #348 and #349, far above the 15-minute objective.
