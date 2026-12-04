# ELIKERS BTC Dashboard — Autonomous QA

**Audit cutoff:** 2026-12-04 13:16:14 Asia/Manila (05:16:14 UTC)

## Repository and Actions inventory

- Main: `d458ddf1de95236e078b848e6da6a1c5119f9ce2`, GitHub signature valid.
- All eight pages of the requested Actions API retrieved: 800 unique runs: 320 schedule, 268 push, 210 pull_request, 2 workflow_dispatch.
- 15 failures total: 8 push, 7 pull_request, zero scheduled. Successful main/event=schedule target runs: 270 captures and 13 daily paper audits.
- #44898036259 (Nov 21) is a push smoke with only two observations; #44897289838 is first genuine scheduled capture; #44897739711 is a failed push.

## Latest capture #275

[Run #47272569235](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47272569235) is main/schedule/success, created 05:15:50Z and completed 05:16:13Z on current main. All 16 steps passed; log confirms 319 tests in 0.533s.

Five archive ZIPs (four capture, one daily) were downloaded. All passed ZIP CRC; independently computed SHA-256 matched GitHub metadata; all JSON parsed.

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw capture | 15811093482 | 152,992 | `ce7fc0bf41628364b93fc8f56855bd8c1b84b0a56fff6a57c09d185bab049e7b` |
| Historical-only | 15811138127 | 4,970 | `0309042af1ccb23d34cb2cf252290ffa8ce6c83d5f60e2856ea061836e38d649` |
| Liquidity Lab | 15811218093 | 723 | `36c8f066f40601a51920ad5db62240814b78045cfacd11165cda2971900d77a2` |
| Classic forward | 15811602209 | 943 | `153ed665d18d7e30fd8387d3e634e7bca75a63d2580bcc79f1ded85f8f547d4a` |
| Daily #23 | 15792981569 | 2,672 | `999e4408666a72a70eb33c515201ce7760287eb0e22fd383228e6447b2b5caba` |

Raw candles: 2,600/1,300/650 for 15m/30m/1h; zero duplicate timestamps, step gaps or invalid OHLCV. Reconstructed 1,299 complete 30m and 649 complete 1h groups with zero mismatches; one partial boundary per higher timeframe.

Capture run-creation gaps across 269 intervals: min 38.867m, median 59.300m, P90 118.150m, P95 132.983m, max 164.667m; all 269 exceed 15m and 125 exceed 60m. Latest #274→#275 = 71.833m. This is not exact missed-cron-slot attribution. 15m target remains unmet.

## Daily paper audit #23

[Run #47244174542](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47244174542) is genuine main/schedule/success, delayed 123.25m from its configured 23:28Z opportunity, not failed. JSON artifact freshly downloaded and parsed.

| Metric | 15m | 30m | 1h |
|---|---:|---:|---:|
| Expected bars | 96 | 48 | 24 |
| Observed unique | 11 | 11 | 11 |
| Internal missing | 76 | 33 | 11 |
| Total unobserved | 85 | 37 | 13 |
| Coverage | 11.46% | 22.92% | 45.83% |

11 read records, zero duplicates, zero hypothetical candidates, open trades, closed trades or resolved outcomes. All performance sufficiency flags false. Fee hypothesis 7 bps one-way per side is illustrative, not measured. All original-source, Discord, automatic-trading and profitability flags false. Sparse sample/zero trades do not prove profitability.

## Classic Macro-Off

Capture #275 checksum-verified evidence: bull/bear 0/6 (15m), 0/5 (30m), 1/5 (1h); no new EMA9/21 crossover or entry. ADR14 3,485.785714 USDC; utilization 64.46% (15m), 57.15% (30m/1h). Session and no-new-cross gates block. Preserve EMA9/21, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and BTC-only Lab remain separate. Exact Pine parity remains unverified (VWAP/session anchoring, HTF merging, ATR initialization).

## Disposition

Reviewed both workflows and Classic factor/ADR/risk/parity modules. No deterministic production failure justified source edits. PR #157 remains open; head CI #47264283129 passed, and this new documentation revision needs its own CI. No production settings, Pages, live alerts, wallets, automation or spending permissions changed.
