# December 9, 2026 — 13:04 Manila: all scheduled daily artifact batch

All 17 successful main/event=schedule daily paper audits in the current 1,000-run inventory were identified: #8–#13, #15, #17, #20–#28. The missing run numbers #14, #16, #18 and #19 are push-triggered executions, not scheduled daily evidence.

Each artifact `btc-paper-audit-*` was downloaded as a real ZIP. All **17/17** passed ZIP CRC testing, JSON parsing and SHA-256 comparison with GitHub artifact metadata. The artifact sizes ranged from 2,597 to 3,350 bytes. All 17 JSON reports specified **7 bps one-way per side** as an illustrative fee hypothesis.

## Rolling snapshot aggregates (not independent samples)

- Read-record appearances: **366**.
- Duplicate-observation appearances: **19**.
- Trade-record appearances: **12**: 9 DATA_GAP, 2 SL and 1 OPEN.
- 15m across snapshots: 365 observed-bar appearances, 1,201 missing-bar appearances, 6 candidate appearances (0 resolved, 6 unresolved).
- 30m: 365 observed, 426 missing, 2 candidates (0 resolved, 2 unresolved).
- 1h: 349 observed, 54 missing, 4 candidates (2 resolved, 2 unresolved).

These are overlapping 24-hour rolling snapshots; repeated candidates and observations recur between audits. They must not be summed into independent sample sizes, and do not establish profitability.

## Latest daily #28

[Run #48195253198](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48195253198) is genuine main/event=schedule. Its artifact is 3,350 bytes and SHA-256 matches GitHub metadata. It contains 22 read records, 0 duplicates, missing closed bars 74/26/2 (15m/30m/1h), and 2 hypothetical candidates: one unresolved 15m LONG DATA_GAP after one forward bar; one 1h SHORT stopped out after two forward bars (-1R gross; illustrative net -1.0732236R). Fee assumption 7 bps per side. All performance/profitability/authorization flags false.

Historical event provenance was fetched directly: first scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) has event=schedule; daily smoke [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) has event=push.
