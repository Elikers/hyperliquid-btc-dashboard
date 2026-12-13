# December 11, 2026 — 08:59 Manila follow-up audit

## Scope and provenance

All 13 pages of the requested Actions runs API were retrieved (1,274 unique records). Main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Events: 491 schedule, 474 pull_request, 307 push, 2 workflow_dispatch. Fifteen failures: seven pull_request and eight push; no scheduled failure. #44898036259 is a push smoke, not schedule evidence. #44897289838 is the first genuine scheduled capture.

## Capture cadence

413 successful main/schedule capture runs, #2–#419; 412 intervals. Min 38.05m, median 60.43m, P90 104.02m, P95 125.72m, max 164.67m. All 412 exceed 15m; 212 exceed 60m. Latest #418→#419: 64.68m. #420 absent at cutoff. Cron is best-effort and does not meet 15-minute collection objective.

## Capture #419

[Run](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48677551770), main/schedule success. All four downloaded ZIPs passed CRC and SHA-256 comparison to GitHub artifact digests: raw 154,119 B (artifact 16469533545); historical-only 4,828 B (16470610845); Lab 710 B (16469538566); compact evidence 898 B (16469253886). Raw bars 2,600/1,300/650 across 15m/30m/1h; ordered unique timestamps, no interval gaps or invalid OHLCV. All substantive jobs passed.

## Daily #30

[Run](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48682079731), main/schedule success, 08:29:58 Manila. Artifact `btc-paper-audit-48682079731`, ID 16473215272, 2,717 B, downloaded; CRC passed and SHA-256 matched GitHub digest `6c789692491693b8e8fa502e18e7492559c23761acafe05a1fa731c0d269fac1`. JSON: 15 read records, zero duplicates. Evidence missing bars 78/32/9; coverage observed 15/96, 15/48, 15/24 (15.63%, 31.25%, 62.50%); coverage missing 81/33/9. Zero hypothetical candidates, open, unresolved or resolved trades. Illustrative fee 7 bps one-way per side. Performance-sufficiency, profitable-strategy, profitability-claim, original-parity, Discord and automatic-trading flags false. Current-cron 24h audit says 15 scheduled runs vs 192 configured opportunities and maximum run-creation gap 140.98m; exact missed slots unverified, and its own JSON warns cron changes can make this comparison misleading.

## Research configuration and safety

Classic Macro-Off remains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor/NQ1! provenance gate and BTC-only Lab remain separate. Outstanding Pine parity: VWAP/session anchoring, HTF RSI/security merge, DMI/ADX initialization, ATR warmup. No source, strategy settings, cron, Pages, secrets, paid feeds, Discord, wallet or automatic trading changes. Sparse samples and zero trades do not establish profitability.
