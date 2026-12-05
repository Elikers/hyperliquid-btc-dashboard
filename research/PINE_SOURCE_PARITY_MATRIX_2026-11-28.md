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
## Fresh #259 Classic Macro-Off raw-candle reproduction — 2026-12-03 04:54 Manila

Capture #259 / run #46967781585 is a genuine successful main-branch event=schedule run. All four archives passed ZIP CRC and GitHub SHA-256 verification; the compact Classic record checksum independently recomputed and matched. Raw 15m/30m/1h bars are 2,600/1,300/650, with zero duplicate timestamps, internal gaps or invalid OHLCV. Independent aggregation from 15m reproduced 1,299 complete 30m and 649 complete 1h groups with zero OHLCV or trade-count mismatches.

The original Library Pine v6 source remains 64,246 bytes with SHA-256 00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de. Source default Macro-On remains unchanged; Classic explicitly selects macroFactorOnInput=false. Original settings remain EMA9/21 closed-bar crossover, seven technical factors at minimum 5/7, 15m RSI14 confirmation, ADR14/100%, ATR14 x 1.5, 1R/2R/3R, breakeven after TP1, New York Europe 03:00–12:00 and US 08:00–17:00 sessions, and weekend block.

Independent Python recomputation from #259 raw candles: 15m 4/7 bull and 1/7 bear; 30m 3/7 and 2/7; 1h 1/7 and 4/7. No new EMA9/21 crossover occurred, so no hypothetical direction or risk ladder was generated. ADR14 was 3,115.142857 USDC; current UTC-day range usage was 49.307530%. Wilder ATR14 was 192.951833 / 305.089172 / 457.898335 and ATR x 1.5 distances were 289.427750 / 457.633758 / 686.847502 USDC (15m/30m/1h). These reproduce the research implementation and compact forward artifact, not TradingView parity.

Unresolved Pine checks remain VWAP anchor/session alignment, historical/realtime 15m request.security merge behavior, ta.dmi(14,14) and ta.atr(14) warmup/initialization, daily-session ADR boundaries, the +0.297805 USDC screenshot stop discrepancy, and authenticated contiguous TradingView 15m/30m/1h exports including zero-signal bars. No input was tuned. Macro-On eight-factor and experimental BTC-only Lab remain separate.
## Fresh #258 Classic Macro-Off raw-candle reproduction — 2026-12-03 04:46:48 Manila

Capture #258 / run #46943561158 is a genuine successful main-branch event=schedule run. Its raw, compact Classic, historical-only and Lab artifacts all passed ZIP CRC and GitHub SHA-256 verification; the compact Classic record checksum independently recomputed and matched. Raw 15m/30m/1h bars are 2,600/1,300/650, with zero duplicate timestamps, internal gaps or invalid OHLCV. Independent aggregation from 15m reproduced all 1,300 complete 30m groups and 649 complete 1h groups with zero OHLCV or trade-count mismatches.

The original Library Pine v6 source remains 64,246 bytes with SHA-256 00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de. Source default Macro-On remains unchanged; Classic explicitly selects macroFactorOnInput=false. Original settings remain EMA9/21 closed-bar crossover, seven technical factors at minimum 5/7, 15m RSI14 confirmation, ADR14/100% exhaustion, ATR14 x 1.5, 1R/2R/3R, breakeven after TP1, New York Europe 03:00–12:00 and US 08:00–17:00 sessions, and weekend block.

Independent Python recomputation from #258 raw candles: 15m 0/7 bull and 5/7 bear; 30m 0/7 and 5/7; 1h 0/7 and 6/7. No new EMA9/21 crossover occurred, so no hypothetical direction or risk ladder was generated. ADR14 was 3,115.142857 USDC; current UTC-day range usage was 49.307530%. Wilder ATR14 was 240.315819 / 336.431590 / 472.396885 and ATR x 1.5 distances were 360.473729 / 504.647385 / 708.595328 USDC (15m/30m/1h). These reproduce the research implementation and compact forward artifact, not TradingView parity.

Unresolved Pine checks remain VWAP anchor/session alignment, historical/realtime 15m request.security merge behavior, ta.dmi(14,14) and ta.atr(14) warmup/initialization, daily-session ADR boundaries, the +0.297805 USDC screenshot stop discrepancy, and authenticated contiguous TradingView 15m/30m/1h exports including zero-signal bars. No input was tuned. Macro-On eight-factor and experimental BTC-only Lab remain separate.
## Fresh #247 Macro-Off raw-candle recheck — 2026-12-02 04:01 Asia/Manila

