# Capture #340 — Actions and daily paper audit QA

# December 7, 2026 — Capture #340 and daily audit revalidation

Audited 04:37 Manila (2026-12-06 20:37 UTC). Main after PR #185 merge: `bd22607f18f6cc496ff148007aa160eea668bc44`. PR #185 exact-head CI [#47693231076](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47693231076) succeeded; PR #185 merged. Capture #340 ran on main `6c3baf15987490e9ac9bebcf964cbaee30bc4d99`.

## Actions inventory
All 10 pages fetched and deduplicated: **993 unique runs**; events: **393 schedule, 291 push, 307 pull_request, 2 workflow_dispatch**. **978 success, 15 failures** (8 push, 7 PR, **0 scheduled failures**). Successful main/schedule counts: **334 Capture BTC research candles**, **15 BTC paper research daily audits**. Nov 21 #44898036259 is a **push** smoke with two observations, not scheduled evidence. First genuine scheduled capture: [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838).

## Capture #340
[Run #340 / 47696424096](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47696424096), event=schedule, main, success, created 20:14:53Z (04:14:53 Manila), source SHA `6c3baf15987490e9ac9bebcf964cbaee30bc4d99`. All 16 substantive steps passed: compile/unit tests, closed-candle collection, seven-factor evaluation, Classic evidence, isolated Lab, historical-only archive and four uploads.

Downloaded all four actual ZIPs; each ZIP CRC passed and actual archive SHA-256 matched GitHub artifact digest:
- Raw candles ID 16006514230, 153,964 B, `c460c74fd4100aa31269911260961d5ca45a5cca793164883bb096096d21e43e`.
- Classic evidence ID 16007322854, 909 B, `8897384fb806f9614ffc5bb23f9d47304a50aa9dd7292c2e8012c3b1d56a7a95`.
- Liquidity Lab ID 16006629135, 709 B, `89b51e65187991509c4a8f18a1838a47babee9bb82d455fcd169818c056a8ef6`.
- Historical-only ID 16007442342, 4,762 B, `dd430b6c8efa4a1cf1e15174c62ad5b62c4a63165ab8cd52d755993b5a72cb51`.

Closed candles 15m/30m/1h: **2,599/1,300/650**; zero duplicate timestamps, interval gaps or invalid OHLCV/negative volume. Embedded Classic/Lab/historical hashes independently matched. Historical recovery remains historical-only.

Classic Macro-Off bull/bear: 15m **6/1**, 30m **5/1**, 1h **6/0**; 5/7 threshold. ADR14 **3,940.0714 USDC**, UTC-day utilization **111.5716%**. All frames blocked by WEEKEND, ADR_EXHAUSTED and NO_NEW_EMA_CROSS; no raw crossover, hypothetical direction or risk ladder. Original verification, Discord and automatic-trading flags false. Preserve EMA9/21, seven factors/5-of-7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate.

## Capture cadence
Across **333 intervals** between 334 successful main/schedule captures: min **38.05m**, median **59.03m**, P90 **102.20m**, P95 **129.05m**, max **164.67m**. All 333 exceeded 15 minutes; 152 exceeded 60 minutes. Latest #339→#340 gap **53m47s**. At 04:37 Manila #340 was latest in the inventory, about 23 minutes earlier. These are run-creation intervals, not exact missed cron slots. GitHub cron is best-effort; 15-minute target unmet.

## Daily paper audit #25
Latest genuine scheduled daily audit remains [#25 / 47585731885](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47585731885), event=schedule, main, success. Artifact ID 15959838887, 2,959 B; freshly downloaded ZIP CRC/JSON passed and SHA-256 `b06d423f37c12f078789c9f16f8f3225581263388901c51c49289fad3e17dfe5` matched metadata.
- Read records **25**; duplicate observations **2**.
- Ledger unique bars 15m/30m/1h **25/25/23**; ledger missing bars **67/21/1**.
- Separate 24h coverage expected/observed/missing: **96/25/71**, **48/25/23**, **24/22/2**; internal gaps **67/21/0**. Hourly coverage's two misses are leading/trailing; ledger and coverage scopes differ.
- Candidates **0**; open **0**; closed/resolved **0**; trades empty. Sparse observations and zero trades are not profitability evidence.
- Illustrative fee assumption **7 bps one-way per side** on entry+exit notional, not measured execution. Causal later-observed candle-open entry; exclude pre-observation opens; uninterrupted bars for resolution; stop-first same-bar; adverse stop-gap; TP1 moves stop to breakeven later.
- performanceSufficient, originalViprasolVerified, discordEligible, automaticTrading, profitableStrategyVerified and profitabilityClaimAllowed all false.

Daily audit cron `28 23 * * *` UTC = **07:28 Manila**. At 04:37 Manila, #26 was not due; do not label missing or failed before schedule. Require main/event=schedule.

## Source/parity
Re-read DECISIONS, required docs, both workflow YAMLs, Classic modules and tests (`classic_macro_off.py`, `classic_decision.py`, `factors.py`, `adr_gate.py`, `atr_reference_alignment.py`, `pine_parity_gate.py`, Classic tests). Capture #340 compile/unit verification passed; no deterministic source/test failure identified. Original Pine parity remains unverified pending authenticated TradingView reference exports and source-backed VWAP/session anchoring, ADR boundaries, HTF RSI merge, DMI/ADX initialization and ATR warmup/seed. No settings tuned.

No production source, strategy settings, cron, Pages chart, credentials or trading permissions changed. No paid feeds, secrets, live Discord trade alerts, wallet orders, automatic trading or profitability claims.

