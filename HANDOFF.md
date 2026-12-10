# HANDOFF — ELIKERS Hyperliquid BTC Dashboard

**As of December 11, 2026, 01:59 Manila.** Production main is `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Latest audit: [DEC11_0159_CAPTURE414_DAILY29_AUDIT.md](research/DEC11_0159_CAPTURE414_DAILY29_AUDIT.md).

## Start here

1. Read [PROJECT_STATE.md](PROJECT_STATE.md), [DECISIONS.md](DECISIONS.md), and [research/VERIFICATION_STATUS.md](research/VERIFICATION_STATUS.md).
2. Confirm current main and live Actions before relying on any historical report.
3. Keep production main and GitHub Pages stable. Work on documentation/research branches and PR/CI; do not merge automatically.

## Verified live checkpoint

- Full Actions API: 1,249 unique runs; 483 schedule, 457 pull_request, 307 push, 2 dispatch; 1,234 success, 15 failures (7 PR, 8 push), zero scheduled failures in the inventory.
- Capture #414: successful main/event=schedule. Four downloaded ZIPs checked; SHA-256 matched GitHub artifact metadata. Raw bars 2,599/1,300/650 for 15m/30m/1h, with no duplicate timestamps, interval gaps among observed bars or invalid OHLCV.
- Scheduled capture cadence remains inadequate: 408 successful main/schedule captures (#2–#414), all 407 intervals >15m; median 60.17m, max 164.67m.
- Daily #29: genuine main/event=schedule; actual JSON checked. 17 records, zero duplicate observations; 15m/30m/1h coverage 17/96, 17/48, 16/24; zero candidates or trades; illustrative 7 bps one-way fee per side.
- Daily #30 is expected at 07:28 Manila on Dec 11; do not count it until the actual scheduled run exists.
- First genuine scheduled capture: [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). November 21 push smoke: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259), excluded from schedule metrics.

## Research configuration

Classic Macro-Off: EMA9/21 crossover, 7 factors, 5/7 threshold, ADR14, ATR14×1.5, targets 1R/2R/3R. Macro-On eight-factor model requires verified NQ1! provenance and stays separate. BTC-only Lab is experimental and separate. Original Viprasol Pine parity and profitability are not verified.

## Immediate next actions

- Verify capture #415, job steps and all four actual artifact archives.
- Verify daily #30 only after its scheduled execution; inspect its actual `btc-paper-audit-*` JSON for coverage, duplicates, hypothetical open/closed outcomes, fee assumptions and safety flags.
- Continue no-cost 15-minute collection architecture research; GitHub cron is best-effort and current measured intervals fail the 15-minute objective.
- Continue Pine parity analysis without changing original settings or claiming equivalence.

Never enable paid data, secrets, wallet orders, automatic trading or live Discord alerts. No production changes without explicit authorization.
