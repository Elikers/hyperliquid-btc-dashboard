# December 4 2026 14:07 Manila — connected GitHub audit

Audit cutoff: 2026-12-04 06:07:06 UTC / 14:07:06 Asia/Manila. Scope: repository-wide Actions API, current main source/workflows, scheduled capture and daily paper audit, and downloaded artifact contents. Research-only.

## Repository and Actions inventory

- Main: `d458ddf1de95236e078b848e6da6a1c5119f9ce2`; GitHub branch metadata reports a valid verified signature.
- Read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md`, and `research/VERIFICATION_STATUS.md` before live inspection.
- Fetched all nine pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: 803 unique runs. Events: 321 schedule, 268 push, 212 pull_request, 2 workflow_dispatch.
- Fifteen historical failures: 8 push and 7 pull_request; zero scheduled failures in the full inventory.
- Genuine `event=schedule`, `head_branch=main`, success counts: 270 `Capture BTC research candles`; 13 `BTC paper research daily audit`.
- Provenance retained: #44898036259 (Nov 21) is a push smoke with only two observations, not scheduled; #44897289838 is the first genuine scheduled capture. Failed #44897739711 is push, not scheduled.

## Capture #275

- [Run #47272569235](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47272569235): main / schedule / success, created 2026-12-04 05:15:50Z, completed 05:16:13Z, main SHA above.
- All capture job steps succeeded. Job log explicitly reports `Ran 319 tests in 0.533s` and `OK`.
- All four actual ZIP archives downloaded. Each passed `ZipFile.testzip()`; independently computed archive SHA-256 matched GitHub artifact metadata:
  - raw `btc-research-candles-47272569235`, ID 15811093482, 152,992 bytes, `ce7fc0bf41628364b93fc8f56855bd8c1b84b0a56fff6a57c09d185bab049e7b`
  - historical-only ID 15811138127, 4,970 bytes, `0309042af1ccb23d34cb2cf252290ffa8ce6c83d5f60e2856ea061836e38d649`
  - Classic forward ID 15811602209, 943 bytes, `153ed665d18d7e30fd8387d3e634e7bca75a63d2580bcc79f1ded85f8f547d4a`
  - Liquidity Lab ID 15811218093, 723 bytes, `36c8f066f40601a51920ad5db62240814b78045cfacd11165cda2971900d77a2`
- Raw closed candle JSON: 15m/30m/1h = 2,600/1,300/650. Zero duplicate timestamps, interval-step gaps or invalid OHLCV. Independent 15m aggregation matched 1,299 complete 30m groups and 649 complete 1h groups; one partial boundary group each; zero OHLCV/volume mismatches.
- Both compact forward JSON `recordSha256` values independently recomputed and matched. Historical-only recovered candles are explicitly not forward observations.
- Classic Macro-Off compact evidence: bull/bear 0/6 (15m), 0/5 (30m), 1/5 (1h); no EMA9/21 crossover, direction or risk ladder. ADR14 3,485.785714 USDC; current-day ADR use 64.4618% (15m), 57.1464% (30m/1h). Blockers: `OUTSIDE_EU_US_SESSION`, `NO_NEW_EMA_CROSS`. No signal is inferred.
- #274→#275 run-creation interval: 71.833 minutes. At cutoff #275 was 51m16s old. #276 was not yet in the inventory; the 06:07Z cron minute had only just begun at cutoff, so no missed-slot conclusion is made.

## Capture cadence

Across 269 intervals between 270 genuine scheduled capture successes: min 38.867m, median 59.300m, P90 111.833m, P95 132.383m, max 164.667m; 269/269 exceed 15m and 125 exceed 60m. These are run-creation intervals, not exact missed-cron-slot attribution. The 15-minute objective remains unmet; GitHub Actions cron is best-effort.

## Daily paper audit #23

- [Run #47244174542](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47244174542): main / schedule / success, created 2026-12-04 01:31:15Z and completed 01:31:38Z. The configured opportunity was 2026-12-03 23:28Z; actual delay 123m15s. Delayed, not failed.
- All nine job steps succeeded. Job log reports 319 tests in 0.346s, `OK`.
- Actual `btc-paper-audit-47244174542` artifact ID 15792981569, 2,672 bytes, downloaded; ZIP CRC passed; SHA-256 matched GitHub metadata: `999e4408666a72a70eb33c515201ce7760287eb0e22fd383228e6447b2b5caba`; `daily_forward_audit.json` parsed.
- 11 read records; 0 duplicate observations. Expected/observed: 96/11 (15m), 48/11 (30m), 24/11 (1h). Internal missing: 76/33/11. Leading missing: 5/2/1; trailing missing: 4/2/1. Total unobserved: 85/37/13; coverage 11.46%/22.92%/45.83%.
- Hypothetical candidates: 0; open/unresolved: 0; closed/resolved: 0; all `performanceSufficient=false`. Empty trades list is not performance evidence.
- Fee hypothesis: 7 bps one-way per side, illustrative rather than measured fills. The JSON explicitly excludes overlapping candidates as a portfolio equity model and requires uninterrupted bars for causal resolution. All flags remain false: original Viprasol verified, Discord eligible, automatic trading, profitable strategy verified.
- Daily #24 is next due 2026-12-04 23:28Z / 2026-12-05 07:28 Manila; it is not due at this cutoff.

## Source and parity disposition

- Inspected `.github/workflows/btc-forward-capture.yml` (cron `7,12,22,27,37,42,52,57 * * * *`), `.github/workflows/btc-paper-audit.yml` (cron `28 23 * * *`), `classic_macro_off.py`, `factors.py`, `adr_gate.py`, `risk_ladder.py`, and `pine_parity_gate.py`.
- Classic Macro-Off remains EMA9/21 new crossover, seven factors with minimum 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. The seven-factor implementation is explicitly research-only. UTC-day VWAP versus TradingView session anchoring, higher-timeframe `request.security` merging, ATR initialization and original Pine reference provenance remain uncertified.
- The parity gate requires an independent original Pine closed-bar export for all three timeframes with contiguous full-bar windows; none is authenticated in this repository. This is a genuine evidence blocker, not a code failure. Macro-On eight-factor remains separate and blocked by NQ1! provenance; BTC-only Lab remains isolated.
- No deterministic production defect or failing test was found. No production source, workflow, cron, Pine setting, Pages asset, live alert, wallet order or trading permission changed.

## PR and CI

- PR #157 remains open and unmerged, branch `audit/2026-12-04-0039-utc`, head `e0fa52429a4fb6432497908a89da06e06477d50c`.
- Its latest known research-safety CI [#47273087622](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47273087622) is a pull_request event and completed success. It is not scheduled research evidence. This documentation refresh will trigger another CI run.
- No paid feeds, secrets, live Discord trading alerts, wallet orders, automatic trading or profitability claim introduced.

