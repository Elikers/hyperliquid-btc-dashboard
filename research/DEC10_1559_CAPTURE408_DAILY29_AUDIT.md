# December 10, 2026 — 15:59 Manila audit

## Repository and Actions

Main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. All four required main documents were read before inspecting source and workflows. The complete paginated Actions API returned 1,232/1,232 unique executions: 477 schedule, 446 pull_request, 307 push, 2 workflow_dispatch; 1,217 success and 15 failure. Failures: seven pull_request and eight push; zero scheduled failures. The first genuine scheduled capture is [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke and excluded from schedule evidence.

## Scheduled captures

There are 402 successful main/event=schedule captures, #2–#408. Across 401 intervals: min 38.05m, median 60.10m, P90 102.20m, P95 125.15m, max 164.67m; all 401 exceed 15m and 201 exceed 60m. #407→#408 was 110.25m. At 15:59:51 Manila, #408 (14:27:52 Manila) was 92m old; #409 was absent. Twelve configured cron times from 14:37 through 15:57 had no matching run. This is observed cadence absence, not proof each cron event was delivered or a workflow failure. GitHub cron is best-effort and the 15-minute objective remains unmet.

## Capture #408 actual artifacts

[Run #408](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48487547131) completed successfully on main with event=schedule; all 16 job steps passed. Downloaded all four actual ZIPs; CRC, JSON parsing, exact byte size and SHA-256 metadata comparison passed:

| Artifact | Size | SHA-256 |
|---|---:|---|
| Raw candles (16373695908) | 154,203 B | `f0ff48d15bd69bf19e2fdd503c00a095df8881bb4a703c8bf4679532488a7a64` |
| Historical-only (16372638682) | 4,802 B | `f7fc2d12798d0a5770ebadb49ea88573eeec7d75a77ed625999f00423def7cec` |
| Liquidity Lab (16373900524) | 722 B | `f93eba053776b6f4fb27bc3b45ddb419aa9048e0e9e651a025bc101851013ddd` |
| Classic evidence (16372548964) | 933 B | `d827d5a74480e9319e55e6466efd3e46dedccddacb86217059d4b9b31fb7f38` |

Raw arrays: 15m/30m/1h = 2,600/1,300/650. Each has unique ordered timestamps, zero interval gaps, zero invalid OHLCV and zero negative volume. Cross-timeframe reconstruction in evidence passed with 1,299 complete 30m groups and 649 complete 1h groups plus one partial boundary each, zero mismatches. Historical-only archive is explicitly excluded from prospective observations.

Classic Macro-Off: 15m bull/bear 1/5, 30m 0/6, 1h 0/5. A raw 1h SHORT crossover was blocked by OUTSIDE_EU_US_SESSION; 15m and 30m also had NO_NEW_EMA_CROSS. No hypothetical direction or risk ladder. ADR14 3,982.50 USDC; utilization 47.8343%. Source/Pine parity remains false.

## Daily paper audit #29

[Run #29](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48440157938) is a genuine successful main/event=schedule execution. There are 19 successful scheduled daily audits (#7–#13, #15, #17, #20–#29); push runs are excluded.

Actual `btc-paper-audit-48440157938` ZIP (artifact 16351732326, 2,801 B) passed CRC and JSON parse; SHA-256 `29f860b73dc98a538117e16b64ed441d647f9727ceb2ab1d4925df4a581b0924` matches GitHub metadata. JSON: 17 read records, zero duplicate observations. Ledger missing 77/30/7 (15m/30m/1h). Separate 24h coverage: unique observed 17/17/16 of 96/48/24; unobserved 79/31/8; coverage 17.71%/35.42%/66.67%; no continuous timeframe coverage. Candidates/open/closed/resolved = 0/0/0/0. Trades array empty. Fee assumption 7 bps per side is illustrative, not measured execution. All performance, original-source, Discord and automatic-trading flags false. The JSON's 17 successes vs 192 configured cron opportunities and 127.12m largest gap are approximate; exact missed cron slots are not verified. Sparse bars and zero trades do not establish profitability.

## Source and boundaries

Main capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor/NQ1! provenance gate remains separate; BTC-only Lab remains experimental. Main source, Pages, workflow settings and permissions unchanged. No deterministic production source/test defect was found; no speculative source repair made. Original Pine parity and profitability unverified. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.

## Next

Check capture #409 and its four actual archives; check daily #30 when scheduled; keep measuring cadence; continue independent Classic Macro-Off parity work without weakening provenance or safety gates.
