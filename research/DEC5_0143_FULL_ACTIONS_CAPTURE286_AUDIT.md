# Full Actions and artifact audit — December 5, 2026 01:43 Manila

## Scope and provenance
Main SHA: `d458ddf1de95236e078b848e6da6a1c5119f9ce2`. All nine pages of the repository Actions endpoint were retrieved (831 unique runs). Events: 331 schedule, 268 push, 230 pull_request, 2 workflow_dispatch. Fifteen failures are 8 push and 7 pull_request; none is scheduled. There are 280 successful main/schedule capture runs and 13 successful main/schedule daily audits.

November 21 controls: #44898036259 is push smoke only (two observations); #44897289838 is first scheduled capture; #44897739711 is a failed push. Event provenance is mandatory.

## Capture #286
[Run #47379165655](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47379165655) is main/schedule/success. All 16 steps passed; logs show 319 tests passed in 0.342s. #287 was not visible at 17:43:08Z, just after the :42 cron opportunity: delayed/unobserved, not a recorded failure.

Artifact verification:

| Artifact | Bytes | SHA-256 | ZIP CRC |
|---|---:|---|---|
| Raw candles, ID 15861029312 | 153,037 | `8ab5980dad542ea0fcc141b2581fd5d3799af846eb6f830a9414f5c1294e3935` | Pass |
| Classic forward, ID 15861428898 | 919 | `bf01652c946ff03c91cde7adddac17c4bc1c48296dd4c0d0fc9b690b92c49a2c` | Pass |
| Daily #23, ID 15792981569 | 2,672 | `999e4408666a72a70eb33c515201ce7760287eb0e22fd383228e6447b2b5caba` | Pass |

All hashes match GitHub artifact metadata. All JSON members parsed. Candle counts are 2,600/1,300/650 for 15m/30m/1h; timestamps unique, no interval gaps, no invalid OHLCV or end-time misalignment. Historical-only recovery is not forward evidence.

## Cadence
279 intervals: min 38.867m, median 59.667m, P90 111.833m, P95 132.983m, max 164.667m; 279/279 exceed 15m, 133 exceed 60m. #285→#286 was 55.10m. Run-creation intervals do not establish exact missed cron slots. 15m target unmet.

## Daily paper audit #23
[Run #47244174542](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47244174542) is genuine main/schedule/success. 11 unique observations, zero duplicate observations. Expected 96/48/24 bars; observed 11/11/11; missing 85/37/13; coverage 11.46%/22.92%/45.83%. Zero candidates, open trades, closed trades or resolved outcomes. All performance-sufficiency flags false. Cost hypothesis is 7 bps one-way per side, not measured fills. Daily #24 is due 2026-12-04 23:28Z / Dec 5 07:28 Manila, after this cutoff.

Prior archive review of all 13 scheduled daily JSON artifacts is retained in the preceding audit record. Rolling windows overlap and must not be summed as independent trades.

## Classic Macro-Off
#286 bull/bear scores: 0/5 (15m), 1/4 (30m), 1/5 (1h). No EMA9/21 cross. ADR14 3,485.785714 USDC; utilization 101.583984%. All timeframes blocked by ADR_EXHAUSTED and NO_NEW_EMA_CROSS. No entry or ladder. Original settings preserved: EMA9/21, 5/7 of seven factors, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. Pine session/VWAP, higher-timeframe merge and ATR parity unverified.

## PR / safety
PR #158 remains open and unmerged. Latest CI #47387465656 passed for head 86b784c9edf54d846f185fe4065c6e1d91f8faef. No production defect justified source edits. No workflow, cron, Pages asset, strategy setting or permission changed. Research-only: no paid feeds, secrets, live Discord, wallet orders or automatic trading. Profitability unverified.
