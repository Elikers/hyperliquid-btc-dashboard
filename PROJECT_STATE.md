# ELIKERS Hyperliquid BTC Dashboard — current project state

Last verified checkpoint: **December 11, 2026, 04:59 Manila**. Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Latest evidence: [capture #416 / daily audit #29](research/DEC11_0459_CAPTURE416_DAILY29_AUDIT.md).

## Current verified status

- Full Actions inventory: **1,253 unique runs**; 1,238 success, 15 failures. Events: 485 schedule, 459 pull_request, 307 push, 2 dispatch. Failures: 7 pull_request and 8 push; zero scheduled failures.
- Latest capture: [#416](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48637407970), successful main/event=schedule. Four actual ZIP archives independently passed CRC, JSON, exact-size and SHA-256 metadata checks.
- 410 successful scheduled captures (#2–#416); all 409 intervals exceed 15 minutes (median 60.25m, maximum 164.67m). Latest #415→#416: 87.67m. At 04:59 Manila, #416 was ~46m old and #417 absent. **15-minute objective unmet.**
- Capture #416 raw closed bars: 15m/30m/1h = 2,600/1,300/650; unique/ordered, zero interval gaps and invalid OHLCV.
- Latest scheduled daily audit remains [#29](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48440157938). Actual JSON: 17 read records, zero duplicates; 24h coverage 17/96, 17/48, 16/24; zero candidates/open/closed/resolved; illustrative 7 bps per-side fees; performance flags false.
- Daily #30 is not present; next configured run is 07:28 Manila Dec 11. Never count push smoke as schedule evidence.
- Classic Macro-Off remains EMA9/21, 7 factors / 5-of-7, ADR14, ATR14×1.5, 1R/2R/3R. #416 had no new crossover; ADR14 3,982.50 USDC, utilization 81.7326%.
- Macro-On eight-factor and experimental Lab remain separate. Original Viprasol parity and profitability remain unverified.

## Production and safety

Production source, GitHub Pages, workflows, cron, source settings and permissions remain unchanged. No paid feeds, secrets, live Discord trading alerts, wallet orders or automatic trading. See [DECISIONS.md](DECISIONS.md) for stable constraints and [HANDOFF.md](HANDOFF.md) for next steps.

## Detailed evidence

[December 11 04:59 audit — capture #416 and daily #29](research/DEC11_0459_CAPTURE416_DAILY29_AUDIT.md).

---

# ELIKERS Hyperliquid BTC Dashboard — current project state

Last verified checkpoint: **December 11, 2026, 02:59 Manila**. Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Latest detailed evidence: [capture #415 and daily audits #28–#29](research/DEC11_0259_CAPTURE415_DAILY29_AUDIT.md).

## Current status

- Public static dashboard / GitHub Pages remains the production baseline; unchanged.
- Complete Actions API inventory: **1,251 unique runs**; 1,236 success, 15 failures. Events: 484 schedule, 458 pull_request, 307 push, 2 dispatch. Failures are 7 pull_request and 8 push; zero scheduled failures in this inventory.
- Latest capture: [#415](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48620045452), successful main/event=schedule. All 16 job steps passed. Four actual ZIP artifacts passed CRC, JSON, size and SHA-256 metadata checks.
- 409 successful main/event=schedule captures (#2–#415); all 408 intervals exceed 15 minutes (median 60.25m, maximum 164.67m). **15-minute collection objective unmet**; GitHub cron is best-effort.
- Latest scheduled daily audit: [#29](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48440157938), actual JSON verified: 17 records, zero duplicates, coverage 17/96 (15m), 17/48 (30m), 16/24 (1h), zero trades, 7 bps per-side illustrative fee.
- Daily #28 actual JSON records one 1h hypothetical SHORT stop (-1R gross; -1.0732R illustrative net) and one 15m LONG quarantined as DATA_GAP. Not live trades; performance flags false.
- Classic Macro-Off remains EMA9/21, seven factors / 5-of-7, ADR14, ATR14×1.5, 1R/2R/3R. Original Pine parity and profitability are **not verified**.
- Macro-On eight-factor/NQ1! provenance gate and experimental BTC-only Lab remain distinct.

## Safety boundaries

Research-only, read-only public market data. No paid feeds, secrets, wallet orders, automatic trading or live Discord trade alerts. Do not change source settings, strategy permissions, production workflows, Pages or scheduler without explicit authorization. Do not make profitability claims from sparse bars, zero trades or unverified backtests.

## Next work

1. Verify capture #416 and its four actual archives.
2. Verify daily #30 after its genuine scheduled execution (07:28 Manila).
3. Investigate a dependable no-cost 15-minute collection design without weakening event provenance.
4. Continue independent original Viprasol Classic Macro-Off parity: Pine VWAP/session anchoring, lower-timeframe security merge, DMI/ADX initialization, ATR warmup and signal-by-signal comparisons.

Stable constraints and rationale remain in [DECISIONS.md](DECISIONS.md). Detailed historical audit records remain under [research](research/).
