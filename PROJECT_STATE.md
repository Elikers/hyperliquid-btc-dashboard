# ELIKERS Hyperliquid BTC Dashboard — current project state

Last verified checkpoint: **December 11, 2026, 01:59 Manila**. Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Latest detailed evidence: [capture #414 and daily audit #29](research/DEC11_0159_CAPTURE414_DAILY29_AUDIT.md).

## Current status

- Public static dashboard / GitHub Pages remains the production baseline. Do not destabilize it for research changes.
- Latest full GitHub Actions inventory: **1,249 unique runs**, 1,234 success, 15 failures; failures are 7 pull_request and 8 push, with zero scheduled failures in the returned inventory. Push and pull_request are never counted as scheduled evidence.
- Latest scheduled capture: [#414](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48601682362), successful main/event=schedule. Four actual ZIP artifacts passed CRC, JSON/size and SHA-256 metadata checks.
- 408 successful scheduled main captures (#2–#414); all 407 consecutive run intervals exceed 15 minutes (median 60.17m, maximum 164.67m). **15-minute collection objective unmet**; GitHub cron is best-effort.
- Latest actual scheduled daily audit: [#29](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48440157938), successful. Its actual JSON has 17 read records, zero duplicates, coverage 17/96 (15m), 17/48 (30m), 16/24 (1h), zero candidates/open/closed trades, and a 7 bps one-way-per-side illustrative fee assumption. No continuous coverage.
- Classic Macro-Off remains EMA9/21, seven factors / 5-of-7, ADR14, ATR14×1.5, 1R/2R/3R. Original Pine parity and profitability are **not verified**.
- Macro-On eight-factor/NQ1! provenance gate and experimental BTC-only Lab remain distinct.

## Safety boundaries

Research-only, read-only public market data. No paid feeds, secrets, wallet orders, automatic trading or live Discord trade alerts. Do not change source settings, strategy permissions, production workflows, Pages or scheduler without explicit authorization. Do not make profitability claims from sparse bars, zero trades or unverified backtests.

## Next work

1. Verify scheduled capture #415 and its actual artifacts.
2. Verify daily audit #30 after its scheduled execution.
3. Investigate a dependable no-cost 15-minute collection design without weakening event provenance.
4. Continue independent original Viprasol Classic Macro-Off parity: Pine VWAP/session anchoring, lower-timeframe security merge, DMI/ADX initialization, ATR warmup and signal-by-signal comparisons.

Stable constraints and rationale remain in [DECISIONS.md](DECISIONS.md). Detailed historical audit records remain under [research](research/).
