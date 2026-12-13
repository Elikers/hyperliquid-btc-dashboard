# Connected-GitHub autonomous audit — 2026-12-02 17:02 Manila / 09:02:34 UTC

## Scope and disposition

Read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md` and `research/VERIFICATION_STATUS.md` before inspecting main, source, Actions, workflows and research artifacts. Current main is signed and verified at `2142c16830bf6d03106fca5904102380b9b0f7e4`; PR #131 is merged. This refresh found **no new capture after #253**, so the collection outage remains active. No daily #22 is due yet. No deterministic production-code or test defect was found; this is a verified operational observation gap, not a scheduled workflow conclusion=failure.

## Current main and CI

- Main: [`2142c16830bf6d03106fca5904102380b9b0f7e4`](https://github.com/Elikers/hyperliquid-btc-dashboard/commit/2142c16830bf6d03106fca5904102380b9b0f7e4), GitHub commit verification `verified=true`, reason `valid`.
- [PR #131](https://github.com/Elikers/hyperliquid-btc-dashboard/pull/131) is merged. It changed only `PROJECT_STATE.md`, `HANDOFF.md`, `research/VERIFICATION_STATUS.md` and its audit report.
- Main CI [#46840726758](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46840726758) is a successful `event=push` verification run on the current main SHA, **not a scheduled BTC capture**. Job `offline-tests` passed syntax, offline market-data/parity tests and no-live-alert checks; its log reports **319 tests passed**.
- The original Pine source, capture/audit workflows, Macro-Off/Macro-On settings, Lab and `docs/**` Pages chart were not changed.

## Actions inventory and event provenance

The exact requested Actions endpoint was paginated through seven nonempty pages (page 8 empty): **687 total runs**.

| Event | Runs |
|---|---:|
| schedule | 291 |
| push | 244 |
| pull_request | 150 |
| workflow_dispatch | 2 |

There are **15 historical failures**, all non-scheduled: **8 push + 7 pull_request**. No scheduled failure or incomplete run appears in the inventory. The failures are in Verify research safety (10), historical research backtest/forward audit (2), daily paper audit (1) and Pages deployment (2).

- `Capture BTC research candles`: 253 total runs = **248 main/event=schedule successes** + 5 push runs; zero scheduled failures.
- `BTC paper research daily audit`: 21 total runs = **11 main/event=schedule successes** + 10 push runs (9 successful, 1 failed); zero scheduled failures.
- [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259), 2026-11-21, remains the push-triggered daily-audit smoke, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

## Capture reliability — #253 remains latest

[Capture #253](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46835640670) is a completed successful main `event=schedule` run: started **07:48:04Z**, snapshot **07:48:17.940Z**, completed **07:48:29Z**; 16/16 job steps succeeded and its pre-sampling suite logged 319 tests passed.

At the **09:02:34Z** cutoff:
- #253 run-start age: **74.50 minutes**.
- No #254 visible.
- Ten configured opportunities after #253 had passed without a corresponding run visible: 07:52, 07:57, 08:07, 08:12, 08:22, 08:27, 08:37, 08:42, 08:52 and 08:57 UTC.
- 09:07 UTC is the next configured opportunity.
- This is an observed run-creation gap, not proof of exactly which cron dispatches GitHub skipped.

The #252→#253 interval was **132.38 minutes**. Across **247** adjacent successful scheduled-capture intervals: minimum **38.87m**, median **58.08m**, p90 **85.35m**, p95 **106.53m**, maximum **150.03m**; **247/247** exceed 15m, 103 exceed 60m, 21 exceed 90m and 9 exceed 120m. The workflow's eight best-effort UTC opportunities/hour (`7,12,22,27,37,42,52,57`) do not provide a 15-minute service guarantee.

The workflow uses a five-minute job timeout, a single capture concurrency group with `cancel-in-progress: false`, and the job normally completes in seconds. No queued/in-progress capture or failed scheduled execution explains the present absence. The Actions scheduler/dispatch path remains the operational uncertainty; changing strategy code or increasing cron entries is not justified by this evidence.

## Capture #253 artifacts

Downloaded all four archives, passed ZIP CRC checks and independently matched SHA-256 against GitHub artifact metadata (**4/4 verified**):

| Artifact | ID | SHA-256 |
|---|---:|---|
| `btc-historical-candles-46835640670` | 15582325689 | `84399a5bcf669361e257575aa3bcd0739cf7d0695ee304b5ed760422e23af4e5` |
| `btc-liquidity-forward-46835640670` | 15581846856 | `d19aadb9c02bb0949204a40d929fb326c08139cddea7d0fb00aff2cb6cca2c2b` |
| `btc-research-candles-46835640670` | 15581243429 | `0dd48042cef15a138b12d21a7f32676a150a8b419ba203c9732a5fb2b4696e1d` |
| `btc-paper-evidence-46835640670` | 15581054240 | `5abe967adc32155af57666137934ece8eda2ee6088ff493fc308e08c07d083c9` |

Raw historical closed bars: **2,600 / 1,300 / 650** for 15m/30m/1h; zero duplicate timestamps, internal gaps or invalid OHLCV. Independent aggregation of 15m reconstructed **1,299 complete 30m** and **649 complete 1h** groups with zero OHLCV mismatches; one bounded leading partial lookback group remains per higher timeframe.

Embedded hashes independently recomputed and matched:
- Classic forward record: `44147d7b9f5462c3441dec3ef1b32bf85a0815afdae2676117466b4585972a4e`.
- Separate Liquidity Lab record: `205982f85e88b1e9f7f9cbd793d4842d2010ef9779d1d66e17787dd1f166540c`.
- Historical-only archive: `d958949aec1cee5d9fde49cd8ac7b828f677402bbb5c5e285e15d024eb033176`.

Historical-only recovery contains 96/48/24 bars and marks `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`; it is not prospective sample size. The compact Classic forward artifact contains only **one new observation per timeframe**, not continuous forward coverage.

## Independent Classic Macro-Off reproduction

Re-materialized the original Library Pine v6 source `Pasted text(20261120-173911).txt`: **64,246 bytes**, SHA-256 `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`.

The source defaults to Macro-On; `macroFactorOnInput=false` is the explicit source-supported Macro-Off path. It preserves EMA9/21 closed-bar crossover, 7 technical factors with 5/7 minimum, RSI14, MACD12/26/9, DMI14/14, volume SMA20, confirmation RSI14 on 15m, ADR14 with 100% exhaustion gate, ATR14×1.5, 1R/2R/3R targets, breakeven after TP1, New York Europe/US windows and weekend blocking.

Independent calculation from #253 raw candles matches the compact research record:

| Timeframe | Bull | Bear | New EMA9/21 crossover |
|---|---:|---:|---|
| 15m | 3/7 | 2/7 | None |
| 30m | 2/7 | 3/7 | None |
| 1h | 1/7 | 4/7 | None |

No entry or risk ladder. ADR14 **3,115.142857 USDC**, UTC-day range use **24.7501%**. ATR14: **199.7460 / 296.9281 / 461.6441**; ATR×1.5: **299.6190 / 445.3921 / 692.4662** (15m/30m/1h).

This reproduces the research implementation, not certified TradingView parity. VWAP session anchoring, lower-timeframe `request.security` RSI merging, DMI/ADX and ATR initialization, and ADR daily-session boundaries still require independent contiguous TradingView reference exports including no-signal bars. Macro-On eight-factor remains separate and blocked by unverified NQ1! provenance; experimental BTC-only Lab remains separate.

## Daily paper audit — all eleven scheduled artifacts

Daily #21 [run #46783924807](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46783924807) remains the latest genuine scheduled daily audit. Daily #22's configured run time is **2026-12-02 23:28Z**, so it is not due at this cutoff.

Downloaded all eleven `btc-paper-audit-*` archives (#7, #8, #9, #10, #11, #12, #13, #15, #17, #20, #21); **11/11 ZIP CRC and GitHub SHA-256 checks passed**.

| Audit | Records | Duplicates | Missing 15m/30m/1h bars | Hypothetical rows |
|---:|---:|---:|---|---|
| #7 | 19 | 6 | 33/9/0 | None |
| #8 | 29 | 7 | 66/20/0 | None |
| #9 | 22 | 0 | 70/24/2 | 1 DATA_GAP |
| #10 | 23 | 0 | 71/24/1 | 2 DATA_GAP |
| #11 | 23 | 1 | 71/24/2 | 2 DATA_GAP; 1 legacy OPEN after 2 bars |
| #12 | 23 | 0 | 70/24/1 | None |
| #13 | 23 | 0 | 70/24/1 | 1 legacy SL, excluded as noncausal |
| #15 | 27 | 3 | 67/21/0 | None |
| #17 | 27 | 3 | 66/20/0 | None |
| #20 | 21 | 0 | 74/27/3 | 1 causal 1h SHORT, then DATA_GAP |
| #21 | 12 | 0 | 79/34/12 | None |

These are overlapping rolling reports, not independent samples. Reports #7–#17 are mixed-event provenance: their 216 source capture IDs include five push runs (`44895884495`, `44956151280`, `44959978832`, `44966844586`, `46232902907`). Each is `event=push`, not scheduled. Reports #20 and #21 are strict scheduled-only; #21's twelve source IDs independently match successful main-branch scheduled captures.

Report #21 has 12 records, zero duplicate observations, 24-hour coverage **12/96 (15m), 12/48 (30m), 12/24 (1h)**, and internal missing bars **79/34/12**. It has zero candidates, zero open trades, zero closed trades and zero resolved outcomes. Its schedule report records 12 successful runs out of 192 configured opportunities (6.25% volume ratio), zero failures and zero incomplete runs; this is not an exact missed-slot count.

Across the audited reports there are six DATA_GAP rows. The #11 legacy OPEN has only two forward bars and is not a result. The #13 legacy SL is noncausal because its exit candle opened before first observation, so it is excluded from valid resolved causal performance. The #20 SHORT has a causal first executable 1h open, one forward bar, then DATA_GAP without a verified exit. There are **zero valid resolved causal outcomes**.

The 7 bps one-way-per-side cost remains illustrative, applied to entry plus exit notional; it is not measured spread, slippage, funding or fills. All artifacts keep `originalViprasolVerified=false`, `discordEligible=false`, `automaticTrading=false`, `profitableStrategyVerified=false`, and `profitabilityClaimAllowed=false`. Zero trades or two observed bars are not profitability evidence.

## Permissions and next work

- Main branch remains unprotected (`protected=false`); rulesets list is empty and branch-protection GET returns HTTP 403 `Resource not accessible by integration`. An administrator-capable GitHub connection is required.
- No deterministic source/test failure justified a code repair. Do not change strategy parameters or workflows to mask missing observations.
- Keep the working read-only Pages chart, original source/settings, Classic Macro-Off, separate Macro-On eight-factor and experimental Lab unchanged.
- Next: verify capture #254 and actual intervals; inspect daily #22 only after its scheduled completion; continue per-bar Pine parity with independent TradingView exports; resolve branch protection through administrator access.
- No paid feeds, secrets, live Discord trade alerts, wallet orders, automatic trading or profitability claims were introduced.
