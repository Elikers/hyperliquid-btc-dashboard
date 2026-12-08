# December 8, 2026 — 19:51 Manila — capture #375 and scheduled daily audit #27

Audit cutoff: 2026-12-08 19:51 Manila (11:51 UTC). Main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. This addendum is documentation-only on PR #203 branch `docs/dec8-0331-postmerge-audit`; production main is unchanged.

## Required provenance and Actions inventory

Read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md`, and `research/VERIFICATION_STATUS.md` before inspecting source and runs. Retrieved all ten pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reports **1,108 total runs**; newest **1,000** inspected, leaving 108 outside the returned window. Event counts: **422 schedule, 354 pull_request, 224 push**. Outcomes: **993 success, 7 failure**. Failures: **5 pull_request, 2 push, 0 schedule**. No scheduled failure in the inspected window.

There are **355 successful main / event=schedule** `Capture BTC research candles` runs in the inspected window, through #375. Across 354 consecutive intervals: minimum **38.05m**, median **59.92m**, P90 **101.58m**, P95 **128.32m**, maximum **164.67m**; **354/354** exceed 15m and **176** exceed 60m. Latest #374→#375 interval is **65m29s**. GitHub cron remains best-effort; 15-minute collection is not achieved. At cutoff #375 was ~18m50s old and #376 was not in the 1,000-run inventory.

Provenance references: November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a **push** smoke with only two observations, not scheduled evidence or profitability evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture. Push and pull_request runs are excluded from scheduled success counts.

## Capture #375 execution and artifact integrity

[Capture #375](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48050791724) ran on main, event=schedule, at **2026-12-08 11:32:45 UTC / 19:32:45 Manila**, conclusion success. Its single job and all 16 visible steps completed successfully, including compileall, unit tests, closed-candle collection, seven-factor evaluation, compact evidence, separate Lab observation, historical-only archive and all uploads.

Downloaded all four actual ZIPs. ZIP CRC passed; JSON parsed; computed SHA-256 matched GitHub artifact metadata:

- Raw `btc-research-candles-48050791724`, artifact **16162912570**, **154,230 B**, SHA-256 `4dee302b81612812851fdc8b417a977172cf399fab4681f738a4e5d9e9c38228`.
- Historical-only `btc-historical-candles-48050791724`, artifact **16162638131**, **4,778 B**, SHA-256 `a7c312ecb0458dcfb5fb964cc12c099757008f44fbddb18c298e2b528bef84c7`.
- Liquidity Lab `btc-liquidity-forward-48050791724`, artifact **16163052098**, **722 B**, SHA-256 `0d5241c5e141366fd3a705e916bb73beda199f3aa5c2ae3c5c0993e8e0709125`.
- Compact paper evidence `btc-paper-evidence-48050791724`, artifact **16163621328**, **907 B**, SHA-256 `23cd4a0ffae9068d5c3a4eae598b8297c785a6b728b1261decbf98c5a7994345`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**, each with zero duplicate timestamps, zero interval gaps and zero invalid OHLCV/negative volume. Cross-timeframe reconstruction passed: **1,300** complete 30m groups; **649** complete 1h groups plus one partial boundary; zero OHLCV mismatches. Historical-only data explicitly says recovered candles are not forward observations.

## Classic Macro-Off observation

Capture #375's independent seven-factor output:

| Timeframe | Bull | Bear | New EMA9/21 crossover |
|---|---:|---:|---|
| 15m | 5/7 | 0/7 | None |
| 30m | 6/7 | 0/7 | None |
| 1h | 4/7 | 1/7 | None |

ADR14 **3,948.2857 USDC**, utilization **37.7632%**, based on 14 complete UTC daily ranges. All three timeframes report `NO_NEW_EMA_CROSS`; no hypothetical direction or risk ladder was generated. UTC Hyperliquid day/session and Pine daily-session equivalence are explicitly uncertified.

Classic Macro-Off remains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor remains separate and NQ1! provenance-gated; BTC-only Lab remains experimental. Original Pine parity remains unverified (VWAP/session anchoring, HTF RSI/security merge, DMI/ADX initialization, ATR warmup and risk-ladder parity).

## Actual scheduled daily paper audit #27

Latest genuine scheduled daily run remains [#27](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47951893541), main/event=schedule/success. Downloaded actual `btc-paper-audit-47951893541`, artifact **16119761513**, **3,237 B**. ZIP CRC passed, JSON parsed, SHA-256 `3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0` matches GitHub metadata.

JSON evidence: **20 read records**, **1 duplicate observation**. Twenty-four-hour closed-bar coverage: 15m **20/96 (20.83%)**, 30m **20/48 (41.67%)**, 1h **19/24 (79.17%)**; unobserved bars **76/28/5**. Ledger-specific missing counts **71/26/5** (different accounting scope; do not conflate with 24h coverage missing counts).

Hypothetical candidates: **2**, both LONG and unresolved `DATA_GAP`; 15m has **1** forward bar and 30m **2**; **0 resolved/closed**. No verified exit, gross R or net R. One-way fee hypothesis **7 bps per side**, illustrative rather than measured. All `performanceSufficient`, `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified`, and `profitabilityClaimAllowed` flags remain false. Zero candidates or only one/two forward bars are not profitability evidence.

Daily schedule provenance: **17** successful main/event=schedule daily audits (#7–#27) in the inspected inventory; latest #27. The configured next daily schedule is **2026-12-09 07:28 Manila**; #28 is not yet due at this cutoff. Push/manual executions excluded.

## Source, safeguards and next work

Re-read main `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, `research/classic_macro_off.py`, and `research/classic_decision.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron remains `28 23 * * *` UTC. The collector's successful tests and artifacts do not cure the cadence deficit. No deterministic production source/test defect was established, so no speculative production change was made.

PR #203's exact-head check for prior head `e3c3f456429636c1aa97aa7a78158c6568bdea85` completed successfully (offline-tests). This addendum creates a new PR head and needs its own CI. Main and Pages/source settings remain unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Next: verify new PR CI; inspect #376 and its actual archives; inspect daily #28 after its scheduled run; continue independent Classic Macro-Off Pine parity work.
