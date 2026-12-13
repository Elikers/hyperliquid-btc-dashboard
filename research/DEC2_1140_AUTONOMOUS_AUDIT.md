# ELIKERS BTC dashboard — autonomous QA audit

**Audit cutoff:** 2026-12-02 11:40:19 Asia/Manila / 03:40:19 UTC  
**Repository:** Elikers/hyperliquid-btc-dashboard  
**Audited main:** ccfa00746b95b2834a7359818c7ee84074d1e8f6  
**Main signature:** GitHub verified=true, reason=valid

## Executive result

- Current main is the post-merge documentation commit for PR #122. PR-head CI #46803608898 and main push CI #46803659675 both passed. The main job log explicitly reports **319 tests, OK**.
- The exact seven-page Actions inventory contains **667 runs**. Capture has **246/246** successful main-branch schedule executions; daily paper audit has **11/11**. There are **zero scheduled failures and zero scheduled incomplete runs**.
- The latest scheduled capture is #251 / run [46802113802](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46802113802). Its snapshot is 17.49 minutes old at cutoff; #252 was not visible after the 03:37 UTC configured opportunity. The next :42 UTC opportunity was still in the future. Do not infer an exact missed cron slot or a failed run.
- Capture #251's four archives and all eleven scheduled daily-audit archives were re-downloaded. Every ZIP CRC passed and every downloaded SHA-256 matched GitHub artifact metadata.
- Independent recalculation of #251's Classic Macro-Off seven-factor votes, EMA crossover, ADR14 and ATR14 matched the stored Macro-Off research output. No new EMA9/21 crossover occurred; the session gate also blocked entries. This is reproduction of the repository's research implementation, **not TradingView parity certification**.
- No deterministic code/test failure was found. No production source, workflow, original Pine setting, or Pages chart change was justified.

## Actions inventory and event classification

The requested endpoint was fetched with per_page=100 and all seven pages were read: **667/667** records.

| Workflow | Total runs | Main event=schedule successes | Scheduled failures | Scheduled incomplete |
|---|---:|---:|---:|---:|
| Capture BTC research candles | 251 | 246 | 0 | 0 |
| BTC paper research daily audit | 21 | 11 | 0 | 0 |

Capture also has five successful push runs. Daily audit has nine successful push runs and one failed push run. Across the complete repository inventory there are **15 failures: 8 push and 7 pull_request; none is scheduled**.

