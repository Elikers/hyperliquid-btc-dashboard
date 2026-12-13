# December 6, 2026 — 17:15 Manila audit

## Scope and limitations

Re-read the four required durable docs, inspected main source and queried scheduled runs filtered to main commit `b4dc4c5bf21f7e47f65cce86b6d5e671460910ed`. The connected GitHub integration does not expose repository-wide paginated Actions listing, so this audit cannot refresh the all-history inventory or failure totals. Last full inventory baseline: 952 executions; 15 failures (8 push, 7 pull_request, zero scheduled). Do not represent that baseline as a fresh count.

## Scheduled capture evidence

- [Capture #326](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47625054410): main / schedule / success, same head commit. Raw artifact metadata: 154,041 bytes, SHA-256 `1c10ae340c6906dac0d5a1b8897e70c07c2992753cd7b336251b0db03c14b93c`.
- [Capture #327](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47629115944): main / schedule / success, all capture steps and uploads successful.
- #327 four archives downloaded; ZIP CRC, JSON parsing and GitHub SHA-256 matched:
  - Raw candles: 154,020 B; `33e58f7fc8ad78571b2757ffa9bfe65396fd8de53858dfc921b2b1908e7045b1`.
  - Historical-only: 4,887 B; `f12b1165251f419ff38aa8b9ae70003051fc07df562e6eaefbfad9ffec5caba1`.
  - Classic evidence: 942 B; `d0394418bdcc3810f2fa72e2ed8ddb3a217706b285a235977031af4e11e33074`.
  - Liquidity Lab: 721 B; `6aea127c9ec2dfe68f519b26051de9c892e84d18d3d2f9927bccac7874904df4`.
- 15m/30m/1h counts 2,600/1,300/650; zero duplicates, interval gaps, invalid OHLCV or negative volume. 15m→30m reconstruction: zero missing groups and mismatches; 15m→1h: one boundary group unavailable, zero mismatches among available groups.
- #326→#327 artifact creation gap: 47.53 minutes. #325→#326 approx. 76.9 minutes using #325 run creation and #326 artifact creation. This confirms 15-minute cadence remains unmet; run/artifact creation gaps are not exact missed cron slots.

## Daily paper audit

Latest genuine scheduled audit remains [#25](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47585731885). Archive freshly downloaded, 2,959 B, ZIP CRC and JSON passed, SHA-256 `b06d423f37c12f078789c9f16f8f3225581263388901c51c49289fad3e17dfe5` matched metadata. #26 is not yet due (23:28 Manila / 15:28 UTC).

- 25 read records; 2 duplicate observations.
- Ledger unique bars: 25/25/23 (15m/30m/1h).
- Full-window missing bars: 71/23/2; internal missing: 67/21/0.
- Candidates/open/closed/resolved trades: 0/0/0/0; performance sufficiency false.
- Fee assumption: illustrative 7 bps one-way per side; not measured. Entry is first later observed candle open; only uninterrupted later bars resolve; stop precedence on same-bar stop/target, adverse stop-gap pricing, TP1-to-breakeven later-bar assumption.
- Ledger hourly count (23) includes all accepted records; coverage count (22) is restricted to the 24-hour window. This is a scope difference, not silently treated as equal.
- All source-verification, profitability, Discord, automatic-trading and claim flags false. Zero trades are not profitability evidence.

## Classic Macro-Off

#327 scores: 15m 4 bull / 1 bear; 30m 5 / 0; 1h 4 / 2. ADR14 3,940.0714 USDC; UTC-day utilization 42.0551%. No new EMA9/21 crossover. Weekend/no-new-crossover blocks all frames; 1h also outside EU/US session. No hypothetical direction/risk ladder.

Preserved settings: EMA9/21, seven factors / 5-of-7, ADR14, ATR14×1.5, 1R/2R/3R. Exact Pine parity remains unverified for VWAP/session anchoring, confirmation RSI barmerge, DMI/ADX initialization and ATR warmup. Macro-On eight-factor and BTC-only Lab remain separate. No production changes justified.

## Historical provenance and safeguards

- [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259): Nov 21 push smoke, two observations, not scheduled.
- [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838): first genuine scheduled capture.
- Push/pull_request are not scheduled successes.
- No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading, source-setting changes or profitability claims.
