# December 8, 2026 — 07:50 Manila autonomous QA

Main inspected: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Audit cutoff: 2026-12-08 07:50:20 Manila (2026-12-07 23:50:20 UTC). All four required documents were read before this refresh. `DECISIONS.md` was unchanged.

## Actions API inventory

Fetched all 10 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reports **1,068 total**; **1,000 unique** runs inspected, so 68 are outside the returned window. Event counts: **421 schedule, 338 pull_request, 241 push**. Outcomes: **990 success, 10 failure**. Failures: **7 pull_request, 3 push, 0 schedule**. No scheduled failures appear in the returned 1,000-run window.

There are **358 successful main/event=schedule** `Capture BTC research candles` executions, from first genuine scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) through #364. Across **357** consecutive intervals: minimum **38.05m**, median **59.30m**, P90 **101.58m**, P95 **128.32m**, maximum **164.67m**; **357/357** exceed 15 minutes and **168** exceed 60 minutes. Latest #363→#364 interval: **65m51s**. At cutoff, #364 (created 07:05:56 Manila) was **44m24s** old; #365 was not present. 15-minute collection objective remains unmet.

November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a **push** daily-audit smoke with two observations, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture. Push and pull_request executions are excluded from scheduled counts and prospective evidence.

## Capture #364 — actual archives

[Run #364 / 47940919518](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47940919518) is main/event=schedule, successful; all 16 capture job steps passed. Downloaded all four actual ZIPs. ZIP CRC tests passed, JSON parsed, and computed SHA-256 matched GitHub artifact metadata:

- Raw candles, artifact **16114790636**, **154,093 B**, SHA-256 `2536396dcdc04e368535e008e322ed36c6d5a8ec65fd3ea52634b9652454e751`.
- Historical-only, artifact **16113637705**, **4,805 B**, SHA-256 `d57b6f1633d7ca7118564232442758499f2e283b2dfedcf6ba5bcff54c0994db`.
- Liquidity Lab, artifact **16113917279**, **704 B**, SHA-256 `b7059a84c7ea508bac6a049dafe2197ebbfe2e63aaa414874f3e28b6b595b888`.
- Classic paper evidence, artifact **16115210069**, **906 B**, SHA-256 `2cac95a41637e417c6f5477fbb14ceacea45cf6c2e98e207c9c3b83231d2e554`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**, unique, ordered, zero interval gaps and zero invalid OHLCV/negative volume. Historical archive is separate and not prospective evidence.

Classic Macro-Off #364: bull/bear scores 15m **5/0**, 30m **5/0**, 1h **4/1**. All three show no new EMA crossover and are blocked by `OUTSIDE_EU_US_SESSION` and `NO_NEW_EMA_CROSS`. No hypothetical direction or risk ladder. `sourceVerified=false`, `originalViprasolVerified=false`.

## Scheduled daily paper audit

The 1,000-run window contains **16 successful main/event=schedule** daily audits (#7–#26). The daily workflow run-number range #7–#26 contains 20 runs, but four (#14, #16, #18, #19) were push-triggered; earlier run numbers #1–#6 were also push events. Latest actual scheduled daily audit remains [#26 / 47720147425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47720147425). **No #27 run was present by 07:50 Manila**, although the configured daily cron is 23:28 UTC / 07:28 Manila; treat this as a missing/late scheduled execution, not a completed failure, unless a later Actions record appears.

Downloaded the actual `btc-paper-audit-47720147425` ZIP (artifact **16017022981**, **2,977 B**). CRC passed, JSON parsed, SHA-256 matched metadata: `18d371c631b3cbcdd7f9fa902444c59a049913e1d00b806c87ee1a222fb0a6dc`.

JSON reports **26 read records**, **2 duplicate observations**. In the 24h window, unique bars 15m/30m/1h **26/96, 25/48, 23/24**; coverage **27.08%, 52.08%, 95.83%**, missing **70/23/1**. Ledger-specific missing bars **67/21/0**. Hypothetical candidates/open/closed/resolved **0/0/0/0**, empty trades array, all `performanceSufficient=false`. Cost assumption **7 bps one-way per side**, illustrative not measured. Replay assumptions include deduplication, causal later-candle-open entry, stop-first same-bar resolution, adverse stop-gap pricing, TP1-to-breakeven on later bars and data-gap restrictions. `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified` and `profitabilityClaimAllowed` remain false. Zero trades and incomplete observations are not profitability evidence.

## Source and safeguards

Main capture workflow retains best-effort UTC cron `7,12,22,27,37,42,52,57 * * * *`; daily audit cron is `28 23 * * *`. Classic Macro-Off remains EMA9/21, 7 factors, 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. It remains distinct from eight-factor Macro-On (NQ1! provenance gated) and BTC-only experimental Lab. Current implementation explicitly disclaims Pine session/VWAP, HTF merge, DMI/ADX and ATR parity. No deterministic production code/test defect was established. No production source, scheduler, Pages, settings, secrets, Discord, wallet or trading permissions changed.

Next: confirm whether daily #27 appears late; inspect capture #365 and daily audit #27 artifacts when available; continue Pine parity research and investigate reliable 15-minute collection. Profitability and original Pine parity remain unverified.
