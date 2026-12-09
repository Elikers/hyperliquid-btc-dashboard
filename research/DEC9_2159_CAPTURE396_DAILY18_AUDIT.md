# December 9, 2026 — 21:59 Manila: capture #396 and daily archive verification

## Scope and provenance

Audited production main 759bf4d563b9e8b079cff65b416ad4d3a75213e1. Read PROJECT_STATE.md, DECISIONS.md, HANDOFF.md, and research/VERIFICATION_STATUS.md, then inspected source, both production workflows, all Actions run pages, and artifact metadata. This is a documentation-only evidence update on PR #203; production main, source, schedule, Pages and trading permissions are unchanged.

## Complete Actions inventory

Fetched all 12 pages of GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N: 1,186/1,186 unique runs. Events: 461 schedule, 416 pull_request, 307 push, 2 workflow_dispatch. Outcomes: 1,171 success, 15 failure. All 15 failures are non-scheduled (7 pull_request, 8 push); no scheduled failure appears in the inventory.

Historical provenance:
- [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine event=schedule capture.
- [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke, not scheduled evidence; its two observations are not a performance sample.

## Capture schedule

There are 390 successful main/event=schedule runs of Capture BTC research candles, run numbers #2–#396 (five push-triggered executions are separate). All 390 scheduled executions succeeded. Across 389 consecutive scheduled intervals: minimum 38.05 min, median 59.80 min, P90 101.58 min, P95 125.72 min, maximum 164.67 min; 389/389 exceed 15 minutes and 190 exceed 60 minutes. Latest #395→#396 interval: 93m20s.

Latest [capture #396](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48313984551) completed successfully on main, event=schedule, SHA 759bf4d563b9e8b079cff65b416ad4d3a75213e1, created 2026-12-09 13:35:27 UTC / 21:35:27 Manila. All 16 job steps passed, including compile/unit tests, public candle collection, seven-factor evaluation and four artifact uploads. GitHub cron remains best-effort; the 15-minute collection objective is unmet.

## Capture #396 actual archive integrity

Downloaded all four actual ZIP artifacts. All passed ZIP CRC, JSON parsing, byte-size comparison and SHA-256 comparison with GitHub artifact metadata:

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 16289502560 | 154,134 | 87ae8b2bf8dc748df001c4fd6d51d0fc26b1908e4b5b22f4538fadbb3e0ed656 |
| Paper evidence | 16289442653 | 918 | 5e8cba0a9da72c477e3ad7749bc08944807d02d6a194566b545311271b8e6735 |
| Historical-only | 16289392818 | 4,695 | 33d5ad3c7ee09e8fdb04773839458267d68497340d7dd0cfda63fba2a228b85a |
| Liquidity Lab | 16289158009 | 725 | 5367516d7344c2e27c0446a045361e2d4e66fb37d76a5d3ead8af9b1147cc562 |

Raw closed bars: 15m/30m/1h 2,600/1,300/650, each ordered and unique, with zero interval gaps and zero invalid OHLCV/negative volume. Rebuilt 30m from 15m: 1,300/1,300 exact matches. Rebuilt 1h: 649 exact matches, with two partial 15m boundary buckets (one leading, one trailing); zero mismatches among complete groups. Historical-only recovery contains 96/48/24 bars and is explicitly not forward evidence.

Classic Macro-Off #396: 15m 7/7 bull, 30m 7/7 bull, 1h 6/7 bull; no new EMA9/21 crossover on any timeframe, so no hypothetical entry or risk ladder. ADR14 3,916.14 USDC; ADR utilization 15m/30m 77.70%, 1h 73.52%. Compact evidence keeps original Viprasol verification, Discord eligibility and automatic trading false.

## Daily paper audit — all genuine scheduled archives

The Actions inventory contains 18 successful main/event=schedule daily audits: #7–#13, #15, #17, #20–#28. Run numbers #14, #16, #18 and #19 are push-triggered and excluded. All 18 actual btc-paper-audit ZIPs were downloaded and independently checked; 18/18 passed CRC, JSON, byte-size and SHA-256 checks against GitHub artifact metadata. No scheduled daily-audit failure was found. Failed push-triggered daily smoke #44897739711 is not a scheduled failure.

Across overlapping 24-hour snapshots: 385 read-record appearances, 25 duplicate-observation appearances, 12 trade-record appearances (9 DATA_GAP, 2 SL, 1 OPEN). Missing-bar appearances: 1,234 15m / 435 30m / 54 1h. These are overlapping appearances, not unique missing bars or independent samples. All 18 reports assume 7 bps one-way per side; this is illustrative, not measured execution cost. All 18 keep performance sufficiency, profitability, original Viprasol verification, Discord eligibility and automatic trading false.

Latest [scheduled daily #28](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48195253198), artifact btc-paper-audit-48195253198 (ID 16232692305), also passed CRC/JSON/size/SHA-256. It reports 22 read records, zero duplicate observations, and 15m/30m/1h coverage 22/96 (22.92%), 22/48 (45.83%), 22/24 (91.67%); missing bars 69/24/1. It records a 15m LONG unresolved DATA_GAP after one forward bar and a 1h SHORT SL after two forward bars: gross -1R, illustrative net -1.0732236R. This tiny two-bar resolution is not performance evidence. Daily #29 is not yet due at this cutoff; configured schedule is 23:28 UTC / 07:28 Manila.

## Source and safeguards

Reviewed .github/workflows/btc-forward-capture.yml, .github/workflows/btc-paper-audit.yml, research/classic_macro_off.py, research/classic_decision.py, research/capture_public_btc.py, research/forward_observation.py, and research/risk_ladder.py. Classic Macro-Off remains EMA9/21, 7 factors with 5/7 threshold, ADR14, ATR14×1.5, and 1R/2R/3R. Macro-On remains a separate eight-factor path gated by verified NQ1! provenance; experimental BTC Lab remains separate. Session/weekend/ADR gates remain present. Original Pine parity remains unverified, including VWAP/session boundaries, HTF RSI/security merging, DMI/ADX initialization and ATR warmup.

No reproducible current-main source/test failure was found: capture #396's 16 steps passed. No speculative production code or scheduler change was made. No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading, or profitability claims were introduced.

## Next checkpoint

1. Verify exact-head CI for this documentation update on PR #203.
2. Inspect capture #397 and its actual artifacts.
3. Inspect daily #29 after its scheduled execution.
4. Continue investigating reliable 15-minute collection and independent Classic Macro-Off Pine parity.
