# Post-merge follow-up — scheduled capture #256 — 2026-12-02 23:01 Manila / 15:01 UTC

## New verified progress

The prior audit report `research/DEC2_2249_AUTONOMOUS_AUDIT.md` was accurate at its 14:49:07Z cutoff: capture #256 had not yet appeared. A delayed scheduled execution then arrived:

- [Capture #256 / run #46908162264](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46908162264)
- Event `schedule`, branch `main`, conclusion `success`.
- Created/started 2026-12-02 14:54:43Z; completed 14:55:03Z.
- Head SHA `9584b792ce2f45d7c90a51e3b75a0d51091b5eaf`.
- Capture job completed 16/16 steps.
- It ran after capture #255 at 12:32:38Z, a 142.08-minute interval. The new run is progress, but the 15-minute collection objective remains unmet. At 15:01Z it was about 6 minutes old; #257 had not yet appeared, and the next configured opportunity was 15:07Z.

## Updated Actions inventory

After #256 and PR #139 merge, the complete eight-page `actions/runs?per_page=100` inventory contains 706 runs:
- 294 schedule
- 252 push
- 158 pull_request
- 2 workflow_dispatch

The 15 historical failures remain non-scheduled only: 8 push and 7 pull_request. Target workflow counts:
- Capture: 251 successful main-branch scheduled runs, 5 successful push runs, no scheduled failures.
- Daily audit: 11 successful scheduled runs, 9 successful push runs and 1 failed push run; no scheduled failures.

Across 250 adjacent scheduled-capture intervals, minimum 38.87m, median 58.525m, p90 87.72m, p95 119.02m, maximum 150.03m; 250/250 exceed 15m. The #255→#256 interval is 142.08m. Do not infer exact skipped cron slots from run creation timestamps.

## Capture #256 artifact integrity

All four #256 artifacts were downloaded, ZIP CRC checked and SHA-256 compared with GitHub artifact metadata (4/4):

| Artifact | ID | Size | SHA-256 |
|---|---:|---:|---|
| Raw research candles | 15616094701 | 152,391 B | `5b0d2c8b1a34ccb49ef7e1c6eb2a349e40119cdc557dd6c22e792d97380d6e96` |
| Historical-only recovery | 15617088983 | 4,735 B | `be50b6dae994e68e408f51b19e18ccc1b5a3b1c403360e8d9324026e5d59cf1c` |
| Liquidity Lab forward | 15616454340 | 736 B | `27673dccab51775c4fd7fe24d4462f31de009509c2b1bd440289c543960883e4` |
| Classic forward evidence | 15618498071 | 938 B | `089bdc9714e93a31a5e6c3cf5fef35feaa15195ae6f3e053adda01f0a1707e1b` |

Embedded JSON digests also match:
- Classic forward: `6b899ab032ae483aa112732dbc28e1a533f6e37259c5caa0ce0c9cf428438c18`.
- Lab forward: `e9bf7be6653278059b8431960cb28f7194b0da60dc1237de0d235434d60a05a`.
- Historical-only archive: `d8e58cf36ade89ffefc7607ffc075c8d8232657a99ae989e036ce9593c9bdde0`.

Raw closed candles: 2,600/1,300/650 for 15m/30m/1h; zero duplicate timestamps, internal gaps or invalid OHLCV. Independent aggregation from 15m matched all 1,299 complete 30m groups and 649 complete 1h groups with zero OHLCV/trade-count mismatches. One leading partial 30m/1h group is due to the bounded lookback; the trailing 14:30 UTC 30m candle and 14:00 UTC 1h candle were still open at the snapshot and are correctly absent from closed higher-timeframe archives. Historical-only 96/48/24 bars remain excluded from prospective evidence.

## Independent Classic Macro-Off #256 reproduction

The original Pine v6 source remains 64,246 bytes, SHA-256 `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`. It was not changed.

Independent current-source calculation from #256 raw candles matches the compact Classic record:

| Timeframe | Bull | Bear | New EMA9/21 crossover |
|---|---:|---:|---|
| 15m | 1/7 | 5/7 | None |
| 30m | 0/7 | 6/7 | None |
| 1h | 0/7 | 5/7 | None |

ADR14 remains 3,115.142857 USDC. UTC-day range usage is 48.954416% on the latest 15m/30m closes and 39.580849% on the latest closed 1h candle. ATR14×1.5 distances are 321.904797 / 454.034334 / 654.281699 USDC (15m/30m/1h). No crossover occurred, so no candidate, hypothetical entry or 1R/2R/3R ladder was emitted.

Original selected settings remain EMA9/21 closed-bar crossover, Macro-Off seven technical factors at 5/7, 15m RSI14 confirmation, ADR14/100%, ATR14×1.5, 1R/2R/3R and breakeven after TP1. Macro-On eight-factor and BTC-only experimental Lab remain separate. Exact TradingView parity remains unverified because VWAP anchoring, lower-timeframe `request.security` merging, indicator initialization and daily-session boundaries still need independent contiguous TradingView exports.

## Daily audit and safety

Daily #21 remains the latest genuine scheduled paper audit [#46783924807](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46783924807); #22 is due at 23:28Z, after this follow-up cutoff. The preceding audit downloaded and verified all eleven scheduled daily JSON archives. #20 and #21 source IDs were independently confirmed as 21/21 and 12/12 successful main schedule captures. Latest #21 still has 12 records, zero duplicates, 79/34/12 internal missing bars, 84/36/12 total unobserved bars, zero candidates/open/closed/resolved, and no continuous timeframe coverage. Six historical DATA_GAP candidates, one two-bar legacy OPEN, one noncausal legacy SL, and one causal #20 1h SHORT followed by DATA_GAP remain; zero valid resolved causal outcomes. 7 bps per side remains an illustrative cost assumption, not measured fills.

All safety flags remain false: original source verified, Discord eligible, automatic trading, profitable strategy verified, and profitability claim allowed. Zero trades are not profitability evidence.

## PR #139 post-merge verification

[PR #139](https://github.com/Elikers/hyperliquid-btc-dashboard/pull/139) merged successfully as main commit `d3f7396fb256d5ead6571b6553c2b98aafaa6f08`, signature verified. PR CI [#46909264445](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46909264445) and main push CI [#46909402075](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46909402075) passed; both logs confirm 319 tests and the no-live-alert guard. PR #139 was documentation-only. Capture #256 ran before that merge on the prior docs-only main SHA; no source or workflow code changed.

Pages assets remain unchanged. `main.protected=false`, rulesets are empty, and branch-protection GET remains HTTP 403 through the connected integration. Administrator-capable GitHub access is still required to configure branch protection.

No production code repair was justified. No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or unverified profitability claims were introduced.
