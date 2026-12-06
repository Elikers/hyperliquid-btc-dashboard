# Capture #342–#343 Actions and artifact audit — 2026-12-07 07:22 Manila

# December 7, 2026 — Captures #342–#343 verification (07:22 Manila)

Current main at audit start: `3acabcf15aaf4fd62d731eb6cf10081df2804429` (PR #187 merge). The GitHub connected workflow-run-by-commit endpoint confirms two successful `event=schedule` runs on the preceding main commit `7478e25a5a9c62dbad8c995f7ed07b3ae4e07817`: capture #342 [47706978626](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47706978626) and #343 [47711485863](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47711485863). Both jobs completed successfully; all 16 substantive capture steps succeeded. This is commit-scoped verification, not a complete 10-page repository-wide Actions inventory.

## Capture #343 artifact verification
All four expected, unexpired artifacts were listed and downloaded as actual ZIPs. Independent ZIP CRC tests passed; actual SHA-256 matched GitHub artifact digests:
- Raw candles ID 16013572178, 154,173 B, `69965e348e84b1252a642184d878df213470d1a37dd9238be8396acbce547f8c`.
- Classic evidence ID 16013397055, 959 B, `ae842ea2671639b5f5d1e3624f258eb2640443b401cf99e7829f2086621eab1a`.
- Liquidity Lab ID 16013048612, 725 B, `387fadde6b342e945569efc053b2c28b18a17a1ba86ff3ad63503dde65aa0507`.
- Historical-only ID 16013995548, 4,805 B, `c29ed9d0f73a0dd558767e57372692c112c4422fc9f6c3c68aaa42fc2c550da5`.

Raw closed bars: 15m/30m/1h = **2,600/1,300/650**. Independent checks: zero duplicate timestamps, zero interval gaps and zero invalid OHLCV/negative volume. 30m reconstruction: 1,300 complete groups, zero mismatches. 1h: 649 complete groups, one partial/non-overlap boundary, zero mismatches. Embedded forward, Lab and historical hashes independently recomputed and matched. Historical archive explicitly sets historicalOnly=true, recoveredCandlesAreForwardObservations=false and profitabilityClaimAllowed=false. Lab says prospectivelyObserved=true, futureOutcomeKnown=false. All originalViprasolVerified, discordEligible and automaticTrading flags remain false.

## Classic Macro-Off
15m bull/bear **2/3**; 30m **3/3**; 1h **6/0**, seven-factor denominator and 5/7 threshold. ADR14 **3,940.0714 USDC**, utilization **111.5716%**. No raw EMA9/21 crossover and no hypothetical direction/risk ladder. All frames blocked by weekend and ADR exhaustion; 15m/30m also outside EU/US session. Original Pine parity remains unverified; no settings changed. Macro-On eight-factor and experimental BTC-only Lab remain separate.

## Daily paper audit and cadence
The latest previously inspected real scheduled daily JSON remains audit #25 [47585731885](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47585731885): 25 read records, 2 duplicate observations; ledger unique bars 25/25/23 and missing 67/21/1; separate 24h coverage 25/96, 25/48, 22/24 with internal gaps 67/21/0. Candidates/open/closed/resolved trades all zero. Fees assumption 7 bps one-way per side is illustrative, not measured. No profitability inference is valid. Daily #26 schedule is 07:28 Manila (23:28 UTC); at 07:22 it is **not yet due**. Verify only a completed main/event=schedule execution after that time.

Capture cadence remains a material failure: prior 334-interval sample had every interval >15 minutes (median 59.03m, max 164.67m). The current connector's commit-scoped workflow-run method does not expose created_at or repository-wide pagination; do not invent exact #342→#343 interval or claim a fresh 10-page inventory. Best-effort Actions cron is not a reliable 15-minute collector.

## Source and safety
Re-inspected Classic decision/factor/ADR/ATR/parity modules. The implementation is explicitly research-only and non-parity-certified. Outstanding independent source checks include TradingView VWAP/session anchoring, ADR daily boundaries, HTF RSI/security merging, DMI/ADX initialization and ATR warmup. Preserve EMA9/21, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. No paid feed, secret, live Discord alert, wallet order, auto-trading, production setting, cron or Pages change.


## Provenance references
- Nov 21 #44898036259 is a push smoke, not scheduled evidence; it had only two observations.
- First genuine scheduled capture remains #44897289838.
- Current main prior to this documentation branch included PR #187 merge #3acabcf15aaf4fd62d731eb6cf10081df2804429.
