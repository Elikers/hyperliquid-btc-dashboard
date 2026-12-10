# December 10, 2026 — 03:59 Manila capture #400 and daily audit verification

## Provenance
- Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`.
- Capture #400: [run 48386730254](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48386730254), main, event=schedule, success; all 16 job steps passed.
- First genuine scheduled capture: [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838).
- [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push smoke, excluded from schedule evidence.

## Complete Actions inventory
All 12 pages of `actions/runs?per_page=100&page=N`: 1,199 unique runs; 465 schedule, 425 pull_request, 307 push, 2 workflow_dispatch; 1,184 successes, 15 failures. Failures: seven pull_request and eight push; zero schedule.

394 successful main/event=schedule capture runs (#2–#400). Across 393 intervals: min 38.05m, median 59.87m, P90 101.58m, P95 125.72m, max 164.67m; all 393 exceed 15m, 194 exceed 60m. Latest #399→#400: 69m48s. Best-effort cron is not a 15-minute service.

## Capture #400 artifact integrity
All four actual ZIPs downloaded. Each passed ZIP CRC, JSON parsing, exact byte-size and SHA-256 digest checks against GitHub artifact metadata.

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| Raw candles | 154,194 | `ae26e004fdec5e0e47b105e5a4bbe9e410e1049fdafb95588839adcd73790129` |
| Historical-only | 4,720 | `ac20100f977126430fea2ad844ceaba472d0c9a22613a565390d49ca3af1583b` |
| Liquidity Lab | 730 | `5f6cce2362e137a7efde682605a6f1e987fc9a03ead31098c7997af4de827b60` |
| Compact paper evidence | 930 | `eae116e68c5e98d94b705899c749af0b33edbf878872dd2d5e38fd7cda3483ba` |

Raw closed bars: 15m/30m/1h = 2,600/1,300/650. All ordered and unique, zero interval gaps and invalid OHLCV/negative volume. Historical archive explicitly marks historical-only and recovered bars are not forward observations.

## Macro-Off observation
ADR14 = 3,916.142857 USDC; utilization = 107.988910%. 15m bull/bear 2/5, 30m 2/5, 1h 7/0. No new EMA9/21 crossover. ADR_EXHAUSTED and NO_NEW_EMA_CROSS block all entries; no risk ladder. Original Pine parity is not certified. Macro-On remains separately blocked by NQ1! provenance; Lab remains separate.

## Scheduled daily audits and all 18 archives
The complete Actions inventory contains 18 successful main/event=schedule daily audits: #7–#13, #15, #17, #20–#28. Four apparent sequence numbers #14/#16/#18/#19 are not scheduled; they were push-triggered. No scheduled daily failure. Daily #29 has not run yet; cron is 23:28 UTC / 07:28 Manila.

All 18 actual `btc-paper-audit-*` ZIPs were downloaded. Every one passed ZIP CRC, exactly-one-JSON parse, exact GitHub artifact byte size and SHA-256 digest verification. Aggregate across overlapping 24h reports: 385 read-record appearances; 25 duplicate appearances; missing-bar appearances 1,234/435/54 for 15m/30m/1h; 12 hypothetical candidates: nine DATA_GAP, one OPEN, two resolved SL. These are overlapping report appearances, not independent samples.

Latest #28 [run 48195253198](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48195253198), artifact ID 16232692305, 3,350 B, digest `c1480afa51f6f5b5c7180dce6a3f96ba6c8f0b2895ae644290cb0789236cc59f`. 22 read records, zero duplicates. Ledger missing 69/24/1; 24h coverage 22/96, 22/48, 22/24. One 15m LONG unresolved DATA_GAP after one forward bar. One 1h SHORT resolved SL after two bars: -1R gross, -1.0732236R illustrative net. No 30m candidate. Cost assumption 7 bps one-way per side, not measured. All performance sufficiency and profitability flags false.

## Workflow/source review and safeguards
Capture cron: `7,12,22,27,37,42,52,57 * * * *` UTC. Daily cron: `28 23 * * *` UTC. Reviewed `classic_macro_off.py`, `classic_decision.py`, `adr_gate.py`, `risk_ladder.py`, `forward_observation.py`, and both workflows. Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and BTC-only Lab remain separate. No reproducible production source/test failure was established. Main, Pages, cron, source settings and trading permissions unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability and original Pine parity remain unverified.

## PR #204
PR remains open/unmerged. Current head is `0bc33607fb6263594ff68b71a029a3a968a3deb0`; exact-head combined status returned no status checks. The prior mention of a9ac180... was not the PR's current head. This report and doc refresh are on the existing PR branch; new commits require fresh CI.
