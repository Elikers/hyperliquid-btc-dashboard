# Capture #278 autonomous audit — 2026-12-04 17:23 Manila

## Scope and provenance
Read the four required project documents before inspecting the current main SHA, source, workflows and all nine nonempty Actions API pages. Main: `d458ddf1de95236e078b848e6da6a1c5119f9ce2`. Actions inventory: 812 unique runs: 324 schedule, 268 push, 218 pull_request, 2 workflow_dispatch. Fifteen failures (8 push, 7 pull_request), zero scheduled failures. Capture: 278 total (273 scheduled, 5 push), all successful; 273 genuine main/schedule successes. Daily audit: 23 total (13 scheduled, 10 push), 22 successes, one failed push; 13 genuine main/schedule successes.

Historical references: [push smoke #44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) (Nov 21, only two observations, not scheduled); [first scheduled capture #44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838); failed #44897739711 is push, not scheduled.

## Capture #278
[Run #47302004820](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47302004820), main/event=schedule/success, created 08:57:03Z, completed 08:57:17Z. 16/16 steps passed, including compile/test, collection, Classic evaluation and uploads.

All four archives were downloaded and independently checked (ZIP CRC, SHA-256 vs GitHub digest, JSON parsing):

| Artifact | ID | Size | SHA-256 |
|---|---:|---:|---|
| Raw candles | 15825550677 | 153,152 B | `0ac3f425b890c3d54dd923927b8b413b91621daf21219790478becdf9022f3de` |
| Historical-only | 15825540652 | 4,936 B | `cc03fd00257ff73fb1afd56ccf759a58b23f139ee871bc1e4c9fea6d363a190d` |
| Classic forward | 15824462479 | 982 B | `b0aab6d61b163f52d1ea54a417e75d0d4f60d9d339b46b1e06722bac04031de0` |
| Liquidity Lab | 15824292843 | 734 B | `2cf4a2823870ba8c836dc847ccc53169c68e7a62b09848ba5bb128cd3efbb144` |

Raw candle validation: 2,600/1,300/650 bars (15m/30m/1h), zero duplicates, internal gaps or invalid OHLCV. Independently reconstructed 1,299 complete 30m and 649 complete 1h groups with zero OHLCV/volume mismatches. Historical recovery excluded from forward evidence.

## Capture cadence
Across 272 intervals: minimum 38.87m, median 59.58m, P90 111.83m, maximum 164.67m; 272/272 exceed 15m and 128 exceed 60m. Latest #277→#278 62.43m. #279 absent at 09:23Z cutoff, not a recorded failed run. Run-creation intervals do not establish exact missed cron slots. The 15-minute target remains unmet. Capture cron: `7,12,22,27,37,42,52,57 * * * *` UTC, best-effort.

## Daily paper audit #23
[Run #47244174542](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47244174542) is main/event=schedule/success, created 01:31:15Z and completed 01:31:38Z, 123.25 minutes after configured 23:28Z cron. Artifact ID 15792981569, 2,672 B; CRC passed and SHA-256 `999e4408666a72a70eb33c515201ce7760287eb0e22fd383228e6447b2b5caba` matched GitHub; JSON parsed.

| Metric | 15m | 30m | 1h |
|---|---:|---:|---:|
| Expected bars | 96 | 48 | 24 |
| Observed unique | 11 | 11 | 11 |
| Internal missing | 76 | 33 | 11 |
| Leading missing | 5 | 2 | 1 |
| Trailing missing | 4 | 2 | 1 |
| Total unobserved | 85 | 37 | 13 |
| Coverage | 11.46% | 22.92% | 45.83% |

11 read records; zero duplicates. Zero candidates, open trades, closed trades or resolved outcomes; all performance-sufficiency flags false. Fee assumption 7 bps per side is illustrative, not measured. Exact missed cron slots unverified. Daily #24 due Dec 5 07:28 Manila / Dec 4 23:28Z.

## Classic Macro-Off and separation

#278: no new EMA9/21 crossover on 15m/30m/1h; bull/bear scores 1/5, 0/6, 1/6. ADR14 3,485.785714 USDC; utilization 101.584%, 101.240%, 99.461%. 15m/30m blocked by ADR_EXHAUSTED and NO_NEW_EMA_CROSS; 1h blocked by OUTSIDE_EU_US_SESSION and NO_NEW_EMA_CROSS. No entry or 1R/2R/3R ladder. Preserve Macro-Off 7 factors, threshold 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and BTC-only Lab remain separate. UTC VWAP/session, Pine barmerge and ATR parity are not certified.

## Disposition
No deterministic production source/test defect justified a repair. PR #157 remains open/unmerged; prior #277 documentation revision CI #47294127614 passed (pull_request, not schedule). This update is documentation-only and requires fresh CI. No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or unverified profitability claims.
