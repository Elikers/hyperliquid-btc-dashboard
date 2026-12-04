# Capture #281 connected-GitHub audit — 2026-12-04 20:23 Manila / 12:23 UTC

## Scope and provenance
- Read the existing PROJECT_STATE.md, DECISIONS.md, HANDOFF.md and research/VERIFICATION_STATUS.md before live inspection.
- Current main resolves to `d458ddf1de95236e078b848e6da6a1c5119f9ce2`.
- Commit-scoped connected GitHub Actions query for this exact main SHA and event=schedule returned Capture BTC research candles #281, #279, #278, #277, #276, #275, #274, #273, #272, #271, #270, #269 and #268, plus daily paper audit #23. Every returned target capture/daily run was completed/success and main/event=schedule. The same SHA's push query returned only Verify research safety #429 (push/success), not a scheduled capture.
- The connector exposes commit-scoped workflow-run lookup, not repository-wide pagination for GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100. Therefore this pass does NOT claim a fresh all-repository run count, complete historical failure count, or full-history cadence percentile. Runs on other head SHAs may be absent from the commit-scoped result.
- Historical provenance remains: #44898036259 (2026-11-21) is a push smoke, not schedule; #44897289838 is the first genuine scheduled capture. #44897739711 was a failed push, not scheduled.

## Capture #281
- Run [#47323020878](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47323020878): Capture BTC research candles, main/event=schedule/completed/success, head SHA matches current main.
- All 16 job steps passed, including pre-sampling research-code verification, closed public candle collection, seven-factor research, compact evidence, isolated Lab observation and four artifact uploads.
- Four artifacts independently downloaded:
  - raw candles ID 15833049271, 152,948 bytes, SHA-256 `96d26123aecc8d99ff06b67a3c82da296162ad23b688bddaa7a672450171aad6`
  - historical-only ID 15833039532, 4,904 bytes, SHA-256 `f28d3a3a02bcad8e4aa4980b7a3805727675dbe545b9d17ac735378a1a32a61c`
  - Classic forward evidence ID 15836525053, 903 bytes, SHA-256 `2987665a195be78b0e183b920e1c5c427695e3f8095dd02fe28589525bb4e570`
  - Liquidity Lab ID 15832844859, 713 bytes, SHA-256 `ef47fde208cb2810cbd5cdddabb032b9ef95c5d32cdb23d75636240b4f923830`
- All four ZIP CRC checks passed; computed SHA-256 matched GitHub artifact metadata; all JSON members parsed. Classic and Lab embedded record SHA-256 values independently recomputed and matched.
- Raw closed candles: 15m/30m/1h = 2,600/1,300/650; zero duplicate timestamps, internal interval gaps or invalid OHLCV. Independent 15m aggregation matched all 1,300 30m and 650 1h groups, zero OHLCV/volume/trade-count mismatches. Latest candle close in all three frames: 2026-12-04 10:59:59.999 UTC. Capture evidence timestamp: 11:12:11.767 UTC. Historical-only recovery is not forward evidence.

## Classic Macro-Off
- Compact record: EMA9/21 new crossover absent on 15m/30m/1h. Bull/bear scores: 15m 1/4, 30m 1/4, 1h 1/5; denominator 7, threshold 5.
- ADR14 3,485.785714 USDC; current UTC-day ADR use 101.583984% in each timeframe. All timeframes blocked by ADR_EXHAUSTED and NO_NEW_EMA_CROSS; no hypothetical direction or risk ladder.
- Original settings remain EMA9/21 crossover, 5/7 of seven factors, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate.
- Source inspection confirms UTC-day VWAP approximation, unverified TradingView session anchoring, lower-timeframe request.security merging and ATR parity. Source itself explicitly keeps originalViprasolVerified, discordEligible and automaticTrading false. No exact Pine parity claim.

## Daily paper audit #23
- Run [#47244174542](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47244174542): genuine main/event=schedule/completed/success. Artifact `btc-paper-audit-47244174542`, ID 15792981569, 2,672 bytes, SHA-256 `999e4408666a72a70eb33c515201ce7760287eb0e22fd383228e6447b2b5caba`; downloaded, ZIP CRC passed, JSON parsed, hash matched.
- 11 read records, zero duplicate observations. Expected/observed bars: 96/11 (15m), 48/11 (30m), 24/11 (1h). Internal missing 76/33/11; total unobserved 85/37/13; coverage 11.46%/22.92%/45.83%.
- Zero hypothetical candidates, open trades, closed trades or resolved outcomes. All performanceSufficient flags false; originalViprasolVerified, discordEligible, automaticTrading and profitableStrategyVerified all false.
- Fee hypothesis: 7 bps one-way per side, illustrative and not measured fills. Entry uses first subsequent observed bar open; only uninterrupted later bars resolve; stop-first handling is conservative OHLC approximation. Zero trades and sparse data are not evidence of profitability or lack thereof.
- Daily #24's configured next opportunity is 2026-12-04 23:28 UTC / 2026-12-05 07:28 Manila; not due at this audit cutoff.

## Collection cadence and failures
- The observed successful scheduled capture sequence on this main SHA has widely spaced run timestamps in prior durable records; this commit-scoped query does not contain enough run metadata across all head SHAs to compute a fresh complete interval distribution. Do not infer exact missed cron slots from a commit-scoped sample.
- No failed scheduled run appears in the current-main commit-scoped results. This is not proof that no scheduled failure exists elsewhere in repository history.
- The intended 15-minute collection objective remains unverified/unmet based on durable historical evidence and the latest observed capture evidence. GitHub Actions cron is best-effort, not a guaranteed 15-minute collector.

## Engineering disposition
- Inspected Classic Macro-Off, factor, ADR, ATR/risk ladder and causal forward-ledger source. No deterministic production code/test defect was established; no production source, workflow, cron, Pages asset or strategy setting was changed.
- Existing PR #157 is documentation-only and remains open/unmerged. Latest checked CI for prior head c859968987f2758bbf7def084bc50d90cfbc6b78 completed successfully (#47318702699). This report and handoff refresh are added to that PR branch; new revision requires fresh CI.
- No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claims introduced.
