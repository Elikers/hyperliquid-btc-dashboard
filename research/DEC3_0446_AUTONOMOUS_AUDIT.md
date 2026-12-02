# Autonomous BTC Dashboard QA — 2026-12-03 04:46:48 Manila / 2026-12-02 20:46:48 UTC

## Executive disposition

- Current main is signature-verified at cdaf919e6afdaa994ea8bf660edd5a804d32d88c. PR #142 and #143 are merged. Four PR/main CI runs passed 319 tests and the no-live-alert guard.
- Latest genuine scheduled capture is #258. No #259 was visible after the 20:42Z opportunity. At cutoff, #258 was 2h01m39s past completion and nine subsequent 15m closes had elapsed since the last closed 15m candle. Do not infer exact missed cron slots.
- The latest-100 Actions API inventory across eight pages contains 718 runs: 296 schedule, 256 push, 164 pull_request and 2 workflow_dispatch. Fifteen historical failures are non-scheduled only (8 push, 7 pull_request).
- Target workflows: capture 253/253 successful main/schedule plus five push runs; daily audit 11/11 successful main/schedule plus ten push runs (nine success, one failure). The failed daily run #44897739711 is a push. #44898036259 is the November 21 push smoke; #44897289838 is the first genuine scheduled capture.

## Capture cadence and job

