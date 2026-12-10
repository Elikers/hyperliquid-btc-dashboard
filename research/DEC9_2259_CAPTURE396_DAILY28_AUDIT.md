# December 9, 2026 — 22:59 Manila supplementary verification

The current-main commit-scoped Actions query returned 44 scheduled runs: 36 successful `Capture BTC research candles`, 2 successful `BTC paper research daily audit`, and 6 other successful scheduled research runs. No failed or incomplete run appeared in this 44-run result. This is not the repository-wide paginated Actions inventory; the connected GitHub tool does not expose the requested generic all-pages endpoint.

Both daily audit artifacts were downloaded and rechecked:
- [#27 / 47951893541](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47951893541): artifact `btc-paper-audit-47951893541`, 3,237 bytes, ZIP CRC passed, JSON parsed, SHA-256 matched GitHub digest `3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0`. 20 read records, 1 duplicate, unique bars 20/20/19; missing replay bars 71/26/5 (15m/30m/1h). Two unresolved LONG candidates (15m and 30m), both DATA_GAP after 1 and 2 forward bars; no closed trades. Coverage 20/96, 20/48, 19/24. Fee assumption 7 bps one-way per side; performanceSufficient false.
- [#28 / 48195253198](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48195253198): artifact `btc-paper-audit-48195253198`, 3,350 bytes, ZIP CRC passed, JSON parsed, SHA-256 matched GitHub digest `c1480afa51f6f5b5c7180dce6a3f96ba6c8f0b2895ae644290cb0789236cc59f`. 22 read records, 0 duplicates, unique bars 22/22/22; missing replay bars 69/24/1 (15m/30m/1h). One unresolved 15m LONG DATA_GAP after 1 forward bar; one 1h SHORT SL after 2 forward bars (-1R gross, -1.0732236R illustrative net); no 30m candidate. Coverage 22/96, 22/48, 22/24. Fee assumption 7 bps one-way per side; performanceSufficient false.

Both are genuine schedule events on main SHA `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Push smoke #44898036259 remains excluded; first scheduled capture #44897289838 remains the provenance anchor.

# December 9, 2026 — 22:59 Manila audit

# December 9, 2026 — 22:59 Manila verification update

Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (unchanged). This update records a fresh connected-GitHub audit. It does not claim a repository-wide Actions inventory: the available GitHub connector exposes up to 100 runs per commit/event, and the current-main scheduled query returned 44 runs, including 36 successful `Capture BTC research candles` runs and 2 `BTC paper research daily audit` runs. The requested all-pages repository Actions endpoint was not exposed by the connector in this run.

- Latest verified scheduled capture: [#396 / run 48313984551](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48313984551), main SHA above, event=schedule, all 16 job steps successful.
- Capture artifacts: four actual ZIPs downloaded. CRC passed; raw SHA-256 matched GitHub digest `87ae8b2bf8dc748df001c4fd6d51d0fc26b1908e4b5b22f4538fadbb3e0ed656`; historical `33d5ad3c7ee09e8fdb04773839458267d68497340d7dd0cfda63fba2a228b85a`; Liquidity Lab `5367516d7344c2e27c0446a045361e2d4e66fb37d76a5d3ead8af9b1147cc562`; compact paper evidence `5e8cba0a9da72c477e3ad7749bc08944807d02d6a194566b545311271b8e6735`. All ZIP CRC and JSON parsing passed. Candle counts 2,600/1,300/650 (15m/30m/1h), no duplicates or interval gaps; 30m/1h reconstruction passed with 1,300 and 649 complete groups plus one partial 1h boundary.
- Latest scheduled daily audit inspected: [#28 / run 48195253198](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48195253198). Actual `btc-paper-audit-48195253198` ZIP downloaded; CRC passed; JSON parsed; SHA-256 matched GitHub digest `c1480afa51f6f5b5c7180dce6a3f96ba6c8f0b2895ae644290cb0789236cc59f`. It contains 22 read-record appearances, 0 duplicates; unique observed bars 22 per timeframe; missing bars 69/24/1 in the replay ledger (15m/30m/1h). Coverage-window expected 96/48/24 and unobserved 74/26/2. One 15m LONG remains DATA_GAP after one forward bar; one 1h SHORT closed at SL after two forward bars (-1R gross, -1.0732236R illustrative net); no 30m candidate. Fee assumption 7 bps one-way per side is illustrative, not measured.
- Safety flags remain false for original Viprasol verification, Discord eligibility, automatic trading and profitability. Two observed forward bars and zero other trades are not performance evidence.
- Capture cadence remains materially below 15-minute objective; scheduled success does not mean continuous candle coverage. November 21 #44898036259 remains a push smoke, excluded from schedule evidence; #44897289838 remains the first genuine scheduled capture.
- Classic Macro-Off source path explicitly disables macro factor, scores seven factors with 5/7 default, uses ADR14 and ATR14 × 1.5 with 1R/2R/3R ladder. The separate eight-factor Macro-On path remains blocked on unverified NQ1! provenance. Pine parity is not certified.
- No reproducible current-main source/test failure was established. No production source, workflow, Pages, settings, secrets, Discord alerts or wallet/trading behavior changed.



## Artifact inventory

| Run | Artifact | Bytes | GitHub SHA-256 |
|---|---|---:|---|
| #396 | btc-research-candles-48313984551 | 154,134 | 87ae8b2bf8dc748df001c4fd6d51d0fc26b1908e4b5b22f4538fadbb3e0ed656 |
| #396 | btc-historical-candles-48313984551 | 4,695 | 33d5ad3c7ee09e8fdb04773839458267d68497340d7dd0cfda63fba2a228b85a |
| #396 | btc-liquidity-forward-48313984551 | 725 | 5367516d7344c2e27c0446a045361e2d4e66fb37d76a5d3ead8af9b1147cc562 |
| #396 | btc-paper-evidence-48313984551 | 918 | 5e8cba0a9da72c477e3ad7749bc08944807d02d6a194566b545311271b8e6735 |
| Daily #28 | btc-paper-audit-48195253198 | 3,350 | c1480afa51f6f5b5c7180dce6a3f96ba6c8f0b2895ae644290cb0789236cc59f |

All downloaded ZIPs passed CRC and JSON parsing; calculated ZIP SHA-256 values matched the GitHub artifact digests.
