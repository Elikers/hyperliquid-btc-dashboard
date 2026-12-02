# Autonomous GitHub audit — 2026-12-02 18:19 Manila / 10:19:45 UTC

## Executive result

Capture **#254** is a new, genuine successful `event=schedule` execution on `main`. Its four research archives pass ZIP CRC, GitHub artifact SHA-256, and embedded JSON digest checks. This is meaningful new prospective evidence, but not a recovery of the intended 15-minute cadence: the #253→#254 start interval was **145.62 minutes**.

No scheduled workflow failure or incomplete execution is present in the full Actions inventory. The historical failures remain confined to `push` and `pull_request` events. Daily paper audit #21 remains the latest real scheduled daily report; #22 is not due until 2026-12-02 23:28 UTC.

## Repository and CI

- Main: `6790ce8676c82e1ffdd47caa88467e10a40c9a54`; GitHub reports its signature as verified.
- PR #132 is merged. Main safety CI [#46840726758](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46840726758) is a successful **push** run on its parent main SHA, not a scheduled market capture; the project record confirms 319 tests passed.
- Capture #254 [run #46858989583](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46858989583) is `event=schedule`, branch `main`, on the current main SHA. It started 10:13:41Z, sampled at 10:13:48.400Z and completed 10:13:57Z. Its pre-sampling verification, collection, seven-factor evaluation, compact evidence, Lab, historical archive and four upload steps all succeeded (16/16 substantive job steps).
- Current capture workflow cron is `7,12,22,27,37,42,52,57 * * * *` UTC. It is best-effort scheduling, not an always-on 15-minute service. Daily audit cron is `28 23 * * *` UTC.

## Full Actions inventory

The exact requested API endpoint was paginated across seven pages: **690 runs** total.

| Event | Runs |
|---|---:|
| schedule | 292 |
| push | 245 |
| pull_request | 151 |
| workflow_dispatch | 2 |

There are **15 historical failed executions**: 8 `push` and 7 `pull_request`. There are **zero scheduled failures** and zero queued/incomplete runs in the inventory.

Target workflow classification:

| Workflow | Successful main schedule runs | Other runs |
|---|---:|---|
| Capture BTC research candles | 249/249 | 5 push |
| BTC paper research daily audit | 11/11 | 10 push (9 success, 1 failure) |

Historical reference classification was rechecked:
- [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259), 2026-11-21: successful daily-audit **push smoke**, not a scheduled audit.
- [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838), 2026-11-21: first genuine scheduled capture.

## Capture cadence

There are 249 successful main-branch scheduled capture runs and 248 adjacent start-to-start intervals. All **248/248** intervals exceed 15 minutes.

| Metric | Minutes |
|---|---:|
| Minimum | 38.87 |
| Median | 58.27 |
| P90 | 85.61 |
| P95 | 109.98 |
| Maximum | 150.03 |
| Over 60 minutes | 104 |
| Over 90 minutes | 22 |
| Over 120 minutes | 10 |

Latest intervals:
- #250→#251: 142.50m
- #251→#252: 142.50m
- #252→#253: 132.38m
- #253→#254: 145.62m

At the 10:19:45Z audit cutoff, #254 was only 6m04.6s old. The next configured opportunity was 10:22Z. A recent capture does not erase the historical cadence failure; run-start intervals are observations and do not prove exact missed cron-slot attribution.

## Capture #254 artifacts and integrity

All four non-expired artifacts were downloaded again. For every ZIP, the computed SHA-256 equals the GitHub Actions artifact metadata digest and ZIP CRC passes.

| Artifact | Artifact ID | ZIP SHA-256 |
|---|---:|---|
| `btc-historical-candles-46858989583` | 15593025834 | `2cdec74c5026be54393432d4968edbc709de9ab1cb7f18642f4be038e9288a1a` |
| `btc-research-candles-46858989583` | 15592711360 | `cf1a1e134ede42a246829630f90bc3db4a857e309209bd1779a9c6b7a7998dc8` |
| `btc-paper-evidence-46858989583` | 15592611464 | `9d7ea02978673af36e5f4803ed21554ccc90a3afde0a8f15b00673a9f83f91a9` |
| `btc-liquidity-forward-46858989583` | 15592287254 | `95b89c92280bd2463c4194453c6ef97dae513619bc18e961721c29eb89da6081` |

The compact Classic record's internal `recordSha256` recomputes to `21f92d0fad2c11e9f62e3227955dc8d6d103e34c0aaa2a86fcf073dd4a16e2ca`; the Lab record recomputes to `3f78a3d4a9128961ef1f28bde6f9a7bef696f8708292c474e4289d3d177850e6`; the historical archive's `archiveSha256` recomputes to `f0c939cef15ef6470b64e46dde13c1c25ad1ca4c43bdcb8338f0f71e2b8b2f6c`.

Raw candle quality:

| Timeframe | Closed bars | Duplicate timestamps | Internal gaps | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2,600 | 0 | 0 | 0 |
| 30m | 1,300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

Independent aggregation from 15m reproduced **1,300/1,300** complete 30m groups and **650/650** complete 1h groups, with zero OHLCV mismatches. The separate historical-only archive contains 96/48/24 bars and explicitly sets `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`; those recovered bars are not prospective observations.

The compact Classic forward record contains **one new observation per timeframe**, not a continuous forward sample. Its last observed closed bar ended 10:00Z; capture timestamp was 10:13:48.400Z.

## Independent Classic Macro-Off recomputation

A separate calculation from the downloaded #254 raw candles reproduced the repository's seven-factor research implementation:

| Timeframe | Bull | Bear | New EMA9/21 crossover | Entry |
|---|---:|---:|---|---|
| 15m | 0/7 | 5/7 | None | None |
| 30m | 1/7 | 5/7 | None | None |
| 1h | 0/7 | 5/7 | None | None |