[Capture #258](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46943561158) ran on main/event=schedule from 18:44:45Z to 18:45:09Z on Dec 2. All 16 steps succeeded; the job log confirms 319 tests passed. The configured cron is 7,12,22,27,37,42,52,57 UTC, eight best-effort opportunities/hour.

Across 252 adjacent successful scheduled-capture intervals: minimum 38.867m, median 58.600m, P90 90.150m, P95 119.067m, maximum 150.033m; 252/252 exceed 15m and 108 exceed 60m. #257 to #258 was 110.967m. The 15-minute target remains unmet despite zero scheduled capture failures.

## Capture #258 artifacts

All four actual archives passed ZIP CRC and GitHub SHA-256 checks:

| Artifact | ID | SHA-256 |
|---|---:|---|
| Raw candles | 15640765204 | 81b4ae9a67c9dc49c201e689a8f3bf97b21545608b8a1730c90112b102454f23 |
| Classic forward | 15640496883 | 706415207c9aa9d0b9d6815f8cb9988e7e0c6e0e0c2d6802d07dede9d74b12f7 |
| Historical-only | 15640352875 | e08dbdfe16ab7058ad72d05baafd0d9214118e80183b472fbbc95a18fe2cbab2 |
| Liquidity Lab | 15640337971 | f08a444c6bf378cd1707c668fcb17531957c95a10c4b988b08a9ae54da1d25ed |

Raw 15m/30m/1h candle counts are 2,600/1,300/650. Duplicate timestamps, internal gaps and invalid OHLCV are all zero. Independent aggregation from 15m matched all 1,300 complete 30m and 649 complete 1h groups without mismatches. The compact Classic record checksum independently recomputed and matched.

## Daily paper audit

All eleven scheduled btc-paper-audit JSON archives (#7–#13, #15, #17, #20, #21) and the November 21 push smoke archive were re-downloaded and checked. Combined with four capture archives, 16/16 ZIP CRC and GitHub SHA-256 checks passed.

Latest daily #21 is [run #46783924807](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46783924807), artifact 15557529030. It has 12 records, zero duplicates, internal missing 79/34/12, expected 96/48/24, observed 12/12/12, total unobserved 84/36/12 and coverage 12.5%/25%/50% (15m/30m/1h). It has zero candidates, open, closed or resolved trades. Daily #22 is due at 23:28Z Dec 2 / 07:28 Manila Dec 3, so it was not due at this audit cutoff.

All 33 source IDs in strict daily reports #20 and #21 were independently verified as completed successful main/event=schedule capture runs. Older rolling reports include five push sources, which are excluded from scheduled-only prospective evidence.

Across rolling reports there are six DATA_GAP candidates, one legacy OPEN after two bars, one legacy SL without causal-entry metadata, and one causal #20 1h SHORT followed by DATA_GAP after one forward bar. There are zero valid resolved causal outcomes. The 7 bps one-way-per-side fee is illustrative, not measured execution cost. All original-source, profitability, Discord and automatic-trading flags remain false.

The November 21 push smoke #44898036259 contains two source observations, #44897289838 (schedule) and #44895884495 (push), zero trades and hasEnoughSamplesForProfitClaim=false. It is not a scheduled daily execution or profitability evidence.

## Classic Macro-Off independent reproduction

Original Library Pine source: 64,246 bytes, SHA-256 00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de. Its input default is Macro-On; Classic explicitly selects macroFactorOnInput=false for seven technical factors and minimum 5/7. EMA9/21 closed-bar crossover, 15m RSI14 confirmation, ADR14, ATR14 x 1.5, 1R/2R/3R and breakeven after TP1 remain unchanged.

Independent #258 results:

| Timeframe | Bull | Bear | New EMA9/21 crossover |
|---|---:|---:|---|
| 15m | 0/7 | 5/7 | None |
| 30m | 0/7 | 5/7 | None |
| 1h | 0/7 | 6/7 | None |

ADR14: 3,115.142857 USDC. UTC-day range usage: 49.307530%. ATR14 x 1.5: 360.473729 / 504.647385 / 708.595328 USDC. No crossover, entry or risk ladder.

This is independent formula reproduction, not certified TradingView parity. VWAP anchoring/session, request.security merge, DMI/ADX and ATR initialization, ADR session boundaries, the +0.297805 USDC screenshot stop discrepancy and authenticated full-bar TradingView exports remain unresolved. Macro-On eight-factor and experimental BTC-only Lab remain separate.

## Source, safety and next steps

Reviewed current capture/daily workflows and capture, Classic, factor, ADR, ATR/risk, observation, paper-ledger and schedule-reliability source. No deterministic current production-code defect justified a source change. Historical timestamp-window, Counter import, shell continuation and artifact redirect failures remain non-scheduled; the dedicated historical backtest workflow has not been rerun end-to-end after its fixes.

Pages assets are unchanged: docs/index.html SHA 1a12b4ba4811fa44beef7041a2b76fc1c63c054e and docs/app.js SHA a356480ba9ff88df11e950ce9c06ae407ff57661. Branch protection remains unprotected, rulesets empty, and the branch-protection endpoint returns HTTP 403 through the integration.

Next: verify #259 and subsequent intervals; inspect daily #22 only after its genuine scheduled execution; continue full-bar Classic Macro-Off parity without changing original settings; preserve Macro-On and Lab separately. Keep paid feeds, secrets, live alerts, wallet orders, automatic trading and profitability claims disabled.


## Post-cutoff scheduled capture #259 verification — 2026-12-03 04:54 Manila / 2026-12-02 20:54 UTC

- New genuine main-branch event=schedule capture #259 [run #46967781585](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46967781585) appeared after the 20:46:48Z audit cutoff. It started 20:50:28Z and completed 20:50:46Z; all 16 job steps succeeded. The log confirms 319 tests passed in 0.407s, 2,600/1,300/650 raw bars, 1,299 complete 30m and 649 complete 1h aggregation groups with zero mismatches, and Macro-Off scores 4/7 bull–1/7 bear (15m), 3/7–2/7 (30m), 1/7–4/7 (1h). No EMA cross occurred. Its created_at is not one of the configured cron minute marks; do not assign it to a specific scheduled slot.
- All four #259 archives were downloaded. ZIP CRC and GitHub SHA-256 passed 4/4: raw 15652602118 (152,231 B) 3bbd4965c04d542a7da2f4f502711f1d4b1176732f9ec4f913dcb7c73f9efc1a; historical-only 15652287477 (4,675 B) da44ff7325b62ed53f9e1f96ee529efd5ca0ffc5b374288244ef7f9ef870de3c; compact Classic 15652067805 (923 B) 2c2505aeb384ccf33def3f4886b9c61175ba5d0d7222777a6f82aa0d87931706; Lab 15651827961 (729 B) 42d909db30773aeebee462d79774c4b385163385d7243dffbbb1c20761283199. Compact Classic record SHA-256 independently recomputed and matched.
- Raw #259 15m/30m/1h candles have 2,600/1,300/650 bars, zero duplicate timestamps, internal gaps or invalid OHLCV. Independent aggregation matched 1,299 complete 30m and 649 complete 1h groups with zero OHLCV/trade-count mismatches.
- #258 to #259 run-creation interval is 125.717 minutes. Across 253 adjacent successful scheduled-capture intervals: minimum 38.867m, median 58.917m, P90 90.617m, P95 125.150m, maximum 150.033m; 253/253 exceed 15m and 109 exceed 60m. The 15-minute target remains unmet.
- Independent #259 Classic Macro-Off reproduction: ADR14 3,115.142857 USDC; UTC-day range usage 49.307530%; ATR14 x 1.5 distances 289.427750 / 457.633758 / 686.847502 USDC (15m/30m/1h). No hypothetical entry or 1R/2R/3R ladder was generated. Macro-On and Lab remain separate; no source settings changed.
- Refreshed Actions inventory after #259 and PR #144 creation: 720 runs (297 schedule, 256 push, 165 pull_request, 2 workflow_dispatch); 15 historical failures remain non-scheduled only (8 push, 7 pull_request). Capture has 254 successful main/schedule runs; daily audit remains 11 successful main/schedule runs. PR #144's current check is running; do not merge until it completes successfully.


## Fresh #259 Classic Macro-Off raw-candle reproduction — 2026-12-03 04:54 Manila

Capture #259 / run #46967781585 is a genuine successful main-branch event=schedule run. All four archives passed ZIP CRC and GitHub SHA-256 verification; the compact Classic record checksum independently recomputed and matched. Raw 15m/30m/1h bars are 2,600/1,300/650, with zero duplicate timestamps, internal gaps or invalid OHLCV. Independent aggregation from 15m reproduced 1,299 complete 30m and 649 complete 1h groups with zero OHLCV or trade-count mismatches.

The original Library Pine v6 source remains 64,246 bytes with SHA-256 00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de. Source default Macro-On remains unchanged; Classic explicitly selects macroFactorOnInput=false. Original settings remain EMA9/21 closed-bar crossover, seven technical factors at minimum 5/7, 15m RSI14 confirmation, ADR14/100%, ATR14 x 1.5, 1R/2R/3R, breakeven after TP1, New York Europe 03:00–12:00 and US 08:00–17:00 sessions, and weekend block.

Independent Python recomputation from #259 raw candles: 15m 4/7 bull and 1/7 bear; 30m 3/7 and 2/7; 1h 1/7 and 4/7. No new EMA9/21 crossover occurred, so no hypothetical direction or risk ladder was generated. ADR14 was 3,115.142857 USDC; current UTC-day range usage was 49.307530%. Wilder ATR14 was 192.951833 / 305.089172 / 457.898335 and ATR x 1.5 distances were 289.427750 / 457.633758 / 686.847502 USDC (15m/30m/1h). These reproduce the research implementation and compact forward artifact, not TradingView parity.

Unresolved Pine checks remain VWAP anchor/session alignment, historical/realtime 15m request.security merge behavior, ta.dmi(14,14) and ta.atr(14) warmup/initialization, daily-session ADR boundaries, the +0.297805 USDC screenshot stop discrepancy, and authenticated contiguous TradingView 15m/30m/1h exports including zero-signal bars. No input was tuned. Macro-On eight-factor and experimental BTC-only Lab remain separate.


## Post-merge verification — 2026-12-03 04:57 Manila / 2026-12-02 20:57:09 UTC

- PR #144 [capture #259 follow-up](https://github.com/Elikers/hyperliquid-btc-dashboard/pull/144) merged successfully by squash as main commit 275d4a4b707eb292081e68eb8e68ff2f30a32e0b (parent cdaf919e6afdaa994ea8bf660edd5a804d32d88c). GitHub commit verification reports verified=true, reason=valid.
- Fresh PR check [#46968783592](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46968783592) passed 319 tests and the no-live-alert guard. Post-merge main push CI [#46968945118](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46968945118) also passed 319 tests and the no-live-alert guard.
- Latest scheduled capture remains #259 [run #46967781585](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46967781585); no #260 appeared in the final Actions inventory refresh. Daily #22 is not due until 23:28Z / 07:28 Manila.
- The refreshed Actions inventory contains 723 runs: 297 schedule, 257 push, 167 pull_request and 2 workflow_dispatch. Fifteen historical failures remain non-scheduled only (8 push, 7 pull_request). Target scheduled successes are 254 captures and 11 daily audits; there are zero scheduled failures.
- All 20 archives checked in this audit (4 each from captures #258 and #259, 11 scheduled daily JSON archives, and one Nov 21 push smoke archive) passed ZIP CRC and GitHub SHA-256 comparisons. No source, strategy, workflow, cron, Pine input, Pages asset or trading permission was changed by PR #144.
