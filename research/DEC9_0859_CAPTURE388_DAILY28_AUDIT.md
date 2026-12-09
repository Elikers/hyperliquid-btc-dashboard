# December 9, 2026 — 08:59 Manila autonomous audit (capture #388 / daily #28)

Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Audit cutoff: 2026-12-09 08:59:51 Manila (00:59:51 UTC). This is a documentation-only evidence refresh on existing PR #203; production code, workflow schedules, Pages and strategy settings were not changed.

## Required documents and current source

Read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md` and `research/VERIFICATION_STATUS.md` from main before inspecting source. Stable decisions D-001 through D-014 remain in force.

Main workflows:
- `.github/workflows/btc-forward-capture.yml`: best-effort UTC cron `7,12,22,27,37,42,52,57 * * * *`; compileall and all research unit tests precede public closed-candle collection, Macro-Off evaluation and separate Lab evidence.
- `.github/workflows/btc-paper-audit.yml`: daily UTC cron `28 23 * * *`; read-only artifact collection, compile/unit-test gate, JSON archive upload.
- `research/classic_macro_off.py`: seven-factor Macro-Off path, effective minimum capped at seven, ADR14 completeness gate, ATR14 risk ladder.
- `research/classic_decision.py`: separate eight-factor Macro-On provenance gate; decisions require a new closed-bar EMA crossover, confluence and session/weekend/ADR gates.

No deterministic production defect was established. No source or workflow repair was justified.

## Actions API inventory

Fetched all ten pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reports **1,143** total runs; **1,000 unique** newest runs inspected, leaving **143 outside the returned window**. Event counts in the inspected window: **436 schedule, 359 pull_request, 205 push**. Outcomes: **998 success, 2 failure**. Both observed failures are non-scheduled: PR Verify research safety run **#46536798032** and push historical research backtest run **#46147683092**. No scheduled failure appears in the inspected 1,000-run window. This is not a claim about the 143 uninspected older runs.

There are **366 successful main/event=schedule** capture runs in the returned window (run numbers #20–#388). Across 365 consecutive intervals: minimum **38.05m**, median **59.90m**, P90 **100.32m**, P95 **125.72m**, maximum **164.67m**; **365/365** exceed 15 minutes and **181** exceed 60 minutes. The target is unmet. The first genuine scheduled capture remains [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a successful **push** daily-audit smoke, not a scheduled execution and not evidence of continuous collection.

Latest scheduled capture [#388 / 48197617095](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48197617095) was created 2026-12-09 00:37:03 UTC / 08:37:03 Manila; previous #387 was created 23:38:10 UTC, so interval **58m53s**. At cutoff it was 22m48s old. All 16 capture job steps succeeded, including compile/unit tests and four uploads.

## Capture #388 actual artifact verification

Downloaded the four actual capture ZIP archives plus the historical-only ZIP. ZIP CRC passed, JSON members parsed, and computed SHA-256 matched GitHub artifact metadata:

- Raw candles artifact **16233279263**, **154,256 B**, SHA-256 `b701f0ab504e2f8e342f17637b7db93f0760ea5171228fe7a3ad0db296c268e6`.
- Historical-only artifact **16234850939**, **4,724 B**, SHA-256 `c8cddaf79f4bfe00db25f054493227db31ce170f97e1d5f525f1095109471821`.
- Compact Classic evidence artifact **16234778831**, **948 B**, SHA-256 `b0d317e2f9a68a73f0d625edf659ddefb55b9dca25d4855c526f6008818038dc`.
- Liquidity Lab artifact **16233499054**, **715 B**, SHA-256 `478bf407bd3739eca5682da0d7fa2f8ac8b14b8d7e91a0b1f798e7c30e3bae0e`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**. All timestamps are ordered and unique, intervals are exactly spaced, no gaps or invalid OHLCV/negative volume. Reconstructed from 15m: **1,300 complete 30m groups** and **649 complete + 1 partial 1h groups**, zero OHLCV mismatches. Historical-only recovery is kept separate and is not prospective evidence.

Classic Macro-Off #388: 15m bull/bear **4/1**, 30m **5/0**, 1h **4/1**; all three have no new EMA9/21 crossover. ADR14 is **3,916.14 USDC** on 15m/30m and **3,948.29 USDC** on 1h; utilization **6.08%** and **49.90%** respectively. No new hypothetical direction or risk ladder. Original source/Pine parity is not certified.

## Scheduled daily paper audit #28 — actual JSON

[Daily #28 / 48195253198](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48195253198) is completed success, **event=schedule**, branch main, same main SHA. Downloaded actual artifact `btc-paper-audit-48195253198`, ID **16232692305**, **3,350 B**. ZIP CRC passed, JSON parsed, SHA-256 **c1480afa51f6f5b5c7180dce6a3f96ba6c8f0b2895ae644290cb0789236cc59f** matches GitHub metadata.

JSON:
- Read records **22**; duplicate observations **0**.
- 24h expected bars 15m/30m/1h **96/48/24**; unique observed **22/22/22**; missing **74/26/2**; coverage **22.92% / 45.83% / 91.67%**.
- Ledger-specific missing closed bars **69/24/1** (different scope from the 24h coverage window).
- Hypothetical candidates **2**: one unresolved 15m LONG (`DATA_GAP`, one forward bar); one resolved 1h SHORT (`SL`, two forward bars), gross **-1.0R**, illustrative net **-1.0732R**. Closed/resolved **1**; open/unresolved **1**.
- Fee assumption **7 bps one-way per side**, illustrative, applied to entry and exit notional; not measured execution cost. The JSON documents causal next-observed-open entry, exclusion of pre-observation opens, uninterrupted-bar resolution, stop-first same-bar handling, adverse stop-gap pricing, TP1 breakeven and non-portfolio treatment of overlapping candidates.
- All `performanceSufficient`, `profitableStrategyVerified`, `originalViprasolVerified`, `discordEligible`, `automaticTrading` and `profitabilityClaimAllowed` flags are false.

The audit's 24h schedule report records **22 successful scheduled captures**, **0 failures**, 192 configured opportunities under the current cron, and largest observed run-creation gap **86.58m**. It explicitly says exact missed cron slots are not verified and that current cron is applied across the full lookback despite schedule changes; do not treat 22/192 as an exact missed-slot count. Candle coverage is discontinuous.

There are **18** successful main/event=schedule daily audits in the returned inventory through #28. Push/manual executions are excluded.

## Original Viprasol parity and safety

Continue independent Classic Macro-Off parity only: EMA9/21 crossover, 7 factors with 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Outstanding: VWAP/session anchoring, HTF RSI/security merge, DMI/ADX initialization, ATR14 warmup, exact risk-ladder parity and authenticated original Pine reference bars. Macro-On eight-factor remains separate and gated by unverified NQ1! provenance; BTC-only Lab remains experimental.

No paid feeds, secrets, live Discord trade alerts, wallet orders or automatic trading. No production Pages/source settings changes. Successful workflow runs, one resolved -1R hypothetical, missing observations or zero trades do not establish strategy profitability.
