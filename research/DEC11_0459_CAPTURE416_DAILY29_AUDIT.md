# December 11, 2026 — 04:59 Manila audit refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Fresh GitHub inventory was fetched from `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N` across 13 pages: **1,253/1,253 unique runs**. Events: **485 schedule, 459 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,238 success, 15 failure**. All failures are non-scheduled: **7 pull_request, 8 push, 0 schedule**. No scheduled failure appears in the returned inventory.

There are **410 successful main/event=schedule** `Capture BTC research candles` runs (#2–#416), beginning with genuine scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). Across 409 consecutive intervals: minimum **38.05m**, median **60.25m**, maximum **164.67m**; **409/409** exceed 15 minutes and **209** exceed 60 minutes. Latest #415→#416 interval: **87.67m**. #416 was created **2026-12-11 04:13:30 Manila**; at the 04:59 cutoff it was about **46m** old and #417 was absent. This confirms the 15-minute objective remains unmet; the configured GitHub cron is best-effort and actual gaps are much larger than target.

The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a **push** smoke, not scheduled evidence. Push/pull_request/manual runs are excluded from prospective capture and daily-audit counts.

## Capture #416 actual artifacts

[Run #416 / 48637407970](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48637407970) is a completed successful **main/event=schedule** execution on production SHA above.

Downloaded all four actual ZIPs. Each passed ZIP CRC, JSON parsing, exact archive-size and SHA-256 comparison with GitHub artifact metadata:

- Raw candles artifact **16452060771**, **154,118 B**, SHA-256 `f2a59cf9a5415ddbea9047aac10758604c18766189ba540c9aefc97a7768d807`.
- Historical-only artifact **16452170692**, **4,824 B**, SHA-256 `638ee8a25a3a1894433c8fd39ff21e5c8136b0b729d0b3d8b531c4f11faf525e`.
- Classic evidence artifact **16452300680**, **881 B**, SHA-256 `5aa9735d1b31c02531d304541824d275f8641e7be3ac0863deae516be3b5ffd3`.
- Liquidity Lab artifact **16452425647**, **703 B**, SHA-256 `f32686c5b724334c27984797f6fc7e756f741cd78688dd4b534573eecefecbfc`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**. Independent checks found unique, ordered timestamps, **zero interval gaps**, and zero invalid OHLCV/negative volume in all three timeframes. Historical-only data remains explicitly separate and excluded from prospective observations.

Classic Macro-Off evidence at #416: 15m bull/bear **1/4**, 30m **1/5**, 1h **0/6**; no new EMA9/21 crossover on any timeframe. ADR14 **3,982.50 USDC**, utilization **81.7326%**. No hypothetical direction or risk ladder was created. Original Viprasol parity remains false.

## Scheduled daily paper audit

The complete returned Actions inventory contains **19 successful main/event=schedule** daily audits (#7–#29); latest remains [#29 / 48440157938](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48440157938). Daily #30 is not present and is not due until the configured 23:28 UTC / **07:28 Manila** schedule on December 11. The November 21 push smoke [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) and failed push daily run [#44897739711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897739711) are not scheduled evidence.

Downloaded the actual `btc-paper-audit-48440157938` ZIP, artifact **16351732326**, **2,801 B**. ZIP CRC passed, JSON parsed, and SHA-256 `29f860b73dc98a538117e16b64ed441d647f9727ceb2ab1d4925df4a581b0924` matched GitHub artifact metadata.

JSON reports **17 read records**, **0 duplicate observations**, and 24-hour coverage:
- 15m: **17/96**, 79 unobserved (17.71%).
- 30m: **17/48**, 31 unobserved (35.42%).
- 1h: **16/24**, 8 unobserved (66.67%).

Ledger counters differ by their inclusion boundary: unique ledger bars 17/17/17 and ledger missing 77/30/7. Hypothetical candidates/open/closed/resolved **0/0/0/0**; trades array empty. Illustrative fees remain **7 bps per side**, not measured execution. All `performanceSufficient`, original Viprasol, profitable-strategy, Discord and automatic-trading flags remain false. Zero trades and sparse coverage are not profitability evidence.

The daily JSON's own schedule-reliability section reports 17 successful scheduled source runs over its 24h window, largest observed run-creation gap **127.12m**, and 17/192 configured cron opportunities observed; exact missed cron slots are explicitly unverified. This is corroborating evidence of collection scarcity, not an exact cron-miss count.

## Source, strategy and safeguards

Re-read all four required durable docs from main, inspected current capture/daily workflow definitions and Classic Macro-Off decision modules. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit remains `28 23 * * *` UTC. Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor/NQ1! provenance gating and experimental BTC Lab remain separate. Original Pine parity remains unverified, including VWAP/session anchoring, HTF RSI/security merge, DMI/ADX initialization and ATR warmup. No reproducible production source/test failure was established; no production source, workflow, cron, Pages, strategy settings, secrets, Discord alerts, wallet orders or trading permissions changed.

Previous PR #204 exact-head CI for `9e70bfa52b28bb039b2af43e58421908f9289c29` passed at [run #48623222044](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48623222044). This new documentation commit will require its own exact-head CI; previous CI does not certify it. Profitability remains unverified.
