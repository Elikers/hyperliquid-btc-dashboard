# December 7, 2026 — Capture #345 and scheduled daily audit #26 (09:30 Manila)

Main at audit start: `b11a2a14f5892f4551fdeb7ca248869f7c7de833`. PR #190's exact-head research-safety run [#47723300842](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47723300842) succeeded; PR #190 was then squash-merged as `dfc5ec79068454d1a6a1db2a0caceba61ca9d282`. This audit's documentation branch is based on that merge.

## Actions inventory and event provenance

Fetched the requested `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100` endpoint with all 10 pages. GitHub reports `total_count=1011`; the endpoint returned its 1,000-item page window. Deduplicated returned runs: **1,000**. Event counts: **401 schedule, 312 pull_request, 287 push**. Outcomes: **987 success, 13 failure, 1 in progress**. All 13 failures are non-scheduled; there are **zero scheduled failures** in this returned window. Failures: 7 pull_request research-safety, 3 push research-safety, 1 push daily audit, 2 push historical backtest.

There are **339 successful main/event=schedule Capture BTC research candles** runs in the returned window, from the first genuine scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) through #345. The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push smoke with only two observations; it is not scheduled evidence.

Across 338 intervals: minimum **38.05m**, median **59.00m**, P90 **101.58m**, P95 **128.32m**, maximum **164.67m**; **338/338** exceed 15 minutes and **152** exceed 60 minutes. Latest #344→#345 gap was **48m14s**. Capture #345 was created at **08:13:57 Manila**; no #346 was present in the 1,000-run window at the 09:30 Manila cutoff. At cutoff, #345 was 76m14s old. GitHub Actions cron remains best-effort and does not meet a 15-minute capture objective.

## Capture #345

[Run #345 / 47721006135](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47721006135), **event=schedule**, branch main, success, source SHA `b11a2a14f5892f4551fdeb7ca248869f7c7de833`, created 2026-12-07 00:13:57 UTC / 08:13:57 Manila. Research compile/unit safety, candle collection, seven-factor evaluation, Classic/Lab/historical archive generation and all uploads passed.

All four actual artifact ZIPs were downloaded, CRC-tested and SHA-256 compared with GitHub metadata:
- Raw `btc-research-candles-47721006135`, ID 16017522296, **154,160 B**, `fd87132dc68e5445da197312e9864b9cfe84c1636e2ebd0780cb964af4532cbe`.
- Classic `btc-paper-evidence-47721006135`, ID 16016908771, **938 B**, `c07b1f718c3231a8ac169e53878a8d06cd84ef17355b758a2cf3984649182533`.
- Lab `btc-liquidity-forward-47721006135`, ID 16017228075, **711 B**, `76648b6e69457c62158b8ec3094369bbc67d2de8dc0e87141fe048594c5dc9a6`.
- Historical-only `btc-historical-candles-47721006135`, ID 16017223812, **4,804 B**, `a089bec2a1d8a0191ec66d165ee5c3479a6fccf947ba28271abe9a9c6998e91d`.

All four CRC checks passed and all four actual archive hashes matched metadata. Raw closed candles 15m/30m/1h = **2,600/1,300/650**, zero duplicate timestamps, interval gaps or invalid OHLCV/negative volume. Cross-timeframe 30m/1h reconstruction passed with 1,300/650 complete groups and zero mismatches. Historical archive is explicitly historical-only and not forward evidence.

Classic Macro-Off (7-factor, threshold 5/7) bull scores 15m/30m/1h **4/5/7**, bear scores **2/1/0**. ADR14 **3,940.0714 USDC**, utilization **111.5716%**. No raw EMA9/21 crossover; each timeframe blocked by outside EU/US session, weekend, ADR exhaustion and no new EMA cross. No hypothetical direction or risk ladder. Original Pine parity remains unverified. Macro-On eight-factor output remains separate (its research candidate path is blocked by unverified NQ1! provenance); BTC-only experimental Lab remains separate. Do not conflate these models.

## Scheduled daily paper audit #26

[Run #26 / 47720147425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47720147425) is a real main/event=schedule success, created **08:06:09 Manila**. It is not a push smoke. Actual `btc-paper-audit-47720147425` artifact ID 16017022981, **2,977 B**, SHA-256 `18d371c631b3cbcdd7f9fa902444c59a049913e1d00b806c87ee1a222fb0a6dc`, passed ZIP CRC, JSON parsing and GitHub digest comparison.

- 26 read records; 2 duplicate observations.
- Unique ledger bars 15m/30m/1h: **26/26/24**; ledger missing bars **67/21/0**.
- Separate 24h coverage: 15m **26/96** (70 missing: 67 internal, 3 trailing); 30m **25/48** (23 missing: 2 leading, 19 internal, 2 trailing); 1h **23/24** (1 trailing). Coverage and ledger windows differ.
- Hypothetical candidates **0**, open **0**, closed/resolved **0**, trades array empty; performanceSufficient false for all frames.
- Cost assumption **7 bps one-way per side** on entry and exit notional, illustrative rather than measured. Causal later-candle-open entries; deduplication; stop-first same-bar; adverse stop-gap pricing; TP1-to-breakeven on later bars; data gaps prevent resolution.
- 24h schedule-health report: **26/26** observed scheduled runs completed successfully, zero failures/incomplete. Run-creation gaps **43.38–82.15m**. Configured cron count 192 is based on applying the current cron across the entire window and is not an exact missed-slot count. 15m coverage **27.08%**, 30m **52.08%**, 1h **95.83%**; no continuous closed-bar coverage.

All originalViprasolVerified, discordEligible, automaticTrading, profitableStrategyVerified and profitabilityClaimAllowed flags remain false. Zero trades and sparse observations are not profitability evidence.

## Source, settings and safeguards

Inspected current capture and daily-audit workflows plus `classic_macro_off.py`, `classic_decision.py`, `factors.py`, `adr_gate.py`, `atr_reference_alignment.py` and `pine_parity_gate.py`. The capture schedule remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit remains `28 23 * * *` UTC. The implementation preserves EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. No deterministic capture/test failure was found; no production code or schedule change was justified. Pine parity remains blocked pending authenticated contiguous original TradingView exports and independent VWAP/session, ADR boundary, HTF RSI/security merge, DMI/ADX and ATR warmup comparisons. Macro-On and Lab remain separate. Docs/Pages, source settings, credentials and permissions were not changed. No paid feeds, secrets, live Discord alerts, wallet orders or auto-trading. No profitability claim.

---

## Verification references
- Actions API: https://api.github.com/repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100
- Capture #345: https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47721006135
- Daily audit #26: https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47720147425
- PR #190 merged after exact-head CI: https://github.com/Elikers/hyperliquid-btc-dashboard/pull/190
