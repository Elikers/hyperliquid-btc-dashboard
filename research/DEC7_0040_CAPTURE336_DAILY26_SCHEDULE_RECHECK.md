# December 7, 2026 — Capture #336 and daily audit #26 schedule recheck

See the top of PROJECT_STATE.md, HANDOFF.md and research/VERIFICATION_STATUS.md for the full audit.

- Genuine main/event=schedule capture #336: [run 47674269053](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47674269053), all 16 substantive steps passed.
- All four capture artifacts independently downloaded and passed ZIP CRC; raw, Classic, Lab and historical JSON parsed; SHA-256 matched GitHub metadata.
- Raw bars 2,600/1,300/650 (15m/30m/1h), zero duplicates, interval gaps or invalid OHLCV; cross-timeframe reconstruction had zero mismatches.
- Classic Macro-Off scores 5/1, 6/0, 7/0; ADR14 3,940.0714 USDC and utilization 111.5716%; all timeframes blocked by weekend, ADR exhaustion and no new EMA crossover.
- Daily #25 freshly revalidated: 25 records, 2 duplicates, missing bars 67/21/1 in ledger; separate 24h coverage missing 71/23/2; no candidates or resolved trades; illustrative 7 bps one-way-per-side cost assumption; all performance and authorization flags false.
- Critical correction: daily workflow cron 28 23 * * * is 07:28 Manila on Dec 7, not 23:28 Manila on Dec 6. Daily #26 was not yet due at 00:40 Manila.
- The connected GitHub tool did not expose the repository-wide paginated Actions endpoint this pass; 978 remains the last complete inventory baseline. No refreshed total/failure count is claimed.

No production source, cron, Pages, strategy settings or permissions changed. Research-only boundaries remain intact; profitability is unverified.
