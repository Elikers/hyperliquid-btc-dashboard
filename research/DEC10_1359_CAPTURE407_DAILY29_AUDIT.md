# December 10, 2026 — 13:59:51 Manila audit



# December 10, 2026 — 13:59:51 Manila audit refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Fresh cutoff **2026-12-10 13:59:51 Manila (05:59:51 UTC)**. Read the four required files from main first, then inspected main source/workflows and all 13 pages of the Actions API: **1,229/1,229 unique runs**. Events: **476 schedule, 444 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,214 success, 15 failure**. All 15 failures are non-scheduled (**7 pull_request, 8 push; zero schedule failures**). The latest scheduled run overall is a separate liquidity historical Lab [#48482917440](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48482917440), not a candle capture.

## Scheduled candle capture cadence

There are **401 successful main/event=schedule** `Capture BTC research candles` executions, #2–#407, beginning with first genuine scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a **push** smoke, not scheduled evidence. Across 400 consecutive capture intervals: minimum **38.05m**, median **60.01m**, P90 **102.05m**, P95 **125.15m**, maximum **164.67m**; **400/400 exceed 15m**, **200 exceed 60m**.

Latest capture is [#407 / 48473365522](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48473365522), successful main/event=schedule on production SHA, created **2026-12-10 12:37:37 Manila**. At cutoff it was **82m14s old**; #408 was absent. Eleven configured cron opportunities after #407 (04:42 through 05:57 UTC) had no corresponding capture run in the retrieved inventory. This is an observed collection gap, not eleven recorded workflow failures or proof each cron event was delivered to GitHub. Main capture cron remains best-effort `7,12,22,27,37,42,52,57 * * * *` UTC and does not provide a dependable 15-minute collector.

## Capture #407 — actual archives downloaded and verified

Downloaded all four actual artifact ZIPs, not only metadata. All passed ZIP CRC, JSON parsing, exact byte-size comparison and SHA-256 comparison against GitHub artifact metadata:

- Raw `btc-research-candles-48473365522`, artifact **16367780049**, **154,212 B**, SHA-256 `8b9672601c7f76f19b673037d494dce937b52a5c85368662c77559b440b9bdd2`.
- Historical-only `btc-historical-candles-48473365522`, artifact **16367620546**, **4,803 B**, SHA-256 `b3f706ecd4cbdf6b671a2e5f39620fe7ab07d9e867c7445ba0ab8c7cfac09fd4`.
- Liquidity Lab `btc-liquidity-forward-48473365522`, artifact **16366882442**, **717 B**, SHA-256 `552b78d013577eecd2205c2b8da3d88d38a04e26d425d706a7552f49e1950a44`.
- Classic evidence `btc-paper-evidence-48473365522`, artifact **16366744713**, **927 B**, SHA-256 `83272a62ab1489a0fa5d12a74d982cc89508bd596d95c7bda4e60b58d982384a`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**. Independently parsed all three arrays: timestamps ordered and unique, zero interval gaps, zero invalid OHLC bounds and zero negative volume. These historical arrays are not prospective forward samples. Historical-only recovery remains explicitly separate from forward evidence.

Classic Macro-Off #407: 15m bull/bear **0/6**, 30m **0/6**, 1h **1/5**; 5/7 threshold. ADR14 **3,982.50 USDC**; utilization 15m/30m **43.7163%**, 1h **42.3101%**. No new EMA9/21 crossover; all frames blocked by `OUTSIDE_EU_US_SESSION` and `NO_NEW_EMA_CROSS`; no hypothetical direction or risk ladder. Original source/Pine parity remains unverified.

## Scheduled daily audit #29 — actual JSON archive rechecked

There are **19 successful main/event=schedule** daily audits (#7–#13, #15, #17, #20–#29); push-triggered #14/#16/#18/#19 are excluded. No scheduled daily-audit failure appears in the full 1,229-run inventory. Latest is [daily #29 / 48440157938](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48440157938), genuine schedule/main success at **2026-12-10 08:29:19 Manila**.

Downloaded actual `btc-paper-audit-48440157938` ZIP (artifact **16351732326**, **2,801 B**). CRC passed, JSON parsed, actual SHA-256 `29f860b73dc98a538117e16b64ed441d647f9727ceb2ab1d4925df4a581b0924` matches GitHub metadata.

JSON: **17 read records**, **0 duplicate observations**. Ledger missing bars 15m/30m/1h **77/30/7**. Separate 24h coverage: observed **17/96, 17/48, 16/24**, unobserved **79/31/8**, coverage **17.71% / 35.42% / 66.67%**; continuous coverage false on all frames. Hypothetical candidates/open/closed/resolved **0/0/0/0**, trades array empty, all `performanceSufficient=false`. Illustrative fee hypothesis **7 bps per side**, not measured execution. Report's 17 successful captures / 192 configured opportunities is approximate; `exactMissedCronSlotsVerified=false`. Zero trades and sparse observations are not profitability evidence. All original-parity, profitability, Discord and automatic-trading flags remain false.

## Source, PR CI and safeguards

Re-read main `.github/workflows/btc-forward-capture.yml` and `.github/workflows/btc-paper-audit.yml`: capture cron as above; daily audit cron `28 23 * * *` UTC. Re-read `research/classic_macro_off.py` and `research/classic_decision.py`: Classic Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R; Macro-On eight-factor NQ1! provenance gate remains distinct; experimental BTC-only Lab remains separate. No deterministic production source/test failure was found, so no speculative source repair was made.

PR #204 remains open/unmerged on `audit/dec9-2259-capture396-daily28`. Its latest head `6e97f37d3c19b25491af51a10757c6e6e0a6ca20` passed exact-head research-safety CI [#48476334965](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48476334965). This audit checkpoint is documentation-only and needs its own CI. Production main, Pages, workflows, strategy settings and permissions are unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Original Pine parity and profitability remain unverified.
