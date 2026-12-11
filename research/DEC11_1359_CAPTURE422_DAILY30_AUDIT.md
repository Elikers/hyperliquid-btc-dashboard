# December 11, 2026 — 13:59 Manila verified refresh

This refresh is based on a fresh 13-page retrieval of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100` (1,286 unique runs), current main source, and actual downloaded artifacts. Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; this note is being added to documentation PR #205 only.

## Actions provenance and cadence

Events across 1,286 unique runs: **495 schedule, 482 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,271 success, 15 failure**. All 15 failures are non-scheduled: 7 pull_request and 8 push; no scheduled failures in the retrieved 1,286-run inventory. The failures include research-safety checks, historical research backtests, a push-triggered daily audit and Pages deployments. November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke, not scheduled evidence. First genuine scheduled capture is [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838).

There are **416** successful main/event=schedule `Capture BTC research candles` runs through #422. Across 415 consecutive intervals, minimum **38.05m**, median **60.62m**, P90 **104.02m**, P95 **125.72m**, maximum **164.67m**; **215** intervals exceed 60 minutes and all 415 exceed 15 minutes. Latest #421→#422 gap is **164.67m**. Capture #422 is [run 48717416050](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48717416050), created 2026-12-11 05:00:23 UTC / 13:00:23 Manila, main/event=schedule/success on the production SHA. The 15-minute target remains unmet; the configured eight cron opportunities are best-effort, not an always-on collector.

## Capture #422 actual artifact integrity

Downloaded all four actual ZIPs and checked ZIP CRC, JSON parsing and SHA-256 against GitHub artifact metadata:

- Raw candles artifact **16487898551**, **154,108 B**, SHA-256 `185c067bb75f34da6b65c0b480585511c77cfb42592d342f964df3af9b736297`.
- Historical-only artifact **16488815575**, **4,790 B**, SHA-256 `22a6d276620cdf286611e1b9c809d1678891d21534e18dcfdca6ad91bea432e1`.
- Liquidity Lab artifact **16488815578**, **713 B**, SHA-256 `ad797664f1273bf7864b78f272e1b45de857601059bcf471e5704e3b6da65c04`.
- Classic evidence artifact **16488058236**, **903 B**, SHA-256 `89fa0ea4ace1c5dc831f6040079a047ebafb28485a9b2281857ec903262e86dc`.

Raw closed bars are 15m/30m/1h **2,600/1,300/650**; each array is ordered and unique with zero interval gaps and zero invalid OHLCV/negative-volume records. Cross-timeframe reconstruction flags pass for 1,300 complete 30m groups and 650 complete 1h groups, zero mismatches. Historical archive is explicitly `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`; it is not prospective evidence. All four archive CRC checks passed.

Classic Macro-Off #422 evidence: all three frames report bull **0/7**, bear **6/7**, no new EMA9/21 crossover, no hypothetical direction and no risk ladder. ADR14 **4,124.3571 USDC**, current utilization **25.3615%**. Session and crossover gates block the record. Original Viprasol parity remains false; Macro-On eight-factor and BTC-only Lab remain separate.

## Scheduled daily paper audit #30

There are **20** successful main/event=schedule daily audits in the 1,286-run inventory, #11–#30 in this current run-number range (do not infer schedule provenance from run number alone). Latest is [#30 / 48682079731](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48682079731), a genuine scheduled main success. The next daily cron (`28 23 * * *` UTC) had not yet become due at this 13:59 Manila cutoff.

Downloaded actual artifact `btc-paper-audit-48682079731`, ID **16473215272**, **2,717 B**; ZIP CRC and JSON parsing passed, SHA-256 `6c789692491693b8e8fa502e18e7492559c23761acafe05a1fa731c0d269fac1` matched GitHub metadata. JSON: **15 read records**, **0 duplicate observations**. Separate 24h coverage: 15m **15/96** (81 unobserved, **15.625%**), 30m **15/48** (33 unobserved, **31.25%**), 1h **15/24** (9 unobserved, **62.5%**). Ledger-specific missing counters are **78/32/9**; coverage counters differ because their boundaries differ. Hypothetical candidates/open/closed/resolved are **0/0/0/0**. Illustrative fee assumption is **7 bps per side**, not measured execution. All `performanceSufficient`, original-parity, profitable-strategy, Discord and automatic-trading flags remain false. The audit's schedule-health window recorded 15/192 configured opportunities, all 15 successful, largest run-creation gap **140.98m**; exact missed cron slots are unverified and configured-opportunity comparison spans cron history. Zero trades and sparse coverage are not profitability evidence.

## Source and safeguards

Re-read the capture and daily-audit workflow YAML plus `classic_macro_off.py`, `classic_decision.py`, `factors.py`, `adr_gate.py`, `risk_ladder.py` and `pine_parity_gate.py`. Capture workflow still runs compileall and research unit tests before sampling; daily audit runs the same safety gate before read-only artifact collection. Macro-Off settings remain EMA9/21, 7 factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. The seven-factor computation is still explicitly not certified as Pine parity; VWAP/session anchoring, HTF RSI merge, DMI/ADX initialization and ATR warmup/reference exports remain outstanding. Macro-On's eight-factor NQ1! provenance gate and BTC-only experimental Lab are preserved. No deterministic production source/test failure was found in the inspected successful capture/audit jobs, so no speculative source change was made. Main, Pages, cron, source settings, secrets, Discord, wallet and trading permissions were not changed. No paid feeds, live alerts, wallet orders or automatic trading.
