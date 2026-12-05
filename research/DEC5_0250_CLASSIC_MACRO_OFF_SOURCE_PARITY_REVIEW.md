# Classic Macro-Off — independent source-to-port review

## Independent source-to-port review — Classic Macro-Off, capture #288 — 2026-12-05 02:50 Manila

Original user-library Pine v6 source was re-read (64,246 bytes; SHA-256 `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`). No copy of the licensed source was added to this repository. The source defaults to Macro-On; the research implementation explicitly evaluates `macroFactorOnInput=false`.

| Original Pine behavior | Research implementation | Assessment |
|---|---|---|
| EMA9/EMA21; `ta.crossover/crossunder`; default bar-close confirmation | `ema()` plus strict previous/current EMA cross in `classic_decision.evaluate`; only closed candles passed | Formula/decision mapping present; TradingView bar-by-bar parity unverified |
| Seven technical votes: VWAP, RSI14, MACD(12,26,9), EMA alignment, ADX14>25 + close/EMA side, volume>SMA20 + candle direction, 15m RSI14 | `compute_seven_factors()` calculates the same seven booleans and score; macro is excluded | Rule mapping present; built-in indicator warmup and data alignment still require reference exports |
| Macro OFF: factorTotal=7; effective threshold=min(input,7) | `classic_macro_off.py` sets macro disabled and clamps threshold to seven | Direct source-setting mapping |
| Session windows 03:00–12:00 and 08:00–17:00 America/New_York; weekend block | `classic_decision.py` uses those default NY windows and weekend gate | Default mapping present; alternate Pine timezone input not modeled |
| ADR: previous completed daily SMA(high-low,14), current chart-day high-low; block at 100% | `adr_gate.py` computes 14 complete UTC days and UTC-day utilization; fails closed on missing/partial days | Conservative approximation; exchange-day/session equivalence not certified |
| `ta.vwap(hlc3)` | `vwap_utc_day()` uses volume-weighted typical price and resets at UTC day | Formula aligns; TradingView anchor/session reset and cumulative-volume parity unverified |
| `request.security(..., "15", ta.rsi(close,14), lookahead_off)` | Last closed 15m RSI at or before chart-bar close, stale data rejected | Causal intent aligns; lower-timeframe historical/realtime merge semantics unverified |
| `ta.dmi(14,14)`, `ta.atr(14)` | Wilder RMA implementations in factors/risk modules | Mathematical form intended; exact built-in warmup/seed parity unverified |
| Signal-bar-close entry; ATR14×1.5 stop; 1R/2R/3R; TP1 breakeven; stop-first ambiguous OHLC | `risk_ladder.py` reproduces ladder and conservative stop-first outcome; forward paper ledger uses first later observed bar open and re-anchors levels | Trade rules mapped, but paper ledger's causal next-observation fill is deliberately not the Pine same-close chart tracker |
| BTC symbol, session, weekend, ADR and confluence gates | `classic_macro_off.py`/decision context applies research guards | BTC feed is explicitly identified; full Pine symbol/timezone options are not a full UI parity port |

Capture #288 source-derived record: 15m bull/bear 0/5, 30m 0/6, 1h 1/5; no new EMA9/21 crossover. ADR14 3,485.785714 USDC; UTC-day utilization 123.3581% (15m/30m) and 102.0430% (1h). All timeframes were blocked by ADR exhaustion and no new crossover; no direction or ladder was generated. This reproduces the research pipeline's stored output, not TradingView parity.

**Parity gate remains closed.** Missing decisive evidence: authenticated, contiguous TradingView 15m/30m/1h exports including zero-signal bars and indicator series (VWAP, RSI, MACD, +DI/-DI/ADX, ATR, 15m confirmation RSI), plus timestamp-aligned signal/entry/SL/TP comparisons over multiple sessions. A zero-event sample cannot establish parity. No parameters were tuned and no strategy/source code was changed.
