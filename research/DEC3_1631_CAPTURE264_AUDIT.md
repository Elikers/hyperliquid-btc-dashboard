# December 3 16:31 Manila — Capture #264 connected-GitHub audit

## Verified scheduled capture

- Run: [#47060098479](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47060098479)
- Event: schedule; branch: main; head: `3c071c6faa9dccb2d853bd789adced550a5209bc`; conclusion: success.
- All 16 reported capture job steps succeeded.

## Artifact integrity

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 15696018457 | 152435 | `8f4b00c04a6149e2d5d57dd056cf6d77a97d6d833321d76eb602846e23a1f2ac` |
| Historical-only | 15697436384 | 4732 | `b320a54edae8205223fe6fece03097ebe576f8ea27106c43ca3b84efba873c8e` |
| Classic forward | 15697427447 | 955 | `300ab4e7c9f43fbdb6f6e1b6e41be1b11d50d886bb87b870792eefefd90cd547` |
| Liquidity Lab | 15697108059 | 723 | `082618809942e4e91335c0be3d9e19f968d6c9029fda4071441b3d314b417240` |

All ZIP CRC checks passed and all four hashes matched GitHub artifact metadata. Raw snapshot counts: 2,600 15m, 1,300 30m and 650 1h. These are bounded historical snapshots, not equivalent prospective sample sizes.

## Classic Macro-Off observation

| Timeframe | Bull | Bear | New EMA9/21 cross | Candidate |
|---|---:|---:|---|---|
| 15m | 0/7 | 7/7 | No | None |
| 30m | 0/7 | 7/7 | No | None |
| 1h | 1/7 | 5/7 | No | None |

ADR14: 3,047.142857 USDC. ADR usage: 119.685888% on 15m/30m and 117.782466% on 1h. Blocked by outside-session, ADR exhausted and no new EMA crossover. No risk ladder.

## Daily audit status

Latest previously verified scheduled report remains #22; #23's configured 23:28 UTC opportunity had not occurred by this audit cutoff. #22 coverage and limitations remain documented in the project files. No performance sufficiency or profitability conclusion is warranted.

## API coverage limitation

The connected GitHub integration exposed commit-scoped workflow-run lookup, jobs, artifacts and file fetch/update, but not the repository-wide paginated Actions run listing endpoint requested. The direct API URL was inaccessible via web. This report therefore does not invent a fresh repository-wide count, all-history failure tally or full cadence distribution. A repository-wide Actions listing permission/connector operation is needed to complete those checks.

## Safety and source disposition

Inspected Macro-Off evaluator, factor, ADR, ATR/risk and forward ledger modules. No deterministic production defect established. No production code, workflow schedule, source settings, Pages assets, Macro-On configuration, Lab separation or trading permissions changed. No paid feed, secret, live alert, wallet order or automatic trading enabled.
