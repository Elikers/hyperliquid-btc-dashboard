# December 8, 2026 — 18:12 Manila autonomous QA refresh

Audit cutoff: 2026-12-08 18:12:16 Manila (10:12:16 UTC). Main is still `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; do not confuse the open documentation PR with deployed main. Read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md` and `research/VERIFICATION_STATUS.md` before this refresh. Detailed evidence: [DEC8_1812_CAPTURE373_DAILY27_AUDIT.md](research/DEC8_1812_CAPTURE373_DAILY27_AUDIT.md).

## Actions inventory and event provenance

Fetched all 10 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: GitHub total **1,104**, newest **1,000** inspected (104 outside the returned window). Event counts: **421 schedule, 353 pull_request, 226 push**. Outcomes: **993 success, 7 failure**. All seven failures are non-scheduled: **5 pull_request and 2 push; 0 schedule**. Failure records: research-safety PR runs #269/#97/#92/#91/#86 and historical-backtest push runs #5/#2. No scheduled capture or scheduled daily-audit failure appears in the inspected window.

There are **354 successful main/event=schedule** `Capture BTC research candles` runs, #20–#373, in the returned window. Across 353 consecutive intervals: minimum **38.05m**, median **59.87m**, P90 **101.58m**, P95 **128.32m**, maximum **164.67m**; **353/353** exceed 15m and **174** exceed 60m. Latest #372→#373 interval **67m43s**. Latest #373 [48027343059](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48027343059) is main/event=schedule/success at 2026-12-08 09:14:21 UTC / 17:14:21 Manila. At cutoff it was about 58m old; #374 was not in the API window. Cron remains best-effort, not a 15-minute guarantee.

Daily audit inventory: **17 genuine main/event=schedule** executions (#11–#27) and **7 push** executions. Only the 17 scheduled runs count as daily audits. Latest #27 [47951893541](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47951893541), main/event=schedule/success, 2026-12-08 00:14:20 UTC / 08:14:20 Manila. #28 is not due until 23:28 UTC / Dec 9 07:28 Manila. Push-triggered daily workflow executions are excluded.

Historical references: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) (2026-11-21) is a push smoke, not scheduled evidence; it had only two observations. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture. Neither two bars nor zero trades is profitability evidence.

## Capture #373 — actual archives

Run metadata confirms main, `event=schedule`, success, SHA `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Downloaded all four actual artifacts; ZIP CRC and JSON parsing passed, and local SHA-256 matched GitHub artifact `digest` metadata:

- `btc-research-candles-48027343059`, artifact **16152935961**, **154,185 B**, SHA-256 `ea5affa3d0efbce63135037745806cced7c2be8a4acf81918a75075b750196e1`.
- `btc-historical-candles-48027343059`, artifact **16152656202**, **4,786 B**, SHA-256 `ae5877d7a986775ee5ad0a810d241c825f3a5666e23ceb848774145677a93fdd`.
- `btc-liquidity-forward-48027343059`, artifact **16152277102**, **708 B**, SHA-256 `063c6e8000ce2ae9691074de43262a924ebe4723c06a9bf522ee46dfd288e403`.
- `btc-paper-evidence-48027343059`, artifact **16153236004**, **889 B**, SHA-256 `be51ead93c24fc09b89a3c51a8ca8456a63b400213abdb9ed2434d85649d2485`.

Raw `closedCandles`: 15m/30m/1h **2,600/1,300/650**, each zero duplicate timestamps, zero interval gaps, zero invalid OHLCV/negative volume. Cross-timeframe reconstruction in `research_candidates.json` reports 1,300 complete 30m groups and 650 complete 1h groups, zero mismatches. Historical archive is explicitly `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`; do not mix it into prospective ledger evidence.

Classic Macro-Off #373: 15m bull 6/7, 30m 5/7, 1h 4/7 bull/1/7 bear; no new EMA9/21 crossover on any timeframe. ADR14 **3,948.2857 USDC**, utilization **36.0663%**. No candidate or risk ladder. This is calculated research evidence, not verified Pine parity.

## Daily audit #27 — actual JSON

Downloaded `btc-paper-audit-47951893541`, artifact **16119761513**, **3,237 B**. ZIP CRC, JSON parse and SHA-256 all passed; archive digest `3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0` matched GitHub metadata.

- Read records **20**; duplicate observations **1**.
- 24h observed unique bars: 15m **20/96** (76 missing, 20.83%); 30m **20/48** (28 missing, 41.67%); 1h **19/24** (5 missing, 79.17%).
- Ledger missing counts: **71/26/5** (15m/30m/1h); distinct from the window coverage missing counts.
- Hypothetical trades: one LONG 15m and one LONG 30m; both unresolved `DATA_GAP`, with one and two forward bars respectively. Closed/resolved **0**, exit prices null, realized R unavailable.
- Illustrative fee assumption **7 bps one-way per side**, not measured execution.
- `performanceSufficient=false` across timeframes; `originalViprasolVerified=false`, `discordEligible=false`, `automaticTrading=false`, `profitableStrategyVerified=false`, `profitabilityClaimAllowed=false`.
- The 24h schedule-health subreport counts 20 successful observed scheduled runs versus 192 configured opportunities under the current cron; it explicitly says exact missed slots are not verified and the ratio can be misleading across cron changes.

## Source, CI and safety

Re-read main workflows and source. Capture cron is `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron `28 23 * * *` UTC. Capture workflow compiles research modules, runs unit tests before sampling, collects closed public candles, evaluates Classic Macro-Off, and keeps historical, liquidity Lab and compact paper evidence in separate artifacts. Macro-Off source preserves EMA9/21, 7 factors, threshold 5/7, ADR14 and ATR14×1.5 risk ladder 1R/2R/3R. Macro-On remains a separate eight-factor path with NQ1! provenance gate; BTC-only Lab remains experimental. Pine parity gaps remain VWAP/session anchoring, HTF RSI/security merge, DMI/ADX initialization and ATR warmup.

PR #203 remains open/unmerged; its current head is `c788bf29e3c9eaad37e480ec86b73bbcd8895290`. Exact-head research-safety CI runs #48029809245, #48029843734 and #48029881833 all report success. The latest main commit is unchanged from the 02:58 Manila documentation refresh; earlier assistant summaries describing later #371–#373 docs as already on PR were not yet reflected in PR head at this cutoff. This refresh is being added now on the existing PR branch, not directly to main. No deterministic current production defect established; no production/workflow schedule/Pages/source settings/secrets/Discord/wallet/trading permission changed. Research-only and profitability boundaries unchanged.

