# December 9, 2026 — 16:59 Manila audit (main SHA 759bf4d)

## Scope and provenance

Read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md` and `research/VERIFICATION_STATUS.md` from main before inspecting source and workflows. Current main is `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; this is newer than the stale main SHA recorded at the top of the current state/handoff documents. The audit used the connected GitHub commit-scoped Actions endpoint. It returned 41 `event=schedule` runs attached to this current main SHA: 33 Capture BTC research candles runs (#361–#393), two BTC paper research daily audits (#27/#28), and six other scheduled research workflows. All returned runs were completed successfully. Current-main `event=push` lookup returned run #604 successful; current-main pull_request lookup returned none.

**Inventory limitation:** the connected GitHub tool exposes commit-scoped workflow-run retrieval, not the repository-wide paginated `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N` endpoint. A direct browser attempt to the API URL was inaccessible. Therefore this run does not claim a refreshed 1,000-run / all-pages count, nor a new repository-wide failure total. This is a permission/tool-surface limitation, not evidence that older runs do not exist.

Historical provenance references remain: [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture; [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke and is excluded from scheduled evidence.

## Latest capture #393

[Run #393](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48262710666) is main / event=schedule, completed success. All 16 job steps, including compile/unit tests, closed-candle collection, seven-factor evaluation and all four uploads, succeeded.

Downloaded all four actual ZIPs. ZIP CRC passed, JSON parsed, and locally computed SHA-256 matched GitHub artifact metadata:

- Raw candles: artifact 16263936828, 154,163 bytes, SHA-256 `55b6cd8f9362f60d1e173c16f238d4044b7e4ba8d11a6342f0ec3560d4da607b`.
- Historical-only: artifact 16264500093, 4,691 bytes, SHA-256 `9cfa46c3134ae3217c872130959ac92d51888794d180399409eaa981a64af031`.
- Liquidity Lab: artifact 16263582934, 724 bytes, SHA-256 `fbf2e04604589707d3fee0fd87a7f410bf8780d669649147b8984091eb70e95e`.
- Compact paper evidence: artifact 16262949025, 930 bytes, SHA-256 `4c04ea9e82f94a039bf628700741a5757d4f30c4a2a274803f0992b313587919`.

Raw candle counts: 15m/30m/1h = 2,600/1,300/650. All timestamps strictly ordered and unique; zero interval gaps, invalid OHLCV or negative volume. Exact Decimal reconstruction from 15m bars matched all 1,300 30m candles and all 649 complete 1h groups, with one partial 1h boundary and zero mismatches.

Capture #393 timestamp: 2026-12-09T08:38:24.554Z. Previous #392 evidence timestamp: 2026-12-09T06:31:07.886Z. The observed capture interval was about 127m17s, far above 15 minutes. The immediately preceding #391→#392 interval was also about 96m25s. The 15-minute target remains unmet; GitHub cron is best-effort.

Classic Macro-Off #393 observation: 15m bull 6/7, 30m bull 5/7, 1h bull 6/7; no new EMA9/21 crossover on any timeframe. 1h additionally blocked by the session filter. ADR14 3,916.14 USDC; reported utilization 44.7379%. No hypothetical entry or risk ladder. Macro-On remains separately blocked by unverified NQ1! provenance. BTC-only Lab remains separate.

## Actual scheduled daily audit artifacts

Current-main scheduled run list contains daily #27 [47951893541](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47951893541) and #28 [48195253198](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48195253198), both completed success. Downloaded each actual `btc-paper-audit-*` ZIP. Both passed ZIP CRC, JSON parsing and SHA-256 comparison:

- #27 artifact 16119761513, 3,237 bytes, SHA-256 `3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0`.
- #28 artifact 16232692305, 3,350 bytes, SHA-256 `c1480afa51f6f5b5c7180dce6a3f96ba6c8f0b2895ae644290cb0789236cc59f`.

Daily #27: 20 read records, 1 duplicate observation. Unique bars 15m/30m/1h = 20/20/19; missing 71/26/5. Hypothetical candidates: two (15m LONG and 30m LONG), both unresolved DATA_GAP after one and two forward bars respectively; no closed trades. Coverage 20.83% / 41.67% / 79.17%.

Daily #28: 22 read records, zero duplicates. Unique bars 15m/30m/1h = 22/22/22; missing 69/24/1 in the ledger. Coverage 22.92% / 45.83% / 91.67%. Two hypothetical candidates: 15m LONG unresolved DATA_GAP after one forward bar; 1h SHORT resolved SL after two forward bars, -1R gross and illustrative -1.0732236R net. No 30m candidate.

Both reports assume 7 bps one-way cost per side; this is not measured execution cost. Both retain `performanceSufficient=false` for every timeframe and false for `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified` and `profitabilityClaimAllowed`. Small samples, missing bars, two-bar trade outcomes or zero trades are not profitability evidence. These daily windows overlap and must not be treated as independent samples.

## Source, safeguards and repairs

Reviewed `research/classic_macro_off.py`, `research/classic_decision.py`, `.github/workflows/btc-forward-capture.yml` and `.github/workflows/btc-paper-audit.yml`. Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and the experimental Lab remain separate. No reproducible current-main code/test failure was found; #393 compile/tests passed, so no speculative source repair was made.

No production source, schedule, Pages chart, strategy settings, secrets, Discord alerts, wallet orders or trading permissions changed. Continue independent Pine parity work: VWAP/session boundaries, HTF RSI merge, DMI/ADX initialization, ATR14 warmup and risk-ladder equivalence. Original Viprasol parity and profitability remain unverified.
