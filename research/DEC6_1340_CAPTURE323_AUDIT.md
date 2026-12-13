# Capture #323 — 2026-12-06 13:40 Manila

## Provenance
- Run: https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47614154450
- Trigger: main / event=schedule / success
- Source: a16c9f240a5dbcc8a9ef0a496c6d501281941e9b
- Captured: 2026-12-06T05:40:02.978Z

## Artifact integrity
| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 15972826911 | 153985 | 22e334e55a0757bdfc2e3f9a439f8d01d72b08c36e2fe87013a2ba386efa47dd |
| Historical only | 15973050833 | 4883 | 0c51e662492599b35c892ead28be9be03065717e311610a2e110ef92d53e985f |
| Classic forward evidence | 15972841645 | 934 | dbe32f8e119a88537e8e6d86ffb10cf961d87e55c76dd97c30409264f4f93688 |
| Liquidity Lab | 15972976293 | 719 | f4aa2eeee45bd1473958f697dd61f8b877193de633326fd662fe2b06467bb02c |

All archives downloaded. ZIP CRC passed; JSON parsed; SHA-256 matched GitHub artifact digest metadata. Embedded record/archive checksums independently recomputed.

## Candle integrity
| Timeframe | Bars | Duplicate timestamps | Internal gaps | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2600 | 0 | 0 | 0 |
| 30m | 1300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

Cross-timeframe reconstruction: 1,300 complete 30m groups; 649 complete 1h groups; one partial/non-overlap hourly boundary; zero mismatches.

## Classic Macro-Off
| Timeframe | Bull | Bear | ADR14 used |
|---|---:|---:|---:|
| 15m | 4/7 | 1/7 | 42.0551% |
| 30m | 5/7 | 0/7 | 42.0551% |
| 1h | 4/7 | 2/7 | 42.0551% |

ADR14 = 3,940.0714 USDC. No EMA9/21 crossover. All frames blocked by outside EU/US session, weekend and no new EMA cross. No hypothetical direction or risk ladder.

## Paper audit
Latest genuine daily remains #25. Daily #26 is not yet due at the capture cutoff. #25 is sparse (25 read records, 2 duplicate observations, 71/23/2 full-window missing bars for 15m/30m/1h), with zero candidates/trades. This is not profitability evidence. Fee assumption 7 bps one-way per side remains illustrative.

## Boundaries
Classic Macro-Off remains distinct from Macro-On eight-factor and the experimental BTC-only Lab. Pine VWAP/session anchoring, confirmation RSI merging, DMI/ADX initialization and ATR warmup remain unverified. No production code, cron, Pages or strategy settings changed. No live alerts, secrets, paid feeds, wallet actions or automatic trading.
