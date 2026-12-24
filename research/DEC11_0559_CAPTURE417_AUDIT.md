# December 11, 2026 — 05:59 Manila Capture #417 QA



---

# December 11, 2026 — 05:59 Manila live QA checkpoint

Main verified by recent commit search: `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (latest commit returned; created 2026-12-07 19:32:02 UTC). Required project documents and current workflow/source files were read from main. This checkpoint is recorded on a separate audit branch; production main and Pages were not changed.

## Capture #417 — genuine scheduled run

[Run #417](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48653994396) appears in the connected GitHub query filtered to `event=schedule`, workflow **Capture BTC research candles**, run number 417; it completed successfully. Run SHA is main `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Created 2026-12-10 21:40:37 UTC (2026-12-11 05:40:37 Manila). All 16 job steps reported success, including compile/unit tests, candle collection, seven-factor evaluation, forward evidence, historical archive and artifact uploads.

All four actual artifact ZIPs were downloaded. ZIP CRC passed and SHA-256 exactly matched GitHub artifact metadata:

- Raw candles, artifact 16459297608, 154,172 B, `a2e2c87893526335ea4f940eb891157114a3d81d2c8d2a6f92838086cf0b6cfe`.
- Historical-only, artifact 16458977731, 4,845 B, `52e6703c96cd19ba9ff237d59d31e2c8535feb17f59cfa241d635cdf7e667bfa`.
- Liquidity Lab, artifact 16458138266, 717 B, `48eee64f45e448353b366ba011730ee23447fa06d3d59c517ec3a8eeecd7acba`.
- Compact forward evidence, artifact 16457049830, 894 B, `bf773021ffb52862689712e97e0ad5833439a1e8ff8755e6c71a0dcb69cd8c9e`.

Raw closed candles: 15m/30m/1h = 2,600/1,300/650; zero duplicate timestamps, interval gaps or invalid OHLCV. All intervals are exact 15m/30m/1h increments. Cross-timeframe reconstruction in the evidence passed: 1,300 complete 30m groups; 649 complete 1h groups plus one partial boundary; zero mismatches. Historical-only data is not forward evidence.

Classic Macro-Off #417: 15m bull/bear 1/5, 30m 1/5, 1h 0/6; no new EMA9/21 crossover on any timeframe. ADR14 3,982.50 USDC; utilization 81.7326%. No candidate or risk ladder. Macro-Off remains 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Original Pine parity remains unverified. Macro-On eight-factor and BTC-only Lab remain separate.

## Daily audit latest verified artifact

The connected schedule-filtered workflow query returned genuine scheduled daily audits #27, #28 and #29; #29 is latest in the returned set. [Daily #29](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48440157938) is successful on main. Its actual 2,801 B ZIP (artifact 16351732326) was downloaded; CRC passed and SHA-256 matched GitHub metadata: `29f860b73dc98a538117e16b64ed441d647f9727ceb2ab1d4925df4a581b0924`.

JSON: 17 read records; 0 duplicate observations; missing closed bars 77/30/7 for 15m/30m/1h. Unique coverage 17/96, 17/48, 17/24? The artifact's explicit coverage counters report 15m 17/96 (17.71%), 30m 17/48 (35.42%), 1h 16/24 (66.67%); the evidence/ledger timeframe counters show 17/17/17 due a different record boundary. Use the explicit closedCandleCoverage fields for coverage. No hypothetical candidates, open trades or closed trades. Illustrative fee 7 bps per side, not measured costs. `performanceSufficient`, `profitableStrategyVerified` and `profitabilityClaimAllowed` are false.

The 24h schedule reliability subsection reports 17 successful scheduled runs, no failed/incomplete observed executions, but only 17/192 configured cron opportunities, and run creation gaps of 57.68–127.12 minutes. Exact missed cron slots are not verified. Sparse sample and zero trades do not establish profitability. Daily #30 is not yet present in the connected schedule-filtered run results at this 05:59 Manila cutoff; configured time is 07:28 Manila.

## Actions inventory limitation and collection cadence

The connected GitHub wrapper for workflow runs is commit-filtered, not the requested repository-wide paginated `GET /actions/runs?per_page=100&page=N` endpoint. For main SHA above it returned 69 schedule-filtered run records, including 57 capture runs #361–#417 and scheduled daily #27–#29. It does not expose the complete 13-page repository inventory, so no total run/failure counts are asserted in this checkpoint. The exact API URL was inaccessible through web fallback. Historical references remain: #44897289838 is the first true scheduled capture; #44898036259 is a push smoke and excluded from scheduled evidence.

Latest capture #416→#417 artifact creation gap is 87.03 minutes (20:13:43→21:40:45 UTC). Previous recent gaps also substantially exceed 15 minutes. The current GitHub cron `7,12,22,27,37,42,52,57 * * * *` remains best-effort and does not deliver a dependable 15-minute collector. No paid feed or always-on service was introduced.

No deterministic production source/test defect was established. No production source, cron, Pages, original settings, secrets, Discord alerts, wallet orders or trading permissions changed. Continue with capture #418, daily #30 after its actual schedule, full repository-wide Actions pagination when connector support permits, and independent Pine parity (VWAP/session, HTF RSI merge, DMI/ADX initialization, ATR warmup). Profitability and original Viprasol parity remain unverified.
