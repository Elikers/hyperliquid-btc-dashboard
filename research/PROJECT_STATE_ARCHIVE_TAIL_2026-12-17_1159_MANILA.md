# Archived earlier PROJECT_STATE history


# December 7, 2026 — Captures #346–#347 and Actions audit (11:19 Manila)

Main documentation baseline: `22aa6194581bd2e2b96baf65c485e68ac62eb13a` (PR #191 was merged after its exact-head CI passed). The requested Actions API was fetched across all 10 pages: **1,000 unique runs returned of 1,017 reported total**. Returned events: **403 schedule, 315 pull_request, 282 push**; conclusions: **987 success, 13 failure**. All 13 failures in this returned window are non-scheduled (**7 pull_request, 6 push**); **zero scheduled failures**. This is a bounded 1,000-run snapshot, not a lifetime-complete inventory.

## Scheduled capture cadence

The returned window contains **341 successful main/event=schedule Capture BTC research candles runs** and 340 intervals. Run-creation intervals: minimum **38.05m**, median **59.03m**, P90 **101.58m**, P95 **128.32m**, maximum **164.67m**. All **340/340** exceed 15 minutes; **154** exceed 60 minutes. Latest:
- Capture #346 [47730983909](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47730983909), created 2026-12-07 01:44:35Z (09:44:35 Manila), main, event=schedule, success, SHA `dfc5ec79068454d1a6a1db2a0caceba61ca9d282`.
- Capture #347 [47737825909](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47737825909), created 2026-12-07 02:46:13Z (10:46:13 Manila), main, event=schedule, success, same SHA. #346→#347 gap **61m38s**; #345→#346 gap **90m38s**.

Capture #347 job completed successfully. All substantive steps passed: checkout/runtime, research-code verification, closed public candle collection, seven-factor evaluation, Classic evidence, isolated Lab, historical-only archive and four uploads.

## Capture #347 actual artifact checks

Downloaded all four actual ZIPs. ZIP CRC passed; archive sizes and SHA-256 matched GitHub artifact metadata:
- Raw candles ID 16024198014, **154,232 B**, `66b42f484ca01d113109d3adc18e58a6d66ad9e788ea4ebcfb249cb4b3d7a34a`.
- Classic evidence ID 16024553467, **959 B**, `47b11e0466e00c7cfe05d2cb79a34ebd490d5f173d8c5c1f92155ea6bd4175ec`.
- Liquidity Lab ID 16024777625, **731 B**, `c3fd55d6798a4ad6602323a022feb653c1478bc4e975cbe1907fc547b0019934`.
- Historical-only ID 16024009932, **4,819 B**, `91ce98833648c6f26e1d7a37ef7f4e95d3875f9c1f927aef78d4a39ecf454da1`.

JSON parsing passed. Raw closed bars 15m/30m/1h: **2,600/1,300/650**; zero duplicate timestamps, interval gaps or invalid OHLCV/negative volume. Cross-timeframe reconstruction: 30m **1,299** complete groups, 1h **649**, zero OHLCV mismatches. Embedded Classic and Lab record hashes independently recomputed and matched. Historical archive explicitly remains historical-only and disallows forward/profitability claims.

Classic Macro-Off evidence: 15m bull/bear **5/0**, 30m **5/1**, 1h **5/0**, denominator 7 and threshold 5. ADR14 **4,046.4286 USDC**; utilization 15m/30m **35.27%**, 1h **20.31%**. No new EMA9/21 crossover; all frames blocked by outside EU/US session, weekend and no new EMA cross. No hypothetical direction or risk ladder.

Important separation in `research_candidates.json`: `viprasolClassicMacroOff` is the seven-factor, 5/7 Classic Macro-Off output; `btcOnlyLab` is a separate experimental seven-factor model; the root eight-factor candidate path remains separately blocked by unverified NQ1! provenance. Do not conflate these outputs. All original-source, Discord and automatic-trading flags remain false.

## Daily paper audit #26

Latest completed genuine main/event=schedule daily audit remains [#26 / 47720147425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47720147425). Re-downloaded actual artifact ID 16017022981, `btc-paper-audit-47720147425`, **2,977 B**. ZIP CRC and JSON parsing passed; SHA-256 `18d371c631b3cbcdd7f9fa902444c59a049913e1d00b806c87ee1a222fb0a6dc` matched GitHub metadata.

- Read records **26**; duplicate observations **2**.
- Unique ledger bars 15m/30m/1h **26/26/24**; ledger missing bars **67/21/0**.
- Separate 24h coverage: 15m **26/96** (70 missing: 67 internal, 3 trailing); 30m **25/48** (23 missing: 2 leading, 19 internal, 2 trailing); 1h **23/24** (1 trailing). Coverage and ledger windows differ.
- Hypothetical candidates/open/closed/resolved: **0/0/0/0**; `trades=[]`; performanceSufficient false for every timeframe.
- Fee assumption: **7 bps one-way per side** on entry plus exit notional, illustrative rather than measured. Causal later-candle entry, deduplication, stop-first same-bar handling, adverse stop-gap pricing, TP1-to-breakeven on later bars and DATA_GAP resolution safeguards retained.
- Daily report's 24h schedule-health sample: **26/26 completed scheduled successes**, zero failures/incomplete, run gaps **43.38–82.15m**. Coverage 15m **27.08%**, 30m **52.08%**, 1h **95.83%**. This does not prove continuous coverage or exact missed cron slots.

Daily #27 is not due at this audit cutoff: cron `28 23 * * *` UTC corresponds to **07:28 Manila on December 8**. Do not classify it as missing or failed before that opportunity.

## Classic parity and safety

Preserve Classic Macro-Off EMA9/21 closed-bar crossover, 7 factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Pine parity remains unverified: TradingView VWAP/session anchoring, ADR day boundary, HTF RSI/security merge, DMI/ADX initialization and ATR warmup/seed still require independent source-backed comparison. Macro-On eight-factor remains separate and NQ1!-blocked; experimental BTC-only Lab remains separate. No deterministic production source/test failure found. No production source/settings, cron, Pages, secrets, paid feed, live Discord alerts, wallet orders or automatic trading changed. No profitability claim supported.


## December 7, 2026 — Capture #348 (12:00 Manila)

Main at this audit: `22aa6194581bd2e2b96baf65c485e68ac62eb13a`; PR #192's exact-head offline-tests passed and it was squash-merged as `1839ad160340b57dc54c6aa8d92ce8b0810e2c12`. Genuine scheduled capture [#348 / 47744995232](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47744995232) succeeded on main at 11:49:24 Manila. Its four actual ZIPs passed CRC/JSON checks and independently computed SHA-256 matched GitHub metadata; raw candle archive contained 2,600/1,300/650 closed bars (15m/30m/1h), no duplicate timestamps, and cross-timeframe reconstruction had zero mismatches.

The 10-page Actions inventory returned 1,000 unique runs of 1,019 total: 404 schedule, 316 pull_request, 280 push; 987 success and 13 failure. All 13 failures are non-scheduled (7 PR, 6 push). There are 342 successful main/schedule capture runs in this returned window. Across 341 intervals, median gap 59.03m, maximum 164.67m, and 341/341 exceed 15m; #347→#348 was 63m11s. The 15-minute target remains unmet. Push smoke #44898036259 (two observations) is not scheduled evidence; first genuine scheduled capture is #44897289838.

Daily #26 [47720147425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47720147425) remains the latest genuine scheduled daily paper audit. Its actual 2,977-byte JSON ZIP was re-downloaded and SHA-256/CRC/JSON verified. It reports 26 read records, 2 duplicate observations; unique ledger bars 26/26/24, ledger missing 67/21/0; separate 24h coverage 26/96, 25/48, 23/24; zero candidates/open/closed/resolved trades; illustrative 7 bps one-way-per-side cost; performance sufficiency false. Daily #27 is due Dec 8 at 07:28 Manila.

Classic Macro-Off scores bull/bear 15m 5/0, 30m 5/1, 1h 6/0; ADR14 4,046.4286 USDC, utilization 40.31%/40.31%/36.13%. No new EMA9/21 crossover; session/weekend/no-cross gates block. Preserve EMA9/21, 5/7 of seven factors, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. Original Pine parity and profitability remain unverified. No production settings, cron, Pages, credentials or permissions changed; research-only safeguards remain intact.

Full evidence and artifact digests: [research/DEC7_1200_CAPTURE348_AUDIT.md](research/DEC7_1200_CAPTURE348_AUDIT.md).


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


# December 7, 2026 — Scheduled capture #351 verification (16:08 Manila)

Current main: `df27c28aecaca82180952a4c114841c918660535`. Recent-commit search identifies this as the newest main commit at audit time. Required project documents (PROJECT_STATE.md, DECISIONS.md, HANDOFF.md, research/VERIFICATION_STATUS.md) were read before the run inspection. The commit-scoped GitHub Actions lookup returned Capture BTC research candles #351 [run 47776658974](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47776658974), **main/event=schedule/success**, plus Verify research safety #584 [run 47767719423](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47767719423), **push/success**. The push safety run is not scheduled capture evidence. Capture #351's job and all substantive steps completed successfully, including code verification, closed candle collection, factor evaluation, Classic/Lab/historical generation and four uploads.

## Capture #351 artifact integrity

All four actual artifact ZIPs were downloaded. Independent ZIP CRC tests passed, all JSON members parsed, and computed archive SHA-256 matched GitHub artifact metadata:
- Raw candles ID 16040548225, 154,130 B, `ef5a8d4843601d4549adf79418d1f7cae39aae7ecb9a0af29a50e0f28eb47c22`.
- Classic evidence ID 16041335408, 914 B, `bf62a6db1f7f1616863d2dd219a940aa615dd283c1f1bed1bf5280909bdc711c`.
- Liquidity Lab ID 16040124923, 712 B, `e1701d2c678c2dfa239d6cecff0fa52021288babf0232e00fcea28e35b0df1c2`.
- Historical-only ID 16041235756, 4,813 B, `3ca5020b84b58debcd50482b0dc5da70f42d01180512cf66f34a34e790e53e53`.

Raw closed candles 15m/30m/1h = **2,600/1,300/650**. Independent checks found zero duplicate timestamps, zero interval gaps, ordered timestamps and no invalid OHLCV/negative volume. Reconstructing higher timeframes from 15m produced **1,300 complete 30m** and **650 complete 1h** groups with zero OHLCV mismatches. The historical archive remains explicitly historical-only.

Classic Macro-Off evidence: bull/bear scores 15m **4/2**, 30m **6/0**, 1h **6/0**; ADR14 **4,046.4286 USDC**, utilization **63.9576%**. No new EMA9/21 crossover; all frames blocked by outside-session and no-new-cross restrictions. No hypothetical direction or risk ladder. Preserve EMA9/21, seven factors/5-of-7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and BTC-only Lab remain separate. Original Pine parity is not verified.

## Cadence and daily audit

Latest verified consecutive capture artifacts are #350 and #351. Artifact upload timestamps are 06:16:11–13Z for #350 and 08:01:50–55Z for #351; these are upload times, not authoritative run-creation times, so no exact execution interval is claimed from them. The repeated observed pattern remains far slower than 15-minute collection; GitHub Actions cron is best-effort and the 15-minute target remains unmet.

The latest daily paper audit confirmed by the current evidence remains #26 [run 47720147425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47720147425), main/event=schedule/success. Its actual 2,977-byte artifact ID 16017022981 remains unexpired; metadata digest is `18d371c631b3cbcdd7f9fa902444c59a049913e1d00b806c87ee1a222fb0a6dc`. Its recorded sample: 26 read records, 2 duplicate observations; ledger unique bars 26/26/24 and missing 67/21/0; separate 24h coverage 15m 26/96, 30m 25/48, 1h 23/24; candidates/open/closed/resolved 0/0/0/0; illustrative fees 7 bps one-way per side; performanceSufficient=false. The daily #27 opportunity (23:28 UTC Dec 7 / 07:28 Manila Dec 8) has not occurred at this audit cutoff. Zero trades and sparse bars are not profitability evidence.

The requested full 10-page repository-wide Actions endpoint was not available through the connected GitHub run-list action in this pass; only commit-scoped event lookups were used. Do not represent older 1,000-run totals as freshly refreshed. Historical provenance remains: #44898036259 is a Nov 21 push smoke with only two observations, while #44897289838 is the first genuine scheduled capture. No deterministic production code/test failure was identified. No strategy settings, production cron, Pages, credentials, paid feeds, live Discord alerts, wallet orders or automatic trading were changed. No profitability claim is supported.


# December 7, 2026 — Full Actions inventory and capture #351 re-audit (16:45 Manila)

Main at audit cutoff: `69f9ed982dae2f68ba2123be364dac11873d8e6e` (PR #196 merge). The latest capture remains #351 [run 47776658974](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47776658974), main/event=schedule/success, source SHA `df27c28aecaca82180952a4c114841c918660535`. Main's post-merge research-safety run #587 [47778828583](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47778828583) is **push/success**, not a scheduled capture. No #352 existed in the 1,000-run API window at 16:45 Manila; #351 was 43.4 minutes old.

## Complete Actions API page-window audit

Fetched all 10 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reports `total_count=1031`; the 1,000-item page window was deduplicated to **1,000**. Events: **408 schedule, 320 pull_request, 272 push**. Conclusions: **987 success, 13 failure**. All 13 failures are non-scheduled: **7 pull_request and 6 push**; zero scheduled failures in this returned window. Failures include the Nov 21 push daily-audit smoke #44897739711, two push historical-backtest runs, and older push/PR research-safety checks. The 31 runs outside the returned page window are not counted.

There are **345 successful main/event=schedule Capture BTC research candles** runs in the returned window, from first genuine scheduled capture #2 [44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) through #351. Across 344 intervals: min **38.05m**, median **59.18m**, P90 **102.20m**, P95 **128.32m**, max **164.67m**; **344/344** exceed 15 minutes and **158** exceed 60 minutes. Latest #350→#351 interval was **105m38s** (06:16:01Z→08:01:39Z). This definitively fails the 15-minute capture objective despite zero scheduled failures in the returned window. GitHub schedule dispatch is best-effort; no cron change was made.

The Nov 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a **push** smoke with only two observed bars, not scheduled evidence. The first genuine scheduled capture is #44897289838. The old daily audit push failure #44897739711 is likewise not a scheduled failure.

## Capture #351 actual artifact revalidation

Run #351 [47776658974](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47776658974) job `capture` and all 16 listed steps succeeded, including pre-sampling research checks, closed candle collection, factor evaluation, Classic/Lab/historical generation and all uploads. All four actual ZIPs were downloaded again; ZIP CRC passed, every JSON member parsed, and independently calculated SHA-256 matched GitHub artifact metadata:
- Raw candles ID 16040548225, **154,130 B**, `ef5a8d4843601d4549adf79418d1f7cae39aae7ecb9a0af29a50e0f28eb47c22`.
- Classic evidence ID 16041335408, **914 B**, `bf62a6db1f7f1616863d2dd219a940aa615dd283c1f1bed1bf5280909bdc711c`.
- Liquidity Lab ID 16040124923, **712 B**, `e1701d2c678c2dfa239d6cecff0fa52021288babf0232e00fcea28e35b0df1c2`.
- Historical-only ID 16041235756, **4,813 B**, `3ca5020b84b58debcd50482b0dc5da70f42d01180512cf66f34a34e790e53e53`.

Closed candles 15m/30m/1h = **2,600/1,300/650**; each timeframe has ordered timestamps, zero duplicate timestamps, zero interval gaps, no invalid OHLCV and no negative volume. Reconstructed from 15m: **1,300 complete 30m** and **650 complete 1h** groups; zero OHLCV mismatches. Historical archive remains historical-only and is not forward evidence.

Classic Macro-Off evidence: bull/bear 15m **4/2**, 30m **6/0**, 1h **6/0**; ADR14 **4,046.4286 USDC**, utilization **63.9576%**. No raw EMA9/21 crossover; all frames blocked by outside-session and no-new-cross. No hypothetical direction or risk ladder. Preserve EMA9/21, seven factors/5-of-7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and BTC-only experimental Lab remain separate. Original Pine parity is unverified.

## Latest scheduled daily paper audit #26

Full Actions inventory still identifies #26 [run 47720147425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47720147425) as latest completed main/event=schedule daily audit; 16 such scheduled audit runs are in the 1,000-run window. Actual artifact ID 16017022981, **2,977 B**, SHA-256 `18d371c631b3cbcdd7f9fa902444c59a049913e1d00b806c87ee1a222fb0a6dc`; downloaded again, ZIP CRC and JSON parsing passed and hash matches metadata.

JSON: **26 read records**, **2 duplicate observations**; unique ledger bars 15m/30m/1h **26/26/24**, ledger missing **67/21/0**. Separate 24h coverage: 15m **26/96** (70 missing: 67 internal, 3 trailing); 30m **25/48** (23 missing: 2 leading, 19 internal, 2 trailing); 1h **23/24** (1 trailing). Candidates **0**, open **0**, closed/resolved **0**, trades array empty, performanceSufficient=false. Fee assumption **7 bps one-way per side** on entry plus exit notional is illustrative, not measured. Causal later-candle entry, deduplication, stop-first same-bar, adverse stop-gap, TP1-to-breakeven and gap restrictions remain documented. No profitability inference is valid. Daily #27 is not due until **2026-12-08 07:28 Manila** (2026-12-07 23:28Z).

## Source and safety

Re-read the four required project documents and inspected main's `classic_macro_off.py`, `classic_decision.py`, `factors.py`, `adr_gate.py`, `risk_ladder.py` and `pine_parity_gate.py`. Current code retains the requested seven-factor Macro-Off denominator, 5/7 threshold, EMA9/21 new-cross gate, ADR14 and ATR-based risk ladder; exact TradingView Pine parity remains unverified due to VWAP/session anchoring, ADR day boundary, HTF RSI/security merge, DMI/ADX initialization and ATR warmup. Macro-On and Lab remain separate. No deterministic source/test defect was found; no production code, cron, Pages, source settings, permissions or secrets changed. No paid feed, live Discord alert, wallet order, automatic trading or profitability claim.


# December 7, 2026 — 18:45 Manila follow-up

Main remains `3d4bac4c849fb1614ae56d926cdd16a2f5661886`. The post-merge research-safety workflow [#47791846827](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47791846827) completed successfully on `push` for this exact main SHA. This is CI provenance, not a scheduled capture.

A fresh 10-page Actions inventory returned 1,000 unique runs (GitHub total_count 1,034): 409 schedule, 322 pull_request, 269 push; 987 success and 13 failure. No scheduled failures appear in the returned window. The latest successful main/event=schedule capture remains #352 ([47790777195](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47790777195), 2026-12-07 09:31:09Z). No #353 was present in the inventory at this audit cutoff. Latest capture artifact metadata still lists all four archives unexpired; they were downloaded again and their ZIP CRCs passed, JSON parsed, and SHA-256 values matched GitHub digests. Raw closed bars remain 2,600/1,300/650 for 15m/30m/1h with zero duplicate timestamps, interval gaps, out-of-order timestamps or invalid OHLCV. Historical recovery remains explicitly excluded from prospective observations.

The actual scheduled daily audit #26 artifact was also downloaded again and verified: 2,977 bytes; SHA-256 `18d371c631b3cbcdd7f9fa902444c59a049913e1d00b806c87ee1a222fb0a6dc`; ZIP CRC and JSON parse passed. It records 26 read records, 2 duplicate observations, unique ledger bars 26/26/24, ledger missing bars 67/21/0, and 24-hour coverage 26/96, 25/48, 23/24 (27.08%, 52.08%, 95.83%). There are zero hypothetical candidates, open trades, closed trades or resolved trades; the 7 bps one-way-per-side fee remains illustrative. All performance-sufficiency/profitability flags remain false. Daily #27 is not due until 2026-12-08 07:28 Manila.

The observed 15-minute collection target remains unmet; successful scheduled executions are widely spaced. No source defect or safe code repair was established in this pass. Classic Macro-Off settings remain EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. Original Pine parity and profitability remain unverified. No production code, cron, Pages, permissions or strategy settings changed; no paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.

# December 7, 2026 — 19:59 Manila follow-up: capture #354

Main at audit cutoff: `3d4bac4c849fb1614ae56d926cdd16a2f5661886`. Freshly fetched all ten pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100`: GitHub total_count **1,038**, 1,000 unique returned runs. Event counts: **411 schedule, 322 pull_request, 267 push**; outcomes **987 success, 13 failure**. All 13 failures are non-scheduled (7 pull_request, 6 push); none are scheduled failures in the returned window. The 38 runs outside the first 1,000 are excluded.

There are **348 successful main/event=schedule** `Capture BTC research candles` runs in the returned window, beginning with the first genuine scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). Across 347 intervals: minimum **38.05m**, median **59.18m**, P90 **102.20m**, P95 **128.32m**, maximum **164.67m**; **347/347** exceed 15 minutes and **160** exceed 60 minutes. Recent gaps: #352→#353 **76m51s**; #353→#354 **55m32s**. The 15-minute capture target remains unmet despite eight best-effort cron opportunities per hour.

## Capture #354

[Run #354 / 47812913466](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47812913466) is a completed successful **main/event=schedule** run, created 2026-12-07 11:43:32 UTC / **19:43:32 Manila**, on main SHA above. Its single capture job and all substantive steps succeeded, including compile/unit safety, public candle collection, Classic/Lab evaluation, historical-only archive generation and four uploads. At 19:59:30 Manila it was the latest scheduled capture and approximately 16 minutes old.

All four actual ZIPs were downloaded; ZIP CRC passed, all JSON parsed, and archive SHA-256 matched GitHub artifact metadata:
- Raw `btc-research-candles-47812913466`, artifact ID **16057280988**, **154,143 B**, SHA-256 `af6ce561e4cdf561027ed8314955de9009e2f61aacd4a257fee5d7fc6352b5ff`.
- Classic `btc-paper-evidence-47812913466`, ID **16057055944**, **912 B**, SHA-256 `ed2f80547148783d17bc0c6c280505e6bc5f73a9d35315580177deb82da3135f`.
- Lab `btc-liquidity-forward-47812913466`, ID **16057145587**, **721 B**, SHA-256 `3f779483de529917c0c236874c7696eea9dd39b27691fbfaf6819837c99b9573`.
- Historical-only `btc-historical-candles-47812913466`, ID **16056618147**, **4,847 B**, SHA-256 `96f6b73e62792027f26c1889ec09fbe4efaab8b6c86b3c44efa63b6f5b006de7`.

Raw closed candles 15m/30m/1h: **2,600/1,300/650**. Independent checks: zero duplicate timestamps, gaps, out-of-order timestamps or invalid OHLCV/negative volume. Cross-timeframe reconstruction from 15m: 30m **1,300 complete groups, 0 mismatches**; 1h **649 complete groups, 1 partial/non-overlap group, 0 mismatches**. Historical archive contains 96/48/24 bars but explicitly marks `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`; it is excluded from prospective evidence.

Classic Macro-Off evidence: bull/bear scores 15m **1/5**, 30m **3/3**, 1h **4/3**; denominator 7, threshold 5. ADR14 **4,046.428571 USDC**, utilization **70.6796%**. No new EMA9/21 crossover on any timeframe; no direction or risk ladder. Macro-On eight-factor remains separate and blocked by unverified NQ1! provenance; BTC-only Lab remains separate. Original Pine parity remains unverified.

## Scheduled daily audit #26

The first 1,000 runs contain **16** main/event=schedule `BTC paper research daily audit` executions, all **16 successful**, zero failures. Latest remains [#26 / 47720147425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47720147425); #27 has not executed at this cutoff. Its actual `btc-paper-audit-47720147425` ZIP (artifact ID **16017022981**, **2,977 B**) was downloaded again; CRC/JSON passed and SHA-256 `18d371c631b3cbcdd7f9fa902444c59a049913e1d00b806c87ee1a222fb0a6dc` matched GitHub metadata.

JSON: **26 read records**, **2 duplicate observations**; unique ledger bars 15m/30m/1h **26/26/24**; ledger missing **67/21/0**. Separate 24h coverage: **26/96**, **25/48**, **23/24** (27.08%, 52.08%, 95.83%); missing bars **70/23/1**. Coverage and ledger windows differ. Hypothetical candidates/open/closed/resolved: **0/0/0/0**; trades array empty; `performanceSufficient=false`. Fee hypothesis remains **7 bps one-way per side**, illustrative rather than measured execution. Stop-first same-bar, adverse stop-gap, later-candle causal entry, TP1-to-breakeven and data-gap restrictions remain documented. Zero trades and this incomplete sample are not profitability evidence.

## Source and safety

Re-inspected capture and daily-audit workflow definitions plus Classic Macro-Off source/evidence. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC (best-effort). Daily audit cron remains `28 23 * * *` UTC. Classic Macro-Off settings remain EMA9/21, 7 factors, 5/7 threshold, ADR14, ATR14×1.5, targets 1R/2R/3R. Macro-On eight-factor and experimental Lab are separate. No deterministic source/test defect was established; no production code, cron, Pages, permissions or source settings changed. Pine parity and profitability remain unverified. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


# December 7, 2026 — 21:27 Manila audit: scheduled capture #355

Current main at audit start: `ad38b459ec33ade507bbb5535b6744985bf0b230`. The four requested state/decision/handoff/verification documents were read from main before inspection. A fresh ten-page fetch of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N` returned 1,000 unique runs from GitHub `total_count=1,041`; the 41 runs outside this page window are excluded. Events: **412 schedule, 323 pull_request, 265 push**. Outcomes: **987 success, 13 failure**. Failures: 7 pull_request research-safety, 3 push research-safety, 1 push daily paper audit, 2 push historical research backtest. No scheduled failure appears in the returned 1,000-run window.

There are **349 successful main/event=schedule** `Capture BTC research candles` runs, from first genuine scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) through #355. Across 348 intervals: minimum **38.05m**, median **59.18m**, P90 **101.58m**, P95 **125.72m**, maximum **164.67m**; **348/348** exceed the 15-minute target and **161** exceed 60 minutes. Recent intervals: #351→#352 **89m30s**, #352→#353 **76m51s**, #353→#354 **55m32s**, #354→#355 **62m54s**. The current best-effort cron is not delivering a 15-minute collection service. The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push-triggered smoke with only two observations; it is not scheduled evidence.

## Capture #355

[Run #355 / 47823531551](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47823531551) is a completed **main/event=schedule** success, created **2026-12-07 12:46:26 UTC / 20:46:26 Manila**, on main SHA above. All capture steps and four uploads succeeded.

Downloaded all four actual ZIPs. Every ZIP CRC passed; JSON files parsed; actual archive SHA-256 matched GitHub artifact metadata:
- Raw candles ID **16061136304**, **154,195 B**, SHA-256 `aae6caf4c1204291009f15301399d688a4912d7d4bbaee89d7231ac92db2fad8`.
- Historical-only ID **16061096476**, **4,847 B**, SHA-256 `79c2de40c703ecb49a842827c7c7804126bfa162916f9a65b06ddbd053831550`.
- Classic evidence ID **16060881853**, **929 B**, SHA-256 `a0aedb12486390e8f7f23e6260a3e948120938c78e3a99129d5909d598d2fa17`.
- Liquidity Lab ID **16059679399**, **735 B**, SHA-256 `fc0561d9c725a8ea93c65d5702c982641150b313911d00ba92364c054cc658cc`.

Raw closed bars 15m/30m/1h: **2,600/1,300/650**. Independent checks: zero duplicate timestamps, interval gaps, out-of-order timestamps or invalid OHLCV/negative volume. Historical-only archive contains 96/48/24 bars, explicitly sets `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`, and is excluded from prospective evidence. Lab remains separate with `prospectivelyObserved=true`, `futureOutcomeKnown=false`, `researchOnly=true`.

Classic Macro-Off evidence: bull/bear scores 15m **0/7**, 30m **1/5**, 1h **4/2**; no raw EMA9/21 crossover, no direction and no risk ladder. ADR14 **4,046.428571 USDC**, utilization **70.6796%**. Source flags `originalViprasolVerified=false`, `discordEligible=false`, `automaticTrading=false`, `profitabilityClaimAllowed=false`.

## Scheduled daily paper audit

The 1,000-run window contains **16** main/event=schedule `BTC paper research daily audit` executions; all 16 succeeded. Latest is daily #26 [47720147425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47720147425). Daily #27 is not yet due at this cutoff (configured 23:28 UTC / 07:28 Manila next day); do not treat the prior push-triggered audit failure [#44897739711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897739711) as a scheduled failure.

Downloaded the actual `btc-paper-audit-47720147425` archive again: ID **16017022981**, **2,977 B**, ZIP CRC passed, JSON parsed, SHA-256 `18d371c631b3cbcdd7f9fa902444c59a049913e1d00b806c87ee1a222fb0a6dc` matched GitHub metadata. JSON: **26 read records**, **2 duplicate observations**; unique ledger bars 15m/30m/1h **26/26/24**; ledger missing **67/21/0**. Separate 24-hour coverage: **26/96**, **25/48**, **23/24** (27.08%, 52.08%, 95.83%), missing **70/23/1**; ledger and coverage windows differ. Hypothetical candidates/open/closed/resolved: **0/0/0/0**, trades array empty, `performanceSufficient=false` for all frames. Fee hypothesis **7 bps one-way per side**, illustrative and not measured execution. Replay assumptions retain first observation per closed bar, causal later-candle-open entry, stop-first same-bar resolution, adverse stop-gap pricing, TP1-to-breakeven on later bars, and data-gap restrictions. Profitability, original Pine verification, Discord and automatic-trading flags remain false. Zero trades and sparse coverage are not profitability evidence.

## Source and safety

Inspected both workflow definitions and main-branch `classic_macro_off.py`, `classic_decision.py`, `factors.py`, `adr_gate.py`, `risk_ladder.py`, `atr_reference_alignment.py` and `pine_parity_gate.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron remains `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. Original Pine parity remains unverified; independent original TradingView reference exports and VWAP/session, ADR boundary, HTF RSI/security merge, DMI/ADX and ATR warmup comparisons remain outstanding. No deterministic source/test defect was established, so no production source, cron, Pages, strategy settings, permissions or secrets were changed. No paid feeds, live Discord alerts, wallet orders or automatic trading.


# December 8, 2026 — 00:41 Manila scheduled audit refresh

Main at audit: `d432f9dbaab1804ad3024bf43d8c4c411c95ec98`. Fresh audit cutoff 2026-12-08 00:41:47 Manila (2026-12-07 16:41:47 UTC). All four required durable documents were read before inspection; `DECISIONS.md` remains unchanged.

## Actions inventory and capture cadence

Fetched all 10 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub total_count **1,051**; first 1,000 unique runs inspected, 51 outside window. Event counts: **415 schedule, 328 pull_request, 257 push**. Outcomes: **989 success, 11 failure**; all 11 failures are non-scheduled (**7 pull_request, 4 push**), with no scheduled failure in the returned window.

There are **352 successful main/event=schedule** `Capture BTC research candles` runs, from first genuine scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) through #358. Across 351 intervals: minimum **38.05m**, median **59.22m**, P90 **101.58m**, P95 **128.32m**, maximum **164.67m**; **351/351** exceed 15 minutes and **164** exceed 60 minutes. Latest #357→#358 gap **71.43m**. Capture #358 was created 2026-12-07 16:29:15 UTC / 2026-12-08 00:29:15 Manila; at cutoff it was **12m32s** old. The best-effort cron is not a reliable 15-minute collector.

The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push-triggered smoke with only two observations, not scheduled evidence. Push/pull_request runs are excluded from scheduled counts.

## Capture #358 actual artifact verification

[Run #358 / 47867037998](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47867037998) completed successfully on main SHA above, event=schedule. All 16 capture job steps succeeded, including code/test gate, collection, evaluation, forward evidence and uploads.

Downloaded all four actual ZIP archives; ZIP CRC passed, JSON parsed, and computed SHA-256 matched GitHub artifact metadata:

- Raw candles, artifact **16078974400**, **154,540 B**, SHA-256 `9a51362ddf34908395111a2b36bfcd35c144e574bcdbb40c05a212c708d4e029`.
- Historical-only, artifact **16082105048**, **4,853 B**, SHA-256 `36c47f2c8f3257ac76fcea530f026b3635c22933e28c579a2d75e0310469c1f0`.
- Liquidity Lab, artifact **16081440952**, **727 B**, SHA-256 `5fe63750e6095ebff39559b781072c76547e54d5c6a89f0a86302d673a35c023`.
- Compact paper evidence, artifact **16080551984**, **1,066 B**, SHA-256 `24c1909b9ac4f038444063e95fba940b2673fe565261fbc5b5c1f2c4ccd4438b`.

Raw closed bars 15m/30m/1h **2,600/1,300/650**, unique and ordered, zero interval gaps and zero invalid OHLCV/negative volume. Cross-timeframe reconstruction: 1,299 complete 30m groups and 649 complete 1h groups, one partial boundary each, zero mismatches. Historical archive remains explicitly historical-only and not forward evidence.

## New Classic Macro-Off event (hypothetical only)

Capture #358 differs from #357: 15m now has a raw EMA9/21 **LONG crossover**, Classic Macro-Off bull score **6/7**, bear **0/7**, threshold **5/7**, ADR14 **4,046.428571 USDC**, utilization **70.6796%**. The research-only hypothetical ladder uses entry **47,809**, ATR14×1.5 risk distance **663.1423**, stop **47,145.8577**, and targets **48,472.1423 / 49,135.2846 / 49,798.4269** (1R/2R/3R). This is not an execution or profitability claim. 30m and 1h have no new crossover. The separate BTC-only Lab also reports a LONG, but remains a distinct experimental model. Original Viprasol Pine parity remains false; VWAP/session anchoring, HTF RSI merge, DMI/ADX, ATR warmup and source-export comparison remain outstanding. Macro-On eight-factor remains separate and unchanged.

## Daily paper audit

The returned 1,000-run window contains **16** completed main/event=schedule daily-audit runs, #11–#26; all 16 succeeded. Latest is [daily #26](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47720147425). Daily #27 has not run at cutoff; configured cron is 23:28 UTC / 07:28 Manila on Dec 8.

Downloaded actual `btc-paper-audit-47720147425` archive, artifact **16017022981**, **2,977 B**; CRC passed, JSON parsed, SHA-256 `18d371c631b3cbcdd7f9fa902444c59a049913e1d00b806c87ee1a222fb0a6dc` matched metadata. JSON reports **26 read records**, **2 duplicate observations**; 24h observed unique bars **26/96 (15m), 25/48 (30m), 23/24 (1h)**; missing **70/23/1**; ledger-specific missing **67/21/0**. Hypothetical candidates/open/closed/resolved **0/0/0/0**. Fee hypothesis **7 bps one-way per side**, illustrative only. `performanceSufficient=false` all frames; originalViprasolVerified, Discord, automatic trading and profitability flags false. No inference of profitability from zero trades or incomplete observations.

## Source/safety

Re-read current capture workflow and Classic Macro-Off/decision/parity modules. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; its actual run intervals show poor delivery despite zero scheduled failures in the returned API window. No deterministic production code/test defect established; no source, cron, Pages, strategy settings or permissions changed. Classic remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


# December 8, 2026 — 01:40 Manila scheduled audit refresh

Main at audit: `d432f9dbaab1804ad3024bf43d8c4c411c95ec98`. Audit cutoff 2026-12-08 01:40:43 Manila (2026-12-07 17:40:43 UTC). All four required documents were read first; `DECISIONS.md` remains unchanged.

## Actions inventory and capture cadence

Fetched all 10 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub total_count **1,053**; 1,000 unique returned runs inspected, 53 outside this window. Events: **416 schedule, 329 pull_request, 255 push**. Outcomes: **989 success, 11 failure**; failures are non-scheduled (**7 pull_request, 4 push**), with no scheduled failure in the returned window.

There are **353 successful main/event=schedule** `Capture BTC research candles` runs in the returned window, from first genuine scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) through #359. Across 352 intervals: minimum **38.05m**, median **59.22m**, P90 **100.32m**, P95 **125.72m**, maximum **164.67m**; **352/352** exceed 15 minutes and **165** exceed 60 minutes. Latest capture #359 [47879890807](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47879890807) was created 2026-12-07 17:31:57 UTC / December 8 01:31:57 Manila, on main SHA above, event=schedule, conclusion=success. At cutoff it was 8m46s old. The 15-minute target remains unmet despite no scheduled failures.

The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke with only two observations, not scheduled evidence. Push and pull_request runs are excluded from capture counts.

## Capture #359 actual artifact integrity

Downloaded all four actual ZIP archives, tested CRC, parsed JSON and compared computed SHA-256 with GitHub artifact metadata; all passed:

- Raw candles artifact **16086403422**, **154,212 B**, SHA-256 `0dde8ff7381f3a69807fef70c0a0b6d64819fd64594ce570ab11463ad3cee0f4`.
- Historical-only artifact **16086028090**, **4,857 B**, SHA-256 `7b11d13f1c9e951bfce2263d6c3af3db406b412d6df06f9a026548f9bbaeae73`.
- Liquidity Lab artifact **16087895069**, **724 B**, SHA-256 `bdda75eabd82a1638e80178356ed77b7b771ec2bb3999640014e8e44110a9be0`.
- Classic paper evidence artifact **16087780303**, **913 B**, SHA-256 `e6333d311e90ea497b091b885b240eafc859f6a97f353c7b16a464b22f5868fa`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**; zero duplicate timestamps, out-of-order timestamps, interval gaps or invalid OHLCV. Cross-timeframe reconstruction: **1,300** complete 30m groups, **649** complete 1h groups, one partial 1h boundary, zero mismatches. Historical-only data remains excluded from prospective observations.

Classic Macro-Off #359: 15m bull/bear **2/4**, 30m **1/4**, 1h **4/2**; no new EMA9/21 crossover on any timeframe, so no hypothetical Classic direction or risk ladder. ADR14 **4,046.428571 USDC**, utilization **70.6796%**. The #358 15m LONG was a prior single-capture hypothetical event; #359 is not a new crossover and does not create a trade outcome. Macro-On remains separately blocked by unverified NQ1! input; BTC-only Lab remains experimental and separate. Original Viprasol Pine parity remains false.

## Scheduled daily paper audit

The returned 1,000-run window contains **16** completed main/event=schedule daily audits (#7–#26); all successful. Latest is daily #26 [47720147425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47720147425). Daily #27 is not yet due at cutoff; configured cron is 23:28 UTC / 07:28 Manila.

Downloaded the actual `btc-paper-audit-47720147425` archive (artifact **16017022981**, **2,977 B**); CRC passed, JSON parsed, computed SHA-256 `18d371c631b3cbcdd7f9fa902444c59a049913e1d00b806c87ee1a222fb0a6dc` matched GitHub metadata. JSON: **26 read records**, **2 duplicate observations**. 24h unique coverage: 15m **26/96** (70 missing), 30m **25/48** (23 missing), 1h **23/24** (1 missing); ledger-specific missing bars **67/21/0**. Hypothetical candidates/open/closed/resolved **0/0/0/0**. Fee hypothesis **7 bps one-way per side**, illustrative only. All timeframes have `performanceSufficient=false`; originalViprasolVerified, profitableStrategyVerified, Discord and automaticTrading remain false. Zero trades and incomplete coverage are not profitability evidence.

## Source and safety

Inspected main capture workflow and `research/classic_macro_off.py`, plus the #359 generated evidence. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC and is not a reliable 15-minute collector. Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. No deterministic production source/test failure was established; no source, cron, Pages, strategy settings, permissions or secrets changed. No paid feeds, live Discord alerts, wallet orders or automatic trading.