All three records are blocked by `NO_NEW_EMA_CROSS`. The 15m bar's New York open time is 04:45 EST; 30m is 04:30 EST; 1h is 04:00 EST. The session/weekend gates do not block these bars; no new crossover is the decisive gate.

- ADR14: **3,115.142857 USDC**.
- Current UTC-day range usage: **39.580849%**.
- Independently recomputed Wilder ATR14 / ATR14×1.5:
  - 15m: 223.107397 / 334.661095 USDC
  - 30m: 327.069627 / 490.604440 USDC
  - 1h: 489.220913 / 733.831370 USDC

No entry occurred, so no 1R/2R/3R ladder was emitted. Original settings remain EMA9/21 closed-bar crossover, Macro-Off seven factors with 5/7, ADR14, ATR14×1.5, targets 1R/2R/3R and breakeven after TP1. This recomputation checks the repository's research formulas against raw bars; it is **not** independent TradingView certification. Existing parity blockers remain VWAP/session anchoring, lower-timeframe `request.security` merging, DMI/ADX and ATR initialization, ADR daily-session boundaries, and the previously recorded +0.297805 USDC screenshot stop discrepancy.

The previously revalidated private Library Pine source identity remains recorded as 64,246 bytes with SHA-256 `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`. It was not copied into the public repository or modified. Macro-On eight-factor and experimental BTC-only Lab remain separate.

## Daily paper audit and all 11 JSON archives

Daily #21 [run #46783924807](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46783924807) remains the latest completed genuine main-branch `event=schedule` daily audit. Its artifact `btc-paper-audit-46783924807` (ID 15557529030) passed ZIP CRC and GitHub SHA-256 verification. The 12 source run IDs in its 24-hour collection were individually fetched and all 12 are successful main-branch scheduled capture runs. Daily #22 is not due until 2026-12-02 23:28Z.

All eleven scheduled daily JSON artifacts were re-downloaded; **11/11** ZIP CRC and GitHub artifact SHA-256 comparisons passed.

| Report | Read records | Duplicate observations | Missing internal bars 15m/30m/1h |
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

Report #21 has 12 unique observations per timeframe, with 24-hour coverage:
- 15m: 12/96 (12.5%), 79 internal bars missing.
- 30m: 12/48 (25%), 34 internal bars missing.
- 1h: 12/24 (50%), 12 internal bars missing.

It has zero hypothetical candidates, zero open, zero closed and zero resolved trades. Across overlapping historical reports, notable records are DATA_GAP candidates, one legacy OPEN after only two observed bars (#11), a legacy SL (#13) excluded from causal performance, and one causally entered 1h SHORT followed by DATA_GAP (#20). There are **zero valid resolved causal outcomes**. Reports overlap and are not independent samples.

The cost model remains **7 bps one-way per side** on entry and exit notional: illustrative only, not measured fees, spread, slippage, funding or fills. Flags remain false: original source verified, Discord eligible, automatic trading, profitable strategy verified and profitability claim allowed. A two-bar OPEN or zero trades is not evidence of profitability.

D-014 scheduled-only provenance remains enforced for prospective paper evidence. Reports #7–#17 include historical mixed-event provenance (five push-triggered source captures among 216 distinct IDs); reports #20 and #21 are strict scheduled-only reports. The November 21 push smoke #44898036259 must not be counted as scheduled evidence.

## Failures, permissions and disposition

- No scheduled capture or scheduled daily-audit failure/incomplete run was found.
- The 15 historical failures are non-scheduled only (8 push, 7 pull_request). The one failed daily-audit push is historical and is not a scheduled failure.
- No current deterministic source/test failure justified a production repair. Capture #254's pre-sampling verification succeeded; latest main safety CI passed. No workflow, production source, Pine setting or Pages asset was changed.
- Rulesets endpoint remains empty; branch-protection GET remains HTTP 403 `Resource not accessible by integration`. An administrator-capable GitHub connection is required to enable required checks/reviews and force-push protection.
- Public Pages assets `docs/index.html` and `docs/app.js` remain untouched.

**Research-only boundary preserved:** no paid feeds, secrets, live Discord trading alerts, wallet orders, automatic trading or profitability claims.


## Post-merge verification — 2026-12-02 18:29 Manila / 10:29:04 UTC

- PR [#133](https://github.com/Elikers/hyperliquid-btc-dashboard/pull/133) merged successfully as signature-verified main commit `bcaa3c6b934f2876e001f476a22533082bfae901`. PR CI [#46861449959](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46861449959) and post-merge main push CI [#46861570436](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46861570436) both passed syntax, offline market-data/parity and no-live-alert checks. These are PR/push CI, not scheduled market captures.
- Refreshed the full Actions endpoint after merge: **692 runs** (292 schedule, 246 push, 152 pull_request, 2 workflow_dispatch). The 15 historical failures remain non-scheduled only (8 push, 7 pull_request). Capture remains 249/249 successful main scheduled runs; daily audit remains 11/11.
- At 10:29:04Z, capture #254 [#46858989583](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46858989583) remained the latest genuine scheduled capture and was 16.32m old. No #255 appeared after the 10:22Z and 10:27Z configured opportunities; 10:37Z was the next opportunity. The 15m collection objective remains unmet.
- Pages files remain unchanged: `docs/index.html` blob `1a12b4ba4811fa44beef7041a2b76fc1c63c054e`; `docs/app.js` blob `a356480ba9ff88df11e950ce9c06ae407ff57661`.
- Main branch protection remains blocked: rulesets empty; branch-protection GET HTTP 403 through the connected integration. Administrator-capable access remains required.
