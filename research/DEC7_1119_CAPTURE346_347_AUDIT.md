# December 7, 2026 — Scheduled captures #346–#347

Audit cutoff 11:19 Manila. Full findings are appended to PROJECT_STATE.md, HANDOFF.md and research/VERIFICATION_STATUS.md.

- Main baseline after PR #191 merge: `22aa6194581bd2e2b96baf65c485e68ac62eb13a`.
- Actions API: 1,000 unique returned of 1,017 reported; 403 schedule, 315 pull_request, 282 push; 987 success, 13 failure; zero scheduled failures in returned window.
- 341 successful main/event=schedule capture runs in returned window; 340 intervals, all >15m; median 59.03m, max 164.67m.
- Capture #346 [47730983909](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47730983909) and #347 [47737825909](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47737825909) both genuine scheduled main successes.
- Capture #347 four actual ZIP artifacts downloaded; CRC, JSON and SHA-256 matched GitHub metadata. Raw 15m/30m/1h counts 2,600/1,300/650; zero duplicates/gaps/invalid OHLCV; cross-timeframe 1,299 30m and 649 1h groups, zero mismatches.
- Daily #26 [47720147425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47720147425) actual JSON ZIP re-downloaded and verified; 26 records, 2 duplicates, ledger missing 67/21/0, no candidates/open/closed/resolved trades, 7 bps illustrative one-way fee.
- Daily #27 not due until 07:28 Manila Dec 8. No profitability inference. Classic Macro-Off, Macro-On and Lab remain separate; original Pine parity unverified; all trading flags false.
- No production changes, paid feeds, secrets, live alerts, wallet orders or automatic trading.
