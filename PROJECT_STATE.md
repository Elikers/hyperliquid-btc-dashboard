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
