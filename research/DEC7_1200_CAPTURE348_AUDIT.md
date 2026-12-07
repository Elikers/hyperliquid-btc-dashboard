# December 7, 2026 — Capture #348 and scheduled audit status (12:00 Manila)

## December 7, 2026 — Capture #348 and Actions audit (12:00 Manila)

Current main at audit: `22aa6194581bd2e2b96baf65c485e68ac62eb13a`; prior PR #192 exact-head check `offline-tests` completed successfully on `23647e92e8e49bbd25ebe878a4d34b4143e5559d`, so PR #192 was squash-merged as `1839ad160340b57dc54c6aa8d92ce8b0810e2c12`. This documentation update is based on the post-merge main.

### Actions inventory and provenance

Fetched all 10 pages of the requested Actions endpoint. GitHub reports **1,019 total**; the 10 pages contain **1,000 unique** runs. Event counts: **404 schedule, 316 pull_request, 280 push**. Outcomes: **987 success, 13 failure**. All 13 failures are non-scheduled (7 pull_request, 6 push); no scheduled failures appear in the returned window. There are **342 successful main/event=schedule** `Capture BTC research candles` executions in the returned window. This is a bounded 1,000-run inventory, not the repository's entire lifetime.

The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a **push** smoke with only two observations, not scheduled evidence. First genuine scheduled capture remains [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838).

Across **341 intervals** between successful main/schedule capture runs: median **59.03 minutes**, maximum **164.67 minutes**, and **341/341 exceed 15 minutes**. Latest #347→#348 gap is **63m11s**. GitHub cron is best-effort; the current schedule does not meet the 15-minute collection objective. No exact missed cron-slot count is claimed.

### Capture #348

[Run #348 / 47744995232](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47744995232) is a genuine **main/event=schedule** success, created **11:49:24 Manila** on source SHA `22aa6194581bd2e2b96baf65c485e68ac62eb13a`. All substantive job steps passed: code compile/unit safety, candle collection, seven-factor evaluation, Classic/Lab/historical archive generation and four uploads.

Downloaded all four actual ZIP archives; ZIP CRC and JSON parsing passed, and independently computed SHA-256 matched GitHub artifact digest for all four:
- Raw `btc-research-candles-47744995232`, artifact ID **16027458202**, **154,247 B**, SHA-256 `d32d7ff92762b161df5c26e4657ab3cdfc930ed3c096c2e0dc3cd1b711dc44cf`.
- Historical-only `btc-historical-candles-47744995232`, ID **16027442360**, **4,833 B**, SHA-256 `cf7b4f240dc89c3287ddbd296070f8bb34ae1230c99bceeb244860ff9b5a13af`.
- Liquidity Lab `btc-liquidity-forward-47744995232`, ID **16027218293**, **732 B**, SHA-256 `2a94dae29df805e73710cd354127e30bb8d647bdcd153c8143ce68449c1adb7d`.
- Classic paper evidence `btc-paper-evidence-47744995232`, ID **16027168305**, **963 B**, SHA-256 `0ab9c0bbf0bde8e363e16ba3601df1b226911fe31b1d4e37e8eca1ea8f556347`.

Raw closed candles 15m/30m/1h = **2,600/1,300/650**, each with unique timestamps and no detected duplicate timestamps. Cross-timeframe reconstruction: **1,299** complete 30m groups and **649** complete 1h groups, one partial/non-overlap boundary each, zero OHLCV mismatches. Historical recovery remains explicitly historical-only and is not forward evidence.

Classic Macro-Off scores bull/bear: 15m **5/0**, 30m **5/1**, 1h **6/0**. ADR14 **4,046.4286 USDC**; utilization **40.31%** on 15m/30m and **36.13%** on 1h. No new EMA9/21 crossover; blocked by outside EU/US session, weekend and no new EMA cross. No hypothetical direction or risk ladder. The separate Macro-On eight-factor path remains blocked by unverified NQ1! provenance; BTC-only Lab remains independent. Classic Pine parity is still unverified.

### Daily paper audit status

Latest genuine scheduled daily audit remains [#26 / 47720147425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47720147425), main/event=schedule success. Its actual `btc-paper-audit-47720147425` archive (ID **16017022981**, **2,977 B**) was re-downloaded; CRC, JSON parsing and SHA-256 `18d371c631b3cbcdd7f9fa902444c59a049913e1d00b806c87ee1a222fb0a6dc` all verified. Daily #27 is not due until **December 8, 07:28 Manila**.

Audit #26: **26** read records, **2** duplicate observations; unique ledger bars 15m/30m/1h **26/26/24**, ledger missing **67/21/0**. Separate 24h coverage: observed **26/96**, **25/48**, **23/24** (coverage **27.08%, 52.08%, 95.83%**); missing **70/23/1**. Hypothetical candidates/open/closed/resolved **0/0/0/0**. 7 bps one-way per side on entry and exit notional is illustrative, not measured execution. Causal later-candle entry, deduplication, stop-first same-bar, adverse stop-gap, later-bar TP1-to-breakeven and gap-resolution restrictions remain. All performance/authorization flags false; zero trades and sparse samples are not profitability evidence.

### Configuration and safeguards

Classic Macro-Off remains EMA9/21 crossover, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Source-supported macro-off setting is preserved. Original Pine parity is unverified pending VWAP/session anchoring, ADR daily boundary, HTF RSI/security merge, DMI/ADX initialization and ATR warmup comparisons. Macro-On eight-factor and experimental Lab remain separate. No source settings, production code, cron, Pages, credentials or permissions changed. No paid feeds, secrets, live Discord trade alerts, wallet orders or automatic trading. No profitability claim.
