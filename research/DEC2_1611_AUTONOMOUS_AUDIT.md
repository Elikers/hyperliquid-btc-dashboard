# Connected-GitHub autonomous audit — 2026-12-02 16:11 Manila / 08:11:12 UTC

## Scope and disposition

Read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md` and `research/VERIFICATION_STATUS.md` before inspecting the current main branch, source, Actions history, job logs and artifacts. Current main is signature-verified `cdac2a2d724dd17a5cdee385bdf79c71e5ecf002`. This audit found one new genuine scheduled capture (#253), but did not find restored 15-minute reliability, a new daily audit, a deterministic production-code defect, or evidence supporting a profitability claim. Documentation only is changed by this audit; production source, workflows, original Pine settings and Pages assets are untouched.

## Actions inventory and provenance

The exact requested Actions API endpoint was paginated across seven pages: **685 total runs** (291 schedule, 243 push, 149 pull_request, 2 workflow_dispatch). There are **15 historical failures**, all non-scheduled: 8 push and 7 pull_request. No scheduled failure or incomplete execution appears in the inventory.

- `Capture BTC research candles`: 253 total runs, comprising **248 successful main/event=schedule** runs and 5 push runs. No scheduled failure.
- `BTC paper research daily audit`: 21 total runs, comprising **11 successful main/event=schedule** runs and 10 push runs (9 successful, 1 failed). No scheduled failure.
- [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259), 2026-11-21, is the verified push-triggered daily-audit smoke; it is not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

## New scheduled capture #253

[Run #46835640670](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46835640670) is a completed successful `event=schedule` run on main SHA `cdac2a2d724dd17a5cdee385bdf79c71e5ecf002`. It started at **07:48:04Z**, froze the snapshot at **07:48:17.940Z**, and completed at **07:48:29Z**. All 16 job steps succeeded; the pre-sampling research suite logged **319 tests passed**.

At the 08:11:12Z cutoff, #253 was 23m08s old by run start and 22m54s old by snapshot. No #254 was visible. Configured opportunities at 07:52, 07:57 and 08:07 had passed; 08:12 was the next future opportunity. This is an observation gap, not proof of exactly which cron dispatches GitHub skipped.

The #252-to-#253 start interval was **132.38 minutes**. Across **247** adjacent successful scheduled-capture intervals: minimum **38.87m**, median **58.08m**, p90 **85.30m**, p95 **104.30m**, maximum **150.03m**; **247/247** exceed 15m, 103 exceed 60m, 21 exceed 90m and 9 exceed 120m. The configured eight cron opportunities/hour (`7,12,22,27,37,42,52,57`) are best-effort, not a guaranteed 15-minute collector.

## Capture #253 artifact integrity

Downloaded all four archives, tested ZIP CRCs, independently calculated SHA-256, and compared the results to GitHub artifact metadata. **4/4 passed**:

| Artifact | ID | SHA-256 |
|---|---:|---|
| `btc-historical-candles-46835640670` | 15582325689 | `84399a5bcf669361e257575aa3bcd0739cf7d0695ee304b5ed760422e23af4e5` |
| `btc-liquidity-forward-46835640670` | 15581846856 | `d19aadb9c02bb0949204a40d929fb326c08139cddea7d0fb00aff2cb6cca2c2b` |
| `btc-research-candles-46835640670` | 15581243429 | `0dd48042cef15a138b12d21a7f32676a150a8b419ba203c9732a5fb2b4696e1d` |
| `btc-paper-evidence-46835640670` | 15581054240 | `5abe967adc32155af57666137934ece8eda2ee6088ff493fc308e08c07d083c9` |

Raw closed candles contain **2,600 / 1,300 / 650** 15m/30m/1h bars, with zero duplicate timestamps, internal gaps or invalid OHLCV. Independent aggregation of 15m bars exactly reconstructed **1,299 complete 30m** and **649 complete 1h** groups; each higher timeframe has one leading partial lookback group and there are zero OHLCV mismatches.

Embedded JSON hashes independently recomputed:
- Classic Macro-Off forward record: `44147d7b9f5462c3441dec3ef1b32bf85a0815afdae2676117466b4585972a4e`.
- Separate prospective Liquidity Lab record: `205982f85e88b1e9f7f9cbd793d4842d2010ef9779d1d66e17787dd1f166540c`.
- Historical-only archive: `d958949aec1cee5d9fde49cd8ac7b828f677402bbb5c5e285e15d024eb033176`.

The historical archive contains 96/48/24 bars and explicitly marks `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`. Do not add those recovered candles to prospective sample size. The compact Classic forward artifact contains one new observation per timeframe, not continuous forward coverage.

## Independent Classic Macro-Off reproduction

Re-materialized the original Library Pine v6 file `Pasted text(20261120-173911).txt`: **64,246 bytes**, CRLF SHA-256 `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`.

The source defaults to Macro-On (`macroFactorOnInput=true`); Macro-Off is an explicit source-supported setting. In Macro-Off, the factor denominator is 7 and the default minimum score remains 5. Original inputs include EMA9/21, bar-close confirmation, 15m RSI14 confirmation, MACD12/26/9, DMI14/14, volume SMA20, ADR14 with a 100% exhaustion threshold, ATR14 × 1.5, three targets at 1R/2R/3R, and breakeven after TP1. New entries are gated by the original New York Europe/US windows and weekend filter.

Independent calculations from #253 raw candles using the current research calculation modules reproduce the compact record:
- 15m: **3/7 bull, 2/7 bear**.
- 30m: **2/7 bull, 3/7 bear**.
- 1h: **1/7 bull, 4/7 bear**.
- No new closed-bar EMA9/21 crossover on any timeframe; all three latest bars are outside the configured New York sessions. No candidate, entry or risk ladder.
- ADR14 **3,115.142857 USDC**, current UTC-day range use **24.7501%**.
- Independently calculated ATR14: **199.7460 / 296.9281 / 461.6441** (15m/30m/1h); ATR × 1.5: **299.6190 / 445.3921 / 692.4662**.

These calculations reproduce the current research implementation, not certified TradingView parity. VWAP session anchoring, lower-timeframe `request.security` merging, DMI/ADX and ATR initialization, and ADR daily-session semantics remain unverified. The separate Macro-On eight-factor output still carries `NQ1_MACRO_UNVERIFIED`; the experimental BTC-only Lab remains isolated and has no candidate. Do not merge these paths or tune original settings.

## Daily paper audit and all eleven artifacts

Daily #21 [run #46783924807](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46783924807) remains the latest genuine scheduled audit. Daily #22 is not due until **2026-12-02 23:28Z**.

Downloaded all eleven `btc-paper-audit-*` archives (#7, #8, #9, #10, #11, #12, #13, #15, #17, #20, #21). **11/11 ZIP CRC and GitHub SHA-256 checks passed**:

| Audit | Artifact ID | SHA-256 |
|---:|---:|---|
| #7 | 14729919613 | `6848eb0beb2acaa329072e976e9ec668c99298ffb0d7b839ec9a8b4c826c3230` |
| #8 | 14779148578 | `e92e0c627d4e344acd7f175da9acdb2920850a25b714296070847237c86213e1` |
| #9 | 14875024558 | `a9ef824d090a59bd898a4cf100f361484ad593556ab318e31a5dc625aaf15132` |
| #10 | 14975899439 | `7579f15eef6c1bed381b62e8ec6b746e18987df79ae9cc1444122ad89fa959d8` |
| #11 | 15074552333 | `cb03b641f8892dc6b786344ab37444072b24b568045b49918b60dc1e852b0aa6` |
| #12 | 15161958107 | `dd48e6c174e28aef8139be354023bb0fe4f17af05c0dc7f40dcd6fd0a58f3e0a` |
| #13 | 15239147281 | `99f7cb975e3eb298cabf9a530dd8cea9f7fddce960301abc7a174f398b9e05a2` |
| #15 | 15287296240 | `6748ee3a24b315723edc29812e58f806fbb5458eb1d7b5ea93298384fe9764f6` |
| #17 | 15335563707 | `9ba6561a3fb890f4bb1232b58cd0c81abdfe112c888354119742f4c01d934f5f` |
| #20 | 15437895611 | `302012a00c86be1f9c19e022b7127a2e43172a71231b08374f824c0a4b3e463b` |
| #21 | 15557529030 | `1d8675853619898c19d31277687a0b1baccacf73c1bbf76e498405deb7c50d37` |

Per-report observations (read records / duplicate observations / ledger missing internal bars 15m-30m-1h / notable hypothetical rows):

| Audit | Records | Duplicates | Missing bars | Trade/flag notes |
|---:|---:|---:|---|---|
| #7 | 19 | 6 | 33/9/0 | No trade rows |
| #8 | 29 | 7 | 66/20/0 | No trade rows |
| #9 | 22 | 0 | 70/24/2 | 1 DATA_GAP |
| #10 | 23 | 0 | 71/24/1 | 2 DATA_GAP |
| #11 | 23 | 1 | 71/24/2 | 2 DATA_GAP; legacy OPEN after only 2 observed bars |
| #12 | 23 | 0 | 70/24/1 | No trade rows |
| #13 | 23 | 0 | 70/24/1 | Legacy SL is noncausal and excluded |
| #15 | 27 | 3 | 67/21/0 | No trade rows |
| #17 | 27 | 3 | 66/20/0 | No trade rows |
| #20 | 21 | 0 | 74/27/3 | Causal 1h SHORT; one forward bar then DATA_GAP |
| #21 | 12 | 0 | 79/34/12 | No candidates or trade rows |

The reports are overlapping rolling windows, not independent samples. Older reports #7–#17 are mixed-event provenance: their 216 source capture IDs include five push runs (`44895884495`, `44956151280`, `44959978832`, `44966844586`, `46232902907`). All five are verified `event=push`, not scheduled. Reports #20 and #21 are strict scheduled-only; the twelve source IDs in #21 were each independently matched to successful main-branch scheduled capture runs.

Report #21 has 12 source records, zero duplicate observations, 24-hour coverage **12/96 (15m), 12/48 (30m), 12/24 (1h)** and internal missing bars **79/34/12**. Its schedule summary records 12 successful scheduled runs out of 192 configured opportunities, zero failures and zero incomplete runs; the ratio is a volume comparison, not exact missed-slot attribution. It has zero candidates, zero open trades, zero closed trades and zero resolved causal outcomes. Across the audited reports there are zero valid resolved causal outcomes. The #13 SL exit candle opened before its first observation and is noncausal; #11's two-bar OPEN is not performance evidence; #20's causal short has no verified exit.

The 7 bps one-way-per-side fee assumption is illustrative, not measured execution cost. `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified` and `profitabilityClaimAllowed` remain false. Zero trades or sparse observations are not evidence of profitability.

## Failures, permissions and next work

No deterministic source/test failure justified a production repair. Capture #253's own code verification and 319-test suite passed. The main branch remains unprotected (`protected=false`, rulesets empty); branch-protection GET returns HTTP 403 `Resource not accessible by integration`, so an administrator-capable connection is required. `docs/index.html` and `docs/app.js` were not changed. No paid feed, secret, live Discord trade alert, wallet order, automatic trading or profitability claim was introduced.

Next: verify #254 and the next actual interval; inspect daily #22 only after its schedule; continue per-bar Pine parity using authenticated TradingView reference exports; preserve Classic Macro-Off, Macro-On eight-factor and experimental Lab as separate paths.