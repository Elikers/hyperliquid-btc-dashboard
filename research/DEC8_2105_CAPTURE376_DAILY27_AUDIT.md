# December 8, 2026 — 21:05 Manila — capture #376 / daily audit #27

Main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Audit cutoff: 2026-12-08 21:05:42 Manila (13:05:42 UTC). Documentation-only refresh on PR #203 branch `docs/dec8-0331-postmerge-audit`; production main, source settings, Pages and workflows unchanged.

## Actions inventory and capture cadence

Fetched all ten pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reports **1,111** total; **1,000** unique runs inspected and **111** outside this window. Events: **423 schedule / 354 pull_request / 223 push**. Outcomes: **994 success / 6 failure**. All six failures are non-scheduled: **4 pull_request** and **2 push**, with **0 scheduled failures** in this returned window.

There are **356 successful main/event=schedule** `Capture BTC research candles` runs in the returned window, with **355 consecutive intervals**. Minimum **38.05m**, median **59.92m**, P90 **100.32m**, P95 **125.72m**, maximum **164.67m**; **355/355 exceed 15m**, and **177** exceed 60m. Latest #375→#376 interval is **65m51s**. Capture #376 was created **20:38:36 Manila** and was about **27m06s old** at cutoff. The 15-minute objective remains unmet; Actions cron is best-effort, not an always-on collector.

November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a **push** smoke with two observations, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture. Push and pull_request runs are excluded from prospective capture counts.

## Capture #376 actual artifacts

[Capture #376](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48061738413) completed successfully on main, `event=schedule`, at **2026-12-08 20:38:36 Manila**. All 16 job steps passed, including compile/tests, candle collection, Classic evaluation and uploads.

Downloaded all four actual ZIP archives and compared their computed SHA-256 to GitHub artifact digests; ZIP CRC tests passed and all contained JSON parsed:
- Raw candles artifact **16167888962**, **154,230 B**, SHA-256 `9272684e0c0bc41a354d22381d00ce450f3dcf218c52fddbaeeb25521a819102`.
- Historical-only artifact **16167849093**, **4,777 B**, SHA-256 `82ba98e66008cbe5d684a5d3863a5a6b858c16a3464dd04d95e751d8ac483040`.
- Liquidity Lab artifact **16166814414**, **724 B**, SHA-256 `fc44b19e4dd497b8e5d4aba33f344bc214a7b0184ad1b19660788a3e955f36b6`.
- Compact paper evidence artifact **16168631394**, **915 B**, SHA-256 `d1fcf98ef96b94ccf3d9b0cb963d24b43f11b52c66d49f0daea85054a1f88196`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**. Each timeframe has unique ordered timestamps, zero interval gaps, and zero invalid OHLCV/negative volume. Cross-timeframe evidence reports **1,300** complete 30m groups, **649** complete 1h groups and one partial 1h boundary, with zero mismatches. Historical-only archive contains 96/48/24 candles (15m/30m/1h) and is explicitly marked historical-only, not prospective evidence.

## Classic Macro-Off #376

Compact evidence: 15m bull/bear **5/1**, 30m **5/1**, 1h **5/0**; all three have `rawCrossover=null`, no hypothetical direction and no risk ladder. Each is blocked by `NO_NEW_EMA_CROSS`. ADR14 is **3,948.2857 USDC**; ADR utilization is approximately **41.01%** on 15m/30m and **37.76%** on 1h. The evidence explicitly says UTC Hyperliquid daily scope is not Pine daily-session parity and `sourceVerified=false`.

Main source `research/classic_macro_off.py` still implements the source-supported Macro-Off path: EMA9/21, seven factors, effective minimum score capped at 7 (default 5), ADR14 gate and ATR14-based ladder at 1R/2R/3R. It explicitly retains unverified UTC VWAP/session, lower-timeframe merge and ATR parity limitations. Macro-On eight-factor remains separate and blocked by unverified NQ1! provenance; BTC-only Lab remains separate and experimental. Original Viprasol parity is false.

## Scheduled daily paper audit #27 — actual JSON

[Daily audit #27](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47951893541) is a successful main/event=schedule execution. Downloaded `btc-paper-audit-47951893541`, artifact **16119761513**, **3,237 B**; ZIP CRC passed, JSON parsed, computed SHA-256 `3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0` matched GitHub metadata.

JSON: **20 read records**, **1 duplicate observation**. Coverage in its 24h window: 15m **20/96** (76 missing; 20.83%), 30m **20/48** (28 missing; 41.67%), 1h **19/24** (5 missing; 79.17%). Ledger-specific missing counts are **71/26/5**. Hypothetical candidates: **2** (one 15m LONG, one 30m LONG); **2 unresolved**, **0 resolved/closed**. Outcomes both `DATA_GAP`; observed forward bars are one and two respectively; no exit price or realized R exists. Cost hypothesis is **7 bps one-way per side**, illustrative and not measured execution. All `performanceSufficient`, `originalViprasolVerified`, `profitableStrategyVerified`, `discordEligible`, `automaticTrading` and `profitabilityClaimAllowed` flags remain false.

The returned Actions window contains **17** successful main/event=schedule daily audits (#7–#27); no scheduled daily-audit failure appears in the returned window. Daily #28 is due **December 9, 07:28 Manila** (23:28 UTC on Dec 8); it was not yet due at cutoff. Push/manual audits are excluded. The two-bar November 21 push smoke and zero-candidate days must not be interpreted as profitability evidence.

## CI, docs and safeguards

The four requested source documents were reread on main and the current PR branch: `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md`, and `research/VERIFICATION_STATUS.md`. Capture and daily-audit workflow definitions plus `research/classic_macro_off.py` were inspected. Capture cron remains `7,12,22,27,37,42,52,57 * * * *`; daily audit cron remains `28 23 * * *`.

PR #203 remains open and unmerged, head `aeacbdfaf2e642a4802c678fdde8616cdddc37bb`; exact-head research-safety CI [#48054512192](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48054512192) passed with `event=pull_request`. This is PR CI, not scheduled evidence. No deterministic production source/test failure was established, so no production code or workflow changes were made. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Original Viprasol parity and profitability remain unverified.
