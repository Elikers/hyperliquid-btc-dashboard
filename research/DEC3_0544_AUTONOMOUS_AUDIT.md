# Autonomous BTC dashboard audit — 2026-12-03 05:44 Manila

## Scope and source of truth

Audited the connected GitHub repository `Elikers/hyperliquid-btc-dashboard` at the current `main` ref, read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md`, and `research/VERIFICATION_STATUS.md`, paginated the Actions API inventory across all eight populated pages, inspected the capture workflow and Classic Macro-Off implementation, and downloaded the capture and paper-audit archives described below.

## Repository and CI

- Current main: [`372980b96c523aafd7ee978f2a018b4cc8248698`](https://github.com/Elikers/hyperliquid-btc-dashboard/commit/372980b96c523aafd7ee978f2a018b4cc8248698); GitHub branch metadata reports signature verification `verified=true`, reason `valid`, and `protected=false`.
- PR [#144](https://github.com/Elikers/hyperliquid-btc-dashboard/pull/144) merged at `275d4a4b707eb292081e68eb8e68ff2f30a32e0b`; PR [#145](https://github.com/Elikers/hyperliquid-btc-dashboard/pull/145) merged at `372980b96c523aafd7ee978f2a018b4cc8248698`.
- The two PR checks and two post-merge main checks (#46968783592, #46968945118, #46969186827, #46969264243) are recorded as successful, each with 319 tests and the no-live-alert guard.
- The main branch tree includes `research/classic_macro_off.py`, `research/classic_decision.py`, `research/factors.py`, `research/adr_gate.py`, `research/risk_ladder.py`, and their tests. Classic Macro-Off code explicitly sets the macro factor false, uses seven factors, and retains the original crossover/session/ADR gates; comments explicitly state parity is not certified.
- Capture workflow: `.github/workflows/btc-forward-capture.yml`, cron `7,12,22,27,37,42,52,57 * * * *`. These are best-effort GitHub Actions opportunities, not a guaranteed 15-minute collector.

## Actions inventory at 2026-12-03 05:44:39 Manila / 2026-12-02 21:44:39 UTC

The requested `actions/runs?per_page=100` endpoint was paginated across eight pages: 725 runs total.

| Event | Runs |
|---|---:|
| schedule | 297 |
| push | 258 |
| pull_request | 168 |
| workflow_dispatch | 2 |

There are 15 historical failed runs in the inventory; none are scheduled. Failures are from push and pull_request events. Target workflow breakdown:

- `Capture BTC research candles`: 254 completed successful main/schedule runs and 5 push runs; no failed scheduled capture.
- `BTC paper research daily audit`: 11 completed successful main/schedule runs and 10 push runs (9 successful, 1 failed). The failed run #44897739711 is a push, not a schedule.
- Reference [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is the November 21 **push** smoke audit. Its artifact was inspected: only two observations, one from the first scheduled capture #44897289838 and one push source; no trades and `hasEnoughSamplesForProfitClaim=false`. It is not a scheduled daily audit or profitability evidence.
- [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine main/event=schedule capture.

## Capture #259 and cadence

Latest genuine main/event=schedule capture remains [#259 / run #46967781585](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46967781585), created 2026-12-02 20:50:28 UTC and completed 20:50:46 UTC. At the audit cutoff 21:44:39 UTC, no #260 appeared after the 21:42 UTC cron opportunity; next configured opportunity is 21:52 UTC. Capture #259 is 54m11s old by run-creation time (53m53s since completion). Its raw 15m archive's latest closed candle ends 20:44:59.999 UTC; three later 15m closes had elapsed by the cutoff.

Across 254 successful scheduled capture runs (253 adjacent intervals): minimum 38.867m, median 58.917m, P90 90.617m, P95 125.150m, maximum 150.033m. All 253/253 intervals exceed 15 minutes; 109 exceed 60 minutes. #258→#259 was 125.717m. The 15-minute objective remains unmet; do not infer exact missed cron slots from the best-effort schedule.

### Capture #259 artifacts

Downloaded all four artifacts and independently checked ZIP CRC plus SHA-256 against GitHub artifact metadata (4/4 passed):

| Artifact | ID | SHA-256 |
|---|---:|---|
| Raw candles | 15652602118 | `3bbd4965c04d542a7da2f4f502711f1d4b1176732f9ec4f913dcb7c73f9efc1a` |
| Historical-only | 15652287477 | `da44ff7325b62ed53f9e1f96ee529efd5ca0ffc5b374288244ef7f9ef870de3c` |
| Classic forward | 15652067805 | `2c2505aeb384ccf33def3f4886b9c61175ba5d0d7222777a6f82aa0d87931706` |
| Liquidity Lab | 15651827961 | `42d909db30773aeebee462d79774c4b385163385d7243dffbbb1c20761283199` |

Raw candles: 2,600/1,300/650 bars for 15m/30m/1h; zero duplicate timestamps, internal gaps or invalid OHLCV. Independent aggregation matched 1,299 complete 30m groups and 649 complete 1h groups with zero OHLCV/trade-count mismatches. Latest 15m close: 20:44:59.999 UTC. Historical-only recovery is excluded from prospective forward evidence.

## Daily paper audit

All eleven successful main/event=schedule daily JSON artifacts (#7–#13, #15, #17, #20, #21) were downloaded. All 11/11 ZIP CRC checks and SHA-256 comparisons passed. Their artifact IDs are 14729919613, 14779148578, 14875024558, 14975899439, 15074552333, 15161958107, 15239147281, 15287296240, 15335563707, 15437895611, and 15557529030.

Across the eleven rolling reports: 249 read records (not 249 distinct unique source captures across overlapping windows), 20 duplicate observations counted within the individual report windows, and per-report missing bars shown in the JSON. The report record counts are 19, 29, 22, 23, 23, 23, 23, 27, 27, 21 and 12. Earlier reports include mixed-event source IDs; strict reports #20 and #21 use the successful scheduled-run allowlist and explicitly exclude non-scheduled artifacts.

Trade ledger across those reports:
- Six `DATA_GAP` candidates.
- One legacy `OPEN` after only two forward bars.
- One legacy `SL` without causal-entry metadata; exclude it from valid causal performance.
- Zero valid resolved causal outcomes.

Latest [daily #21 / run #46783924807](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46783924807): 12 records, zero duplicates, 12 unique closed bars per timeframe. Expected/observed bars are 96/12 (15m), 48/12 (30m), and 24/12 (1h); internal missing bars 79/34/12; coverage 12.5%/25%/50%. It has zero candidates, open trades, closed trades or resolved outcomes. This is insufficient data, not evidence of no signals or profitability.

All daily reports retain the illustrative 7 bps one-way-per-side cost assumption; it is not measured spread, slippage or funding. `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified`, and `profitabilityClaimAllowed` remain false. No JSON failures/errors were present in the inspected daily reports.

Daily #22 is not yet due at the cutoff; its configured time is 23:28 UTC on Dec 2 / 07:28 Manila on Dec 3. Inspect only after the actual successful scheduled run appears.

## Independent Classic Macro-Off status

Original source-supported configuration remains EMA9/21 closed-bar crossover, seven factors with minimum 5/7, ADR14, ATR14×1.5 and 1R/2R/3R, with Macro-On eight-factor and BTC-only experimental Lab kept separate. The original Pine source hash recorded in the project is `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de` (64,246 bytes); it defaults Macro-On, so Classic Macro-Off explicitly selects `macroFactorOnInput=false`.

The latest raw capture is still #259, so there is no new candle snapshot to create a new independent signal calculation in this run. Previously reproduced #259 Macro-Off scores remain 15m 4/7 bull and 1/7 bear; 30m 3/7 and 2/7; 1h 1/7 and 4/7. No EMA9/21 cross, candidate or risk ladder. ADR14 3,115.142857 USDC; UTC-day range usage 49.307530%; ATR14×1.5 distances 289.427750 / 457.633758 / 686.847502 USDC (15m/30m/1h). This is formula reproduction, not certified TradingView parity.

Outstanding parity work remains VWAP anchoring/session, lower-timeframe `request.security` merge, indicator initialization, ADR session boundaries, screenshot stop discrepancy and authenticated full closed-bar TradingView exports. Do not alter original source settings to force a match.

## Remaining blockers and safety

- Branch metadata confirms `main.protected=false`; branch protection/rulesets still require administrator-capable API access.
- No deterministic scheduled workflow failure or new production-code defect was found, so no source/workflow change was justified.
- Keep Macro-On, Lab, docs/Pages chart and source settings unchanged.
- No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claims.
