# Capture #293 autonomous QA — 2026-12-05 07:47 Manila

## Scope

Main SHA: d458ddf1de95236e078b848e6da6a1c5119f9ce2. The four required project documents were read before live inspection. The exact repository-wide Actions endpoint was attempted through connected GitHub fetch but rejected as unsupported. This report therefore uses commit-scoped schedule results for the exact current main SHA and makes no claim about all-repository run totals or all-time failure counts.

Commit-scoped schedule results contained 25 successful target captures (#268–#279 and #281–#293) plus daily #23. This is not a replacement for full repository pagination.

## Capture #293

Run: https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47447258407

- Main / event=schedule / success; created 2026-12-04 23:30:20 UTC.
- Job 145439777223 completed all 16 steps.
- Logs confirm 319 tests passed in 0.622 seconds and 2,600/1,300/650 checked closed bars for 15m/30m/1h.

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 15901316414 | 153,473 | 397c559faa45fbc1c85ae017d810bd0b0680744397ba3eef6f1fe916f1eb2e94 |
| Historical-only | 15901082014 | 4,971 | c3d24ac5cc25ba6dc115699bcf93e962d5c6129de5a3fb0a5a81eaa883340de6 |
| Liquidity Lab | 15900023247 | 730 | 316af873ffc262494facdf3b9ad7ea3c2cbe010f8a747ed21110e4e1233bb772 |
| Classic forward | 15899363713 | 963 | 94359f472ab353a8df49f714802f4b84672ea7df0f13f0a8bbfb016d8ebe12a3 |

All four archives were downloaded. ZIP CRC, JSON parsing and SHA-256 comparison against GitHub metadata passed 4/4. Raw candle timestamps had zero duplicates, interval-step gaps or invalid OHLCV. Cross-timeframe reconstruction found 1,300 complete 30m groups, 649 complete 1h groups, one partial hourly boundary and zero mismatches. Historical recovery is excluded from forward evidence.

## Cadence

- #291: 2026-12-04 21:34:15Z
- #292: 2026-12-04 22:30:32Z; interval 56.283 minutes.
- #293: 2026-12-04 23:30:20Z; interval 59.800 minutes.

Both measured intervals exceed 15 minutes. Three runs cannot establish the full cadence distribution or exact missed cron slots. Capture cron remains best-effort 7,12,22,27,37,42,52,57 UTC.

## Daily paper audit

Latest returned genuine scheduled daily audit: #23, https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47244174542.

Artifact ID 15792981569, 2,672 bytes; ZIP CRC and JSON parsing passed; SHA-256 999e4408666a72a70eb33c515201ce7760287eb0e22fd383228e6447b2b5caba.

- 11 read records; zero duplicate observations.
- Expected 96/48/24 bars; observed 11/11/11.
- Internal missing 76/33/11; total unobserved 85/37/13.
- Coverage 11.46%/22.92%/45.83%.
- Zero hypothetical candidates, open trades, closed trades or resolved outcomes.
- All performance and permission flags false.
- 7 bps one-way per side is illustrative, not measured execution.

Daily #24 was due 2026-12-04 23:28Z. It did not appear in the current-main commit-scoped schedule response at the 23:47Z cutoff. Mark overdue/not observed, not a confirmed failed run; full repository pagination was unavailable, so another-head execution cannot be ruled out.

## Classic Macro-Off

| Timeframe | Bull/bear | EMA9/21 cross | ADR usage |
|---|---:|---|---:|
| 15m | 1/6 | None | 341.8455% |
| 30m | 0/7 | None | 341.8455% |
| 1h | 0/7 | None | 260.6586% |

ADR14 = 3,485.785714 USDC. All timeframes blocked by OUTSIDE_EU_US_SESSION, ADR_EXHAUSTED and NO_NEW_EMA_CROSS; no hypothetical direction or risk ladder. Preserve EMA9/21, seven factors/minimum 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and BTC-only Lab remain separate. Exact Pine VWAP/session, lower-timeframe merge, ADR session boundary and ATR initialization parity remain unverified.

## Safety

No deterministic production defect found. No production code, cron, Pages asset, source setting or trading permission changed. No paid feeds, secrets, live alerts, wallet orders, automatic trading or profitability claims introduced. Sparse observations and zero trades are not evidence of profitability.