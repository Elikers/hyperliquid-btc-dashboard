# December 4, 2026 15:58 Manila — Connected GitHub audit




## Fresh connected-GitHub audit — 2026-12-04 15:58 Manila / 07:58 UTC

- Main verified by GitHub fetch: `d458ddf1de95236e078b848e6da6a1c5119f9ce2`. Read PROJECT_STATE.md, DECISIONS.md, HANDOFF.md and research/VERIFICATION_STATUS.md before the live audit. Durable records on this PR branch are updated; main is unchanged.
- Retrieved all nine pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100`: 808 unique runs: 323 schedule, 268 push, 215 pull_request, 2 workflow_dispatch. Fifteen historical failures: 8 push, 7 pull_request; zero scheduled failures. The 15 failures are historical and none are current scheduled capture/daily failures. Capture workflow has 272 successful main/event=schedule runs; BTC paper research daily audit has 13 successful main/event=schedule runs. Other scheduled research workflows remain separate and are not counted as capture or daily paper audit.
- Provenance references: #44898036259 (2026-11-21) is the verified push smoke daily audit with only two observations, not scheduled; #44897289838 is the first genuine scheduled capture; failed #44897739711 is a push failure, not a scheduled failure.

### Latest capture #277

- Run [#47293018934](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47293018934): main / schedule / success, created 2026-12-04 07:54:37Z, completed 07:54:55Z, head SHA `d458ddf1de95236e078b848e6da6a1c5119f9ce2`. All 16 job steps completed successfully. Job log confirms 319 tests passed in 0.612s.
- Downloaded four capture artifacts and independently verified ZIP CRC, SHA-256 against GitHub artifact metadata, and JSON parsing:
  - raw candles ID 15820836327, 153,065 bytes, `7bf28cfd9660ae3112accb683cdb10f5f622daf43f1bfbdd15e0c8888a19815e`;
  - historical-only ID 15820581608, 4,934 bytes, `3811367e8a5ef874fc01c1af8911db5f94ed60075388a03d78275942e9ea7f63`;
  - liquidity Lab ID 15820328844, 735 bytes, `060529ce8327f8a236c970c9c691d421fa8b3111e3707310064bb0c5aa1b06ff`;
  - compact Classic evidence ID 15820303854, 957 bytes, `8a04581ce627de6150ffe052b2e42a7ffc2c1904e8598c6c7e6cd25990349c16`.
- Raw closed candle arrays: 15m/30m/1h = 2,600/1,300/650; zero duplicate timestamps, interval gaps or invalid OHLCV. Embedded reconstruction flag passes: 1,299 complete 30m groups and 649 complete 1h groups plus one partial boundary each, zero mismatches. Historical archive explicitly sets historicalOnly=true, recoveredCandlesAreForwardObservations=false and profitabilityClaimAllowed=false.
- Capture #276→#277 creation gap: 91.383 minutes. Across 272 genuine scheduled captures (271 intervals): min 38.867m, median 59.400m, P90 111.833m, P95 132.983m, max 164.667m; 271/271 exceed 15m and 127 exceed 60m. These are run-creation gaps, not exact missed cron-slot counts. 15-minute objective remains unmet.

### Latest genuine scheduled daily paper audit

- Daily #23 [#47244174542](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47244174542) remains latest successful main/event=schedule daily audit. It was created 2026-12-04 01:31:15Z, 123.25 minutes after the configured 2026-12-03 23:28Z cron opportunity; it succeeded and is delayed, not failed. Daily #24 is not yet due at this cutoff (next configured 23:28Z on Dec 4).
- Re-downloaded `btc-paper-audit-47244174542`, artifact ID 15792981569, 2,672 bytes. ZIP CRC passed, SHA-256 matched GitHub metadata (`999e4408666a72a70eb33c515201ce7760287eb0e22fd383228e6447b2b5caba`), and `daily_forward_audit.json` parsed.
- 11 read records, zero duplicate observations. Expected closed bars 96/48/24 for 15m/30m/1h; observed 11/11/11; total unobserved 85/37/13 (leading/internal/trailing: 5/76/4, 2/33/2, 1/11/1); coverage 11.46%/22.92%/45.83%. No hypothetical candidates, open trades, closed trades or resolved outcomes; performanceSufficient=false on all three timeframes. Fee hypothesis is 7 bps per side, illustrative rather than measured fills. Zero trades and sparse observations are not profitability evidence.
- JSON reports 11 scheduled capture observations in its rolling 24h window, 11 completed successes, zero failures/incomplete, and 192 configured opportunities under the current cron assumption. It explicitly warns that exact missed cron slots are not verified and that current cron is applied across the window; do not overstate this as a precise missed-run count.

### Classic Macro-Off, Macro-On and Lab

- #277 compact Classic evidence checksum verified. Macro-Off EMA9/21 raw crossover is null on all three timeframes. Scores: 15m bull/bear 0/6; 30m 0/6; 1h 1/5; threshold 5/7. ADR14 is 3,485.785714 USDC; utilization 75.5353% (15m), 75.5353% (30m), 67.8470% (1h). All three blocked by OUTSIDE_EU_US_SESSION and NO_NEW_EMA_CROSS; no direction or ATR risk ladder produced.
- Original settings preserved: EMA9/21, seven factors/minimum 5 of 7, ADR14, ATR14×1.5, 1R/2R/3R. Source still explicitly labels UTC-day VWAP/session, Pine lower-timeframe merge and ATR equivalence as unverified. Exact independent original Pine closed-bar export/authentication remains the parity blocker. Macro-On eight-factor remains separate and blocked by unverified NQ1!/TradingView provenance. BTC-only Lab remains separate/experimental and generated no candidate. No source settings changed.
- Workflow source confirms capture cron `7,12,22,27,37,42,52,57 * * * *` UTC is best-effort; daily cron `28 23 * * *`. No production defect/test failure found. No code fix justified.
- PR #157's current head at audit start was `53d09b2bbec49161a8b513d9c8f3aba52f97b39a`; its offline-tests CI [#47290075919](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47290075919) passed. This audit update is documentation-only and is not yet merged or CI-verified. Keep main, Pages chart, original source settings, Macro-On/Lab separation, no-paid-feed/no-secrets/no-live-alert/no-wallet/no-automation boundaries unchanged.


## Post-update CI verification — 2026-12-04 16:00 Manila / 08:00 UTC

- The documentation commit `c02debf1eed25601ab86a2dbd4c2dd58c53c175e` triggered PR workflow [#47293972261](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47293972261). The `offline-tests` job completed successfully: syntax check, offline market-data/parity tests and no-live-alert workflow guard all passed; job log confirms 319 tests passed in 0.505s.
- PR #157 remains open, unmerged, mergeable, with 19 changed files. CI success verifies the documentation branch's offline test gate; it does not verify TradingView parity, 15-minute collection reliability or profitability. Main remains `d458ddf1de95236e078b848e6da6a1c5119f9ce2`.
