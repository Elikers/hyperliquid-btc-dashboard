# December 8, 2026 — 02:58 Manila audit refresh

Main: `d432f9dbaab1804ad3024bf43d8c4c411c95ec98`. Fresh cutoff: 2026-12-08 02:58 Manila (2026-12-07 18:58 UTC). Current main documents still carry the 00:10 audit; this refresh is being added to the existing open PR #202 branch, not directly to main.

## Actions API inventory

Fetched all 10 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reports **1,055** total; **1,000 unique** runs inspected and **55** fall outside this returned window. Event counts: **417 schedule, 330 pull_request, 253 push**. Outcomes: **989 success, 11 failure**. All 11 failures are non-scheduled: **7 pull_request, 4 push, 0 schedule**. No scheduled failure appears in the returned window.

There are **354 successful main/event=schedule** `Capture BTC research candles` executions, from first genuine scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) through #360. Across **353** consecutive intervals: minimum **38.05m**, median **59.26m**, P90 **101.58m**, P95 **128.32m**, maximum **164.67m**; **353/353** exceed 15 minutes and **165** exceed 60 minutes. Latest #359→#360 interval is **58m22s**. The 15-minute objective remains unmet; GitHub cron is best-effort.

November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a **push** smoke with only two observations, not scheduled evidence. #44897289838 is the first actual schedule capture. Push and pull_request runs are excluded from prospective capture counts.

## Capture #360 actual artifact verification

[Run #360 / 47891402847](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47891402847) completed successfully on **main**, **event=schedule**, SHA `d432f9dbaab1804ad3024bf43d8c4c411c95ec98`, at 2026-12-07 18:30:19 UTC / 2026-12-08 02:30:19 Manila.

Downloaded all four actual ZIPs. All ZIP CRC checks passed, JSON parsed, and computed SHA-256 matched GitHub artifact metadata:

- Raw candles `btc-research-candles-47891402847`, artifact **16091462782**, **154,491 B**, SHA-256 `03b6709351327e1e2d59df7a380002226527bd2ade7e97aef49fa16a07b8e897`.
- Historical-only `btc-historical-candles-47891402847`, **16092965523**, **4,847 B**, SHA-256 `224032e9c30b57d7c3a9c54f80f0333ca43514286d31b6bfbc1a4db6e7bdd2df`.
- Liquidity Lab `btc-liquidity-forward-47891402847`, **16091793483**, **724 B**, SHA-256 `3d64878fd1cffc5dbd8a83958ea59f31cea70ade7449be8863a33bc8f3343056`.
- Compact paper evidence `btc-paper-evidence-47891402847`, **16091577592**, **1,059 B**, SHA-256 `b5400b2993b46218c8b83f123e54e6951cb166a946c4fbcdb9d33318e079e12c`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**, each with unique ordered timestamps, zero interval gaps, and zero invalid OHLCV/negative volume. Cross-timeframe reconstruction: 30m **1,300 complete groups**, 1h **649 complete + 1 partial boundary**, zero mismatches. Historical-only data remains explicitly excluded from forward observations.

## Classic Macro-Off #360 observation

The separate `forward_observation.json` records a **30m hypothetical LONG** with EMA9/21 bullish crossover, **6/7** factors, threshold **5/7**, ADR14 **4,046.43 USDC**, utilization **70.68%**. Illustrative ladder: entry **48,119.00**, stop **47,274.40**, targets **48,963.60 / 49,808.19 / 50,652.79 USDC**. This is a research record only, not an execution or a Pine-parity-certified signal.

15m: bull 6/7, no new crossover. 1h: bull 3/7, bear 2/7, no new crossover. Original Viprasol verification, Discord eligibility and automatic trading remain false. The 8-factor Macro-On result is separately blocked for unverified NQ1! provenance; BTC-only Lab remains experimental and separate.

Classic Macro-Off settings remain EMA9/21, 7 factors, 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Original Pine parity remains unverified, including VWAP/session boundaries, HTF RSI merge, DMI/ADX initialization and ATR warmup.

## Scheduled daily paper audit — correction and current status

A fresh filter of the 1,000-run Actions inventory finds **16 successful main/event=schedule** daily audits (#7–#26). The run-number range contains 20 executions total, but **four (#14, #16, #18, #19) were push-triggered**, not scheduled; they must not be counted as scheduled daily audits. This corrects the earlier 00:10 note that called all 20 scheduled. There are no failed scheduled daily audits in the returned inventory.

Latest actual scheduled daily audit remains #26 [47720147425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47720147425). Its previously downloaded actual `btc-paper-audit-47720147425` archive (artifact **16017022981**, 2,977 B) passed ZIP CRC, JSON parsing and SHA-256 verification (`18d371c631b3cbcdd7f9fa902444c59a049913e1d00b806c87ee1a222fb0a6dc`).

Its JSON reports **26 read records**, **2 duplicate observations**; 24h observed unique bars 15m/30m/1h **26/96, 25/48, 23/24** (coverage **27.08%, 52.08%, 95.83%**), missing **70/23/1**. Ledger-specific missing counts **67/21/0**. Hypothetical candidates/open/closed/resolved **0/0/0/0**. Illustrative fees **7 bps per side**, not measured execution. All `performanceSufficient` flags remain false. Daily #27 was not yet present by the 02:58 Manila cutoff; configured schedule is 07:28 Manila.

## Source, safeguards and next work

Main `.github/workflows/btc-forward-capture.yml` retains cron `7,12,22,27,37,42,52,57 * * * *` UTC, explicitly best-effort. `.github/workflows/btc-paper-audit.yml` schedules daily at `28 23 * * *` UTC. `research/classic_macro_off.py` preserves 7-factor Macro-Off and blocks on incomplete ADR history; `research/classic_decision.py` keeps 8-factor Macro-On provenance gating distinct.

No deterministic production source/test failure was established. No production code, scheduler, Pages, source settings, secrets, Discord alerts, wallet orders or trading permissions changed. Next: verify daily #27 when it actually runs; verify capture #361; continue independent Pine parity and investigate a dependable 15-minute collector. Profitability remains unverified.
