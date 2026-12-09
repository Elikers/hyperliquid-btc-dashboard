# December 9, 2026 — 11:59:52 Manila audit refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. The four required documents were read from main before inspection. This refresh is documentation-only on PR #203; production main, workflows, Pages and strategy settings are unchanged.

## Actions API inventory

Fetched all ten pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reports **1,153** total; **1,000 unique** runs inspected. Event counts: **437 schedule, 365 pull_request, 198 push**. Conclusions: **998 success, 2 failure**. The two failures are non-scheduled: PR #46536798032 (Verify research safety) and push #46147683092 (historical research backtest). No scheduled failure appears in this returned window.

There are **368 successful main/event=schedule** `Capture BTC research candles` runs (#20–#390) in the inspected window. Across 367 consecutive intervals: minimum **38.05m**, median **59.92m**, P90 **95.90m**, P95 **125.15m**, maximum **164.67m**; **367/367** exceed 15 minutes and **183** exceed 60 minutes. Latest #389→#390 interval was about **72m54s**. At the 11:59:52 Manila cutoff, #390 (03:12:07 UTC / 11:12:07 Manila) was about **47m45s** old; #391 was not in the inventory. This is a confirmed cadence failure, not proof of a missed exact cron slot.

Historical provenance remains distinct: [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture; [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is the November 21 push-triggered daily-audit smoke and is not scheduled evidence.

## Capture #390 archive verification

[Capture #390](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48219057339) is a successful main/event=schedule execution; all 16 job steps, compile/test gate, collection, evaluation and artifact upload steps passed.

Downloaded the four actual capture ZIPs and compared computed SHA-256 with GitHub artifact metadata. All passed ZIP CRC, JSON parsing and digest comparison:

- Raw candles, artifact **16244402347**, **154,145 B**, SHA-256 `e6d7813b3db8c1fdff1598a95f8b7c902c7cae205b059feecc80d215e83c4ad0`.
- Historical-only, artifact **16244855842**, **4,677 B**, SHA-256 `28b84142360bc895d00cafc2da1527043b175d4cf66c8f222d7134a171d1bd64`.
- Liquidity Lab, artifact **16244711565**, **713 B**, SHA-256 `7f118ea3b4f2b8dc45880595346abd96f8a6985d6336c22cf04abf5a761243be`.
- Classic evidence, artifact **16244492182**, **926 B**, SHA-256 `5017314401727518293dbafe387df9b5117cd679d78fbe8ea64a52738640e170`.

Raw candle archive: 15m/30m/1h **2,600/1,300/650**. Each timeframe has unique strictly ordered timestamps, zero interval gaps and zero invalid OHLCV/negative-volume records. Independent 15m aggregation reconstructed **1,300/1,300** 30m candles and **650/650** 1h candles with zero OHLCV mismatches. Historical-only recovery remains excluded from prospective observations.

## Scheduled daily audit #28

[Daily #28](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48195253198) is a successful main/event=schedule execution. Its actual `btc-paper-audit-48195253198` archive, artifact **16232692305**, **3,350 B**, was downloaded; ZIP CRC passed, JSON parsed, and SHA-256 `c1480afa51f6f5b5c7180dce6a3f96ba6c8f0b2895ae644290cb0789236cc59f` matched GitHub metadata.

The JSON records **22 reads**, **0 duplicate observations**. Unique observed bars: 15m/30m/1h **22/22/22**. The 24-hour window expected 96/48/24 and observed 22/22/22, leaving **74/26/2** unobserved (coverage **22.92%/45.83%/91.67%**); ledger-specific missing counts are **69/24/1**.

Hypothetical candidates: **2**; resolved: **1**; unresolved: **1**; closed: **1**. The 15m LONG remains `DATA_GAP` after one forward bar, with no verified exit. The 1h SHORT reached its stop after two forward bars: **-1.0000R gross**, illustrative net **-1.0732236R**. Fees are assumed at **7 bps one-way per side**, not measured execution costs. All timeframe `performanceSufficient` flags are false; `profitableStrategyVerified`, `originalViprasolVerified`, `discordEligible`, `automaticTrading` and `profitabilityClaimAllowed` are false. Two observed bars and an empty/short ledger are not profitability evidence.

The audit's schedule-health record reports 22 observed scheduled runs and 192 configured opportunities in its rolling window, zero observed failures and an 86.58-minute largest run-creation gap. The denominator applies the current cron to the entire window and may be misleading across schedule changes; exact missed cron slots are unverified.

The newest 1,000-run inventory contains **17 successful main/event=schedule daily audits**, #8–#13, #15, #17 and #20–#28. Run-number gaps include non-scheduled executions and are not evidence of failed scheduled audits.

## Source, parity and CI

Main capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC (best-effort); daily audit cron remains `28 23 * * *` UTC. Current source retains Classic Macro-Off EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor still has separate NQ1! provenance gating; BTC-only Lab remains experimental. Pine VWAP/session alignment, HTF RSI merge, DMI/ADX initialization and ATR warmup remain unverified.

Historical failures remain non-scheduled: PR #46536798032 had one timestamp-window regression-test failure; push #46147683092 had `Counter` undefined after 315 unit tests passed. Current main imports Counter, and capture #390's current-main full test gate passed. No deterministic current-main defect justified a production repair.

PR #203 exact-head check `offline-tests` for `165e100317b253f303160e3763ba3310987909f9` completed **success** in run [#48221240908](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48221240908). This check validates that prior PR head only; this audit update will trigger a new check.

No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading, production workflow changes or strategy-setting changes. Profitability and original Viprasol parity remain unverified.
