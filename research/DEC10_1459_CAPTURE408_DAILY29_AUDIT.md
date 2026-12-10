# December 10, 2026 — 14:59:51 Manila audit

Production main `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. All 13 Actions API pages: 1,231 unique runs; 477 schedule, 445 pull_request, 307 push, 2 dispatch; 1,216 success, 15 failures (7 PR, 8 push, zero schedule). First genuine scheduled capture remains [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838); November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke and excluded.

## Capture #408

[Run #408 / 48487547131](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48487547131): main/event=schedule success, created 2026-12-10 14:27:52 Manila. Downloaded all four actual ZIPs; each passed ZIP CRC, JSON parsing, byte-size and SHA-256 checks against GitHub metadata:

- Raw artifact 16373695908, 154,203 B, SHA-256 `f0ff48d15bd69bf19e2fdd503c00a095df8881bb4a703c8bf4679532488a7a64`.
- Historical artifact 16372638682, 4,802 B, SHA-256 `f7fc2d12798d0a5770ebadb49ea88573eeec7d75a77ed625999f00423def7cec`.
- Liquidity Lab artifact 16373900524, 722 B, SHA-256 `f93eba053776b6f4fb27bc3b45ddb419aa9048e0e9e651a025bc101851013ddd`.
- Classic evidence artifact 16372548964, 933 B, SHA-256 `d827d5a74480e931e9e55e6466efd3e46dedccddacb86217059d4b9b31fb7f38`.

Raw closed candles 15m/30m/1h: 2,600/1,300/650. All timestamps ordered and unique, interval steps exact, no invalid OHLCV numeric values or negative volume. Historical-only data explicitly excludes recovered bars from forward observations.

Classic Macro-Off: 15m bull/bear 1/5, 30m 0/6, 1h 0/5. 1h raw SHORT crossover blocked by `OUTSIDE_EU_US_SESSION`; all frames have no hypothetical direction/risk ladder. ADR14 3,982.50 USDC; utilization 47.8343%. Original parity, Discord and automatic trading flags false.

## Capture cadence

402 successful main/event=schedule captures through #408, 401 intervals. Minimum 38.05m, median 60.01m, P90 102.20m, P95 125.15m, maximum 164.67m. 401/401 exceed 15m; 201 exceed 60m. Latest #407→#408 110.25m. GitHub cron remains best-effort; gaps are not classified as failed workflow runs.

## Daily audit #29

[Run #29 / 48440157938](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48440157938), genuine main/event=schedule success. Actual `btc-paper-audit-48440157938` artifact 16351732326, 2,801 B, passed ZIP CRC, JSON parse and SHA-256 `29f860b73dc98a538117e16b64ed441d647f9727ceb2ab1d4925df4a581b0924`.

17 read records, zero duplicate observations. Unique bars 15m/30m/1h 17/17/16; ledger missing 77/30/7. 24h coverage 17/96 (17.71%), 17/48 (35.42%), 16/24 (66.67%); unobserved 79/31/8. Candidates/open/closed/resolved 0/0/0/0; trades empty; performanceSufficient false. Illustrative fees 7 bps per side, not measured execution. 17 successful captures in schedule subreport, zero failures/incomplete, largest run gap 127.12m; exact missed cron slots not verified. Zero trades/sparse coverage are not profitability evidence. 19 successful scheduled daily audits in inventory, latest #29.

## Safeguards

Capture cron `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor provenance gate and experimental BTC Lab remain separate. No deterministic source/test failure found. Production source, workflows, Pages and settings unchanged. Next: inspect #409, daily #30 after its schedule, and continue independent Pine parity research. No paid feeds, secrets, live Discord alerts, wallet orders or auto trading. Profitability and original Viprasol parity unverified.
