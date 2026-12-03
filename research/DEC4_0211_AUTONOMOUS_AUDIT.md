# Autonomous QA — 2026-12-04 02:11 Manila

## Current repository
- Main SHA: `d458ddf1de95236e078b848e6da6a1c5119f9ce2`.
- Existing documentation PR #157 branch: `audit/2026-12-04-0039-utc`; no production code changes.

## Actions inventory
- Exact repository Actions API fetched across eight pages: 776 runs.
- Events: 310 schedule, 268 push, 196 pull_request, 2 workflow_dispatch.
- Failures: 8 push, 7 pull_request, zero schedule.
- Target main/schedule successes: capture 263; daily paper audit 12.
- Daily audit includes 10 push runs; #44897739711 is the failed push. #44898036259 is push smoke (two reads); #44897289838 first scheduled capture.

## Capture #268
[Run #47158798638](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47158798638) is main/schedule/success on current main SHA. Created 17:07:48Z, completed 17:08:05Z. All 16 job steps passed; 319 tests passed.

Capture log reports 2,600/1,300/650 closed candles for 15m/30m/1h. Cross-timeframe checks: 1,300 full 30m groups and 650 full 1h groups; zero mismatches. Classic factors: 15m 5/7 bull, 1/7 bear; 30m 3/7 each; 1h 2/7 bull, 4/7 bear. No EMA9/21 raw crossover. Lab: NONE all timeframes.

Artifact metadata (GitHub finalized, non-expired):
| Artifact | ID | Bytes | GitHub SHA-256 |
|---|---:|---:|---|
| Raw candles | 15752611507 | 152,595 | `b2533547ad9a114a396b26b7adce1415ac40765295d39ce4b5dc5b29d10a5139` |
| Historical only | 15752901353 | 4,848 | `4edbaf35f191a73aeeabe4773f4d0e5eac64ea8c8171414e38e3f899b67c9b76` |
| Classic paper evidence | 15752093246 | 912 | `741a14a844236017e8418f508c3bccd0bf521b534f766c0f72bbd175c1f71bab` |
| Liquidity Lab | 15752396553 | 707 | `612ec03f4d4041c906ed1a34f98d45ba0b27e0bffc0fa2486f9dfc2dab1e9a9f` |

The connected GitHub fetch returns artifact metadata and upload logs but not binary ZIP bytes. Thus SHA values are GitHub upload-finalization digests; independent ZIP CRC and download/re-hash are not claimed here.

## Cadence
263 successful scheduled captures produce 262 intervals: min 38.867m, median 59.033m, P90 106.533m, P95 132.383m, max 164.667m. All 262 intervals exceed 15m; 118 exceed 60m. Latest #267→#268 is 119.55m. #269 absent at cutoff; #268 age 64.1m. Run intervals do not identify exact missed cron slots.

## Daily paper audit #22
[Run #47010463293](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47010463293). Job log reports 11 records; observed 11/11/11 vs expected 96/48/24. Internal missing 75/33/11; additional edge-unobserved 10/4/2, total unobserved 85/37/13. Zero candidates and resolved outcomes. Prior independent JSON inspection: zero duplicate observations, zero open/closed trades, all sufficiency flags false; illustrative 7 bps per-side fees. Rolling history has six DATA_GAP, one OPEN after two bars, one legacy SL without causal-entry metadata; none is valid resolved causal outcome. JSON artifact 15675045120, 2,679 bytes, GitHub SHA-256 `094210c7339b24e20dc136c168c8e359dacff2815d2765d3b2187476af17201b`. Binary download not available in this pass.

Daily #23 is due 23:28 UTC Dec 3 / 07:28 Manila Dec 4; not yet due at 18:11 UTC.

## Strategy and safety
Classic Macro-Off remains EMA9/21 new cross, 5/7 of seven factors, ADR14, ATR14×1.5 and 1R/2R/3R. Source itself explicitly says exact Pine parity unverified (VWAP/session anchoring, higher-timeframe request.security merge, ATR/warmup). Macro-On eight-factor and BTC-only experimental Lab remain separate. No production defect justified a code change. No paid feed, secrets, live alerts, wallet orders, automatic trading or profitability assertion.
