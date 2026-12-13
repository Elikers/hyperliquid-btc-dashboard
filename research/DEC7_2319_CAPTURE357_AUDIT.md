# December 7, 2026 — 23:19 Manila capture #357 audit

# December 7, 2026 — 23:19 Manila audit refresh

Main at audit: `e4ccfc719f531ab5fe72dcb9f5c11e814efed909`. Latest successful main/event=schedule capture in the 1,000-run API window is #357 [47852303238](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47852303238), created 2026-12-07T15:17:49Z UTC / 2026-12-07 23:17:49 Manila. It ran on main at the current main SHA and completed successfully. At the 23:19 Manila cutoff it was about 1m19s old; no newer scheduled capture was present in the retrieved inventory.

## Fresh Actions API inventory

Fetched all 10 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100`. GitHub reports total_count **1047**; 1,000 unique runs were returned and deduplicated. Event counts: **414 schedule, 326 pull_request, 260 push**. Outcomes: **989 success, 11 failure**. Failures in the returned window: 11 (7 pull_request, 4 push, 0 schedule). Runs outside the first 1,000 are excluded.

There are **351 successful main/event=schedule** runs named `Capture BTC research candles` in the returned window, from the first genuine scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) through #357. Across 350 intervals, min **38.05m**, median **59.21m**, max **164.67m**; **350/350** exceed 15 minutes and **163** exceed 60 minutes. The eight best-effort UTC cron opportunities are not a reliable 15-minute collection service.

The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push-triggered smoke with only two observations, not scheduled evidence. Push and pull_request runs are never counted as prospective scheduled captures.

## Capture #357 artifact integrity

All four actual ZIP archives were downloaded. ZIP CRC tests passed, JSON files parsed, and calculated SHA-256 matched GitHub artifact metadata:

- Raw candles artifact ID **16072374875**, **154,138 B**, SHA-256 `d65705c19f8f444f007e2a8aa8d1ed0c8ee0baa48aff503d8c4659eaea48f9d3`.
- Historical-only artifact ID **16074672233**, **4,827 B**, SHA-256 `76bef1a073aa2fbf4546b9a6e836d233aed7e0187e210884175d3c9152fbde8d`.
- Liquidity Lab artifact ID **16072729322**, **722 B**, SHA-256 `a058292879e065f47482f56685fe831654fb29f00f0a0ffef894c0fcf0c5abf1`.
- Classic evidence artifact ID **16072679415**, **902 B**, SHA-256 `dce4b38c0fc9405facd5d443900ec9c1ef90a52e0c84fc3c34bb13618b45e8ff`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**; zero duplicate timestamps, interval gaps, out-of-order timestamps or invalid OHLCV. Independent 15m reconstruction matched **1,299/1,300** complete 30m groups and **649/650** complete 1h groups, with zero OHLCV mismatches; one partial/non-overlap boundary per higher timeframe. Historical-only archive is explicitly excluded from prospective evidence.

Classic Macro-Off forward evidence: 15m bull/bear **4/3**, 30m **1/6**, 1h **1/5**; no new EMA9/21 crossover, so no candidate or risk ladder. ADR14 **4,046.4286 USDC**, utilization **70.6796%**. The separate Macro-On evidence remains distinct and unverified; Lab remains experimental.

## Scheduled daily paper audit #26

[Run #26 / 47720147425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47720147425) is a completed main/event=schedule success. Its actual `btc-paper-audit-47720147425` archive ID **16017022981**, **2,977 B**, SHA-256 `18d371c631b3cbcdd7f9fa902444c59a049913e1d00b806c87ee1a222fb0a6dc`, was downloaded again; ZIP CRC, JSON parsing and digest comparison passed.

- 26 read records; 2 duplicate observations.
- Unique coverage: 15m **26/96** (70 missing), 30m **25/48** (23 missing), 1h **23/24** (1 missing); coverage **27.08% / 52.08% / 95.83%**. Ledger-specific missing bars **67/21/0** because ledger and 24h coverage windows differ.
- Hypothetical candidates **0**, open **0**, closed/resolved **0**, trades array empty; `performanceSufficient=false` for all frames.
- Illustrative cost: **7 bps one-way per side**, not measured execution. Replay assumptions include causal later-candle-open entry, first capture per closed bar, stop-first same-bar resolution, adverse stop-gap pricing, TP1-to-breakeven on later bars and data-gap restrictions.
- All profitability, original-source verification, Discord and automatic-trading flags are false. No candidates/zero trades are not profitability evidence.

The returned window contains **16** successful main/event=schedule daily audits; latest is #26. Daily #27 has not yet reached its configured 23:28 UTC / 07:28 Manila schedule at this audit cutoff.

## Source, parity and safety

Re-read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md` and `research/VERIFICATION_STATUS.md`. Inspected capture and daily-audit workflows plus Classic Macro-Off, decision, ADR14, ATR14 and Pine parity modules. Macro-Off baseline remains EMA9/21, 7 factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and BTC-only Lab remain separate. Pine parity remains unverified pending independent original TradingView reference exports and VWAP/session, ADR-boundary, HTF RSI, DMI/ADX and ATR warmup comparisons. No deterministic source/test failure was established; no production settings, cron, Pages or permissions changed. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.

---