Historical reference classification:
- [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) — successful **push** daily-audit smoke on 2026-11-21, not a scheduled execution.
- [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) — first genuine **schedule** capture.
- [#44897739711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897739711) — historical failed **push** daily-audit run, not a scheduled failure.
- [#46536798032](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46536798032) — historical pull_request fixture failure; its timestamp regression is fixed and passes on current main.

## Capture cadence

Current workflow cron remains 7,12,22,27,37,42,52,57 UTC (eight best-effort opportunities/hour). It is not a guaranteed 15-minute collection service.

Latest run [#251](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46802113802):
- Event= schedule, branch=main, conclusion=success.
- Started 2026-12-02 03:22:42 UTC; snapshot timestamp 03:22:49.605 UTC; completed 03:22:57 UTC.
- All 16 job steps passed, including compileall, the offline research suite and all artifact uploads.
- Capture log: **Ran 319 tests in 0.492s — OK**.
- At 03:40:19 UTC the snapshot age was **17.49 minutes**. No #252 appeared after the :37 opportunity; :42 was still future.

Across 245 adjacent genuine scheduled-capture run-start intervals:
- minimum 38.87m; median 58.07m; p90 84.71m; p95 103.51m; maximum 150.03m;
- **245/245** exceed 15m; 101 exceed 60m, 19 exceed 90m, 7 exceed 120m;
- #250→#251 was 142.50m.

These are observed run-start gaps, not exact missed-cron-slot attribution. GitHub schedule delivery is best-effort; a successful run does not imply continuous observation.

## Capture #251 artifact integrity

All four artifact ZIPs were downloaded and checked with ZIP CRC plus SHA-256 against GitHub metadata. The embedded canonical JSON digests for forward, Lab and historical-only records were also independently recomputed.

| Artifact | Artifact ID | ZIP bytes | SHA-256 |
|---|---:|---:|---|
| btc-research-candles-46802113802 | 15567595077 | 152,495 | 088ec414f9383af5aef1a7c5b4b90f3192f831a0239d8a5d5a63d8696bfa7e4c |
| btc-liquidity-forward-46802113802 | 15567181039 | 724 | f4790420f38a22efe150745c411cff25de72a955b28d75dbb9ba65c465635488 |
| btc-paper-evidence-46802113802 | 15566851469 | 932 | 03a822210d36283aef5e473edf65d297a6432064cb9e452c73e1df4321f2a346 |
| btc-historical-candles-46802113802 | 15566574644 | 4,760 | f4fd75a265cd4c76bd99b9001e29bba60c43651559625fc49dbe1a7d4f677d95 |

Embedded digest checks:
- forward recordSha256: 14a46faa893f8dee9b1b7fa43f81a35fc4a8c9a189435650e5d8b76797ab1318 — matched;
- Lab recordSha256: 30faece1280b6e503b8169a2e63fc294689b151c871e2d9ccc206380ea4fcff9 — matched;
- historical archiveSha256: 15515fa65e688753b7a92c362d1d70b906113294c21ba90be69b11e1809af929 — matched.

Raw historical lookback candle quality:

| Timeframe | Bars | Duplicate timestamps | Internal gaps | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2,600 | 0 | 0 | 0 |
| 30m | 1,300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

Independent aggregation from 15m reconstructed 1,299 complete 30m groups and 649 complete 1h groups, with zero OHLCV mismatches. The bounded lookback has one incomplete/non-overlapping boundary group for each higher timeframe. The 24-hour recovery archive is explicitly historicalOnly=true and recoveredCandlesAreForwardObservations=false; these 96/48/24 recovered bars are not forward observations.

## Daily paper audit #21

[Run #21](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46783924807) is a genuine successful main-branch event=schedule execution. It started 2026-12-02 01:02:14 UTC and completed 01:02:39 UTC, about **94m14s after** its configured 2026-12-01 23:28 UTC opportunity. It was delayed, not failed or missing.

Artifact btc-paper-audit-46783924807:
- artifact ID 15557529030; 2,656 ZIP bytes;
- SHA-256 1d8675853619898c19d31277687a0b1baccacf73c1bbf76e498405deb7c50d37;
- ZIP CRC and SHA-256 both passed;
- one daily_forward_audit.json, 12 source records, all twelve source run IDs independently matched successful main-branch schedule capture runs;
- zero duplicate observations and no artifact-limit truncation.

24-hour closed-candle coverage:

| Timeframe | Observed | Expected | Unobserved | Internal missing | Coverage |
|---|---:|---:|---:|---:|---:|
| 15m | 12 | 96 | 84 | 79 | 12.5% |
| 30m | 12 | 48 | 36 | 34 | 25.0% |
| 1h | 12 | 24 | 12 | 12 | 50.0% |

The report's schedule audit found 12 successful scheduled runs, zero failures/incomplete, 192 configured opportunities under the current cron, a 6.25% run/opportunity ratio and a 150.03m largest run gap. It explicitly does not verify exact missed cron slots. The next daily audit #22 is not due until 2026-12-02 23:28 UTC (2026-12-03 07:28 Manila).

### All eleven scheduled daily-audit archives

All eleven ZIPs were downloaded again. Every CRC check passed and every SHA-256 matched GitHub artifact metadata.

| Report | Artifact ID | Bytes | SHA-256 |
|---:|---:|---:|---|
| #7 | 14729919613 | 2,433 | 6848eb0beb2acaa329072e976e9ec668c99298ffb0d7b839ec9a8b4c826c3230 |
| #8 | 14779148578 | 2,702 | e92e0c627d4e344acd7f175da9acdb2920850a25b714296070847237c86213e1 |
| #9 | 14875024558 | 2,692 | a9ef824d090a59bd898a4cf100f361484ad593556ab318e31a5dc625aaf15132 |
| #10 | 14975899439 | 2,750 | 7579f15eef6c1bed381b62e8ec6b746e18987df79ae9cc1444122ad89fa959d8 |
| #11 | 15074552333 | 2,777 | cb03b641f8892dc6b786344ab37444072b24b568045b49918b60dc1e852b0aa6 |
| #12 | 15161958107 | 2,597 | dd48e6c174e28aef8139be354023bb0fe4f17af05c0dc7f40dcd6fd0a58f3e0a |
| #13 | 15239147281 | 2,736 | 99f7cb975e3eb298cabf9a530dd8cea9f7fddce960301abc7a174f398b9e05a2 |
| #15 | 15287296240 | 2,949 | 6748ee3a24b315723edc29812e58f806fbb5458eb1d7b5ea93298384fe9764f6 |
| #17 | 15335563707 | 2,968 | 9ba6561a3fb890f4bb1232b58cd0c81abdfe112c888354119742f4c01d934f5f |
| #20 | 15437895611 | 3,173 | 302012a00c86be1f9c19e022b7127a2e43172a71231b08374f824c0a4b3e463b |
| #21 | 15557529030 | 2,656 | 1d8675853619898c19d31277687a0b1baccacf73c1bbf76e498405deb7c50d37 |

Historical report metrics (15m/30m/1h internal missing bars):

| Report | Records | Duplicates | Internal missing | Trade rows |
|---:|---:|---:|---:|---|
| #7 | 19 | 6 | 33/9/0 | 0 |
| #8 | 29 | 7 | 66/20/0 | 0 |
| #9 | 22 | 0 | 70/24/2 | 1 DATA_GAP |
| #10 | 23 | 0 | 71/24/1 | 2 DATA_GAP |
| #11 | 23 | 1 | 71/24/2 | 2 DATA_GAP, 1 legacy OPEN after 2 bars |
| #12 | 23 | 0 | 70/24/1 | 0 |
| #13 | 23 | 0 | 70/24/1 | 1 legacy SL excluded as noncausal |
| #15 | 27 | 3 | 67/21/0 | 0 |
| #17 | 27 | 3 | 66/20/0 | 0 |
| #20 | 21 | 0 | 74/27/3 | 1 causal DATA_GAP after 1 forward bar |
| #21 | 12 | 0 | 79/34/12 | 0 |

**Evidence provenance:** reports #7–#17 are historical mixed-event snapshots. Their 216 distinct source capture IDs comprise 211 schedule runs and five push runs: 44895884495, 44956151280, 44959978832, 44966844586 and 46232902907. Do not describe those older ledgers/coverage as strictly scheduled-only. The PR #90 collector fix allowlists completed successful main-branch schedule captures and validates capture timestamps. Reports #20 and #21 are strict scheduled-only reports; #21's twelve source IDs were independently checked against the current Actions inventory.

Across overlapping historical reports there are six DATA_GAP candidates, one legacy OPEN after only two observed bars, and one legacy SL excluded because causal entry proof is absent. These reports overlap and are not independent samples. There are **zero valid resolved causal outcomes**. Report #21 has zero candidates/trades because its sparse observations produced no qualifying causal entry; this is not profitability evidence.

The 7 bps one-way-per-side cost remains illustrative, not measured spread, slippage, funding or fills. Report flags remain false for original-source verification, Discord eligibility, automatic trading, profitable-strategy verification and profitability claims.

## Independent original Viprasol Classic Macro-Off reproduction

The original Library Pine v6 file Pasted text(20261120-173911).txt was re-materialized and hashed: **64,246 bytes**, SHA-256 00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de.

Source inputs verified from the original file:
- EMA 9/21; bar-close confirmation enabled;
- minimum score 5; macroFactorOnInput default is true, so Classic Macro-Off is an explicit override to false and uses seven technical factors;
- 15-minute RSI confirmation;
- America/New_York Europe 03:00–12:00 and US 08:00–17:00 sessions; weekend block;
- ADR14 from completed daily ranges, block at 100% used;
- ATR14 × 1.5 stop; 1R/2R/3R targets; breakeven after TP1.

I independently re-executed the current main factors.py calculation against #251's downloaded raw candles and compared it with the nested viprasolClassicMacroOff output. Votes matched exactly:

| Timeframe | Bull | Bear | New EMA9/21 crossover |
|---|---:|---:|---|
| 15m | 1/7 | 6/7 | None |
| 30m | 2/7 | 5/7 | None |
| 1h | 1/7 | 4/7 | None |

All last bars were outside the configured New York windows (22:00, 21:30 and 21:00 on Dec 1). No crossover or session permission means no candidate or risk ladder.

- ADR14: **3,115.142857 USDC**; UTC-day range usage: **17.5915%**.
- ATR14 (15m/30m/1h): **225.821603 / 312.631256 / 485.083207**.
- ATR × 1.5: **338.732404 / 468.946885 / 727.624810**.

The 8-factor Macro-On path remains separate and blocked by unverified NQ1! provenance. The BTC-only experimental Liquidity Lab remains separately labeled, with no candidate. The compact forward paper evidence is explicitly Classic Macro-Off. No Pine settings were changed and no original source code was copied into the public repository.

This is independent reproduction of the current research implementation only. TradingView parity remains unverified for VWAP session anchoring, lower-timeframe request.security merging, DMI/ADX and ATR initialization, ADR daily-session boundaries and exact original reference bars including zero-signal bars.

## Source, Pages, CI and permissions

Inspected current capture and daily workflows, candle collector, seven-factor calculation, Classic Macro-Off decision gate, ADR/ATR/risk modules, scheduled-only artifact collector, causal paper ledger, tests and Pages files.

- Current main CI [#46803659675](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46803659675): job succeeded; syntax, offline market-data/parity tests and no-live-alert check passed; log reports **319 tests, OK**.
- Capture #251's pre-sampling suite also reports **319 tests, OK**.
- Pages hashes are unchanged: docs/index.html 1a12b4ba4811fa44beef7041a2b76fc1c63c054e; docs/app.js a356480ba9ff88df11e950ce9c06ae407ff57661.
- Main reports protected=false; repository rulesets endpoint returns an empty list. Branch-protection GET returns HTTP 403 Resource not accessible by integration. An owner/admin must configure required checks, reviews and force-push protection through an administrator-capable session.

No code/test defect justified a production repair. No production source, workflow, original Pine setting, Macro-On, Classic Macro-Off, experimental Lab or Pages file was changed.

## Safety disposition and next steps

All work remains research-only:
- no paid feeds or secrets;
- no live Discord trading alerts;
- no wallet orders or automatic trading;
- no original-source verification, profitable-strategy verification or profitability claim.

Next: monitor genuine scheduled capture #252 and subsequent run intervals; inspect daily audit #22 after its Dec 2 23:28 UTC schedule; continue independent Pine parity without changing source settings; keep Macro-On, Classic Macro-Off and Lab separate; obtain administrator branch protection.
