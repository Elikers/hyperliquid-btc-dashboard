# December 8, 2026 — 07:17 Manila: Capture #364 and daily audit #26

## Provenance
Capture [#364](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47940919518) is a completed successful main-branch `event=schedule` run, created 2026-12-07 23:05:56 UTC / 2026-12-08 07:05:56 Manila. Run SHA: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. All 16 job steps succeeded, including compile/unit verification, candle collection, factor evaluation and four artifact uploads.

The historical [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a **push** smoke with two observations, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture. Push and pull_request are excluded from prospective capture counts.

## Actions inventory and cadence
Fetched all ten pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub total_count **1,066**; **1,000 unique** newest runs inspected, 66 outside the returned window. Events: **421 schedule, 243 push, 336 pull_request**. Outcomes: **990 success, 10 failure**; all failures are non-scheduled (**7 pull_request, 3 push, 0 schedule**).

There are **358 successful main/event=schedule** capture runs, #2 through #364. Across 357 consecutive intervals: min **38.05m**, median **59.30m**, P90 **101.58m**, P95 **128.32m**, max **164.67m**; **357/357 exceed 15m**, and **168 exceed 60m**. Latest #363→#364 interval: **65m51s**. The configured GitHub schedule is best-effort and does not meet a 15-minute collection objective.

## Capture #364 artifact integrity
Downloaded all four actual archives. ZIP CRC passed, JSON parsed, and computed SHA-256 matched GitHub artifact metadata:

| Artifact | ID | Size | SHA-256 |
|---|---:|---:|---|
| `btc-paper-evidence-47940919518` | 16115210069 | 906 B | `2cac95a41637e417c6f5477fbb14ceacea45cf6c2e98e207c9c3b83231d2e554` |
| `btc-research-candles-47940919518` | 16114790636 | 154,093 B | `2536396dcdc04e368535e008e322ed36c6d5a8ec65fd3ea52634b9652454e751` |
| `btc-liquidity-forward-47940919518` | 16113917279 | 704 B | `b7059a84c7ea508bac6a049dafe2197ebbfe2e63aaa414874f3e28b6b595b888` |
| `btc-historical-candles-47940919518` | 16113637705 | 4,805 B | `d57b6f1633d7ca7118564232442758499f2e283b2dfedcf6ba5bcff54c0994db` |

Raw closed candle counts: 15m/30m/1h **2,600/1,300/650**. Each series is timestamp-ordered, has zero duplicate timestamps, zero interval gaps, and zero invalid OHLCV/negative-volume records. Historical-only archive is explicitly marked historical and not forward evidence.

## Classic research evidence
Capture #364 forward evidence: bull/bear scores **15m 5/0, 30m 5/0, 1h 4/1**. No new EMA9/21 crossover. All frames are blocked by `OUTSIDE_EU_US_SESSION` and `NO_NEW_EMA_CROSS`; no direction or risk ladder. ADR14 **4,046.43 USDC**, utilization **70.68%**. Macro-Off source remains seven factors, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R; Pine parity is not certified. Macro-On eight-factor and BTC-only experimental Lab remain separate.

## Daily paper audit #26
The inventory contains **16 successful main/event=schedule** daily audits (#7–#26). Four numbers in the #7–#26 range (#14, #16, #18, #19) were push-triggered and must not be counted as scheduled. No scheduled daily failure appears in the returned 1,000-run window. Daily #27 is configured for 2026-12-08 07:28 Manila and had not yet run at the 07:17 cutoff.

Downloaded actual archive `btc-paper-audit-47720147425` (artifact **16017022981**, **2,977 B**). ZIP CRC passed; JSON parsed; SHA-256 **18d371c631b3cbcdd7f9fa902444c59a049913e1d00b806c87ee1a222fb0a6dc** matched GitHub metadata.

JSON: **26 read records**, **2 duplicate observations**. Ledger unique bars: 15m/30m/1h **26/26/24**, ledger missing **67/21/0**. Separate 24h coverage: observed **26/96, 25/48, 23/24** (27.08%, 52.08%, 95.83%); missing **70/23/1**. Hypothetical candidates/open/closed/resolved **0/0/0/0**, trades array empty; all `performanceSufficient=false`. Illustrative fee hypothesis **7 bps one-way per side**, not measured execution. Replay assumptions include first observation per closed bar, deduplication, causal later-candle-open entry, stop-first same-bar handling, adverse stop-gap pricing, TP1-to-breakeven on later bars, and DATA_GAP restrictions. `originalViprasolVerified`, `profitableStrategyVerified`, `profitabilityClaimAllowed`, `discordEligible`, and `automaticTrading` are all false. Zero trades and incomplete coverage do not establish profitability.

## Safeguards and next steps
No deterministic source/test failure was established. No production code, workflow schedule, Pages, strategy settings, credentials, Discord alerts, wallet orders or trading permissions changed. Next: inspect daily #27 after its actual scheduled run, continue capture cadence monitoring, and continue independent Pine parity research (VWAP/session boundaries, HTF RSI merge, DMI/ADX initialization, ATR warmup).