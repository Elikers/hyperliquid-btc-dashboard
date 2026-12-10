# HANDOFF — ELIKERS Hyperliquid BTC Dashboard

**As of December 11, 2026, 04:59 Manila.** Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Latest report: [DEC11_0459_CAPTURE416_DAILY29_AUDIT.md](research/DEC11_0459_CAPTURE416_DAILY29_AUDIT.md).

## Start here

1. Read [PROJECT_STATE.md](PROJECT_STATE.md), [DECISIONS.md](DECISIONS.md), and [research/VERIFICATION_STATUS.md](research/VERIFICATION_STATUS.md).
2. Confirm current main and live Actions before relying on any historical report.
3. Keep production main and GitHub Pages stable. Use research/documentation branches and PR/CI; do not merge automatically.

## Latest verified checkpoint

- Actions inventory: 1,253 unique; 485 schedule, 459 pull_request, 307 push, 2 dispatch; 1,238 success, 15 failures (7 PR, 8 push), zero scheduled failures.
- Latest capture #416: genuine main/event=schedule success; four actual ZIP archives passed CRC, JSON, size and SHA-256 metadata checks. Raw bars 2,600/1,300/650, unique/ordered, zero interval gaps or invalid OHLCV.
- 410 successful scheduled captures (#2–#416); all 409 intervals >15m; median 60.25m, maximum 164.67m. Latest gap 87.67m; #416 ~46m old at cutoff. 15-minute target remains unmet.
- Daily #29: genuine main/event=schedule; actual JSON verified. 17 records, zero duplicates; 24h coverage 17/96, 17/48, 16/24; no hypothetical trades; 7 bps per-side illustrative fee; performance flags false.
- Daily #30 is not present and is scheduled for 07:28 Manila Dec 11. Verify its actual event, branch, conclusion and JSON artifact before counting it.
- Historical references: #44897289838 is first genuine scheduled capture; #44898036259 is a push smoke with two bars and is excluded from schedule evidence.
- Classic Macro-Off stays EMA9/21, seven factors/5-of-7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and BTC Lab remain isolated. Original Pine parity and profitability are unverified.

## Next work

1. Inspect capture #417 and all four actual artifacts; independently verify ZIP CRC, JSON, sizes, digests, candle uniqueness/order/gaps/OHLCV.
2. Inspect daily #30 only after its genuine schedule execution; examine sample size, duplicates, missing bars, hypothetical candidates/open/closed trades, fee assumptions and flags.
3. Continue no-cost collector reliability research; GitHub cron is best-effort and currently misses the 15-minute objective. Do not claim exact missed cron slots without independently validating the applicable schedule history.
4. Continue independent original Pine parity: VWAP/session boundaries, higher-timeframe RSI/security merge, DMI/ADX initialization, ATR warmup and signal-by-signal exports.
5. Keep research-only. Do not enable paid feeds, secrets, live Discord, wallet orders or automatic trading.

## PR/CI

PR #204 remains open/unmerged. Previous exact-head CI passed for `9e70bfa52b28bb039b2af43e58421908f9289c29` at [#48623222044](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48623222044). Any new documentation commit requires its own exact-head CI; never transfer a prior pass to a later SHA.

---

# HANDOFF — ELIKERS Hyperliquid BTC Dashboard

**As of December 11, 2026, 02:59 Manila.** Production main is `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Latest audit: [DEC11_0259_CAPTURE415_DAILY29_AUDIT.md](research/DEC11_0259_CAPTURE415_DAILY29_AUDIT.md).

## Start here

1. Read [PROJECT_STATE.md](PROJECT_STATE.md), [DECISIONS.md](DECISIONS.md), and [research/VERIFICATION_STATUS.md](research/VERIFICATION_STATUS.md).
2. Confirm current main and live Actions before relying on any historical report.
3. Keep production main and GitHub Pages stable. Work on documentation/research branches and PR/CI; do not merge automatically.

## Verified live checkpoint

- Complete Actions API: 1,251 unique runs; 484 schedule, 458 pull_request, 307 push, 2 dispatch; 1,236 success, 15 failures (7 PR, 8 push), zero scheduled failures.
- Capture #415: successful main/event=schedule, all 16 job steps passed. Four actual ZIPs checked; CRC, JSON, size and SHA-256 metadata matched. Raw bars 2,600/1,300/650 for 15m/30m/1h; no duplicates, observed interval gaps or invalid OHLCV.
- Scheduled cadence remains inadequate: 409 successful captures (#2–#415), all 408 intervals >15m; median 60.25m, max 164.67m.
- Daily #29: genuine main/event=schedule; actual JSON checked. 17 records, zero duplicates; coverage 17/96, 17/48, 16/24; no hypothetical trades. Daily #28 had one hypothetical 1h SL (-1R gross) and one 15m DATA_GAP. Both use illustrative 7 bps per-side fee; performance flags false.
- Daily #30 is expected at 07:28 Manila Dec 11; do not count until actual scheduled run and artifact exist.
- First genuine scheduled capture: [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). November 21 push smoke: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259), excluded from schedule metrics.

## Research configuration

Classic Macro-Off: EMA9/21 crossover, 7 factors, 5/7 threshold, ADR14, ATR14×1.5, targets 1R/2R/3R. Macro-On eight-factor model requires verified NQ1! provenance and stays separate. BTC-only Lab is experimental and separate. Original Viprasol Pine parity and profitability are not verified.

## Immediate next actions

- Verify capture #416, job steps and all four actual artifact archives.
- Verify daily #30 only after its scheduled execution; inspect its actual JSON for coverage, duplicates, hypothetical open/closed outcomes, fee assumptions and safety flags.
- Continue no-cost 15-minute collection architecture research; GitHub cron is best-effort and current measured intervals fail the 15-minute objective.
- Continue Pine parity analysis without changing original settings or claiming equivalence.

Never enable paid data, secrets, wallet orders, automatic trading or live Discord alerts. No production changes without explicit authorization.
