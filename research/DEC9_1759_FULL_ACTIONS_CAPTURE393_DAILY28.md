# December 9, 2026 — 17:59 Manila autonomous QA

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. This refresh is documentation-only on PR #203; no production source, workflow, Pages, or settings changed.

## Complete Actions API inventory

Fetched all 12 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: **1,175/1,175 unique runs**. Events: **458 schedule, 408 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,160 success, 15 failure**. Failures: **7 pull_request and 8 push; zero scheduled failures**.

There are **387 successful main/event=schedule** `Capture BTC research candles` runs (#2–#393), beginning with first genuine scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). Across 386 consecutive intervals: minimum **38.05m**, median **59.75m**, P90 **100.32m**, P95 **125.72m**, maximum **164.67m**; **386/386 exceed 15 minutes**, 187 exceed 60 minutes. Latest #392→#393 interval: **127m07s**. At 17:59:50 Manila, #393 was about **81m41s** old and #394 was absent. The configured GitHub cron is best-effort, not a dependable 15-minute service.

Historical classification: [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first scheduled capture. [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a successful **push** daily-audit smoke, not scheduled evidence. Push, pull_request and workflow_dispatch runs are excluded from prospective evidence.

The 15 failures are all non-scheduled: seven PR research-safety failures and eight push failures (historical backtests, early daily artifact retrieval/research safety/Pages). Representative records: #46536798032, #46147683092, #44963599180, #44961487475, #44956803305, #44956743245, #44956075345, #44954306734, #44897739711, #44895687785, #44894718022, #44893501442, #44893487622, #44890019678 and #44890002483. These are not scheduled collector failures.

## Capture #393 actual artifacts

[Scheduled run #393](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48262710666), created 2026-12-09 08:38:09 UTC / 16:38:09 Manila, completed successfully on main at the production SHA above. All four actual ZIPs were downloaded, CRC-tested, parsed and checked against GitHub artifact SHA-256 metadata:

- Raw `btc-research-candles-48262710666`, artifact 16263936828, **154,163 B**, SHA-256 `55b6cd8f9362f60d1e173c16f238d4044b7e4ba8d11a6342f0ec3560d4da607b`.
- Historical-only artifact 16264500093, **4,691 B**, SHA-256 `9cfa46c3134ae3217c872130959ac92d51888794d180399409eaa981a64af031`.
- Liquidity Lab artifact 16263582934, **724 B**, SHA-256 `fbf2e04604589707d3fee0fd87a7f410bf8780d669649147b8984091eb70e95e`.
- Classic evidence artifact 16262949025, **930 B**, SHA-256 `4c04ea9e82f94a039bf628700741a5757d4f30c4a2a274803f0992b313587919`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**, unique ordered timestamps, zero interval gaps, zero invalid OHLCV/negative volume. Independent reconstruction: **1,300/1,300** 30m groups and **649** complete 1h groups plus one partial boundary; zero OHLCV mismatches. Historical-only candles remain excluded from prospective observations.

Classic Macro-Off #393: bull/bear scores 15m **6/0**, 30m **5/1**, 1h **6/0**; no new EMA9/21 crossover. ADR14 **3,916.14 USDC**, utilization **44.74%**. No hypothetical direction or risk ladder. Original Pine parity remains false.

## Scheduled daily paper audits

The full inventory contains **18 successful main/event=schedule** daily audits: #7–#13, #15, #17, #20–#28. Run-number gaps #14, #16, #18 and #19 are push-triggered and excluded. There are no scheduled daily-audit failures in the inspected inventory. #29 is not yet due at this cutoff (configured daily cron 23:28 UTC / 07:28 Manila on Dec 10).

This run independently downloaded and verified the two latest daily archives:

- [Daily #27](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47951893541), artifact 16119761513, **3,237 B**, SHA-256 `3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0`.
- [Daily #28](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48195253198), artifact 16232692305, **3,350 B**, SHA-256 `c1480afa51f6f5b5c7180dce6a3f96ba6c8f0b2895ae644290cb0789236cc59f`.

Both actual ZIPs passed CRC, JSON parsing and SHA-256 comparison with GitHub metadata.

Daily #27: 20 read records, 1 duplicate; unique bars 15m/30m/1h **20/20/19**; missing bars **71/26/5**; coverage **20.83%/41.67%/79.17%**. Two hypothetical LONG candidates, both unresolved DATA_GAP (one 15m with one forward bar, one 30m with two forward bars); no closed trades.

Daily #28: 22 read records, 0 duplicates; unique bars **22/22/22**; missing **69/24/1**; coverage **22.92%/45.83%/91.67%**. One unresolved 15m LONG (one forward bar) and one resolved 1h SHORT SL (two forward bars). SHORT gross **-1.0000R**, illustrative net **-1.0732R**.

Both JSON reports assume **7 bps one-way per side**, not measured execution costs. All `performanceSufficient`, `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified` and `profitabilityClaimAllowed` flags are false. Two-bar outcomes, zero trades, or overlapping rolling-window records are not evidence of profitability.

## Source, workflows and constraints

Read main `research/classic_macro_off.py`, `research/classic_decision.py`, `.github/workflows/btc-forward-capture.yml` and `.github/workflows/btc-paper-audit.yml`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron remains `28 23 * * *` UTC. Main code retains read-only closed-candle capture and research-test gates.

Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor remains separately gated by NQ1! provenance; BTC-only Lab remains experimental and isolated. Pine parity work remains open: VWAP/session anchoring, HTF RSI merge, DMI/ADX initialization, ATR14 warmup and exact risk-ladder equivalence.

No deterministic current-main source/test defect was established. No speculative source repair was made. No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claims. The public Pages chart and production settings remain untouched.

## Next

Verify exact-head CI on this documentation PR; inspect capture #394 and its actual archives; inspect daily #29 after its genuine schedule; continue investigating reliable 15-minute collection and independent original Viprasol parity.
