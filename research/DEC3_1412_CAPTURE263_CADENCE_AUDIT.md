# Autonomous QA — 2026-12-03 14:12 Manila

## Repository and CI

- Main: `3c071c6faa9dccb2d853bd789adced550a5209bc`; main branch API reports `protected=false`.
- Main safety CI [#47042399763](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47042399763) succeeded at 05:25:06Z; 319 research tests passed in the workflow suite. No source/workflow changes were made.

## Actions API inventory

Fetched all eight pages of `actions/runs?per_page=100` at 06:12:26Z: 751 runs (304 schedule, 264 push, 181 pull_request, 2 workflow_dispatch). Fifteen historical failures: eight push and seven pull_request; zero scheduled failures. Target workflows: 258 successful main/schedule capture runs and 12 successful main/schedule daily paper audits. Capture has five successful push runs; daily audit has nine successful push successes and one failed push. #44897739711 is push failure, not scheduled failure.

Reference provenance: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is the Nov 21 push smoke with two source observations only; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

## Capture #263 and cadence

[#47041517496](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47041517496) is main/event=schedule/success, created 05:17:43Z and completed 05:18:07Z Dec 3. Its capture job and all 16 steps succeeded. At 06:12:26Z it remains the latest scheduled capture; #264 is not present. Three 15m closes after its last sampled bar have elapsed; the next 06:14:59.999Z close had not yet elapsed.

Across 258 successful scheduled runs (257 intervals): min 38.867m, median 59.000m, P90 101.583m, P95 128.317m, max 157.000m; 257/257 exceed 15m and 113 exceed 60m. Latest #262→#263 interval: 129.05m. These are run-creation intervals, not exact missed cron slots. Fifteen-minute objective remains unmet.

Raw snapshot: 2,600/1,300/650 closed 15m/30m/1h candles, zero duplicates, zero internal step gaps, zero invalid OHLCV. Bounded lookback 2026-11-06 03:15Z to 2026-12-03 05:14:59.999Z. This is not 2,600 prospective observations.

All four #263 archives downloaded and verified (ZIP CRC and GitHub SHA-256):

| Archive | Artifact ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 15688338945 | 152,258 | `66d156d97f5cf45213fc66722ec73321cc71b7c8abd68aa8dd4baa9c08aba9b7` |
| Classic forward | 15687654827 | 932 | `f783f2e9f68bed1ec6e8c972f86f3dfedf0631269c71ffe7a3fb78ce5ef5cd42` |
| Historical-only | 15688765256 | 4,683 | `95acb082ba5420065a1c8b1f0faa8495269dcd584f229bc478a27b6bcc88b0d9` |
| Liquidity Lab | 15688358991 | 724 | `e5d848bd8e70f7db5c410396df34241d5058716173f00284fa3f6fcd8cac1c6f` |

## Daily paper audit #22

[#47010463293](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47010463293) remains the latest genuine main/schedule success. Artifact 15675045120, 2,679 bytes, SHA-256 `094210c7339b24e20dc136c168c8e359dacff2815d2765d3b2187476af17201b`; ZIP CRC and JSON parsing passed.

- 11 read records; zero duplicates.
- Expected 96/48/24 closed bars; observed 11/11/11.
- Internal missing 75/33/11; total unobserved 85/37/13; coverage 11.46%/22.92%/45.83%.
- Zero candidates, open trades, closed trades or resolved outcomes; all performanceSufficient=false.
- 7 bps one-way-per-side is illustrative, not measured execution cost. All original-source, Discord, automatic-trading and profitability flags false.
- Historical overlapping records: six DATA_GAP, one OPEN after two bars, one legacy SL without causal-entry metadata. None is valid resolved causal evidence.
- Daily #23 next due 2026-12-03 23:28Z / Dec 4 07:28 Manila; not overdue at cutoff.

## Classic Macro-Off

#263 compact evidence: bull 0/7, bear 6/7 on 15m/30m/1h; no EMA9/21 crossover. ADR14 3,047.142857 USDC. UTC-day range usage 37.707454% (15m) and 32.981716% (30m/1h). ATR14×1.5: 303.561199 / 443.292415 / 673.098770 USDC. Blocked by outside-session/no-new-cross; no entry or risk ladder.

Preserve EMA9/21, seven factors with 5/7 minimum, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. Exact Pine parity and profitability unverified.

## Disposition

No deterministic code/test defect justified a production change. Main protection is disabled (`protected=false`); recorded as a governance hardening issue, not changed here. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.
