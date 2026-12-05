# Capture #287 follow-up — December 5, 2026 01:46 Manila

- Full Actions inventory refreshed across nine pages: 833 unique runs (331 schedule, 268 push, 232 pull_request, 2 workflow_dispatch). 15 failures: 8 push and 7 pull_request; zero scheduled failures. 281 successful main/schedule captures and 13 successful main/schedule daily audits.
- [Capture #287, run #47390362386](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47390362386) is main/schedule/success. Its capture job succeeded. #286→#287 interval 61.60m.
- Raw artifact 15868739195: 153,055 bytes; ZIP CRC passed; SHA-256 matches GitHub digest `6f5183773a57bd0ff2f1028ac5451f91e64a4c638c55ad1f3985d28bbaa41054`. Classic artifact 15869284110: 930 bytes; CRC passed; SHA-256 matches `9f5df9cd6888b4efd751feaf8bc61aa90d96209d9c82329d32880b8bd3e84bf3`. JSON parsed.
- Candle counts 2,600/1,300/650 (15m/30m/1h), unique timestamps, no interval gaps, no invalid OHLCV or close-time alignment. Classic scores 0/5, 0/5, 1/5 bull/bear; no EMA cross; ADR14 3,485.785714 USDC and 101.583984% UTC-day utilization. All blocked ADR_EXHAUSTED and NO_NEW_EMA_CROSS. No direction or risk ladder.
- 280 capture intervals: min 38.867m, median 59.750m, P90 110.967m, P95 132.383m, max 164.667m; 280/280 exceed 15m, 134 exceed 60m. Collection target unmet.
- PR #158 remains open/unmerged. Latest CI #47390559265 passed for docs commit `aaf5787f94327dec4c85a8617f343fd6263a3494`. Daily #24 is not due until 23:28Z Dec 4 / 07:28 Manila Dec 5. No production or trading permissions changed; profitability remains unverified.
