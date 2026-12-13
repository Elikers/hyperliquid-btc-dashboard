# December 7, 2026 — Capture #337 and corrected daily audit timing

See the top of PROJECT_STATE.md, HANDOFF.md and research/VERIFICATION_STATUS.md for the full verified audit.

- 985 unique Actions executions from all 10 API pages; 390 schedule / 289 push / 304 pull_request / 2 workflow_dispatch; 15 failures (8 push, 7 PR, zero schedule).
- 331 successful main/event=schedule capture runs and 15 successful main/event=schedule daily audits. Nov 21 smoke #44898036259 is push, not scheduled; first genuine scheduled capture #44897289838.
- Capture #337 [run 47679246964](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47679246964), main/schedule/success, all 16 substantive steps passed.
- Four downloaded artifacts passed ZIP CRC, JSON parsing and SHA-256 metadata verification: raw 154,086 B / 12a3bde568859cfbbb120a82555c404822cdfd4585afefc0e8402731b086a789; Classic 932 B / 8676d54c3e56790fddfe85abc7562335a8b083dabf5240922323dccf80739eaf; Lab 727 B / eb063c5a616e4b813354566d9011fbb1fc75b741e64eafab4a1de46cb1625119; historical 4,855 B / 5e24dde43125a3e339ca264aa26f8a5c21b3c7946b65941530e0e906582890c0.
- Raw bars 2,600/1,300/650 (15m/30m/1h), no duplicate timestamps, interval gaps or invalid OHLCV. Cross-timeframe reconstruction: 1,299 30m and 649 hourly complete groups, zero mismatches. Embedded Classic and Lab record hashes matched.
- Classic Macro-Off scores 5/1, 6/0, 6/0; ADR14 3,940.0714 USDC, utilization 111.5716%; weekend, ADR exhaustion and no-new-crossover gates blocked all frames.
- Capture cadence: 330 intervals, min 38.05m, median 59.18m, P90 102.20m, P95 129.05m, max 164.67m; all exceed 15m.
- Daily #25 freshly downloaded: 2,959 B, CRC/JSON/SHA-256 passed. 25 read records, 2 duplicates; ledger unique bars 25/25/23, ledger missing 67/21/1; 24h coverage missing 71/23/2; no candidates/open/closed/resolved trades; illustrative 7 bps one-way-per-side fee assumption; performance and authorization flags false.
- Correct timezone: daily cron 28 23 UTC = 07:28 Manila next day. At 01:53 Manila Dec 7, daily #26 is not yet due. PR #183's earlier 23:57 Manila "29 minutes overdue" claim was false and has been corrected in its audit record.
- Macro-Off remains unverified against authenticated original Pine exports. Macro-On eight-factor and experimental BTC-only Lab remain separate. No code/settings/schedule/Pages/trading permissions changed.

