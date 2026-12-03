# December 3, 2026 20:06 Manila — hourly verification refresh

## Repository and CI
- Read PROJECT_STATE.md, DECISIONS.md, HANDOFF.md and research/VERIFICATION_STATUS.md before inspecting current state.
- Current main: `ba0fd5e8e0742c01d11f6d9435544348eb761771`; GitHub reports its commit signature valid. PR #153 and PR #154 are merged; PR #155 remains open.
- PR #155 head `4003bc726e0a557a29ec197da6f3b9bf02dd1382` has successful pull_request CI [#47091040282](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47091040282). Main push CI [#47087377983](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47087377983) also succeeded. This is CI, not a scheduled capture.
- Repository-wide Actions API was fetched across eight pages: 764 runs total: 307 schedule, 266 push, 189 pull_request, 2 workflow_dispatch. Fifteen failures: 8 push, 7 pull_request, zero schedule failures.
- Exact target filter (workflow name + event=schedule + branch=main): 260/260 successful capture runs and 12/12 successful daily paper-audit runs; no failed or incomplete target scheduled executions in the returned inventory.

## Capture cadence
- Latest genuine capture remains [#265](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47086120886), main/event=schedule/success, created 2026-12-03 10:26:49Z and completed 10:27:17Z. At 12:06:53Z it was 99m36s old; no #266 was present.
- Across 259 successive main/schedule capture intervals: min 38.867m, median 59.033m, P90 103.833m, P95 131.517m, max 164.667m; 259/259 exceed 15m and 115 exceed 60m. Latest #264→#265 interval is 164.667m. These are observed run-creation intervals, not exact attribution of missed cron slots. GitHub Actions cron remains best-effort.
- Capture workflow remains eight best-effort opportunities/hour at :07,:12,:22,:27,:37,:42,:52,:57 UTC; no workflow or cron changes made.

## Capture #265 artifact recheck
- Re-downloaded all four artifacts. ZIP CRC and SHA-256 matched GitHub metadata 4/4:
  - historical-only 15709521080, 4,750 B, `4fe19163782f2de63f67c2cb925bc33171c40b9a39e88e89776a782666326766`
  - raw candles 15708902433, 152,420 B, `0ed505eeeb870582ba18d48ab67c58b69ff38b8687635864dc6fa50f85088bc0`
  - Classic forward 15708717737, 925 B, `674bb6a1b27576f9e5548e8e4d24698c0f541107dfcb6a49c7955304bbcacd21`
  - Lab forward 15707739158, 729 B, `cef0249a7206a91e064e6e43f1c2c9351e15a98627a5337fcc7cc093cc56b231`
- Raw candle integrity: 2,600/1,300/650 bars for 15m/30m/1h; zero duplicate timestamps, internal step gaps or invalid OHLCV. Independent embedded record checksums for Classic and Lab matched. Historical recovery remains explicitly excluded from prospective evidence.

## Daily paper audit #22
- Latest genuine daily remains [#22](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47010463293), main/event=schedule/success. Its artifact 15675045120 was re-downloaded; ZIP CRC and GitHub SHA-256 matched; JSON parsed successfully.
- 11 reads, zero duplicate observations; observed 11/11/11 of expected 96/48/24; missing 75/33/11; coverage 11.46%/22.92%/45.83%.
- Zero candidates, open trades, closed trades or resolved outcomes; all performanceSufficient flags false. 7 bps one-way-per-side is an illustrative cost assumption, not measured execution. No trades means no performance sample, not profitability.
- Schedule-health payload reports 11 successful scheduled runs, zero failures/incomplete in its 24h sample, largest run-creation gap 145.62m; exact missed cron slots are not verified. Daily #23 is due 2026-12-03 23:28Z / 2026-12-04 07:28 Manila, not yet due at this audit cutoff.

## Provenance and Classic Macro-Off
- [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a successful **push** daily smoke, not schedule; its two observed bars are not a performance sample. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine **scheduled** capture.
- Independently checked current factors, Classic decision, ADR and risk-ladder source. #265 Classic Macro-Off: bull/bear scores 1/6 (15m), 0/7 (30m), 0/7 (1h); no EMA9/21 crossover. ADR14 3,047.142857 USDC; current UTC range 7,738 USDC (253.942804% ADR). Wilder ATR14×1.5: 1,115.145620 / 1,168.917950 / 1,375.812635 USDC (15m/30m/1h). No entry, so no 1R/2R/3R ladder.
- Original EMA9/21, seven-factor 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R configuration remain unchanged. Macro-On eight-factor remains separate and unverified; BTC-only Lab remains isolated. Public Pages dashboard preserved.
- No deterministic production defect found; no source/workflow changes. No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claim introduced.

## Next checks
1. Verify a new main/event=schedule capture only when it actually appears; keep measuring run gaps and unique forward coverage.
2. Verify daily #23 only after its 23:28Z scheduled opportunity.
3. Continue independent Classic Macro-Off parity work without changing the baseline; keep Macro-On and Lab separate.
4. Keep all live execution and alert permissions disabled.
