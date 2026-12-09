# December 9, 2026 — 13:59 Manila autonomous audit

Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Audit cutoff: 2026-12-09 13:59:51 Manila (05:59:51 UTC). This is a documentation-only update on PR #203; production main, source, workflows, Pages and strategy settings are unchanged.

## Required documents and source

Read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md`, and `research/VERIFICATION_STATUS.md` from main before auditing. Re-read the capture and daily-audit workflow definitions and current research source. Capture remains best-effort cron `7,12,22,27,37,42,52,57 * * * *` UTC; daily paper audit remains `28 23 * * *` UTC. No paid feed, secret, live alert, wallet order or automatic trading was introduced.

## Actions API inventory

Fetched all ten pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: GitHub reports **1,160 total**; **1,000 unique newest runs** inspected, **160 older runs** outside the window. Events: **438 schedule, 369 pull_request, 193 push**. Outcomes: **998 success, 2 failure**. Both failures are non-scheduled: PR research-safety run [#46536798032](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46536798032) and push historical-backtest run [#46147683092](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46147683092). No scheduled failure appears in this newest-1,000 inventory.

There are **369 successful main/event=schedule** `Capture BTC research candles` executions through #391; count is 369. Across **368** consecutive intervals: minimum **38.05m**, median **60.10m**, P90 **101.58m**, P95 **125.72m**, maximum **164.67m**; **368/368** exceed 15 minutes and **184** exceed 60 minutes. Recent intervals: #388→#389 **82m10s**, #389→#390 **72m54s**, #390→#391 **102m36s**. The 15-minute objective remains unmet.

Historical provenance remains explicit: [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture. [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259), November 21, is a **push** daily-audit smoke, not scheduled evidence. Push and pull_request successes are excluded from prospective counts.

## Capture #391 — actual archives

[Scheduled capture #391](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48232006667) completed successfully on main at 2026-12-09 04:54:43 UTC / 12:54:43 Manila. All four artifacts were downloaded. ZIP CRC and JSON parsing passed; computed archive SHA-256 matched the GitHub artifact digest:

- Raw candles artifact **16249638525**, 154,158 B, SHA-256 `66cfcdff21fef04a770b7baa2a5763300fc7997884e7f1227d693eedd8f3aeac`.
- Historical-only artifact **16249054181**, 4,654 B, SHA-256 `c35d30f4e01e4ca03b35869045cddef27860d2f9a91af7c34c6e3922e6fb3ed5`.
- Liquidity Lab artifact **16250915077**, 731 B, SHA-256 `03f31567dfaf55a3f5b2d945010b6d350ef14ffbf3374d15882342c4bf0d4f7e`.
- Classic evidence artifact **16248719806**, 935 B, SHA-256 `e2bf4f17d9e96d70a0a599a5d8a38bd10b22547e03bf5572a9d79a1ce2c2458d`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**, unique, strictly ordered, zero interval gaps and zero invalid OHLCV/negative volume. Independent aggregation from 15m reconstructed **1,299 complete 30m groups** and **649 complete 1h groups**, with one partial boundary at each higher timeframe and **zero OHLCV mismatches**. Historical-only candles are not prospective evidence.

Classic Macro-Off #391: 15m bull/bear **4/1**, 30m **3/2**, 1h **4/1**; no new EMA crossover. ADR14 **3,916.14 USDC**; utilization **25.9694%**. No hypothetical entry or risk ladder. Macro-On eight-factor remains separately provenance-gated; BTC-only Lab remains experimental.

## Scheduled daily paper audit

The newest 1,000 Actions runs contain **17 successful main/event=schedule** daily audits: #8–#13, #15, #17, #20–#28. Run-number gaps #14, #16, #18 and #19 are not scheduled successes; do not infer event type from numbering. Latest is [daily audit #28](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48195253198). No later scheduled daily audit appears in the inventory.

Actual artifact `btc-paper-audit-48195253198`, artifact **16232692305**, 3,350 B, downloaded and checked: ZIP CRC passed, JSON parsed, SHA-256 `c1480afa51f6f5b5c7180dce6a3f96ba6c8f0b2895ae644290cb0789236cc59f` matched GitHub metadata.

Audit JSON: **22 read records**, **0 duplicate observations**. 24h coverage: 15m **22/96 (22.92%; 74 missing)**, 30m **22/48 (45.83%; 26 missing)**, 1h **22/24 (91.67%; 2 missing)**. Ledger missing counts **69/24/1**. Two hypothetical candidates: 15m LONG remains unresolved `DATA_GAP` after one forward bar; 1h SHORT resolved `SL` after two forward bars, **-1.0000R gross / -1.0732236R illustrative net**. This is not a meaningful performance sample and not profitability evidence.

Illustrative transaction cost assumption: **7 bps one-way per side**, not measured execution. Replay assumptions include causal later-candle-open entry, pre-observation exclusion, stop-first same-bar handling, adverse stop-gap pricing, TP1-to-breakeven on subsequent bars and data-gap restrictions. All `performanceSufficient`, profitable-strategy, original Viprasol verification, Discord and automatic-trading flags remain false.

The 17 daily run inventory is an execution classification, not a claim that all 17 ZIPs were newly downloaded in this audit. This run independently downloaded and integrity-checked the latest #28 JSON archive. Prior audit reports document the broader batch verification separately.

## CI, source and next steps

PR #203 remains open and unmerged; current head `abe5e01c715c1e52e73e98b9a54b450434dc3367`. Exact-head Verify research safety run [#48232947864](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48232947864) completed successfully. No deterministic current-main defect was reproduced; no production repair was justified.

Classic Macro-Off settings remain EMA9/21, 7 factors with 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Independent Pine parity remains unverified, including VWAP/session anchoring, HTF RSI merge, DMI/ADX initialization and ATR warmup. Do not merge or promote experiments as original parity.

Next: inspect the next successful scheduled capture and actual archives; inspect the next real scheduled daily audit; investigate a reliable 15-minute collector without assuming GitHub cron is a service; continue independent original Pine parity. Profitability remains unverified.
