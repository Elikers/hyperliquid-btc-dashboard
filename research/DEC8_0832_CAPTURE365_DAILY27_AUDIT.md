# December 8, 2026 — 08:32 Manila: capture #365 and daily audit #27

## Scope and provenance
- Repository main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`.
- Actions endpoint: `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100`, all ten pages; 1,075 reported, 1,000 newest unique inspected, 75 outside window.
- Capture #365: [run 47949673123](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47949673123), main, event=schedule, success, created 2026-12-08 00:00:09 UTC / 08:00:09 Manila.
- Daily audit #27: [run 47951893541](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47951893541), main, event=schedule, success, created 2026-12-08 00:14:20 UTC / 08:14:20 Manila.
- Historical provenance: [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is first genuine scheduled capture. [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a successful **push** daily-audit smoke on Nov 21, 2026; exclude it from scheduled daily evidence.

## Actions inventory and cadence
Unique run event counts: schedule 425, pull_request 339, push 236. Outcomes: 991 success, 9 failure. Failures in returned window: 6 pull_request and 3 push; none scheduled. The 75 runs outside the newest 1,000 are not classified here.

Successful main/event=schedule captures: 359, run numbers #2 through #365 (first actual scheduled #2). Across 358 intervals:
- minimum 38.05 min
- median 59.30 min
- P90 101.58 min
- maximum 164.67 min
- 358/358 intervals exceed 15 min
- 168 intervals exceed 60 min
- latest #364→#365: 54.22 min

GitHub cron is best-effort; the configured eight opportunities/hour do not provide a guaranteed 15-minute service. No schedule replacement was made.

## Capture #365 artifact verification
Downloaded all four actual ZIPs. ZIP CRC checks passed, JSON parsed, and each calculated SHA-256 matched the Actions artifact digest:
| Artifact | Bytes | SHA-256 |
|---|---:|---|
| Raw candles | 154,120 | `aaee01fcfda6ef2e94c412216d959271d144bab258a5fa8e732fac2b0c0d36ad` |
| Forward evidence | 909 | `601e2e6b36ae3d160e91b9fb217823c08425f892a1728a641c826940b1e22372` |
| Liquidity Lab | 709 | `ce3231c84bbbba10c11378e9ba3b6b18d7f10574f67283da92ddfb5509e87e91` |
| Historical-only | 4,800 | `bac4410ac2fa25649ecf42232f198ab5639b98ba0cf41e15bdd8078a672e9a8d` |

Raw closed candles: 15m/30m/1h = 2,600/1,300/650. All timestamps ordered and unique, zero interval gaps, zero invalid OHLCV and zero negative volume. The compact evidence JSON records no new EMA9/21 crossover. Scores bull/bear: 15m 2/4, 30m 3/2, 1h 3/2. ADR14 4,046.43 USDC; ADR utilization 70.68%. No hypothetical direction or risk ladder. Original Viprasol parity remains false.

## Daily paper audit #27 — actual JSON
Downloaded `btc-paper-audit-47951893541` (artifact 16119761513, 3,237 B). CRC passed; JSON parsed; SHA-256 matched GitHub metadata:
`3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0`.

- Read records: 20
- Duplicate observations: 1
- 24h expected/unique/missing:
  - 15m: 96 / 20 / 76 (20.83%)
  - 30m: 48 / 20 / 28 (41.67%)
  - 1h: 24 / 19 / 5 (79.17%)
- Ledger-specific missing bars: 71 / 26 / 5.
- Hypothetical candidates: 15m 1 LONG; 30m 1 LONG; 1h 0.
- Both candidates are unresolved `DATA_GAP`; 2 open/unresolved, 0 closed/resolved. No realized R.
- Each candidate had only 1 or 2 forward bars before a data gap; neither is an outcome.
- Illustrative fee assumption: 7 bps one-way per side, applied to entry plus exit notional; not measured execution.

Assumptions explicitly preserve causal later-candle entry, exclude bars opened before first observation, deduplicate observations, stop-first same-bar resolution, adverse stop-gap pricing, TP1-to-breakeven on later bars, and data-gap quarantine. Overlapping candidates are not a portfolio equity model.

Flags: `performanceSufficient=false` for all timeframes; `originalViprasolVerified=false`; `profitableStrategyVerified=false`; `profitabilityClaimAllowed=false`; `discordEligible=false`; `automaticTrading=false`. The small sample, incomplete bars, two unresolved data-gap candidates and zero resolved trades do not establish profitability.

## Source and safety review
Reviewed `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, `research/classic_macro_off.py`, `research/classic_decision.py`, `research/factors.py`, `research/adr_gate.py`, and `research/risk_ladder.py`.
- Capture cron: `7,12,22,27,37,42,52,57 * * * *` UTC, best-effort.
- Daily audit cron: `28 23 * * *` UTC.
- Classic Macro-Off: EMA9/21, 7 factors, 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R.
- Macro-On eight-factor and BTC-only experimental Lab remain separate.
- No deterministic production source/test defect found; no production changes made.
- No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.
- Pages and working source settings preserved.
- Original Pine parity and profitability remain unverified.

## PR status
PR #203 remains open. Existing exact-head offline-tests run #47948498373 passed for prior head `e89d631eb5d2453c38d10a568c5f3725c6acb4a2`. This audit adds documentation and will require a fresh exact-head CI result before merge.
