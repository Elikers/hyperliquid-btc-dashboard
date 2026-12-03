# Autonomous QA — 2026-12-03 13:19 Manila

## Verified repository state

- Main: `a57479bc49ad1c2787954802c3fb68c3956f71dc`; branch endpoint reports a valid GitHub commit signature.
- Main CI [#47033228578](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47033228578) succeeded. The offline-tests job passed; the current research suite remains at 319 tests.
- This audit is documentation-only. No strategy source, capture cron, Pine setting, Pages asset, alert permission, wallet access or execution capability was changed.

## Actions inventory and provenance

Fetched `https://api.github.com/repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100` across eight pages (749 runs total at 2026-12-03 05:19:50 UTC):

| Event | Runs |
|---|---:|
| schedule | 304 |
| push | 263 |
| pull_request | 180 |
| workflow_dispatch | 2 |

There are 15 historical failed runs: 8 push and 7 pull_request; none are scheduled failures. Target workflow counts: 258 successful main/schedule capture runs, 5 successful capture push runs; 12 successful main/schedule daily paper audits, 9 successful daily push runs and 1 failed daily push. Do not mix event classes.

Reference runs: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is the November 21 **push smoke** daily audit (two observations only); [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine **schedule** capture. Historical failed daily run #44897739711 is a push failure, not a scheduled failure.

## Latest scheduled capture #263

[Run #47041517496](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47041517496) is main / event=schedule / success. Created 2026-12-03 05:17:43 UTC, completed 05:18:07 UTC. Its only job and all 16 reported steps succeeded, including pre-sampling compile/tests, public candle collection, Classic/Lab evidence generation and all four uploads. The workflow ran from main SHA `a57479bc49ad1c2787954802c3fb68c3956f71dc`.

### Four capture archives

All four were downloaded, ZIP CRC-tested and SHA-256 matched to GitHub artifact metadata:

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw research snapshots | 15688338945 | 152,258 | `66d156d97f5cf45213fc66722ec73321cc71b7c8abd68aa8dd4baa9c08aba9b7` |
| Classic forward evidence | 15687654827 | 932 | `f783f2e9f68bed1ec6e8c972f86f3dfedf0631269c71ffe7a3fb78ce5ef5cd42` |
| Historical-only recovery | 15688765256 | 4,683 | `95acb082ba5420065a1c8b1f0faa8495269dcd584f229bc478a27b6bcc88b0d9` |
| Liquidity Lab forward | 15688358991 | 724 | `e5d848bd8e70f7db5c410396df34241d5058716173f00284fa3f6fcd8cac1c6f` |

Raw snapshot integrity: 15m/30m/1h contain 2,600/1,300/650 closed candles, with zero duplicate timestamps, zero internal step gaps and zero invalid OHLCV. First 15m candle opens 2026-11-06 03:15 UTC; latest closes 2026-12-03 05:14:59.999 UTC. These are full bounded-lookback snapshots, not 2,600 newly collected prospective observations. The compact forward evidence samples only the latest closed bar per timeframe.

### Collection cadence

There are 258 successful scheduled capture runs, hence 257 adjacent run-creation intervals. The latest #262→#263 interval is 129.05 minutes. Across all intervals: minimum 38.867m, median 59.0m, P90 101.583m, P95 128.317m, maximum 157.0m; 257/257 exceed 15 minutes and 113 exceed 60 minutes. These are observed successful-run creation intervals, not exact missed-cron-slot counts.

At the audit cutoff (05:19:50 UTC), #263 was the newest scheduled capture and had completed 1m43s earlier. Its newest 15m bar closed 05:14:59.999 UTC; the next 15m close was not yet due. Do not call #264 missing before a later opportunity. The configured cron remains `7,12,22,27,37,42,52,57 * * * *`, a best-effort GitHub schedule, not a guaranteed 15-minute service.

## Daily paper audit and all scheduled JSON archives

There are 12 successful main/schedule daily audit executions: #7–#13, #15, #17, #20–#22. The 12 corresponding `btc-paper-audit-*` ZIPs were re-downloaded in this audit; each contains exactly one parseable `daily_forward_audit.json`, passes ZIP CRC, and matches the GitHub artifact SHA-256 digest. No archive is truncated. The scheduled daily workflow has zero recorded scheduled failures. The one historical failed daily run #44897739711 is push.

Latest report: [daily #22, run #47010463293](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47010463293), a genuine main/schedule success, started 01:18:32 UTC and completed 01:18:55 UTC on December 3, 110m32s after its 23:28 UTC December 2 cron opportunity. #23 is next due 2026-12-03 23:28 UTC / 2026-12-04 07:28 Manila and was not due at this audit cutoff.

Daily #22 JSON:
- 11 read records; 0 duplicate observations.
- Expected closed bars 96/48/24; unique observed 11/11/11.
- Total unobserved 85/37/13; internal missing 75/33/11; coverage 11.46%/22.92%/45.83%.
- 0 candidates, 0 open trades, 0 closed trades, 0 resolved outcomes; performanceSufficient=false for all timeframes.
- 7 bps one-way-per-side is illustrative cost per side, not measured execution/fills.
- All originalViprasolVerified, discordEligible, automaticTrading and profitableStrategyVerified flags are false.

Rolling reports overlap. Prior rolling history has six DATA_GAP candidates, one legacy OPEN after only two forward bars, and one legacy SL without causal-entry metadata; none is a valid resolved causal outcome. Do not sum overlapping records as independent trades. Two observations or zero trades are not profitability evidence.

## Classic Macro-Off reproduction from capture #263

Independent read of the captured `research_candidates.json` and compact Classic JSON:
- 15m: bull 0/7, bear 6/7; no EMA9/21 crossover.
- 30m: bull 0/7, bear 6/7; no EMA9/21 crossover.
- 1h: bull 0/7, bear 6/7; no EMA9/21 crossover.
- ADR14: 3,047.142857 USDC. UTC-day range usage: 37.707454% (15m), 32.981716% (30m and 1h).
- Independently recomputed ATR14×1.5 distances: 303.561199 / 443.292415 / 673.098770 USDC (15m/30m/1h).
- Decision reasons on all timeframes: OUTSIDE_EU_US_SESSION and NO_NEW_EMA_CROSS. No entry or 1R/2R/3R ladder was generated.

The seven-factor Macro-Off implementation retains EMA9/21, 5/7 minimum, ADR14, ATR14×1.5 and 1R/2R/3R. Source modules and tests were inspected. Exact original Pine parity remains unverified: UTC Hyperliquid VWAP/day anchoring, Pine lower-timeframe security merging, ATR initialization and session alignment still require source-level validation. Macro-On eight-factor and BTC-only experimental Lab remain separate and unchanged.

## Disposition

No deterministic production code/test failure was found, so no source repair was justified. Main branch currently reports `protected=false`; this is a repository configuration hardening item, not a blocker to this documentation-only PR. Existing public Pages chart remains untouched.

No paid feed, secret, live Discord trade alert, wallet order, automatic trading or profitability claim was introduced.