Capture [#247 / run #46726807425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46726807425) is a genuine successful main-branch scheduled run. Its four archives passed ZIP CRC and GitHub artifact SHA-256 checks; the compact Classic, isolated Lab and historical-only JSON embedded digests were independently recomputed and matched. Raw 15m/30m/1h candles contain 2,600/1,300/650 historical lookback bars, with zero duplicates, internal gaps or invalid OHLCV. Independent 15m reconstruction matched 1,299 complete 30m and 649 complete 1h candles with zero OHLCV mismatches.

The original Library Pine v6 file `Pasted text(20261120-173911).txt` was re-materialized at 64,246 bytes; SHA-256 remains `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`. Source default Macro-On remains unchanged; Classic explicitly selects `macroFactorOnInput=false`. Original inputs remain EMA9/21, bar-close crossover, 5/7 of seven technical factors, 15m RSI14 confirmation, ADR14/100%, ATR14×1.5, 1R/2R/3R, breakeven after TP1, New York Europe 03:00–12:00 and US 08:00–17:00 sessions, and weekend block.

The current main `classic_macro_off.py` / `factors.py` / `adr_gate.py` / `risk_ladder.py` calculations were independently re-executed on #247 raw candles and matched stored Macro-Off votes: 15m **4/7 bull, 1/7 bear**; 30m **4/7 bull, 2/7 bear**; 1h **5/7 bull, 1/7 bear**. There was no new EMA9/21 crossover, so no hypothetical direction or risk ladder. ADR14 was **3,106.357143 USDC**, current UTC-day range usage **72.3355%**. Wilder ATR14 was **264.477602 / 384.531000 / 555.829033** and ATR×1.5 distances **396.716404 / 576.796499 / 833.743550** (15m/30m/1h). These reproduce the research implementation, not TradingView parity.

Unresolved Pine checks remain: `ta.vwap(hlc3)` anchor/session alignment, historical/realtime 15m `request.security` merge behavior, `ta.dmi(14,14)` and `ta.atr(14)` warmup/initialization, daily-session ADR boundaries, the +0.297805 USDC screenshot stop discrepancy, and the absence of authenticated contiguous TradingView 15m/30m/1h exports including zero-signal bars. No input was tuned and no original source file was copied into this repository. Macro-On eight-factor and experimental BTC-only Lab remain separate.



## Fresh #246 Macro-Off raw-candle recheck — 2026-12-02 01:42 Asia/Manila

Scheduled capture #246 / run #46705261404 completed successfully on main at 17:37:32Z (candle snapshot 17:37:19.432Z). All four archives passed ZIP CRC and GitHub artifact SHA-256 verification; compact forward, historical-only and Lab embedded JSON digests independently recomputed and matched. Raw 15m/30m/1h counts are 2,600/1,300/650 with zero duplicate timestamps, internal gaps or invalid OHLCV. Independent aggregation from 15m reproduced all 1,300 complete 30m bars and 649 complete 1h bars with zero OHLCV mismatches; one leading partial 1h group was excluded.

The original Library Pine v6 source remains 64,246 bytes with SHA-256 `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`. Classic Macro-Off remains an explicit override of the source's Macro-On default: EMA9/21 closed-bar crossover, seven technical factors at 5/7, 15m RSI14 confirmation, ADR14/100%, ATR14×1.5, 1R/2R/3R, breakeven after TP1, New York Europe/US sessions and weekend block. No Pine setting or strategy code changed.

Independent Python recomputation from #246 raw candles reproduced the stored Macro-Off votes: 15m 1/7 bull and 4/7 bear; 30m 1/7 bull and 5/7 bear; 1h 4/7 bull and 1/7 bear. No new EMA9/21 crossover occurred, so no hypothetical entry/risk ladder was generated. ADR14 was 3,106.357143 USDC; current UTC-day range was 2,247 USDC (72.3355% ADR). Wilder ATR14 was 298.085837 / 394.564435 / 559.778050 for 15m/30m/1h, with ATR×1.5 distances 447.128755 / 591.846652 / 839.667075. This is internal research reproduction, not TradingView parity. VWAP anchoring, lower-timeframe `request.security` merge, DMI/ADX and ATR initialization, ADR daily boundary, the +0.297805 USDC screenshot stop difference and authenticated contiguous TradingView zero-signal-inclusive exports remain unresolved.


## Fresh #245 Macro-Off raw-candle recheck — 2026-12-02 01:34 Asia/Manila

The latest scheduled capture #245 (run #46683967940) was independently downloaded and validated. The four archive ZIP CRC checks and GitHub artifact SHA-256 values passed; forward, historical-only and Lab embedded JSON digests also recomputed correctly. The raw 15m/30m/1h series contains 2,600/1,300/650 closed bars with zero duplicates, internal gaps or invalid OHLCV. Independent 15m aggregation reproduced 1,299 complete 30m and 649 complete 1h bars with zero OHLCV mismatches.

The original Library Pine v6 source was re-materialized at 64,246 bytes and retains SHA-256 `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`. The requested Classic selection remains an explicit Macro-Off override of the source's Macro-On default: EMA9/21 closed-bar crossover, seven technical factors at 5/7, 15m RSI14 confirmation, ADR14/100%, ATR14×1.5, 1R/2R/3R, breakeven after TP1, New York sessions and weekend block. No source setting or strategy code changed.

An independent Python recomputation from #245 raw candles reproduced the stored Macro-Off votes: 15m 4/7 bull and 2/7 bear; 30m 4/7 bull and 3/7 bear; 1h 7/7 bull and 0/7 bear. No new EMA9/21 crossover occurred. ADR14 was 3,106.357143 USDC; current UTC-day range 2,247 USDC (72.3355% of ADR). Wilder ATR14 was 323.602667 / 404.519076 / 545.843182 for 15m/30m/1h; ATR×1.5 distances were 485.404000 / 606.778613 / 818.764774. These checks reproduce the research calculation only; they do not prove TradingView parity. VWAP anchor, lower-timeframe `request.security` merge, DMI/ADX and ATR initialization, daily-session boundary and the existing +0.297805 USDC screenshot stop difference remain unresolved. Independent contiguous TradingView exports including zero-signal bars are still required.
# Original Viprasol Pine v6 source-to-research parity matrix — 2026-12-01

## Provenance and scope

The user-supplied original Pine v6 source was recovered from the private ChatGPT Library copy named `Pasted text(20261120-173911).txt`. Its original bytes were materialized for this audit and SHA-256 verified:

- Size: 64,246 bytes
- SHA-256: `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`
- Pine version: v6
- Indicator: `[Viprasol] Bitcoin Sniper Confluence`
- The source declares an `indicator()`, not a broker-executing strategy. Its chart trade tracker is a visual hypothetical tracker, not exchange fills.

The source file itself is not copied into this repository. This document records only settings, formula references and verification gaps. Source identity is revalidated; calculated parity is not.

## Exact Macro-Off input selection

The Pine source defaults `macroFactorOnInput=true`. The requested Classic Macro-Off configuration explicitly overrides that input to `false`; it is not the unmodified source default.

| Setting | Original Pine input / behavior | Macro-Off selection |
|---|---|---|
| Fast / slow EMA | 9 / 21 | 9 / 21 |
| Entry trigger | `ta.crossover` / `ta.crossunder`, bar-close confirmation on | Closed-bar cross only |
| Confluence gate | Enabled; minimum score input 5 | 5 of 7 |
| Macro factor | Source default ON; `factorTotal=8` when on | OFF; `factorTotal=7`, `minScoreEff=min(5,7)=5` |
| Technical factors | VWAP, RSI, MACD, EMA, ADX, volume, confirmation-timeframe RSI | All seven retained |
| Confirmation RSI | RSI(14), default confirmation timeframe 15m, `lookahead_off` | 15m RSI(14) |
| Session filter | Enabled; Europe 03:00–12:00 and US 08:00–17:00, America/New_York | Enabled |
| Weekend filter | Enabled | Enabled |
| ADR exhaustion | Enabled; 14 completed daily ranges; block at 100% used | ADR14, 100% threshold |
| Stop | ATR(14) × 1.5 | ATR14 × 1.5 |
| Targets | Three levels at 1R / 2R / 3R | 1R / 2R / 3R |
| Breakeven | Move working stop to entry after TP1 | Enabled |

Pine source locations:
- Inputs: EMA/confluence lines 44–56; macro lines 64–76; session/weekend lines 78–90; ADR lines 92–98; risk lines 100–110; confirmation timeframe lines 112–114.
- Core indicators: lines 208–216.
- Seven technical factor definitions and scores: lines 255–280.
- Session and weekend gates: lines 293–301.
- Completed-day ADR and current-day range: lines 304–324.
- Signal-bar-close entry and visual ladder: lines 350–359 and 468–495.
- Visual trade tracker: lines 378–399; it skips the entry candle, checks stop before targets, and moves the stop to breakeven after TP1.

The macro symbol default is `CME_MINI:NQ1!`, but it is not required in Macro-Off. Macro-On eight-factor research remains a separate configuration and is not altered by this matrix.

## Python implementation mapping

| Pine behavior | Current research implementation | Status |
|---|---|---|
| EMA9/21 closed-bar crossover | `classic_macro_off.py`, `classic_decision.py`, `factors.py` | Source mapping reviewed; independent event parity unverified |
| Seven factor votes and 5/7 threshold | `compute_seven_factors()`; `Context(macro_factor_enabled=False,min_score=5)` | Definitions mapped; bar-by-bar values unverified |
| VWAP of HLC3 | `vwap_utc_day()` using volume-weighted HLC3 and UTC-day reset | Approximation only; TradingView anchor/exchange timezone not certified |
| RSI14, MACD(12,26,9), DMI/ADX(14,14), volume SMA20 | `factors.py` | Formula families mapped; initialization and exact Pine series values unverified |
| 15m RSI14 confirmation | `compute_seven_factors()` selects the last closed 15m bar not later than the chart-bar close | Historical lower-timeframe `request.security(..., lookahead_off)` merge semantics not independently checked |
| Europe/US and weekend gates | `classic_decision.py`, America/New_York | Session windows and weekday rules mapped; no complete independent event export |
| ADR14 | `adr_gate.py` groups complete UTC days and averages the prior 14 daily ranges | Deliberately fail-closed deviation when history is unavailable; see below |
| ATR14 and risk ladder | `risk_ladder.py` uses Wilder RMA, 1.5× risk and 1R/2R/3R levels | Formula mapping reviewed; known numeric mismatch remains |
| Prospective outcome ledger | `forward_paper_ledger.py` | Separate causal first-open-after-observation model, not the Pine signal-close visual tracker |

## Explicit differences and unresolved checks

1. **VWAP anchor:** Python resets at UTC midnight. Pine calls `ta.vwap(hlc3)` without an explicit anchor. Exact exchange/chart daily-boundary equivalence has not been independently proven.
2. **Lower-timeframe confirmation:** Pine requests 15m RSI through `request.security` with `lookahead_off`. The Python engine chooses the latest completed 15m candle at or before the 30m/1h close. This is plausible for closed bars but is not a verified reproduction of Pine's historical and realtime merge behavior.
3. **ADX / ATR initialization:** Python uses explicit Wilder RMA implementations. The original source uses `ta.dmi(14,14)` and `ta.atr(14)`. No complete TradingView indicator-value export exists to verify every warmup and first-valid value.
4. **ADR unavailable behavior:** Pine's `adrExhausted` is false when ADR is `na`, so the source does not block solely because ADR is unavailable. Python intentionally rejects a candidate with `ADR_INPUT_NOT_VERIFIED` unless it has 14 complete prior UTC days. This is a safety deviation, not exact parity.
5. **Daily boundary:** Python uses UTC-day grouping. Pine uses the symbol's daily request and chart `time("D")`. The Hyperliquid symbol's exact TradingView daily-session alignment has not been independently compared.
6. **ATR discrepancy (rechecked 2026-12-01):** Capture #241's raw 15m candles reproduce the saved 2026-11-20 14:15 UTC bar open / 14:30 UTC close at 62,077.0. Wilder ATR14 is 273.06813015, so ATR×1.5 is 409.60219523 and the calculated stop is 61,667.397805 versus displayed 61,667.1 (+0.297805 USDC). Adjacent bar offsets -2/-1/+1/+2 produce stop deltas -7.786570/+4.905328/-46.730610/-65.435566 USDC, so the exact bar is aligned by its close and a one- or two-bar shift does not remove the mismatch. Warmup windows 14/20/50/100/200/500+ bars produce stops 61,662.464286/61,669.511950/61,665.660583/61,667.293906/61,667.397752/61,667.397805; the result converges by about 200 bars and ordinary ATR seeding does not explain the residual. This is still one screenshot, not authenticated Pine parity. Do not fit the multiplier or period to this one event.
7. **Entry/exit model:** Pine's visual tracker enters at the signal-bar close and skips that candle for exit checks. The prospective ledger instead waits until a capture has actually observed the close, excludes already-opened bars, and enters at the first subsequent bar open. This is intentionally a separate causal paper-execution model, not Pine parity. The historical replay now keeps signal-close baseline and next-open sensitivity separate.

## Evidence currently available

- One saved 15m screenshot comparison exists for the 2026-11-20 14:15–14:30 UTC bar. OHLC and entry price (62,077.0) match; the BUY marker time/direction line up. Stop/target values do not match exactly.
- No independent, contiguous TradingView original-Pine exports were found for all 15m, 30m and 1h bars, including zero-signal bars, factor booleans, scores, crossover events, session/ADR gates, ATR and risk levels.
- The parity gate requires at least 100 contiguous rows per timeframe and compares both positive and negative events. A single screenshot or a candidate-only list cannot prove absence of extra/missing signals.

## Next verification steps

1. Obtain independent original-Pine closed-bar exports for 15m, 30m and 1h with timestamps, all seven bull/bear factor booleans, raw crossover, final direction, gate reasons, ADR, ATR and entry/SL/TP1/TP2/TP3. Include zero-signal bars and enough warmup / completed daily history.
2. Compare every exported bar and event in both directions using the existing parity gate; reject missing, extra, duplicated or misaligned rows.
3. Investigate VWAP and daily-session boundaries, lower-timeframe RSI merge behavior, DMI/ATR initialization and the existing ATR discrepancy across multiple independent events before any code change.
4. Keep any deliberate safety divergence (especially missing-ADR fail-closed behavior) explicitly labeled rather than silently changing source semantics.
5. Preserve separate Macro-On eight-factor and experimental Lab paths. Do not alter source settings, dashboard/Pages, live alerts or trading permissions to make a comparison pass.

**Status:** Original source identity and requested Macro-Off input mapping are now verified. Full numerical Pine parity, forward profitability and execution quality remain unverified. No paid feed, secret, Discord trade alert, wallet order or automatic trading is used or authorized.


## Fresh raw-candle ATR recheck — 2026-11-28 16:50 UTC

- Re-materialized the original Library Pine v6 file `Pasted text(20261120-173911).txt`: 64,246 bytes, SHA-256 `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`. Relevant source lines were rechecked: EMA/score inputs 45–56; macro OFF override 65–76; sessions/weekend 79–90; ADR14 92–98; ATR/risk 101–108; confirmation RSI 112–114; core indicators 208–216; factor votes 257–280; session/ADR logic 293–324; crossover and entry 468–495.
- The current scheduled raw artifact [#46165868476](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46165868476) contains the 2026-11-20 14:15–14:30 UTC 15m candle with OHLC 61,893 / 62,150 / 61,837 / 62,077, matching the saved screenshot note. Recomputed Python Wilder ATR14 from that historical candle and the full available raw series is 273.068130152965; 1.5× risk is 409.602195229447. The screenshot stop 61,667.1 implies about 409.9 risk, retaining the +0.2978 USDC difference. Starting the RMA history 0, 1, 10, 50, 100, 200, 500 or 1,000 earlier bars before the target yields the same ATR to displayed precision; simple warmup-length truncation does not explain the mismatch.
- A fresh Library search found the existing 15m comparison note only; no independent 30m/1h reference exports or contiguous zero-signal-inclusive per-bar factor exports were found. This remains a genuine evidence blocker. Do not tune ATR or claim parity from one 15m screenshot.
- No strategy code or settings changed. Macro-Off remains EMA9/21, seven factors with 5/7, ADR14, ATR14×1.5 and 1R/2R/3R; Macro-On eight-factor and Lab remain separate. Numerical Pine parity and profitability remain unverified.


## Source recheck — 2026-11-29 02:16 Asia/Manila

The private Library source was re-materialized again and its 64,246-byte SHA-256 still matches `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`. Relevant source anchors were re-read: EMA 9/21 and bar-close input (45–50); Macro-Off is an explicit override of the source's Macro-On default and reduces the denominator to seven (65, 245–246); core `ta.vwap`, `ta.atr`, `ta.rsi`, 15m `request.security`, `ta.macd`, `ta.dmi` (208–216); technical factor formulas (257–280); daily ADR request/current-day range (307–324); crossover and final gates (468–481).

The current main evaluator still intentionally uses UTC-day VWAP/ADR approximations and a conservative missing-ADR block. No independent TradingView exports with all closed bars, factor values and zero-signal bars for 15m/30m/1h were available in this audit. The existing +0.2978 USDC 15m stop difference remains unresolved; no ATR parameter was changed to fit the single screenshot. Macro-On and Lab remain separate. Numerical parity is still unverified.

## Source recheck — 2026-11-29 02:48 Asia/Manila

The private Library Pine v6 source was materialized again (64,246 bytes; SHA-256 `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`). Re-read the exact inputs and formulas: EMA9/21 with bar-close confirmation (45–50); confluence enabled/minimum 5 (52–56); macro input defaults ON and Macro-Off must be an explicit override (64–76); Europe 03:00–12:00 and US 08:00–17:00 America/New_York plus weekend block (78–88); ADR14 and 100% exhaustion threshold (92–98); ATR14×1.5, three 1R/2R/3R levels and breakeven after TP1 (100–108); 15m RSI14 confirmation default with `lookahead_off` (112–114, 213); core indicators (208–216); seven technical factor votes (255–280); completed-day ADR/current-day range (307–324); closed-bar EMA crossover and gates (468–481).

Rechecked the current Python mapping: Macro-Off uses seven factors and clamps a requested threshold of 8 to 7; session/weekend checks use the closed candle's bar-open timestamp and America/New_York; UTC-day HLC3 VWAP and UTC ADR are explicitly approximations; 15m confirmation selects the latest completed 15m candle at or before the higher-timeframe close. The forward ledger's first-open-after-observation fill is intentionally distinct from the Pine indicator's visual signal-close tracker.

No independent contiguous TradingView Pine exports with all bars, factor booleans, scores, crossovers, gate reasons, ADR/ATR and zero-signal bars were available for 15m/30m/1h. The +0.2978 USDC screenshot stop difference remains unresolved. No source setting or calculation was tuned; full numerical parity remains unverified.


## Source recheck — 2026-11-29 06:16 Asia/Manila

The original Library Pine v6 source was re-materialized again during the 06:16 Manila QA run: 64,246 bytes; SHA-256 remains `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`. The explicit Macro-Off selection and its EMA9/21, 5/7, 15m RSI14, ADR14, ATR14×1.5 and 1R/2R/3R settings were rechecked against the source inputs and formulas. This confirms source identity and input mapping only; it adds no independent TradingView bar-by-bar reference data. VWAP/session anchoring, 15m `request.security` merging, DMI/ATR initialization, ADR daily boundaries and the +0.2978 USDC screenshot stop difference remain unresolved. No calculation or setting was tuned. Macro-On eight-factor research and the experimental Lab remain separate; numerical parity and profitability remain unverified.


## Source identity and implementation recheck — 2026-11-29 08:13 Asia/Manila

The private Library source `Pasted text(20261120-173911).txt` was re-materialized again: 64,246 bytes; SHA-256 remains `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`. Re-read the original inputs and formulas for EMA9/21 and closed-bar confirmation, confluence minimum 5, explicit Macro-Off override, 15m RSI14 confirmation, Europe/US sessions and weekend gate, ADR14/100% exhaustion, ATR14×1.5 and 1R/2R/3R with breakeven after TP1, plus the seven technical factor definitions and signal gates.

Current main `ac64c8697fd4491bc49f49458e919385e271b8ec` still maps the requested Classic Macro-Off path through `classic_macro_off.py`, `classic_decision.py`, `factors.py`, `adr_gate.py` and `risk_ladder.py`. This recheck confirms source identity and input mapping only. It adds no independent TradingView per-bar values or zero-signal exports for 15m/30m/1h. VWAP anchor, lower-timeframe `request.security` merging, DMI/ATR initialization, ADR daily-session boundaries and the +0.2978 USDC screenshot stop difference remain unresolved. No calculation, parameter or source setting was changed; full numerical parity and profitability remain unverified.



## Source recheck — 2026-11-29 09:09 Asia/Manila (2026-11-29 01:09 UTC)

The private Library source `Pasted text(20261120-173911).txt` was materialized again from its original raw bytes: 64,246 bytes; SHA-256 remains `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`. Exact input/formula anchors were re-read: EMA9/21 and closed-bar confirmation (45–50); minimum score 5 and explicit Macro-Off override of the source's Macro-On default (52–56, 65, 245–246); seven technical factor definitions (257–280); 15m RSI14 `request.security` with `lookahead_off` (112–114, 213); Europe/US sessions and weekend filter (78–88, 293–301); completed-day ADR14 and 100% threshold (92–98, 307–324); ATR14×1.5, three 1R/2R/3R levels and breakeven after TP1 (100–108, 350–359, 378–399).

Current main still maps the Classic Macro-Off research path through `classic_macro_off.py`, `classic_decision.py`, `factors.py`, `adr_gate.py` and `risk_ladder.py`. The latest 15m observation has a raw SHORT crossover at 5/7 but is blocked by the source-mapped session/weekend gates; 30m and 1h have no new crossover. This is not an eligible signal or performance sample.

No independent contiguous TradingView exports with zero-signal bars and all seven factor values for 15m/30m/1h were found. VWAP anchor, lower-timeframe RSI merge, DMI/ATR initialization, daily ADR boundary and the +0.2978 USDC stop difference remain unresolved. The Python missing-ADR fail-closed gate and causal next-open ledger remain explicitly documented safety/model differences. No parameter, calculation, source setting or strategy code was changed; full numerical parity and profitability remain unverified.

# Original Viprasol Pine v6 source-to-research parity matrix — 2026-11-29

## Provenance and scope

The user-supplied original Pine v6 source was recovered from the private ChatGPT Library copy named `Pasted text(20261120-173911).txt`. Its original bytes were materialized for this audit and SHA-256 verified:

- Size: 64,246 bytes
- SHA-256: `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`
- Pine version: v6
- Indicator: `[Viprasol] Bitcoin Sniper Confluence`
- The source declares an `indicator()`, not a broker-executing strategy. Its chart trade tracker is a visual hypothetical tracker, not exchange fills.

The source file itself is not copied into this repository. This document records only settings, formula references and verification gaps. Source identity is revalidated; calculated parity is not.

## Exact Macro-Off input selection

The Pine source defaults `macroFactorOnInput=true`. The requested Classic Macro-Off configuration explicitly overrides that input to `false`; it is not the unmodified source default.

| Setting | Original Pine input / behavior | Macro-Off selection |
|---|---|---|
| Fast / slow EMA | 9 / 21 | 9 / 21 |
| Entry trigger | `ta.crossover` / `ta.crossunder`, bar-close confirmation on | Closed-bar cross only |
| Confluence gate | Enabled; minimum score input 5 | 5 of 7 |
| Macro factor | Source default ON; `factorTotal=8` when on | OFF; `factorTotal=7`, `minScoreEff=min(5,7)=5` |
| Technical factors | VWAP, RSI, MACD, EMA, ADX, volume, confirmation-timeframe RSI | All seven retained |
| Confirmation RSI | RSI(14), default confirmation timeframe 15m, `lookahead_off` | 15m RSI(14) |
| Session filter | Enabled; Europe 03:00–12:00 and US 08:00–17:00, America/New_York | Enabled |
| Weekend filter | Enabled | Enabled |
| ADR exhaustion | Enabled; 14 completed daily ranges; block at 100% used | ADR14, 100% threshold |
| Stop | ATR(14) × 1.5 | ATR14 × 1.5 |
| Targets | Three levels at 1R / 2R / 3R | 1R / 2R / 3R |
| Breakeven | Move working stop to entry after TP1 | Enabled |

Pine source locations:
- Inputs: EMA/confluence lines 44–56; macro lines 64–76; session/weekend lines 78–90; ADR lines 92–98; risk lines 100–110; confirmation timeframe lines 112–114.
- Core indicators: lines 208–216.
- Seven technical factor definitions and scores: lines 255–280.
- Session and weekend gates: lines 293–301.
- Completed-day ADR and current-day range: lines 304–324.
- Signal-bar-close entry and visual ladder: lines 350–359 and 468–495.
- Visual trade tracker: lines 378–399; it skips the entry candle, checks stop before targets, and moves the stop to breakeven after TP1.

The macro symbol default is `CME_MINI:NQ1!`, but it is not required in Macro-Off. Macro-On eight-factor research remains a separate configuration and is not altered by this matrix.

## Python implementation mapping

| Pine behavior | Current research implementation | Status |
|---|---|---|
| EMA9/21 closed-bar crossover | `classic_macro_off.py`, `classic_decision.py`, `factors.py` | Source mapping reviewed; independent event parity unverified |
| Seven factor votes and 5/7 threshold | `compute_seven_factors()`; `Context(macro_factor_enabled=False,min_score=5)` | Definitions mapped; bar-by-bar values unverified |
| VWAP of HLC3 | `vwap_utc_day()` using volume-weighted HLC3 and UTC-day reset | Approximation only; TradingView anchor/exchange timezone not certified |
| RSI14, MACD(12,26,9), DMI/ADX(14,14), volume SMA20 | `factors.py` | Formula families mapped; initialization and exact Pine series values unverified |
| 15m RSI14 confirmation | `compute_seven_factors()` selects the last closed 15m bar not later than the chart-bar close | Historical lower-timeframe `request.security(..., lookahead_off)` merge semantics not independently checked |
| Europe/US and weekend gates | `classic_decision.py`, America/New_York | Session windows and weekday rules mapped; no complete independent event export |
| ADR14 | `adr_gate.py` groups complete UTC days and averages the prior 14 daily ranges | Deliberately fail-closed deviation when history is unavailable; see below |
| ATR14 and risk ladder | `risk_ladder.py` uses Wilder RMA, 1.5× risk and 1R/2R/3R levels | Formula mapping reviewed; known numeric mismatch remains |
| Prospective outcome ledger | `forward_paper_ledger.py` | Separate causal first-open-after-observation model, not the Pine signal-close visual tracker |

## Explicit differences and unresolved checks

1. **VWAP anchor:** Python resets at UTC midnight. Pine calls `ta.vwap(hlc3)` without an explicit anchor. Exact exchange/chart daily-boundary equivalence has not been independently proven.
2. **Lower-timeframe confirmation:** Pine requests 15m RSI through `request.security` with `lookahead_off`. The Python engine chooses the latest completed 15m candle at or before the 30m/1h close. This is plausible for closed bars but is not a verified reproduction of Pine's historical and realtime merge behavior.
3. **ADX / ATR initialization:** Python uses explicit Wilder RMA implementations. The original source uses `ta.dmi(14,14)` and `ta.atr(14)`. No complete TradingView indicator-value export exists to verify every warmup and first-valid value.
4. **ADR unavailable behavior:** Pine's `adrExhausted` is false when ADR is `na`, so the source does not block solely because ADR is unavailable. Python intentionally rejects a candidate with `ADR_INPUT_NOT_VERIFIED` unless it has 14 complete prior UTC days. This is a safety deviation, not exact parity.
5. **Daily boundary:** Python uses UTC-day grouping. Pine uses the symbol's daily request and chart `time("D")`. The Hyperliquid symbol's exact TradingView daily-session alignment has not been independently compared.
6. **ATR discrepancy:** The saved 15m screenshot reference at 2026-11-20 14:30 UTC has matching OHLC, entry and LONG direction, but the screenshot stop is 61,667.1 versus Python 61,667.3978 (difference +0.2978 USDC); TP1/TP2/TP3 also differ. Prior warmup sensitivity showed ordinary long-history ATR seeding does not explain this. Do not fit the multiplier or period to this one event.
7. **Entry/exit model:** Pine's visual tracker enters at the signal-bar close and skips that candle for exit checks. The prospective ledger instead waits until a capture has actually observed the close, excludes already-opened bars, and enters at the first subsequent bar open. This is intentionally a separate causal paper-execution model, not Pine parity. The historical replay now keeps signal-close baseline and next-open sensitivity separate.

## Evidence currently available

- One saved 15m screenshot comparison exists for the 2026-11-20 14:15–14:30 UTC bar. OHLC and entry price (62,077.0) match; the BUY marker time/direction line up. Stop/target values do not match exactly.
- No independent, contiguous TradingView original-Pine exports were found for all 15m, 30m and 1h bars, including zero-signal bars, factor booleans, scores, crossover events, session/ADR gates, ATR and risk levels.
- The parity gate requires at least 100 contiguous rows per timeframe and compares both positive and negative events. A single screenshot or a candidate-only list cannot prove absence of extra/missing signals.

## Next verification steps

1. Obtain independent original-Pine closed-bar exports for 15m, 30m and 1h with timestamps, all seven bull/bear factor booleans, raw crossover, final direction, gate reasons, ADR, ATR and entry/SL/TP1/TP2/TP3. Include zero-signal bars and enough warmup / completed daily history.
2. Compare every exported bar and event in both directions using the existing parity gate; reject missing, extra, duplicated or misaligned rows.
3. Investigate VWAP and daily-session boundaries, lower-timeframe RSI merge behavior, DMI/ATR initialization and the existing ATR discrepancy across multiple independent events before any code change.
4. Keep any deliberate safety divergence (especially missing-ADR fail-closed behavior) explicitly labeled rather than silently changing source semantics.
5. Preserve separate Macro-On eight-factor and experimental Lab paths. Do not alter source settings, dashboard/Pages, live alerts or trading permissions to make a comparison pass.

**Status:** Original source identity and requested Macro-Off input mapping are now verified. Full numerical Pine parity, forward profitability and execution quality remain unverified. No paid feed, secret, Discord trade alert, wallet order or automatic trading is used or authorized.


## Fresh raw-candle ATR recheck — 2026-11-28 16:50 UTC

- Re-materialized the original Library Pine v6 file `Pasted text(20261120-173911).txt`: 64,246 bytes, SHA-256 `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`. Relevant source lines were rechecked: EMA/score inputs 45–56; macro OFF override 65–76; sessions/weekend 79–90; ADR14 92–98; ATR/risk 101–108; confirmation RSI 112–114; core indicators 208–216; factor votes 257–280; session/ADR logic 293–324; crossover and entry 468–495.
- The current scheduled raw artifact [#46165868476](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46165868476) contains the 2026-11-20 14:15–14:30 UTC 15m candle with OHLC 61,893 / 62,150 / 61,837 / 62,077, matching the saved screenshot note. Recomputed Python Wilder ATR14 from that historical candle and the full available raw series is 273.068130152965; 1.5× risk is 409.602195229447. The screenshot stop 61,667.1 implies about 409.9 risk, retaining the +0.2978 USDC difference. Starting the RMA history 0, 1, 10, 50, 100, 200, 500 or 1,000 earlier bars before the target yields the same ATR to displayed precision; simple warmup-length truncation does not explain the mismatch.
- A fresh Library search found the existing 15m comparison note only; no independent 30m/1h reference exports or contiguous zero-signal-inclusive per-bar factor exports were found. This remains a genuine evidence blocker. Do not tune ATR or claim parity from one 15m screenshot.
- No strategy code or settings changed. Macro-Off remains EMA9/21, seven factors with 5/7, ADR14, ATR14×1.5 and 1R/2R/3R; Macro-On eight-factor and Lab remain separate. Numerical Pine parity and profitability remain unverified.


## Source recheck — 2026-11-29 02:16 Asia/Manila

The private Library source was re-materialized again and its 64,246-byte SHA-256 still matches `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`. Relevant source anchors were re-read: EMA 9/21 and bar-close input (45–50); Macro-Off is an explicit override of the source's Macro-On default and reduces the denominator to seven (65, 245–246); core `ta.vwap`, `ta.atr`, `ta.rsi`, 15m `request.security`, `ta.macd`, `ta.dmi` (208–216); technical factor formulas (257–280); daily ADR request/current-day range (307–324); crossover and final gates (468–481).

The current main evaluator still intentionally uses UTC-day VWAP/ADR approximations and a conservative missing-ADR block. No independent TradingView exports with all closed bars, factor values and zero-signal bars for 15m/30m/1h were available in this audit. The existing +0.2978 USDC 15m stop difference remains unresolved; no ATR parameter was changed to fit the single screenshot. Macro-On and Lab remain separate. Numerical parity is still unverified.

## Source recheck — 2026-11-29 02:48 Asia/Manila

The private Library Pine v6 source was materialized again (64,246 bytes; SHA-256 `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`). Re-read the exact inputs and formulas: EMA9/21 with bar-close confirmation (45–50); confluence enabled/minimum 5 (52–56); macro input defaults ON and Macro-Off must be an explicit override (64–76); Europe 03:00–12:00 and US 08:00–17:00 America/New_York plus weekend block (78–88); ADR14 and 100% exhaustion threshold (92–98); ATR14×1.5, three 1R/2R/3R levels and breakeven after TP1 (100–108); 15m RSI14 confirmation default with `lookahead_off` (112–114, 213); core indicators (208–216); seven technical factor votes (255–280); completed-day ADR/current-day range (307–324); closed-bar EMA crossover and gates (468–481).

Rechecked the current Python mapping: Macro-Off uses seven factors and clamps a requested threshold of 8 to 7; session/weekend checks use the closed candle's bar-open timestamp and America/New_York; UTC-day HLC3 VWAP and UTC ADR are explicitly approximations; 15m confirmation selects the latest completed 15m candle at or before the higher-timeframe close. The forward ledger's first-open-after-observation fill is intentionally distinct from the Pine indicator's visual signal-close tracker.

No independent contiguous TradingView Pine exports with all bars, factor booleans, scores, crossovers, gate reasons, ADR/ATR and zero-signal bars were available for 15m/30m/1h. The +0.2978 USDC screenshot stop difference remains unresolved. No source setting or calculation was tuned; full numerical parity remains unverified.


## Source recheck — 2026-11-29 06:16 Asia/Manila

The original Library Pine v6 source was re-materialized again during the 06:16 Manila QA run: 64,246 bytes; SHA-256 remains `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`. The explicit Macro-Off selection and its EMA9/21, 5/7, 15m RSI14, ADR14, ATR14×1.5 and 1R/2R/3R settings were rechecked against the source inputs and formulas. This confirms source identity and input mapping only; it adds no independent TradingView bar-by-bar reference data. VWAP/session anchoring, 15m `request.security` merging, DMI/ATR initialization, ADR daily boundaries and the +0.2978 USDC screenshot stop difference remain unresolved. No calculation or setting was tuned. Macro-On eight-factor research and the experimental Lab remain separate; numerical parity and profitability remain unverified.


## Source identity and implementation recheck — 2026-11-29 08:13 Asia/Manila

The private Library source `Pasted text(20261120-173911).txt` was re-materialized again: 64,246 bytes; SHA-256 remains `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`. Re-read the original inputs and formulas for EMA9/21 and closed-bar confirmation, confluence minimum 5, explicit Macro-Off override, 15m RSI14 confirmation, Europe/US sessions and weekend gate, ADR14/100% exhaustion, ATR14×1.5 and 1R/2R/3R with breakeven after TP1, plus the seven technical factor definitions and signal gates.

Current main `ac64c8697fd4491bc49f49458e919385e271b8ec` still maps the requested Classic Macro-Off path through `classic_macro_off.py`, `classic_decision.py`, `factors.py`, `adr_gate.py` and `risk_ladder.py`. This recheck confirms source identity and input mapping only. It adds no independent TradingView per-bar values or zero-signal exports for 15m/30m/1h. VWAP anchor, lower-timeframe `request.security` merging, DMI/ATR initialization, ADR daily-session boundaries and the +0.2978 USDC screenshot stop difference remain unresolved. No calculation, parameter or source setting was changed; full numerical parity and profitability remain unverified.



## Source recheck — 2026-11-29 09:09 Asia/Manila (2026-11-29 01:09 UTC)

The private Library source `Pasted text(20261120-173911).txt` was materialized again from its original raw bytes: 64,246 bytes; SHA-256 remains `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`. Exact input/formula anchors were re-read: EMA9/21 and closed-bar confirmation (45–50); minimum score 5 and explicit Macro-Off override of the source's Macro-On default (52–56, 65, 245–246); seven technical factor definitions (257–280); 15m RSI14 `request.security` with `lookahead_off` (112–114, 213); Europe/US sessions and weekend filter (78–88, 293–301); completed-day ADR14 and 100% threshold (92–98, 307–324); ATR14×1.5, three 1R/2R/3R levels and breakeven after TP1 (100–108, 350–359, 378–399).

Current main still maps the Classic Macro-Off research path through `classic_macro_off.py`, `classic_decision.py`, `factors.py`, `adr_gate.py` and `risk_ladder.py`. The latest 15m observation has a raw SHORT crossover at 5/7 but is blocked by the source-mapped session/weekend gates; 30m and 1h have no new crossover. This is not an eligible signal or performance sample.

No independent contiguous TradingView exports with zero-signal bars and all seven factor values for 15m/30m/1h were found. VWAP anchor, lower-timeframe RSI merge, DMI/ATR initialization, daily ADR boundary and the +0.2978 USDC stop difference remain unresolved. The Python missing-ADR fail-closed gate and causal next-open ledger remain explicitly documented safety/model differences. No parameter, calculation, source setting or strategy code was changed; full numerical parity and profitability remain unverified.

