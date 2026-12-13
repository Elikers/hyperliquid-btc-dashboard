# Dec 2, 2026 — 13:33 Manila autonomous BTC research audit

Cutoff: **2026-12-02 05:33:14 UTC**. Repository: [Elikers/hyperliquid-btc-dashboard](https://github.com/Elikers/hyperliquid-btc-dashboard).

## Repository and CI

- Current main: [62235d92c6217d984dd4edb67f5a1c22e656b9a7](https://github.com/Elikers/hyperliquid-btc-dashboard/commit/62235d92c6217d984dd4edb67f5a1c22e656b9a7), signature verified.
- PR [#126](https://github.com/Elikers/hyperliquid-btc-dashboard/pull/126) merged at 05:27:15Z. Post-merge main CI [#46817221924](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46817221924) is an event=push run, completed successfully and logged **319 tests, OK**. This is not a scheduled capture.
- Actions inventory: **673** runs across seven pages. Capture: **246/246** successful main event=schedule runs. Daily paper audit: **11/11** successful main event=schedule runs. Neither target workflow has a scheduled failure or incomplete execution. All 15 historical failures are non-scheduled (8 push, 7 pull_request).
- Reference classification: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is the Nov 21 push smoke; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

## Capture reliability

Latest genuine scheduled capture remains [#251 / #46802113802](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46802113802):
- Main branch, event=schedule; started 03:22:42Z, snapshot 03:22:49.605Z, completed 03:22:57Z.
- At cutoff, run-start age **130.53 minutes**; snapshot age **130.41 minutes**.
- #252 is absent. Seventeen configured cron instants elapsed after #251. Exact skipped slots are not verified; this is an observation gap, not a recorded failed scheduled execution.
- Cron: 7,12,22,27,37,42,52,57 UTC — eight best-effort opportunities/hour, not a 15-minute service guarantee.

Across 245 adjacent scheduled-capture run-start intervals: minimum **38.87m**, median **58.07m**, p90 **84.73m**, p95 **103.83m**, maximum **150.03m**; **245/245** exceed 15m, 101 exceed 60m, 19 exceed 90m and 7 exceed 120m.

The capture job passed 16/16 steps and its log reports 319 tests passed. The capture workflow source uses a five-minute timeout, a non-cancelling concurrency group, public Hyperliquid candleSnapshot calls and a frozen capture timestamp. No deterministic source or test failure was found, so no production/workflow repair was justified.

## Capture #251 artifact integrity

All four archives were freshly downloaded. ZIP CRC and SHA-256 matched GitHub artifact metadata; embedded JSON digests were independently recomputed.

| Artifact | ID | SHA-256 |
|---|---:|---|
| Raw candles | 15567595077 | 088ec414f9383af5aef1a7c5b4b90f3192f831a0239d8a5d5a63d8696bfa7e4c |
| Liquidity Lab | 15567181039 | f4790420f38a22efe150745c411cff25de72a955b28d75dbb9ba65c465635488 |
| Classic forward | 15566851469 | 03a822210d36283aef5e473edf65d297a6432064cb9e452c73e1df4321f2a346 |
| Historical-only | 15566574644 | f4fd75a265cd4c76bd99b9001e29bba60c43651559625fc49dbe1a7d4f677d95 |

Raw closed candles: 2,600 / 1,300 / 650 for 15m / 30m / 1h, zero duplicate timestamps, internal gaps or invalid OHLCV. Independent reconstruction matched 1,299 complete 30m and 649 complete 1h groups with zero OHLCV mismatches; each higher timeframe has one bounded-lookback partial leading group. These are historical lookback bars, not prospective sample size.

Embedded digests:
- Classic forward record: 14a46faa893f8dee9b1b7fa43f81a35fc4a8c9a189435650e5d8b76797ab1318.
- Liquidity Lab record: 30faece1280b6e503b8169a2e63fc294689b151c871e2d9ccc206380ea4fcff9.
- Historical archive: 15515fa65e688753b7a92c362d1d70b906113294c21ba90be69b11e1809af929.

## Daily paper audit artifacts

Daily #21 is [run 46783924807](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46783924807), a genuine scheduled success delayed about 94m14s from the configured Dec 1 23:28Z cron. It started 01:02:14Z and completed 01:02:39Z on Dec 2. Its job passed all steps and logged 319 tests, OK. Artifact 15557529030, **btc-paper-audit-46783924807**, passed ZIP CRC and SHA-256:
`1d8675853619898c19d31277687a0b1baccacf73c1bbf76e498405deb7c50d37`.

All 11 genuine scheduled daily JSON archives were freshly downloaded and verified. Summary: records / duplicates / missing internal 15m-30m-1h bars.

| Report | Records | Duplicates | Missing 15m/30m/1h |
|---|---:|---:|---|
| #7 | 19 | 6 | 33/9/0 |
| #8 | 29 | 7 | 66/20/0 |
| #9 | 22 | 0 | 70/24/2 |
| #10 | 23 | 0 | 71/24/1 |
| #11 | 23 | 1 | 71/24/2 |
| #12 | 23 | 0 | 70/24/1 |
| #13 | 23 | 0 | 70/24/1 |
| #15 | 27 | 3 | 67/21/0 |
| #17 | 27 | 3 | 66/20/0 |
| #20 | 21 | 0 | 74/27/3 |
| #21 | 12 | 0 | 79/34/12 |

The #21 report has 12 unique observations on each timeframe, 24-hour coverage 12/96 (15m), 12/48 (30m), 12/24 (1h), and zero hypothetical candidates, open trades, closed trades or resolved outcomes. Its 12 source run IDs were individually matched against the Actions inventory as successful main-branch event=schedule capture runs. Daily #22 is not due until 2026-12-02 23:28Z.

Older reports #7–#17 remain mixed-event: 216 distinct source capture IDs include five successful push runs (44895884495, 44956151280, 44959978832, 44966844586, 46232902907). Reports #20 and #21 are strict scheduled-only; push artifacts must not be counted as scheduled evidence.

Historical trade rows are overlapping, not independent:
- Six DATA_GAP records across reports; report #20 has a causal 1h SHORT entry with one forward bar observed, then DATA_GAP.
- One legacy OPEN after two observed bars in #11; it is not a resolved outcome.
- One legacy SL in #13 is noncausal because the exit candle opened before first observation; exclude it from resolved performance.
- #21 has no candidate. Across the verified rolling reports there are **zero valid resolved causal outcomes**.

The assumed fee is **7 bps one-way per side** on entry plus exit notional. It is illustrative, not measured execution cost. All original-source verification, Discord eligibility, automatic trading, profitable-strategy verification and profitability-claim flags remain false. Zero trades is not profitability evidence.

## Independent Classic Macro-Off reproduction

Original Library Pine v6 source: 64,246 bytes, SHA-256 `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`. The source settings were not changed.

Independent calculations on capture #251 matched the archived research output:

| Timeframe | Bull | Bear | New EMA9/21 crossover |
|---|---:|---:|---|
| 15m | 1/7 | 6/7 | No |
| 30m | 2/7 | 5/7 | No |
| 1h | 1/7 | 4/7 | No |

All three bars were outside the configured New York Europe/US windows. ADR14 = **3,115.142857 USDC**; UTC-day range use = **17.5915%**. ATR14 = **225.821603 / 312.631256 / 485.083207**, with ATR×1.5 = **338.732404 / 468.946885 / 727.624810** for 15m / 30m / 1h. No entry or risk ladder was generated.

Classic Macro-Off remains EMA9/21 closed-bar crossover, seven technical factors with 5/7, RSI14 confirmation, ADR14, ATR14×1.5 and 1R/2R/3R. The independent implementation is reproducible but not certified TradingView parity. Remaining gaps: VWAP anchor/session semantics, lower-timeframe request.security merging, DMI/ADX and ATR initialization, and ADR daily-session boundaries. Macro-On eight-factor and experimental Lab remain separate.

## Permission and safety

- Main branch protection remains unverified through this integration: rulesets endpoint is empty; branch-protection GET returns HTTP 403 Resource not accessible by integration. An administrator-capable GitHub connection is required.
- Pages chart and original source settings remain unchanged.
- No paid feed, secret, live Discord alert, wallet order or automatic trading was introduced.
- Profitability remains unproven.
