# Daily paper audit artifact deep revalidation — 2026-12-06 06:41 Manila

All 14 genuine successful main/event=schedule daily paper audit archives (#7–#13, #15, #17, #20–#24) were freshly downloaded from GitHub Actions. Every ZIP passed CRC validation; the sole JSON member parsed; every archive SHA-256 matched the GitHub artifact registry.

| Daily | Read records | Duplicate observations | Missing 15m/30m/1h | Trade records |
|---:|---:|---:|---:|---:|
| #7 | 19 | 6 | 33/9/0 | 0 |
| #8 | 29 | 7 | 66/20/0 | 0 |
| #9 | 22 | 0 | 70/24/2 | 1 DATA_GAP |
| #10 | 23 | 0 | 71/24/1 | 2 DATA_GAP |
| #11 | 23 | 1 | 71/24/2 | 2 DATA_GAP + 1 OPEN |
| #12 | 23 | 0 | 70/24/1 | 0 |
| #13 | 23 | 0 | 70/24/1 | 1 legacy SL |
| #15 | 27 | 3 | 67/21/0 | 0 |
| #17 | 27 | 3 | 66/20/0 | 0 |
| #20 | 21 | 0 | 74/27/3 | 1 DATA_GAP |
| #21 | 12 | 0 | 79/34/12 | 0 |
| #22 | 11 | 0 | 75/33/11 | 0 |
| #23 | 11 | 0 | 76/33/11 | 0 |
| #24 | 21 | 0 | 72/26/3 | 0 |

Read-record sum is 292, but daily reports are overlapping rolling windows and this is not an independent sample. Duplicate observations total 20 across reports. Eight trade records appear: six DATA_GAP, one OPEN after only two forward bars, and one legacy SL lacking independently verified causal-entry/fill metadata. Do not treat the legacy SL as a verified causal outcome. No archive establishes performance sufficiency or profitability.

All archives use the illustrative 7 bps one-way-per-side fee assumption. Original-source verification, Discord eligibility, automatic trading, profitability verification and profitability authorization remain false. Latest daily #24 [run #47453259950](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47453259950). Daily #25 is scheduled 2026-12-05 23:28Z / Dec 6 07:28 Manila; not yet due at the audit cutoff.
