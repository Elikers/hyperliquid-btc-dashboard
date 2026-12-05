# December 5 17:45 Manila — Capture #302 and full Actions audit

Audit cutoff: 2026-12-05 09:45:55 UTC. Repository main remains `d458ddf1de95236e078b848e6da6a1c5119f9ce2`. This is a research-only documentation update; no source, workflow, Pages asset, strategy setting or permission changed.

## Actions inventory

Retrieved and deduplicated all nine pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100`: **878 unique runs** — 351 schedule, 268 push, 257 pull_request, 2 workflow_dispatch. There are 15 historical failures: 8 push and 7 pull_request; zero scheduled failures in the retrieved inventory.

Successful main/event=schedule target runs: **296 Capture BTC research candles** and **14 BTC paper research daily audit**. Push/pull_request success is not scheduled success. Provenance anchors: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is the Nov 21 push smoke with two observations only; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture; [#44897739711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897739711) is a failed push, not a scheduled failure.

## Capture #302

[Run #47504438865](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47504438865) is main / event=schedule / success, created 2026-12-05 09:28:39Z, completed 09:28:52Z, on the exact main SHA above. All 16 job steps succeeded, including the research-code verification gate, closed public candle collection, seven-factor evaluation, compact forward evidence, separate Lab observation and artifact uploads.

All four capture ZIPs were downloaded, ZIP-CRC checked, JSON-parsed and SHA-256 matched to GitHub artifact metadata:

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 15925368637 | 153,618 | `a53a5d2c73f14944049885e059d53d17043fd35aa6bb54fa02f5cf998d17e476` |
| Historical-only | 15925149547 | 4,973 | `81deefdf6368e00ba50e8088d4d887ef8eb639ec726c1fc128924c0735f8d2aa` |
| Classic forward evidence | 15925687924 | 907 | `f71bc9d97ac230be0f0e33e5bf7603fb3af16d7d26ddf2de89491258dd004810` |
| Liquidity Lab | 15925992230 | 723 | `4b052436af0fb0796d896af0fb8dc57d2c2f502b9bb63a6eb14315bdb800b56b` |

Raw candle verification: 15m/30m/1h counts 2,600/1,300/650; zero duplicate timestamps, interval gaps or invalid OHLCV. Independent 15m-to-30m/1h reconstruction passed with 1,299 complete 30m groups and 649 complete 1h groups, zero mismatches; one final partial/non-overlap group per derived timeframe is expected and excluded. Historical-only recovery is not prospective evidence.

## Capture cadence

Across 295 intervals between 296 successful scheduled captures: minimum 38.867m, median 59.800m, P90 106.533m, P95 132.383m, maximum 164.667m. **295/295 intervals exceed 15 minutes; 143 exceed 60 minutes.** Latest #301→#302 interval: 60.183m. These are run-creation intervals, not exact missed cron-slot counts. The 15-minute objective remains unmet despite the configured eight best-effort opportunities per hour.

## All 14 genuine scheduled daily paper JSON archives

All 14 artifacts associated with successful main/event=schedule daily runs (#7–#13, #15, #17, #20–#24) were freshly downloaded. Each passed ZIP CRC and JSON parsing, and each SHA-256 matched the artifact registry. Two additional similarly named archives in the registry were not included because their run IDs were not in the 14-run scheduled/main allowlist.

| Daily run | Read records | Duplicate observations | Internal missing bars 15m/30m/1h | Ledger |
|---:|---:|---:|---:|---|
| #7 | 19 | 6 | 33/9/0 | 0 |
| #8 | 29 | 7 | 66/20/0 | 0 |
| #9 | 22 | 0 | 70/24/2 | 1 DATA_GAP |
| #10 | 23 | 0 | 71/24/1 | 2 DATA_GAP |
| #11 | 23 | 1 | 71/24/2 | 2 DATA_GAP + 1 OPEN |
| #12 | 23 | 0 | 70/24/1 | 0 |
| #13 | 23 | 0 | 70/24/1 | 1 legacy SL |
| #15 | 27 | 3 | 67/21/0 | 0 |
| #17 | 27 | 3 | 66/20/0 | 0 |
| #20 | 21 | 0 | 74/27/3 | 1 DATA_GAP |
| #21 | 12 | 0 | 79/34/12 | 0 |
| #22 | 11 | 0 | 75/33/11 | 0 |
| #23 | 11 | 0 | 76/33/11 | 0 |
| #24 | 21 | 0 | 72/26/3 | 0 |

The table uses the JSON per-timeframe internal missing count. Daily #24's total expected-but-unobserved bars are 75/27/4 after including leading/trailing missing bars; coverage is 21/96, 21/48 and 20/24 (21.88%, 43.75%, 83.33%). Its six? No: the archive ledger is empty. The 24h schedule report recorded 21/192 configured opportunities, 21 successes, zero failures/incomplete runs, and a 139.7-minute largest run-creation gap; exact missed cron slots are not verified.

Across the 14 archives: six DATA_GAP records, one OPEN record after two forward bars, and one legacy SL without causal-entry metadata. There are **zero verified resolved causal outcomes**. Later archives #20–#24 have zero duplicate observations; older duplicates remain visible. Rolling 24h reports overlap and must not be summed as independent samples. Every report uses the illustrative 7 bps one-way-per-side fee assumption, not measured fills. All performance-sufficiency flags and originalViprasolVerified, discordEligible, automaticTrading and profitableStrategyVerified flags remain false. Daily #25 is not yet due (next cron: 2026-12-05 23:28Z / Dec 6 07:28 Manila).

## Classic Macro-Off and separate research paths

Capture #302's independently parsed Classic forward record: seven-factor Macro-Off, threshold 5/7; bull/bear scores 15m 5/0, 30m 4/2, 1h 4/2; no new EMA9/21 crossover; ADR14 3,988 USDC and UTC-day utilization 71.7402%. Weekend and no-new-cross gates blocked all timeframes; no hypothetical direction or ATR14×1.5 / 1R-2R-3R ladder was produced. Original settings remain unchanged.

The source inspection covered `classic_macro_off.py`, `classic_decision.py`, `factors.py`, `adr_gate.py`, `risk_ladder.py` and both capture/daily workflows. No deterministic production code/test defect was established, so no source edit was justified. Classic's exact Pine parity remains unverified (VWAP/session anchoring, lower-timeframe request.security merge and ATR warmup need independent reference validation). Macro-On eight-factor remains separate and blocked by unverified NQ1! provenance; BTC-only Lab remains isolated and experimental. No strategy or permission changes.

No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claims were introduced.
