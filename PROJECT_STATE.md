# January 2, 2027 — 00:59 Manila connected-GitHub QA follow-up

## Fresh verification and connector boundary

Re-read the four requested files from the default branch. The main-branch PROJECT_STATE/HANDOFF/VERIFICATION_STATUS snapshots identify production main as `d432f9dbaab1804ad3024bf43d8c4c411c95ec98`; DECISIONS preserves the research-only and strategy-separation constraints. Re-read capture and daily-audit workflow source. Capture cron is `7,12,22,27,37,42,52,57 * * * *` UTC (best-effort); daily audit cron is `28 23 * * *` UTC.

The connected GitHub action available in this run fetches workflow runs by a specified commit SHA and event, but does not expose the repository-wide `actions/runs?per_page=100` listing or pagination. For main SHA above, its schedule query returned only three runs: capture #360 / 47891402847, #359 / 47879890807, and #358 / 47867037998, all successful. This is not a current repository-wide latest-100 inventory and cannot establish the January 2 latest capture, latest daily audit, or full current failure count. Public web access to the exact API URL was also unavailable. Do not infer #361/#42 status or claim the repository is current through this cutoff.

## Reverified retained artifacts

Capture #360 is a genuine main/event=schedule success on the main SHA above. The raw candle artifact ID 16091462782 is no longer listed in the retained artifact response (the workflow sets raw-candle retention to 2 days), so its ZIP could not be independently re-downloaded in this run. Three retained archives were downloaded, CRC-tested, JSON-parsed and SHA-256 matched GitHub metadata:
- Historical-only ID 16092965523, 4,847 B, SHA-256 `224032e9c30b57d7c3a9c54f80f0333ca43514286d31b6bfbc1a4db6e7bdd2df`.
- Liquidity Lab ID 16091793483, 724 B, SHA-256 `3d64878fd1cffc5dbd8a83958ea59f31cea70ade7449be8863a33bc8f3343056`.
- Compact forward evidence ID 16091577592, 1,059 B, SHA-256 `b5400b2993b46218c8b83f123e54e6951cb166a946c4fbcdb9d33318e079e12c`.

Historical main documentation records the raw #360 artifact digest and 2,600/1,300/650 closed bars with zero duplicates, gaps and invalid OHLCV, but because the raw ZIP has expired, those raw bytes were not revalidated in this run.

Daily audit #26 / run 47720147425 is confirmed in the schedule-event query for its commit. Actual artifact 16017022981 (`btc-paper-audit-47720147425`, 2,977 B) was downloaded and inspected: ZIP CRC passed; JSON parsed; SHA-256 `18d371c631b3cbcdd7f9fa902444c59a049913e1d00b806c87ee1a222fb0a6dc` matched GitHub metadata. JSON reports 26 read records, 2 duplicate observations; 24h observed unique bars 26/96, 25/48, 23/24 (missing 70/23/1; coverage 27.08%/52.08%/95.83%). Ledger-specific missing bars 67/21/0. Hypothetical candidates/open/closed/resolved 0/0/0/0; trades array empty. Illustrative fee assumption 7 bps per side, not measured. All performanceSufficient flags false; originalViprasolVerified, profitableStrategyVerified, discordEligible and automaticTrading false. Zero trades and incomplete data are not profitability evidence.

## Exact-head CI and safeguards

PR #209 remains open and unmerged on `audit/2026-12-20-capture576-daily39`, head `7b6c3cdd483bbafc7a0d71209c513ba931fa4e4d`. Fresh exact-head pull_request query returned CI #1390 / run 53162715418, completed successfully. This is PR safety CI, not scheduled market-data evidence. Production main and Pages remain untouched.

Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. Original Pine parity and profitability remain unverified. No source, cron, Pages, settings, paid feeds, secrets, live Discord alerts, wallet orders or automatic trading permissions changed.

Next required lookup: obtain repository-wide Actions endpoint access or a connector action supporting list workflow runs with pagination, then verify current capture and daily-audit schedule executions and artifacts. Until then, current January 2 cadence/failure status is unverified.

---



# January 1, 2027 — 18:59 Manila scheduled audit refresh

Fresh connected-GitHub audit cutoff: 2027-01-01 18:59:51 Manila (10:59:51 UTC). Read production-main PROJECT_STATE.md, DECISIONS.md, HANDOFF.md and research/VERIFICATION_STATUS.md before checking the current main SHA, source and the requested latest-100 Actions endpoint. Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (Dec 7, 2026); these production docs still begin with the Dec 8, 2026 checkpoint. PR #209 remains open/unmerged, base main, head `01c400698c02b10797e90ad040e3183a60934484`. CI #1384 [run 53122765714](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53122765714) is a successful pull_request check on that exact head; it is not scheduled market-data evidence.

## Actions latest-100 inventory and capture cadence

Fresh `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100`: total_count **2,202**, latest 100 contain **79 pull_request and 21 schedule**, all 100 completed successfully, no failures in this bounded page. No push event appears in this particular page. This is not a complete historical failure census.

Ten successful main/event=schedule `Capture BTC research candles` runs appear in this page, #617–#626. Creation-time gaps across nine intervals: minimum **248.77 min**, median **414.33 min**, P90 **477.85 min**, maximum **477.85 min**; **9/9** exceed 15 minutes and **9/9** exceed 60 minutes. Latest is #626 [run 53108442270](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53108442270), created **2027-01-01 15:42:40 Manila**, on production main SHA, event=schedule, conclusion=success. At this cutoff it is **197.18 minutes old**; #627 is not present. The 15-minute collection target is materially unmet. Workflow `.github/workflows/btc-forward-capture.yml` retains best-effort cron `7,12,22,27,37,42,52,57 * * * *` UTC, contents:read, five-minute job timeout and pre-sampling compileall/unittest gates. No workflow change made.

Historical provenance remains explicit: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) (Nov 21) is a push smoke and not schedule evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture. Push/pull_request are excluded from scheduled-success claims.

## Capture #626 artifact integrity

Fetched run artifacts and downloaded all four actual ZIPs. Each ZIP CRC passed, JSON parsed, and independently calculated whole-archive SHA-256 matched GitHub artifact digest:
- Raw candles, artifact **18389316417**, **152,153 B**, SHA-256 `c977d93a7b775d669f8acfe52a78d6735be395d93b1b7a041ae29723c5d6f146`.
- Liquidity Lab, artifact **18388952548**, **717 B**, SHA-256 `77b5a255d85361b77f94e4ab4b39c52444f2b983c1b358cf316ae98c49250e4e`.
- Historical-only, artifact **18388428857**, **4,716 B**, SHA-256 `f4946af5d75cde90bec0d566ad4e1fbd35ee75b178c3dc54da054d5d0fe9de89`.
- Classic paper evidence, artifact **18388379045**, **929 B**, SHA-256 `b28296524f086182e719e575d8a288674556be358824528a41b3e5723d5ec9c3`.

Raw closed candles 15m/30m/1h: **2,600/1,300/650**. Independent checks: zero duplicate timestamps, non-increasing timestamps, interval gaps or invalid OHLCV/negative volume. Historical-only JSON remains marked historicalOnly=true and recoveredCandlesAreForwardObservations=false; not prospective evidence. Classic Macro-Off forward evidence at #626: 15m bull/bear **5/0**, 30m **4/2**, 1h **2/3**; no EMA9/21 crossover; all hypothetical directions/risk ladders null. ADR14 **2,224.2857 USDC**, utilization **18.70%**. Session and crossover gates blocked new entries. Original parity remains false.

## Scheduled daily paper audit #51

Latest-100 inventory contains three main/event=schedule daily audits #49–#51, all successful; latest is [#51 / 53084735934](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53084735934), created **2027-01-01 11:51:46 Manila**. The daily workflow `.github/workflows/btc-paper-audit.yml` cron is `28 23 * * *` UTC (07:28 Manila); #51 was delayed relative to its nominal slot. #52 is not present at this cutoff. No scheduled daily-audit failure appears in the latest-100 page.

Downloaded actual `btc-paper-audit-53084735934` archive (artifact **18380000308**, **2,531 B**); ZIP CRC and JSON parsing passed; SHA-256 `343d972d27be05c8fd1caee7ee1a9cbedd06deee58fe067c2d1c567d60f25edb` matched GitHub metadata. JSON: **4 read records**, **0 duplicate observations**. Ledger unique bars 15m/30m/1h **4/4/4**, ledger missing **81/39/18**. Separate 24h window: **3/96**, **3/48**, **3/24** observed (3.125%, 6.25%, 12.5%); missing **93/45/21**; internal gaps **50/24/11**. Four ledger observations and three 24h observations differ because one record lies outside the 24h coverage window. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; trades array empty; all performanceSufficient=false. Illustrative cost remains **7 bps per side**, not measured execution. Causal later-candle-open entry, deduplication, stop-first same-bar, adverse stop-gap and gap restrictions remain assumptions. All original parity, profitability, Discord and automatic-trading flags false. Zero trades and sparse observations are not profitability evidence.

## Classic baseline and safeguards

Re-read main `research/classic_macro_off.py`: EMA9/21, seven-factor score, effective minimum 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and its unverified NQ1! provenance gate remain separate; experimental BTC-only Lab remains separate. Pine parity is explicitly unverified (VWAP/session anchoring, HTF RSI/security merge, DMI/ADX and ATR warmup/source-export comparison remain). No deterministic production source/test defect was established. No production code, cron, Pages, source settings, permissions or secrets changed; no paid feeds, live Discord alerts, wallet orders or automatic trading.

# January 1, 2027 — 13:59 Manila autonomous QA refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. PR #209 remains open/unmerged; this checkpoint is documentation-only. Exact-head research-safety CI #1374 passed for prior head `a5aa40cd4561134e7a436ee9e7b28fb99715fa3f`.



# January 1, 2027 — 13:59 Manila autonomous QA refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (last main commit 2026-12-07 19:32:02 UTC). This is a documentation-only checkpoint on PR #209; no production code, workflow, Pages, strategy settings, secrets, Discord permissions or wallet permissions changed.

## Fresh Actions and CI

Fetched the requested latest-100 Actions endpoint at 2027-01-01 05:59:51 UTC: total_count **2,191**, 100 returned. The latest 100 include successful scheduled main-branch capture #625 (run **53064634260**), scheduled daily audit #51 (**53084735934**), and research-safety PR CI #1374 (**53091747502**). All 100 returned runs are completed successfully; event counts in the latest 100 are 20 schedule and 80 pull_request. This is a bounded latest-100 view, not a full historical failure audit. PR CI #1374 passed on exact head `a5aa40cd4561134e7a436ee9c7b28fb99715fa3f`; it is not scheduled market-data evidence.

Historical provenance remains: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) was a **push** smoke with only two observations, not a scheduled success; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture. Push, pull_request, workflow_dispatch and non-main runs are excluded from prospective scheduled evidence.

## Capture #625 and actual archives

Latest successful main/event=schedule capture remains [#625 / 53064634260](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53064634260), created 2027-01-01 00:48:20 UTC / 08:48:20 Manila. At the 13:59:51 Manila cutoff it was **311.5 minutes old**; #626 was not present. #624→#625 was **335.17 minutes**. The latest 100 Actions view contains ten recent scheduled capture successes (#616–#625); no failed execution appears in that bounded view. The 15-minute objective remains unmet; do not infer exact missed cron slots from the run-creation ratio.

Downloaded the four actual #625 ZIP artifacts and independently checked ZIP CRC, JSON parsing and SHA-256 against GitHub artifact metadata. All four passed:
- Raw candles artifact **18369764262**, 152,408 B, SHA-256 `441403ff9581e9d9e92dca6cb46c811fa3a8296810c62a8b5de72fc705f2adab`.
- Historical-only artifact **18370138366**, 4,758 B, SHA-256 `dc45a711c77cba55c3ed4bdbf12c62a35df06f49fdb49dd460374e2f86a3e953`.
- Liquidity Lab artifact **18369774232**, 727 B, SHA-256 `3ad81a08a06c2b78faa4d7c6bcdf2be9f68672b8a75b3ce942312bb3fd6d56a5`.
- Compact Classic evidence artifact **18370881501**, 992 B, SHA-256 `7a4746cae16fdfabc978804bf542f1ff0d8eb083bde6c6ed2cf7f3ba96215539`.

Raw closed candle arrays contain 15m/30m/1h **2,600/1,300/650** bars; each is ordered and timestamp-unique, with zero interval gaps and zero invalid OHLCV/negative volume after numeric parsing. Historical-only archive is explicitly excluded from prospective observations.

Classic Macro-Off #625: 15m bull/bear **1/5**, 30m **3/3**, 1h **0/6**; no new EMA9/21 crossover and no hypothetical direction. 1h ADR14 utilization **130.03%**, with `ADR_EXHAUSTED`; session and no-crossover blockers remain. Pine parity is not certified.

## Daily paper audit #51 — actual JSON

[Daily #51 / 53084735934](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53084735934) is a successful main/event=schedule run. Downloaded actual `btc-paper-audit-53084735934` artifact **18380000308**, 2,531 B; ZIP CRC and JSON parse passed; SHA-256 **343d972d27be05c8fd1caee7ee1a9cbedd06deee58fe067c2d1c567d60f25edb** matches GitHub metadata.

JSON reports **4 read records**, **0 duplicate observations**. Ledger unique bars/missing: 15m **4/81**, 30m **4/39**, 1h **4/18**. Its separate 24-hour coverage window reports **3/96**, **3/48**, **3/24** observed/expected; missing **93/45/21**; coverage **3.125%/6.25%/12.5%**; internal gaps **50/24/11**; leading gaps **31/15/7**; trailing gaps **12/6/3**. Four records include a bar outside the 24-hour coverage window, explaining why ledger and 24-hour coverage counts differ. Hypothetical candidates/open/closed/resolved/unresolved are all **0**; trades array is empty. Illustrative cost is **7 bps per side**, not measured execution. All performanceSufficient, original parity, profitability, Discord and automatic-trading flags remain false. Sparse bars and zero trades are not profitability evidence.

The daily workflow is configured for 23:28 UTC (07:28 Manila); #51's creation timestamp is 03:51:46 UTC. Preserve the distinction between configured schedule and observed execution timestamp; investigate scheduling delay rather than assume a missed/failed audit. The latest 100 Actions include #51, not a later daily #52.

## Source and safeguards

Main capture workflow retains best-effort cron `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron remains `28 23 * * *` UTC. Classic Macro-Off source remains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor path and experimental Lab remain separate. No deterministic production source/test failure was established; no speculative source or cron changes were made. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Original Pine parity and profitability remain unverified.

## Next work

1. Investigate long gaps in scheduled capture; verify #626 and actual forward coverage before claiming cadence improvement.
2. Verify the next genuine scheduled daily audit and inspect its JSON artifact.
3. Continue independent Classic Macro-Off Pine parity work without merging Macro-On or Lab logic.
4. Keep PR #209 documentation-only and production main/Pages unchanged unless separately authorized.


---

# January 1, 2027 — 10:59 Manila autonomous QA refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Documentation-only checkpoint on PR #209; production source, Pages, workflows and strategy settings unchanged.

- Fresh latest-100 Actions API: 2,184 total; 80 `pull_request`, 20 `schedule`; all 100 successful. This is not a complete historical failure audit.
- Latest genuine main/event=schedule capture remains [#625 / 53064634260](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53064634260), created 2027-01-01 00:48:20 UTC. At 10:59 Manila it is about 131.5 minutes old; #626 is absent. #624→#625 gap was 335.17 minutes. Recent latest-100 capture sample has 230 successful scheduled captures (#396–#625), 229 intervals: min 27.13m, median 87.53m, P90 373.27m, max 641.50m; 229/229 exceed 15m, 165 exceed 60m. No failure in the inspected 1,000-run inventory; it covers 1,000 of 2,184 total and is not full history.
- Downloaded all four actual #625 archives and daily #50 JSON. ZIP CRC and JSON parsing passed; SHA-256 matched GitHub metadata for all five. Raw 15m/30m/1h bars 2,600/1,300/650; ordered, zero duplicate timestamps, zero interval gaps, zero invalid OHLCV after numeric parsing.
- #625 Classic Macro-Off: 15m bull/bear 1/5, 30m 3/3, 1h 0/6; no fresh EMA crossover; no candidate. 1h ADR14 utilization 130.03%, blocked `ADR_EXHAUSTED`; session and no-crossover blockers remain. Source parity unverified.
- Daily #50 is genuine main/event=schedule [run 52896081020](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52896081020). Its actual JSON: 3 read records, 0 duplicates; observed 3/3/3 versus expected 96/48/24; missing 93/45/21, internal 50/24/11; coverage 3.125%/6.25%/12.5%; candidates/open/closed/resolved/unresolved 0/0/0/0/0; illustrative fee 7 bps per side. All performance-sufficiency, original-parity, profitability, Discord and automatic-trading flags false. Zero trades and sparse observations are not profitability evidence. Daily #51 is not yet due (cron 23:28 UTC / Jan 2 07:28 Manila).
- Exact-head research safety CI [#1370 / 53072899424](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53072899424) passed for prior PR head `5b46dd1ed0b037d4d17af5f333c59afeaae0b88a` (event=pull_request, not scheduled research evidence). This documentation commit creates a new head requiring exact-head CI.
- #44898036259 remains a Nov 21 push smoke, not scheduled evidence; #44897289838 remains the first genuine scheduled capture. Macro-Off EMA9/21, 7 factors/5-of-7, ADR14, ATR14×1.5, 1R/2R/3R remain preserved; Macro-On eight-factor and experimental Lab remain separate. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. PR #209 remains open/unmerged; production main and Pages unchanged.

---

# December 31, 2026 — 20:59 Manila autonomous QA refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. This checkpoint is documentation-only on PR #209 branch `audit/2026-12-20-capture576-daily39`; production source, Pages, workflows, strategy settings and permissions were not changed.

## Fresh Actions and capture cadence

The requested latest Actions endpoint reports **2,165 total runs**. Its latest 100 contain **77 pull_request and 23 schedule** runs, all completed successfully; this is not a full-history failure reconciliation. The latest 100 main/event=schedule records also all completed successfully. The scheduled filter reports 776 total records, but only the latest 100 were inspected in this checkpoint.

Latest genuine main/event=schedule captures in the all-runs page:
- #621 / 52864688197 — 2026-12-30 23:46:03 UTC
- #622 / 52897288877 — 2026-12-31 03:54:49 UTC
- #623 / 52959700258 — 2026-12-31 11:52:40 UTC

#622→#623 gap: **477.85 minutes**. At the 20:59:52 Manila cutoff, #623 was about **67.2 minutes old** and #624 was not present. The latest 100 scheduled records contain no failed execution. This does not establish that no older scheduled failures exist. Capture #44898036259 (Nov 21) remains a push smoke, not scheduled evidence; #44897289838 remains the first genuine scheduled capture. The 15-minute objective remains unmet.

## Capture #623 actual artifacts

[Run #623 / 52959700258](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52959700258) is completed success on main with event=schedule and production SHA above. All 16 job steps passed, including compile/unit tests, public candle collection, Macro-Off evaluation and four uploads.

Downloaded all four actual ZIPs. ZIP CRC passed and computed SHA-256 matched GitHub artifact metadata:
- Raw candles artifact **18327119871**, **152,578 B**, SHA-256 `b6898d40f6e82895b55f066ecfbdc240cfe8a786979af132c6114b2f4d60084b`.
- Historical-only artifact **18328385672**, **4,752 B**, SHA-256 `5a98b0c1d9445767fa1e54e142a583f57cead4f69386423095ede60f2597e94e`.
- Compact Classic evidence artifact **18326998498**, **947 B**, SHA-256 `016d2ddc3d1444dd4c58b846bd5b41f60a6d6a79fac46cfe92438a32d91a8233`.
- Liquidity Lab artifact **18326998496**, **730 B**, SHA-256 `4d07fb438b812c41eeeefa3dc739f8cc5944e595215e5f8585970484bd34033b`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**; ordered, zero duplicate timestamps, zero interval gaps and zero invalid OHLCV/negative volume after numeric-string parsing. Historical archive explicitly sets `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`.

Classic Macro-Off #623: 15m raw LONG crossover with bull score **4/7**, below 5/7; 30m **4/7**, 1h **4/7**, both no new crossover. No hypothetical direction or risk ladder. ADR14 **2,206.3571 USDC**, utilization **81.6731%**. The 15m candidate is blocked by insufficient confluence. This is not original Pine parity certification.

## Daily paper audit #50 actual JSON

[Run #50 / 52896081020](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52896081020) is a genuine main/event=schedule success, created 2026-12-31 03:44:47 UTC. Its actual `btc-paper-audit-52896081020` archive (artifact **18301081999**, **2,490 B**) passed ZIP CRC, JSON parsing and SHA-256 comparison (`4a5cfd079798443935625732555eb496bec42f430510d305ed7871b94c91e658`).

JSON reports **3 read records**, **0 duplicate observations**. The 24h coverage denominator is 96/48/24 bars; observed unique 15m/30m/1h **3/3/3**, unobserved **93/45/21**, coverage **3.125%/6.25%/12.5%**. Internal unobserved counts are **50/24/11** (with leading 28/13/6 and trailing 15/8/4); these are distinct from total unobserved bars. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**, trades array empty. Illustrative one-way fee assumption **7 bps per side**, not measured execution. All performanceSufficient, originalViprasolVerified, profitableStrategyVerified, discordEligible, automaticTrading and profitabilityClaimAllowed flags remain false. The audit window ended before #622/#623, so it excludes both. Zero trades and three records are not profitability evidence.

## Source and safeguards

Re-read main capture and daily workflow YAML and `research/classic_macro_off.py` / `research/classic_decision.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC (best-effort); daily audit cron remains `28 23 * * *` UTC. Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. No deterministic source defect was established; no production source or schedule changes were made.

## PR CI

[Research safety CI #1353 / 52960789068](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52960789068) passed for exact PR head `734bb51ad01cc8a3db94908192ed8b331311fa4d` (event=pull_request, not scheduled research evidence). PR #209 remains open and unmerged; production main and Pages unchanged. This documentation update creates a new head and requires its own exact-head CI.

No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Original Viprasol Pine parity and profitability remain unverified.

---

# December 31, 2026 — 11:59 Manila autonomous QA refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Fresh Actions API request `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100` returned 100 latest runs of 2,155 total: 77 pull_request and 23 schedule, all 100 success in this page. This is a latest-page snapshot, not a complete 2,155-run reconciliation. Latest scheduled main captures in the page are #622, #621 and #620; all are completed successes. Their creation times: #620 2026-12-30 18:17:25 UTC, #621 23:46:03 UTC, #622 2026-12-31 03:54:49 UTC. Consecutive gaps are 328.63m and 248.77m, so 15-minute capture objective remains unmet. No failed run appears in the latest 100; this does not establish zero failures across all history.

## Capture #622 actual artifacts

Run [#622 / 52897288877](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52897288877) is main/event=schedule success. Downloaded all four actual ZIPs. CRC passed, JSON parsed, and local SHA-256 matched GitHub artifact digest:
- Raw candles artifact 18301533377, 152,496 B, SHA-256 `43ee14b2a4529113196be86e3bc720f8c0ce2139c4a8119984b4a59c6e2fcdeb`.
- Historical-only artifact 18300479608, 4,699 B, SHA-256 `d3650cda240d499b398ed5cae31ff1475078c0af9c08bb7f134b1500f85947d4`.
- Compact evidence artifact 18301642021, 935 B, SHA-256 `99802644e4997be2fda6a03018b120b7cec2cf37098e970f3c3a45e3ace8e08a`.
- Liquidity Lab artifact 18301931632, 728 B, SHA-256 `a2420742e063aeb5e8c09f87eaf9412b601196d4f017911eb1f8f55bb45042fb`.

Raw 15m/30m/1h bars 2,600/1,300/650; timestamps ordered and unique, zero interval gaps, zero invalid OHLCV. Historical-only archive remains excluded from forward observations. Classic Macro-Off scores: 15m 5/7 bull, 1/7 bear; 30m 5/7 bull, 1/7 bear; 1h 6/7 bull, 0/7 bear. No new EMA crossover; no hypothetical direction or risk ladder. ADR14 2,206.36 USDC, utilization 81.67%. Session and no-new-cross gates block candidates. Original Viprasol parity remains unverified.

## Daily paper audit #50 actual JSON

[Run #50 / 52896081020](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52896081020) is a genuine main/event=schedule success, created 2026-12-31 03:44:47 UTC (11:44:47 Manila), about 4h16m after the configured 23:28 UTC / 07:28 Manila cron. #49 was created 2026-12-30 03:34:40 UTC; #49→#50 is about 24h10m. This is delayed execution evidence, not a failed run.

Downloaded actual `btc-paper-audit-52896081020` artifact 18301081999 (2,490 B). ZIP CRC passed, JSON parsed, local SHA-256 matched GitHub digest `4a5cfd079798443935625732555eb496bec42f430510d305ed7871b94c91e658`.
- 3 read records, 0 duplicate observations.
- Unique closed bars 15m/30m/1h: 3/3/3; missing bars: 50/24/11.
- 24h expected/observed/missing: 96/3/93 (15m), 48/3/45 (30m), 24/3/21 (1h); coverage 3.125%/6.25%/12.5%.
- Internal missing: 50/24/11; leading missing 28/13/6; trailing missing 15/8/4.
- Hypothetical candidates 0; open 0; closed/resolved 0; trades array empty.
- Illustrative one-way fee hypothesis 7 bps per side, not measured execution.
- All performanceSufficient, originalViprasolVerified, profitableStrategyVerified, discordEligible, automaticTrading and profitabilityClaimAllowed flags remain false.
- Daily JSON's 24h schedule audit observed 3 scheduled runs and 3 successes, with run-creation gaps 441.03m and 328.63m. Exact missed cron slots are explicitly unverified; the current cron is applied to the entire 24h window and may mislead across cron changes.

## Source and safeguards

Inspected main capture and daily workflow YAML plus `research/classic_macro_off.py` and `research/classic_decision.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC, best-effort; daily cron remains `28 23 * * *` UTC. Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. No deterministic production defect was established; no production code, cron, Pages, source settings or permissions changed. Historical references preserved: #44898036259 is a push smoke (not schedule); #44897289838 is first genuine scheduled capture.

The latest PR safety CI #1345 (run 52898132214) passed for prior documentation head `4e5ca95bf46035b47db8b802a660ee1458bd5c69`; any new documentation commit requires its own exact-head CI. PR #209 remains open/unmerged; main and Pages unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. No profitability claim.


# December 31, 2026 — 07:59 Manila autonomous audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; the latest scheduled capture is now **#621**, not #620. This checkpoint is committed to PR #209's existing documentation branch only. Production main and Pages are unchanged.

## Capture #621 — genuine scheduled success and actual archives

[Run #621 / 52864688197](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52864688197) completed successfully on main with `event=schedule`, created 2026-12-30 23:46:03 UTC / 2026-12-31 07:46:03 Manila. All 16 job steps passed, including compile/test, candle collection, Classic evaluation and all four uploads. At the 07:59:52 Manila cutoff it was 13m49s old.

All four actual ZIP archives were downloaded. ZIP CRC and JSON parsing passed; computed archive SHA-256 matched GitHub artifact digests:
- Raw candles artifact **18287873687**, **152,524 B**, SHA-256 `e631084a269a10da683fd6739c7ff2199291ee1833758c3a4a7f3bba64318ccb`.
- Historical-only artifact **18287901933**, **4,695 B**, SHA-256 `8eec9a94a86cc0c095c18b326209a81ecc3ce153888b373da9705319cc0616b1`.
- Liquidity Lab artifact **18288162647**, **736 B**, SHA-256 `7e10ec8f9cec7c05a56d36cd1bd0dbc95e3bee6d327eb49976c2faba5fbaea2e`.
- Compact evidence artifact **18287587811**, **968 B**, SHA-256 `d4e5f58b3f038fff830d265255de50d6ad47a4151419287e3239b00c740483bc`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**; all timestamps unique and ordered, zero interval gaps, zero invalid OHLCV. Historical-only content explicitly sets `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`.

## Classic Macro-Off #621

All timeframes retain the seven-factor denominator and 5/7 threshold. Scores: 15m bull/bear **7/0**, 30m **6/0**, 1h **6/0**. No new EMA9/21 crossover; no hypothetical direction or risk ladder. ADR14 **2,222.93 USDC**; utilization **112.24%** on 15m and **104.23%** on 30m/1h. The decision is blocked by outside-session, ADR-exhausted and no-new-crossover gates. Original Viprasol parity remains false. Macro-On eight-factor and BTC-only experimental Lab remain separate.

## Daily paper audit — #50 not yet observed

The latest daily audit visible in the current Actions listing remains [#49 / 52672067425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52672067425), a genuine main/event=schedule success. Its actual `btc-paper-audit-52672067425` archive (artifact **18206764068**, **2,517 B**) was downloaded again; ZIP CRC passed, JSON parsed, and SHA-256 `f53fa55673e18b2aa3a81886aa00d5564c78bca54ba7347411cdfeff58d8bd5e` matched GitHub metadata.

JSON: **4 read records**, **0 duplicate observations**. 24h unique coverage 15m/30m/1h **4/96, 4/48, 4/24**, missing **92/44/20**, internal gaps **67/32/15**, coverage **4.17%/8.33%/16.67%**. Hypothetical candidates/open/closed/resolved **0/0/0/0**. Illustrative fee hypothesis **7 bps per side**, not measured execution cost. Every performance-sufficiency flag is false; original-source, profitability, Discord and automatic-trading flags remain false. Four observations and zero trades are not profitability evidence.

Daily cron is `28 23 * * *` UTC (07:28 Manila). At 07:59:52 Manila on Dec 31, daily #50 was not present in the latest Actions results, 31m52s after its nominal schedule. This is an **unobserved/delayed scheduled execution**, not a recorded failed run; monitor for a late run before classifying it as missed.

## Capture cadence and historical provenance

Capture #620 was created 2026-12-30 18:17:25 UTC; #621 at 23:46:03 UTC. The latest gap is **328.63 minutes (5h28m38s)**, so the 15-minute collection objective remains unmet. GitHub cron is best-effort; no exact missed cron-slot count is claimed. The #44898036259 Nov 21 push smoke remains excluded from scheduled evidence; #44897289838 remains the first genuine scheduled capture.

## CI and safeguards

[Research safety CI #52858106206 / #1340](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52858106206) completed successfully for PR #209 head `8c707cb0a4720e43228a06b95c5bbbd5d784c931`; all nine steps passed. It is pull_request CI, not scheduled research evidence.

Re-read main PROJECT_STATE, DECISIONS, HANDOFF, VERIFICATION_STATUS, both workflows and Classic Macro-Off/decision modules. No reproducible deterministic production defect was established; no production code, cron, Pages, strategy settings or permissions changed. Classic baseline remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claims.

---

# December 30, 2026 — 22:59 Manila autonomous audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; its latest commit is still the December 7 documentation refresh for capture #360. Main's four requested documents remain stale at the December 8 #360 checkpoint. This refresh is recorded on PR #209's existing documentation branch only; production main and Pages are unchanged.

## Fresh Actions inventory and provenance

Fetched the exact requested Actions endpoint and paginated the event=schedule inventory (768 runs across 8 pages). The complete scheduled inventory contains **613 successful main/event=schedule** `Capture BTC research candles` runs and **39 successful main/event=schedule** `BTC paper research daily audit` runs. No scheduled failure was returned. Separately queried GitHub's failure-filtered endpoint: **15 failures** total, all non-scheduled: **7 pull_request and 8 push**. The November 21 #44898036259 is a push smoke, not scheduled evidence; #44897289838 remains the first genuine scheduled capture.

Capture intervals across the 613 scheduled successes: **612/612 exceed 15 minutes**; minimum **27.13m**, median **62.67m**, P90 **142.08m**, P95 **303.73m**, maximum **641.50m**. Latest #618→#619 gap is **461.25m (7h41m15s)**. Capture #619 is still the latest successful scheduled capture at this cutoff; it was created 2026-12-30 10:56:23 UTC / 18:56:23 Manila and is about **4h03m** old. #620 is not present. GitHub cron remains best-effort; the 15-minute objective is unmet.

## Capture #619 artifact and candle checks

Run [#619 / 52735389494](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52735389494) is main/event=schedule, completed success. Its capture job and all 16 steps passed.

Downloaded and independently checked the raw candle and compact evidence ZIPs. Both ZIP CRC checks and JSON parsing passed; computed SHA-256 matched the GitHub artifact digest:
- Raw artifact **18233478164**, **152,618 B**, SHA-256 `e044a4e282c6db1c91eed42dbc92772275871e1d521bc7dfb83bc4a148da054a`.
- Compact evidence artifact **18235000221**, **914 B**, SHA-256 `18a32c72a69865e0e5f4312e016fcfcfdd11ecc7ca92ca2954db648940faa32c`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**, each ordered, zero duplicate timestamps, zero interval gaps, zero invalid OHLCV. Compact evidence has no new EMA crossover; 15m bull/bear **4/1**, 30m **5/0**, 1h **5/0**, all below the requirement for a fresh crossover. ADR14 **2,222.93 USDC**, utilization **58.08%**. No hypothetical direction or risk ladder. The other two #619 artifact metadata records (historical-only and Liquidity Lab) were present and unexpired; their ZIP contents were not downloaded in this run.

## Daily paper audit #49 actual JSON

[Daily #49 / 52672067425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52672067425) is a completed main/event=schedule success; its audit job and all 9 steps passed. Downloaded actual `btc-paper-audit-52672067425` ZIP, artifact **18206764068**, **2,517 B**. ZIP CRC and JSON parse passed; SHA-256 `f53fa55673e18b2aa3a81886aa00d5564c78bca54ba7347411cdfeff58d8bd5e` matched GitHub metadata.

JSON evidence: **4 read records**, **0 duplicate observations**. 24h coverage: 15m **4/96** (92 missing; 67 internal), 30m **4/48** (44 missing; 32 internal), 1h **4/24** (20 missing; 15 internal); coverage **4.17% / 8.33% / 16.67%**. Hypothetical candidates/open/closed/resolved **0/0/0/0**; trades array empty. Illustrative fee assumption **7 bps one-way per side**, not measured execution cost. `performanceSufficient=false` for every timeframe; original Viprasol, profitability, Discord and automatic-trading flags remain false. Four observations and zero trades are not profitability evidence. Daily #50 has not yet reached its configured 23:28 UTC / 07:28 Manila schedule.

## Source, parity and CI

Re-read main `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md`, `research/VERIFICATION_STATUS.md`, both capture/audit workflows and Classic Macro-Off/decision modules. Classic Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and BTC-only experimental Lab remain separate. Original Pine parity remains unverified (VWAP/session boundaries, HTF RSI merge, DMI/ADX initialization and ATR warmup). No reproducible production defect was established; no strategy, workflow, Pages, source setting or production permission changed.

PR #209 remains open/unmerged, with head `926231413889188de48f1dadbd8fa5524bde30b5`. Exact-head [Research safety CI #52765621373](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52765621373) is now **completed success**; all 9 steps passed, including syntax, offline market-data/parity tests and the check that no live alert workflow exists. This CI is pull_request evidence, not a scheduled capture.

No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or unverified profitability claims were introduced.

---

# December 30, 2026 — 18:59 Manila audit refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Latest GitHub Actions API reports **2,125** runs. Full 22-page reconciliation: **767 schedule, 1,049 pull_request, 307 push, 2 workflow_dispatch**; **15 historical failures**, all non-scheduled (**7 pull_request, 8 push, 0 schedule**). The November 21 #44898036259 remains a push smoke, not schedule evidence; #44897289838 remains the first genuine scheduled capture.

A new genuine scheduled main capture **#619 / 52735389494** completed successfully at **2026-12-30 10:56:23 UTC / 18:56:23 Manila**, on production main SHA above. This is the first new capture after #618. #618 was created at 03:15:08 UTC; #618→#619 gap is **461.25 minutes (7h41m15s)**. The capture workflow job and all 16 steps passed. The newest capture does not restore 15-minute cadence; the objective remains unmet. Current complete inventory contains **612 successful main/event=schedule capture runs**. The returned inventory contains **39 successful main/event=schedule daily audits**, latest #49 / 52672067425; no scheduled failure was found.

Downloaded all four actual #619 artifact ZIPs; ZIP CRC, JSON parsing and computed SHA-256 vs GitHub artifact metadata passed:
- Raw candles artifact **18233478164**, **152,618 B**, SHA-256 `e044a4e282c6db1c91eed42dbc92772275871e1d521bc7dfb83bc4a148da054a`.
- Historical-only artifact **18233747495**, **4,646 B**, SHA-256 `47bc0d5cc39dcad961cc5eb0eb949a213b49bcb274569b16f3b82b722c1ad02b`.
- Liquidity Lab artifact **18234515968**, **728 B**, SHA-256 `39c714701b0afca8400a664ca05751fc46301f52f7af8e2c686224996ea48b39`.
- Compact evidence artifact **18235000221**, **914 B**, SHA-256 `18a32c72a69865e0e5f4312e016fcfcfdd11ecc7ca92ca2954db648940faa32c`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**, ordered, unique, zero interval gaps and zero invalid OHLCV/negative volume. Historical archive explicitly says `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`. Classic Macro-Off #619 evidence: bull/bear 15m **4/1**, 30m **5/0**, 1h **5/0**; all have `NO_NEW_EMA_CROSS`, no hypothetical direction or risk ladder. ADR14 **2,222.93 USDC**, utilization **58.08%**. Original Viprasol verification remains false. Macro-On eight-factor and experimental BTC-only Lab remain separate.

Latest scheduled daily audit #49 / 52672067425 remains successful; its audit job and all steps passed. Downloaded actual `btc-paper-audit-52672067425` artifact **18206764068**, **2,517 B**; ZIP CRC and JSON parse passed, SHA-256 `f53fa55673e18b2aa3a81886aa00d5564c78bca54ba7347411cdfeff58d8bd5e` matches GitHub metadata. JSON: **4 read records, 0 duplicates**. 24h coverage 15m/30m/1h **4/96, 4/48, 4/24**; missing **92/44/20**; internal missing **67/32/15**; coverage **4.17%/8.33%/16.67%**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; trades empty. Illustrative fee assumption **7 bps per side**, not measured execution. All performance-sufficiency, original-parity, profitability, Discord and automatic-trading flags remain false. Zero trades and sparse observations are not profitability evidence. Schedule-health block records four observed successful captures and a maximum gap of **474.70 minutes**; exact missed cron slots are not verified.

Source inspection confirms capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC and daily cron `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. No deterministic production defect was established; no production source, workflow schedule, Pages, strategy settings, secrets or permissions changed.

PR #209 remains open/unmerged. Current head `b1920c7e207a16db7eded06b06425d0156806984` has exact-head safety CI [#52726615154](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52726615154) passed with `event=pull_request` (not scheduled capture evidence). Production main and Pages remain unchanged. Original Pine parity and profitability remain unverified. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.

---

# December 30, 2026 — 13:59 Manila live audit checkpoint

Production main is still `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; the public Pages source and both production workflows are unchanged. I re-read all four required main-branch documents. Important provenance correction: main's PROJECT_STATE.md, HANDOFF.md and research/VERIFICATION_STATUS.md still end at the December 8 #360 checkpoint. The newer audit notes are on PR #209's documentation branch, not merged to main. PR #209 is open, head `68a448534bd30ba6fa2ea94de69a5e5619e0416f`; prior assistant claims of newer PR heads/commits are not supported by the live PR API.

## Fresh Actions and schedule status

The live Actions endpoint `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100` reports `total_count=2117`. The latest page shows successful main/event=schedule:
- Capture #618, run ID **52669387971**, created **2026-12-30 03:15:08 UTC / 11:15:08 Manila**, main SHA above.
- Daily audit #49, run ID **52672067425**, created **2026-12-30 03:34:40 UTC / 11:34:40 Manila**, main SHA above.
- No #619 was present in the latest 100-run page at 13:59 Manila. #618 was about **2h44m44s** old.
The complete 2,117-run history was not fully re-paginated in this pass; the live latest page is not a full-history failure census. Earlier PR/push results must not be mixed with scheduled production success.

Historical provenance remains: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a **push** smoke, not scheduled; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

## Capture #618 artifacts — all four independently verified

Downloaded actual ZIPs, checked ZIP CRC, parsed all JSON members and matched computed SHA-256 to GitHub artifact metadata:
- Raw candle archive ID **18207316295**, **152,790 B**, SHA-256 `e64f14f90a78ccb39e89a5d8c31aec4ebcd62127238540be77ec0af46704c5d6`.
- Historical-only archive ID **18205969262**, **4,670 B**, SHA-256 `f836248d7efc9f78d19591ecc10cebc6bf2ba1a4b7a0dc8b63e13429e2301db2`.
- Liquidity Lab archive ID **18206662759**, **724 B**, SHA-256 `f505a6416ceb906594067d8b88ee2ac00e37e43bab6a45656d8efb195e7dee31`.
- Compact Classic evidence ID **18207705260**, **931 B**, SHA-256 `b376964a23342ccd4f6ba71dbd2c4a06cc51f6aec035871743ef319ae227e0f4`.

All ZIP CRC checks passed and JSON parsed. Raw 15m/30m/1h closed-candle counts are **2,600/1,300/650**, with no duplicate timestamps, interval gaps or invalid OHLCV. Classic Macro-Off latest scores: 15m bull/bear **5/0**, 30m **5/1**, 1h **4/2**; no new EMA crossover. The 15m frame is blocked outside the EU/US session and by no new crossover; no hypothetical entry/risk ladder. Macro-On remains separately gated by unverified NQ1! provenance; BTC-only Lab remains separate.

## Daily audit #49 — actual JSON

Actual artifact `btc-paper-audit-52672067425`, ID **18206764068**, **2,517 B**, ZIP CRC passed, JSON parsed, SHA-256 `f53fa55673e18b2aa3a81886aa00d5564c78bca54ba7347411cdfeff58d8bd5e` matches GitHub metadata.

Measurement window: 2026-12-29 03:34:51 UTC to 2026-12-30 03:34:51 UTC. Read records **4**, duplicate observations **0**. Unique closed-bar coverage:
- 15m: **4/96**, **92 missing** (24 leading, 67 internal, 1 trailing), **4.17%**.
- 30m: **4/48**, **44 missing** (11 leading, 32 internal, 1 trailing), **8.33%**.
- 1h: **4/24**, **20 missing** (5 leading, 15 internal, 0 trailing), **16.67%**.
Ledger-specific missing bars are **67/32/15**. Hypothetical candidates/open/closed/resolved: **0/0/0/0**; trades array empty. Illustrative fee hypothesis is **7 bps one-way per side**, not measured execution. `performanceSufficient=false` for every timeframe; `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified` and `profitabilityClaimAllowed` are false.

Schedule-health JSON records 192 configured cron opportunities, four observed scheduled captures, four successes, zero completed failures, maximum observed run-creation gap **474.70 minutes**. It explicitly says exact missed cron slots are not verified and the ratio is not a proof of exact missed slots. The 24h evidence is severely incomplete; four observations and zero trades are not profitability evidence.

## Source and next steps

Main capture workflow cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit remains `28 23 * * *` UTC. Capture workflow runs compileall, research unit tests, candle collection, seven-factor evaluation and separate forward artifacts. No deterministic production source/test failure was established; no production code, cron, Pages, strategy settings or permissions changed. Classic Macro-Off baseline remains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. Original Pine parity and profitability remain unverified.

Next: investigate multi-hour GitHub schedule gaps, verify #619 and its four archives when it appears, inspect daily #50 after its scheduled execution, and continue independent Pine parity work. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.

---

# December 29, 2026 — 21:59 Manila full Actions reconciliation

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Re-read PROJECT_STATE.md, DECISIONS.md, HANDOFF.md and research/VERIFICATION_STATUS.md from main, then inspected main capture/daily workflows and Classic Macro-Off source. Fetched all 21 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`; all 2,095 unique executions reconciled.

## Complete Actions inventory

Events: **760 schedule, 1,026 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **2,080 success, 15 failure**. All 15 failures are non-scheduled: **7 pull_request and 8 push**; no scheduled failure. Main-branch successful scheduled workflows: **760**, comprising **609 Capture BTC research candles**, **38 BTC paper research daily audit**, and **113 other scheduled research**. Push and pull_request executions are not prospective scheduled evidence.

Historical reference classification remains: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a November 21 **push** smoke, not scheduled evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

## Capture cadence and latest state

Latest successful main/event=schedule capture remains [#615 / 52496092044](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52496092044), created 2026-12-29 09:58:03 UTC / **17:58:03 Manila**. At the 21:59:52 Manila cutoff it was **4h01m49s old**; #616 was not present. #614→#615 took **443.22 minutes**. Previous full-history interval reconciliation across 609 captures found 608 intervals: minimum **27.13m**, median **62.62m**, P90 **139.70m**, P95 **281.03m**, maximum **641.50m**; **608/608** exceeded 15 minutes. Best-effort cron is not a reliable 15-minute collector.

All four #615 artifacts remain unexpired in GitHub metadata: raw candles artifact 18134965027 (152,841 B, SHA-256 `463885fc2544c540ad1d439a4a087793b76857e80586bbbbfd87933107db2ff2`), historical-only 18132564873 (4,664 B), liquidity Lab 18134012882 (728 B), and Classic evidence 18134605666 (912 B). The raw archive was previously downloaded and independently CRC/JSON/SHA-256 verified; 15m/30m/1h snapshots contained 2,600/1,300/650 ordered candles with no duplicate timestamps, interval gaps or invalid OHLCV. Metadata in this pass confirms all four artifacts are still present; binary CRC was not rerun for the other three in this pass.

## Daily paper audit #48

Latest successful main/event=schedule daily audit remains [#48 / 52450971306](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52450971306), created 2026-12-29 04:44:16 UTC / **12:44:16 Manila**. Its actual `btc-paper-audit-52450971306` archive (artifact **18116025981**, 2,485 B, SHA-256 `d20d4322687ae46cc06f59d710995822f6407b6c18f89170205908d9394bf9a5`) was previously downloaded, CRC-verified and JSON-parsed. Its 24h window ended before capture #615 and must not be described as current through 21:59.

Actual JSON: **3 records**, **0 duplicates**; expected/observed/missing bars: 15m **96/3/93**, 30m **48/3/45**, 1h **24/3/21**; internal gaps **69/34/16**; coverage **3.125%/6.25%/12.5%**. Hypothetical candidates/open/closed/resolved/unresolved trades **0/0/0/0/0**. Fee assumption is illustrative **7 bps one-way per side**, not measured execution. All performance-sufficiency/profitability flags remain false. Three observations and zero trades are not profitability evidence. Daily #49 is not yet due; configured cron `28 23 * * *` UTC corresponds to **07:28 Manila on Dec 30**.

## CI, source and preservation

PR #209's exact latest documentation head `d5b44e7f49c5d9bb9dd4cb05416d2983eca7b6e2` now has successful research-safety CI: [run #52526099950](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52526099950), event=pull_request. This is CI, not a scheduled capture. PR #209 remains open/unmerged; main and Pages are unchanged.

Inspected `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, `research/classic_macro_off.py` and `research/classic_decision.py`. Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor remains separate; BTC-only Lab remains experimental. Pine parity is unverified, including VWAP/session boundaries, HTF RSI merge, DMI/ADX initialization and ATR warmup. No deterministic production defect was established, so no source, cron, Pages, settings, permissions or secrets changed. No paid feeds, live Discord alerts, wallet orders or automatic trading.

## Next work

Verify capture #616 and its four archives when a genuine scheduled main run appears; inspect daily #49 after its next scheduled opportunity; continue independent Classic Macro-Off Pine parity. Prioritize collector reliability before performance evaluation. Profitability remains unverified.

---

# December 29, 2026 — 19:59 Manila autonomous QA follow-up

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Re-read the four required documents from main, then inspected the latest 100 Actions API records, capture/daily workflow definitions and Classic Macro-Off source. The API reports **2,092 total Actions runs**; this pass inspected the latest 100 records and does not claim a fresh all-pages reconciliation. In that page, latest genuine scheduled main capture is #615; latest scheduled daily audit is #48. The 15 historical failures are not newly reconciled across all pages in this pass; prior complete inventory classified 7 pull_request and 8 push failures, zero schedule failures. Push/pull_request are excluded from prospective evidence.

The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push smoke, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

## Capture #615 and current gap

[Run #615 / 52496092044](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52496092044) is completed success, **event=schedule**, branch main, production SHA, created 2026-12-29 09:58:03 UTC / 17:58:03 Manila. At 19:59 Manila it is about **121 minutes old**; #616 is not present in the latest Actions page. The #614→#615 creation gap was **443.22 minutes**. The capture cron remains eight best-effort UTC opportunities/hour; cadence is not a reliable 15-minute service.

Downloaded the actual #615 raw archive (artifact **18134965027**, **152,841 B**). ZIP CRC passed; all seven JSON members parsed. Computed archive SHA-256 **463885fc2544c540ad1d439a4a087793b76857e80586bbbbfd87933107db2ff2** matches GitHub metadata. Raw closed candles: 15m/30m/1h **2,600/1,300/650**, ordered, unique timestamps, zero interval gaps, zero invalid OHLCV and nonnegative volume. The four #615 artifact records are present; only the raw archive was downloaded and byte-verified in this pass, so other three are metadata-only here.

## Latest scheduled daily audit #48

[Run #48 / 52450971306](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52450971306) remains latest genuine scheduled main success. Daily #49 is not yet due; configured cron is 23:28 UTC / 07:28 Manila on Dec 30.

Downloaded actual `btc-paper-audit-52450971306` (artifact **18116025981**, **2,485 B**). ZIP CRC passed, JSON parsed, SHA-256 **d20d4322687ae46cc06f59d710995822f6407b6c18f89170205908d9394bf9a5** matched GitHub metadata.

Actual JSON: **3 read records**, **0 duplicate observations**. 24h coverage: 15m **3/96** observed, **93 missing**; 30m **3/48**, **45 missing**; 1h **3/24**, **21 missing**. Internal missing counts **69/34/16**; coverage **3.125%/6.25%/12.5%**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**. Illustrative fee hypothesis **7 bps one-way per side**, not measured execution. All performance sufficiency, original parity, profitability, Discord and automatic-trading flags false. Three observations and zero trades are not evidence of profitability. The JSON records three successful scheduled captures in its 24h window and run-creation gaps of 641.50 and 426.18 minutes; exact missed cron slots are not verified.

## Source and strategy safeguards

Main capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily cron remains `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. No deterministic production source/test defect was established; no production code, cron, Pages, source settings or permissions changed. Original Pine parity and profitability remain unverified.

PR #209 remains open/unmerged. Production main and Pages remain unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.

---

# December 29, 2026 — 16:59:51 Manila autonomous QA follow-up

Fresh schedule-only reconciliation: all **758** scheduled runs were paged and inspected. There are **608** successful main-branch Capture BTC research candles runs and **38** successful main-branch BTC paper research daily audit runs; no scheduled failure appears. The separate failure endpoint reports **15 total failures**: **7 pull_request and 8 push**, zero schedule. API total Actions count is **2,088**. The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push smoke; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

## New consequential finding — repository-wide schedule silence

The latest scheduled execution of any workflow is [historical-only archive audit #40 / 52452273876](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52452273876), created **2026-12-29 04:54:29 UTC / 12:54:29 Manila**. At the **16:59:51 Manila** cutoff, no later scheduled execution of any workflow appeared in the full 758-run schedule inventory: a **12h05m22s** repository-wide schedule gap. This is not a recorded failed run; the executions are absent. Do not infer a cause without GitHub scheduler/repository-event evidence.

Latest capture remains [#614 / 52434163404](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52434163404), created **02:34:50 UTC / 10:34:50 Manila**, now **14h25m01s old**; #615 is absent. Across all 608 successful scheduled captures (607 intervals): minimum **33.97m**, median **62.62m**, P90 **140.55m**, P95 **281.03m**, maximum **641.50m**; **607/607** exceed 15m and **344/607** exceed 60m. This confirms the 15-minute research cadence remains unmet.

The latest scheduled daily audit is still [#48 / 52450971306](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52450971306), created **04:44:16 UTC / 12:44:16 Manila**. Daily #49 is absent at cutoff; the configured 07:28 Manila slot is **9h31m51s** past. Its absence is a delayed/missing execution, not a failed run.

## Fresh artifact reinspection

Downloaded btc-paper-audit-52450971306 artifact **18116025981** (2,485 B) in this run. ZIP CRC passed; JSON parsed; SHA-256 is `d20d4322687ae46cc06f59d710995822f6407b6c18f89170205908d9394bf9a5`. JSON: **3 read records**, **0 duplicates**, unique observed 15m/30m/1h **3/3/3** against expected **96/48/24**, missing **93/45/21**, coverage **3.125%/6.25%/12.5%**, internal gaps **69/34/16**, leading **16/7/3**, trailing **8/4/2**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; trades array empty. Cost assumption remains illustrative **7 bps one-way per side**. All timeframe performanceSufficient flags and profitability/authorization flags are false. The JSON's 24h window itself sees only three successful scheduled captures (#612–#614), with run-creation gaps **641.50m** and **426.18m**; exact missed cron slots are not verified.

Redownloaded raw capture #614 artifact **18106264846** (152,959 B). ZIP CRC passed; SHA-256 `de53026c34facf90e74da3c32ba3000c761a328cfb34ab112d3d94eb9003be36`. JSON arrays contain 15m/30m/1h **2,600/1,300/650** candles; independent checks found zero duplicates, zero interval gaps, chronological ordering and zero invalid OHLCV/negative volume. These are rolling historical snapshots, not forward sample size. Macro-Off #614 scores remain 15m 4/7 bull, 30m 6/7 bull, 1h 5/7 bull; all were blocked by no new EMA cross and outside session. No direction or risk ladder.

## Source, branch and CI state

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (last main commit dated Dec 7 UTC); main's four durable docs still carry Dec 8 checkpoints. The capture workflow retains best-effort cron `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron remains `28 23 * * *` UTC. No scheduler or production source changes were made.

PR #209 remains open/unmerged. Its current head before this documentation refresh was `a7d1a160ed9a3801c5a75b8478541f09a58c0625`; exact-head research-safety CI [#52477774674](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52477774674) passed at 16:01 Manila. This confirms the previous PR head, not any subsequent documentation commit.

Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor remains separate; BTC-only Lab remains experimental. Original Pine parity and profitability remain unverified. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.

Next: investigate the repository-wide schedule silence and verify a fresh scheduled capture and daily audit only when actual runs appear. Do not claim that zero scheduled failures means the schedule is healthy.

---

# December 29, 2026 — 14:59:51 Manila autonomous QA refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Re-read main PROJECT_STATE.md, DECISIONS.md, HANDOFF.md and research/VERIFICATION_STATUS.md; inspected current capture and daily-audit workflows, Classic Macro-Off and decision modules. Fetched all 21 pages of the Actions API (2,086 unique runs). There are **758 main/event=schedule executions**, including **608 successful Capture BTC research candles**, **38 scheduled BTC paper research daily audits**, and 112 other scheduled research runs. **15 failures** are non-scheduled (7 pull_request, 8 push); no scheduled failure was observed. Push/pull_request are excluded from scheduled evidence.

The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a **push** smoke, not a scheduled daily audit. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

## Latest scheduled capture #614 and continuity

[Capture #614 / 52434163404](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52434163404) is a successful main/event=schedule run on production SHA, created 2026-12-29 02:34:50 UTC / 10:34:50 Manila. Its single capture job and all listed steps passed, including compileall, unittest discovery, candle collection, Macro-Off evaluation and all four artifact uploads. At the 14:59:51 Manila cutoff it was **265.02 minutes old**; #615 was absent.

Successful capture runs #601–#614 have 13 consecutive intervals: minimum **206.80m**, median **367.98m**, maximum **641.50m**; **13/13** exceed 15m and 60m. The final gaps were #612→#613 **641.50m**, #613→#614 **426.18m**. The best-effort cron `7,12,22,27,37,42,52,57 * * * *` UTC is not a 15-minute service. In the full inventory, all 608 successful scheduled captures remain far below the 15-minute objective.

## Actual #614 artifacts

Fetched artifact metadata and downloaded all four ZIPs. Independent ZIP CRC tests passed; JSON members parsed; locally computed SHA-256 matched GitHub artifact metadata:

- Raw candles artifact **18106264846**, 152,959 B, SHA-256 `de53026c34facf90e74da3c32ba3000c761a328cfb34ab112d3d94eb9003be36`.
- Classic evidence artifact **18108555904**, 941 B, SHA-256 `5f2dfcfd60c7b52d98b58e6b7c91d46117954b890f719a13477fa5dc82884d70`.
- Historical-only artifact **18107028997**, 4,665 B, SHA-256 `91c7b8f4ecffa98371d62a0d8e7b14a65d44c644a691be722bf896567d7300c5`.
- Liquidity Lab artifact **18108162917**, 719 B, SHA-256 `847a410a392ed141e2e764db128677a68c57532b0b0e3abcc9618cdf4c834e28`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**. Independent checks found zero duplicate timestamps, zero interval gaps and zero invalid OHLCV/negative volume in each raw timeframe. Historical-only recovery remains excluded from forward observations.

Classic Macro-Off #614 evidence: 15m bull/bear **4/1**, 30m **6/0**, 1h **5/1**; all three blocked by `NO_NEW_EMA_CROSS` and `OUTSIDE_EU_US_SESSION`. ADR14 **2,288.3571 USDC**; no hypothetical direction or risk ladder. Original Viprasol verification remains false. Macro-On eight-factor and BTC-only experimental Lab remain separate.

## Scheduled daily paper audit #48

[Daily audit #48 / 52450971306](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52450971306) is a genuine main/event=schedule success, created 2026-12-29 04:44:16 UTC / 12:44:16 Manila and completed 12:44:53 Manila. It arrived about **5h16m after** the configured 07:28 Manila cron. Its actual `btc-paper-audit-52450971306` artifact **18116025981**, **2,485 B**, was downloaded; ZIP CRC and JSON parsing passed; SHA-256 `d20d4322687ae46cc06f59d710995822f6407b6c18f89170205908d9394bf9a5` matched GitHub metadata.

The JSON covers 2026-12-28 04:44:43Z to 2026-12-29 04:44:43Z: **3 read records**, **0 duplicate observations**. Unique observed 15m/30m/1h bars **3/3/3** of expected **96/48/24**; missing **93/45/21**, coverage **3.125%/6.25%/12.5%**. Internal gaps **69/34/16** (leading **16/7/3**, trailing **8/4/2**). Ledger missing counts are **69/34/16**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; trades array empty. Illustrative fee assumption is **7 bps one-way per side**, not measured execution. Replay assumptions include first capture per closed bar with deduplication, causal first later observed candle-open entry, ATR14×1.5 risk distance, stop-first same-bar handling, adverse stop-gap pricing, TP1-to-breakeven on later bars, and data-gap restrictions.

The daily JSON independently records only three scheduled capture runs in its 24h window (#612, #613, #614), with creation gaps **641.50m** and **426.18m**. Exact missed cron slots are explicitly not verified. `performanceSufficient` is false for all timeframes; originalViprasolVerified, discordEligible, automaticTrading, profitableStrategyVerified and profitabilityClaimAllowed are false. Three records and zero trades are not profitability evidence.

## Source safeguards and handoff

Current main workflow still runs compileall and the complete research unittest discovery before sampling. No deterministic source/test failure was established; no production code, cron, Pages, source settings, secrets, Discord alerts, wallet orders or trading permissions were changed. Classic Macro-Off remains EMA9/21, 7 factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Pine parity remains unverified; independent reference exports and VWAP/session, HTF RSI, DMI/ADX and ATR warmup comparisons remain outstanding.

This checkpoint is on the existing documentation-only PR #209 branch, not production main. At audit time PR #209 is open/unmerged and exact-head CI for prior head `32c252c9d9ace75202238c1158a77ed52e982c50` passed as run [#52460919286](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52460919286). New documentation commits require their own exact-head CI verification. Working Pages chart and production source/settings remain untouched.

---

# December 29, 2026 — 13:59 Manila autonomous QA refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Re-read the four required documents from main, then inspected current capture/daily workflows and Classic Macro-Off/decision modules. GitHub Actions API currently reports **2,085 total runs**; the latest 100-run page was inspected, with a second page sampled for chronology. This refresh does not claim a fresh 21-page all-event reconciliation.

## Fresh scheduled research evidence

Latest successful main/event=schedule capture remains [#614 / 52434163404](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52434163404), created 2026-12-29 02:34:50 UTC / 10:34:50 Manila on production main SHA. Its capture job and all listed steps passed, including compileall/unit tests, public candle collection, Macro-Off evaluation and four artifact uploads. At the 13:59:51 Manila cutoff it was **205.02 minutes old**; no #615 appeared in the latest Actions inventory. #613→#614 gap was **426.18 minutes**. The 15-minute objective remains unmet; the current eight-opportunity-per-hour GitHub cron is best-effort.

The #614 raw archive has 15m/30m/1h historical rolling snapshots **2,600/1,300/650**. The actual latest closed candle ends at 10:29:59 Manila; it was about **209.9 minutes old** at cutoff. These are historical snapshot counts, not prospective sample sizes. Historical recovery remains explicitly excluded from forward observations.

All four #614 ZIP artifacts were downloaded and independently verified: ZIP CRC passed, JSON parsed, and local SHA-256 matched GitHub artifact metadata.

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 18106264846 | 152,959 | `de53026c34facf90e74da3c32ba3000c761a328cfb34ab112d3d94eb9003be36` |
| Historical-only | 18107028997 | 4,665 | `91c7b8f4ecffa98371d62a0d8e7b14a65d44c644a691be722bf896567d7300c5` |
| Liquidity Lab | 18108162917 | 719 | `847a410a392ed141e2e764db128677a68c57532b0b0e3abcc9618cdf4c834e28` |
| Classic evidence | 18108555904 | 941 | `5f2dfcfd60c7b52d98b58e6b7c91d46117954b890f719a13477fa5dc82884d70` |

Independent raw candle checks: zero duplicate timestamps, out-of-order bars, interval gaps or invalid OHLCV in the 2,600/1,300/650 historical snapshots. Classic Macro-Off #614: 15m bull/bear **4/1**, 30m **6/0**, 1h **5/1**; all blocked by `NO_NEW_EMA_CROSS` and `OUTSIDE_EU_US_SESSION`. ADR14 **2,288.3571 USDC**. No hypothetical direction or risk ladder.

## Daily paper audit #48 — actual scheduled run and JSON

The latest successful daily audit is [#48 / 52450971306](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52450971306), genuine **event=schedule**, branch main, created 2026-12-29 04:44:16 UTC / 12:44:16 Manila. The configured cron is 23:28 UTC / 07:28 Manila; this execution arrived about **5h16m after the nominal schedule**. Job and all listed steps passed.

Downloaded actual `btc-paper-audit-52450971306`, artifact **18116025981**, **2,485 B**. ZIP CRC passed, JSON parsed, and SHA-256 **`d20d4322687ae46cc06f59d710995822f6407b6c18f89170205908d9394bf9a5`** matched GitHub artifact metadata.

Actual JSON: **3 read records, 0 duplicate observations**. Closed-candle coverage in the 24h window:

| Timeframe | Observed / expected | Missing | Internal gaps | Coverage |
|---|---:|---:|---:|---:|
| 15m | 3/96 | 93 | 69 | 3.125% |
| 30m | 3/48 | 45 | 34 | 6.25% |
| 1h | 3/24 | 21 | 16 | 12.5% |

Leading/trailing unobserved bars are 16/8 (15m), 7/4 (30m), 3/2 (1h). Ledger-specific missing counts are **69/34/16**. Hypothetical candidates/open/closed/resolved/unresolved: **0/0/0/0/0**; trades array empty. Illustrative fee assumption: **7 bps per side**, not measured execution. Replay preserves deduplication, causal later-candle-open entry, ATR14×1.5 risk distance, stop-first same-bar handling, adverse stop-gap pricing, TP1-to-breakeven on later bars and data-gap restrictions. All performance-sufficiency, original Viprasol verification, profitability, Discord and automatic-trading flags are false. Three observations and zero trades do not establish profitability.

The daily JSON's own 24h schedule audit reports **3 scheduled captures** versus 192 opportunities counted using the current cron for the entire window, with 641.50m and 426.18m creation gaps. It explicitly warns that exact missed cron slots are not verified and current-cron comparison can mislead across cron changes.

## Current Actions/PR status and safeguards

GitHub Actions reports **2,085 total executions**. The latest page includes successful scheduled daily #48 and historical/Lab schedules; #615 is absent. Historical references remain correctly classified: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a **push** smoke, not scheduled evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture. Do not mix push/pull_request with scheduled research counts.

PR #209 remains open/unmerged on `audit/2026-12-20-capture576-daily39`, current head `5c8a90bd9f3c8568629fa5ee09596fff0c911b54`. Exact-head research-safety CI [#52453195442](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52453195442) passed (pull_request event); it is not a scheduled capture. Production main, Pages and source settings are unchanged.

Classic Macro-Off baseline remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. Pine parity remains unverified for VWAP/session anchoring, HTF RSI merge, DMI/ADX initialization and ATR warmup. No deterministic source/test failure was established; no production code or schedule changes. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability remains unverified.

---

# December 29, 2026 — 03:59 Manila autonomous QA refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Read PROJECT_STATE.md, DECISIONS.md, HANDOFF.md and research/VERIFICATION_STATUS.md from main before inspecting current capture/daily workflows and Classic Macro-Off modules.

## Complete Actions API inventory

Fetched all 21 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`; GitHub total_count **2,069**, all 2,069 unique run IDs returned. Event totals: **754 schedule, 1,006 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **2,054 success, 15 failure**. All 15 failures are non-scheduled: **7 pull_request, 8 push, 0 schedule**. The 15 failures are the previously identified PR research-safety and push historical-backtest/daily-audit/research-safety/Pages runs; no new scheduled failure. November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke, not scheduled evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

There are **607 successful main/event=schedule** Capture BTC research candles runs through **#613**. This corrects the previous #612-only checkpoint: [#613 / 52368809744](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52368809744) is a genuine main/event=schedule success on production SHA, created 2026-12-28 19:28:39 UTC / Dec 29 03:28:39 Manila. The #612→#613 creation gap is **641.50 minutes (10h41m30s)**. Prior recent gaps include #608→#609 392.72m, #609→#610 259.72m, #610→#611 243.47m and #611→#612 439.67m. The 15-minute collection objective remains unmet; GitHub cron is best-effort.

## Capture #613 — four actual archives re-downloaded and verified

Run #613 completed successfully. All four real ZIP artifacts were downloaded using the connected GitHub integration; ZIP CRC passed, JSON members parsed, and computed SHA-256 matched GitHub artifact digest metadata:

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 18080752857 | 152,988 | `59f84b33e97a98a091eef6a1adf5c05ad36090f6387637539f1f8d454ff5b84d` |
| Historical-only | 18081401346 | 4,762 | `f40ece0fa5e6d164ebb3c4745a3c61c1b133098ddc9ce30d10f71464c64e8388` |
| Liquidity Lab | 18081760635 | 720 | `ab4cd0bc6dc8f9d8feedbb73c27f05b67a621df00908bfe0987520ca1a52d846` |
| Compact Classic evidence | 18081136968 | 903 | `e47cb0fe3a70a2c51d13be42a948f2787baf629c068a809464e14cc57413fd55` |

Raw closed candles: 15m/30m/1h **2,600/1,300/650**. Independently checked timestamps, ordering, expected interval continuity, OHLC bounds and nonnegative volume: zero duplicate timestamps, zero gaps, zero out-of-order bars and zero invalid OHLCV. Historical-only recovery is explicitly marked historical and excluded from forward observations.

Classic Macro-Off #613: 15m bull/bear **2/3**, 30m **2/3**, 1h **1/5**; all have `NO_NEW_EMA_CROSS`, no hypothetical direction and no risk ladder. ADR14 **2,375.142857 USDC**, utilization **74.2692%**, calculated on UTC Hyperliquid daily candles; Pine daily-session parity is not certified. `originalViprasolVerified=false`, `discordEligible=false`, `automaticTrading=false`. The separate research candidate file retains the eight-factor Macro-On denominator and NQ1! provenance block; BTC-only Lab remains experimental and isolated.

## Latest daily paper audit #47

Latest successful main/event=schedule daily audit remains [#47 / 52213352820](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52213352820); #48 is not yet due (configured 23:28 UTC / 07:28 Manila on Dec 29). Re-downloaded actual `btc-paper-audit-52213352820` artifact ID **18017012788**, **2,531 B**; ZIP CRC passed, JSON parsed, SHA-256 `135f7234c8bcb894d5dfd8a56ff8d08d8317725522a00e646b1886c246de2bf3` matched metadata.

JSON: **5 read records, 0 duplicate observations**. 24h closed-bar coverage 15m **5/96** (91 unobserved, 84 internal), 30m **5/48** (43 unobserved, 40 internal), 1h **5/24** (19 unobserved, 18 internal); coverage **5.21%/10.42%/20.83%**. Ledger-specific missing counts 84/40/18. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; trades array empty. Fee assumption **7 bps one-way per side**, illustrative, not measured execution. Replay assumptions retain deduplication, causal later-candle-open entry, stop-first same-bar handling, adverse stop-gap pricing, TP1-to-breakeven on later bars and data-gap restrictions. All performance sufficiency, original parity, profitability, Discord and automatic-trading flags false. Five records and zero trades are not profitability evidence.

## Source, safeguards and next work

Main capture workflow retains cron `7,12,22,27,37,42,52,57 * * * *` UTC and runs compileall/unit tests before capture. Daily audit cron remains `28 23 * * *` UTC. Classic Macro-Off baseline remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. Pine parity remains unverified for VWAP/session anchoring, higher-timeframe RSI merging, DMI/ADX initialization and ATR warmup. No deterministic source/test failure was established; no production code, schedule, Pages, source settings, credentials or trading permissions changed.

PR #209 remains open/unmerged, documentation branch `audit/2026-12-20-capture576-daily39`, prior head `21a819cc5ccbe1bfa496cfec99fd5aa92ef0b9fe`. This checkpoint updates only PROJECT_STATE.md and HANDOFF.md; exact-head CI for the new documentation head must be checked separately. Production main and Pages remain unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability remains unverified.

---

# December 28, 2026 — 22:59 Manila full Actions and artifact audit

Production main ref was independently resolved to `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. The four required main documents were read first; current capture/daily workflows and Classic Macro-Off source modules were inspected.

## Repository-wide Actions inventory

Fetched all 21 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`; GitHub reports **2,063 runs** and all 2,063 were returned (20×100 + 63). Event totals: **753 schedule, 1,001 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **2,048 success, 15 failure**. All 15 failures are non-scheduled: **7 pull_request, 8 push**, zero schedule failures. The latest new schedule run is the separate BTC single-liquidity historical Lab, not a new candle capture. The 15-minute capture workflow still has **606 successful main/event=schedule** captures through #612; latest capture remains [#612 / 52259714757](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52259714757). The scheduled daily paper audit has **37 successful main/event=schedule** runs through #47. Push and pull_request executions are excluded from both research counts.

November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

## Capture #612 and cadence

Capture #612 is main/event=schedule success, SHA above, created 2026-12-28 08:47:09 UTC / 16:47:09 Manila. Its previous scheduled capture #611 / 52202358299 was created 01:27:29 UTC; the interval is **439.67 minutes**. At 22:59:51 Manila, #612 is **372.7 minutes old**; no #613 exists in the full inventory. The workflow cron remains `7,12,22,27,37,42,52,57 * * * *` UTC and is explicitly best-effort, not a dependable 15-minute service.

## Fresh artifact downloads and independent verification

Downloaded all four #612 archives plus daily #47's JSON archive. Every ZIP CRC test passed; all JSON members parsed; locally computed SHA-256 matched the GitHub artifact digest.

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 18036060922 | 153,158 | `829cf9e6250aa08b40c5db11c1a27714c692b9ca62bccf4332fdf712004478dd` |
| Liquidity Lab | 18035871378 | 735 | `0daa033f8e0cc501d75430cfb329dca1d960e5ec2150de67864c49d61fef972d` |
| Classic evidence | 18033904703 | 946 | `88d660f4f84fade94d39316bed0f956d1d169ce72fb45bc4300d77e7a8a105bd` |
| Historical-only | 18033794912 | 4,731 | `0d7e4dbe748b697864ad65cf75725281e3a9eb98c7556ce91330da052a6ab280` |
| Daily audit #47 | 18017012788 | 2,531 | `135f7234c8bcb894d5dfd8a56ff8d08d8317725522a00e646b1886c246de2bf3` |

Raw closed bars 15m/30m/1h: **2,600/1,300/650**. Independent recheck found zero duplicate timestamps, out-of-order timestamps, interval gaps, invalid OHLC bounds or negative volume. Historical recovered candles remain historical-only and are excluded from prospective evidence.

## Daily #47 actual JSON

[Run #47 / 52213352820](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52213352820) is main/event=schedule success. Its actual JSON reports **5 read records, 0 duplicate observations**. The 24-hour window expected 96/48/24 bars; observed 5/5/5, unobserved 91/43/19, internal gaps 84/40/18, coverage **5.21%/10.42%/20.83%**. Hypothetical candidates/open/closed/resolved/unresolved: **0/0/0/0/0**, trades array empty. Fee assumption: **7 bps one-way per side**, illustrative, not measured execution. Replay assumptions preserve causal later-candle entry, stop-first same-bar handling, adverse stop-gap pricing, TP1-to-breakeven on subsequent bars and data-gap restrictions. All performance-sufficiency, original parity, Discord, automatic-trading and profitability-authorization flags remain false. Five observations and zero trades are not evidence of profitability. Daily #48 is due Dec 29 07:28 Manila; it is not overdue at this cutoff.

## Source and safety

Inspected both workflow definitions and `classic_macro_off.py`, `classic_decision.py`, `factors.py`, `adr_gate.py`, `risk_ladder.py`. Macro-Off remains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. VWAP/session anchoring, HTF RSI merge, DMI/ADX initialization and ATR warmup still require independent Pine parity validation. No deterministic source/test failure was established; no production code, cron, Pages, settings or permissions changed.

## Documentation PR

This audit checkpoint is being added only to PR #209 branch `audit/2026-12-20-capture576-daily39`; PR remains open/unmerged and production main/Pages are unchanged. Latest existing PR head was `dd6516f438d322bd1ac37b698dde34d2afb8ae46`; the current exact-head research-safety run [#52310376862](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52310376862) passed for that head (pull_request event, not scheduled market evidence). This new documentation commit needs its own exact-head CI.

No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability remains unverified.

---

# December 28, 2026 — 17:59 Manila connected-GitHub reconciliation

## Repository state and provenance correction

Fresh connected GitHub reads of all four required documents on `main` show that the production documentation still records the December 8 checkpoint. The repository's recorded main commit is `d432f9dbaab1804ad3024bf43d8c4c411c95ec98` (commit message: "docs: refresh Dec 8 BTC research audit"). The connected GitHub repository metadata confirms the default branch is `main`. This audit does not accept later run numbers #611/#612 from prior chat reports as verified evidence: those IDs were not returned by the connected commit-scoped workflow lookup for the recorded main SHA.

The GitHub connector available in this run exposes workflow runs by exact commit SHA and event, not the requested repository-wide paginated Actions endpoint. A public web open of the API URL was inaccessible. Therefore this is an exact-main-commit reconciliation, **not** a claim that all repository Actions pages were enumerated. Do not infer repository-wide scheduled failure totals from this limited query.

## Main-commit scheduled capture audit

Queried connected GitHub Actions for main SHA `d432f9dbaab1804ad3024bf43d8c4c411c95ec98`, event=`schedule`. It returned three successful `Capture BTC research candles` executions:

- #358 / 47867037998
- #359 / 47879890807
- #360 / 47891402847

All three capture jobs completed successfully. For #360, the 16-step capture job's substantive steps 1–13 all passed, including compile/unit tests, candle collection, seven-factor evaluation, paper evidence generation, Lab observation, historical archive and all three upload steps. The workflow's post-job steps also succeeded.

The November 21 #44898036259 remains a push smoke (two observations; excluded from scheduled evidence). #44897289838 remains the first genuine scheduled capture. Event provenance must be retained; push and pull_request runs are never prospective scheduled evidence.

The current capture workflow cron is `7,12,22,27,37,42,52,57 * * * *` UTC, explicitly best-effort. The available exact-SHA run records establish successful captures #358–#360 but do not expose enough timestamps in this connector response to recompute the complete interval distribution. The 15-minute objective is not demonstrated.

## Capture #360 artifacts

GitHub lists three unexpired 30-day artifacts for #360; each was downloaded and independently checked in this audit:

- Historical-only archive, ID 16092965523, 4,847 bytes; ZIP CRC passed, JSON parsed, SHA-256 matched `224032e9c30b57d7c3a9c54f80f0333ca43514286d31b6bfbc1a4db6e7bdd2df`.
- Liquidity Lab archive, ID 16091793483, 724 bytes; ZIP CRC passed, JSON parsed, SHA-256 matched `3d64878fd1cffc5dbd8a83958ea59f31cea70ade7449be8863a33bc8f3343056`.
- Compact paper evidence, ID 16091577592, 1,059 bytes; ZIP CRC passed, JSON parsed, SHA-256 matched `b5400b2993b46218c8b83f123e54e6951cb166a946c4fbcdb9d33318e079e12c`.

The raw candle archive had a 2-day retention and is now expired; it could not be freshly downloaded for byte-level verification. The #360 job log shows the raw-snapshot upload step succeeded at capture time, but its present bytes are no longer available. Do not describe the raw ZIP as freshly reverified in this audit. Prior December 8 documentation records the original 2,600/1,300/650 raw candle counts and structural checks, but those are historical verification records.

## Scheduled daily paper audit artifact #26

The latest scheduled daily artifact documented on main is #26 / 47720147425 (scheduled success; source SHA b11a2a14f5892f4551fdeb7ca248869f7c7de833). Its actual ZIP was freshly downloaded:

- Artifact ID 16017022981, 2,977 bytes.
- ZIP CRC passed; contained `daily_forward_audit.json`.
- JSON parsed successfully.
- SHA-256 matched GitHub metadata: `18d371c631b3cbcdd7f9fa902444c59a049913e1d00b806c87ee1a222fb0a6dc`.

Actual JSON findings:
- 26 read records; 2 duplicate observations.
- 24h unique closed bars: 15m 26/96 (70 missing; 27.08% coverage), 30m 25/48 (23 missing; 52.08%), 1h 23/24 (1 missing; 95.83%).
- Ledger-specific missing bars: 67/21/0 for 15m/30m/1h; these differ from coverage-window missing counts because the ledger and coverage windows differ.
- Hypothetical candidates/open/closed/resolved: 0/0/0/0; trades array empty.
- Illustrative one-way cost hypothesis: 7 bps per side, not measured execution.
- Entry uses first later observed candle open; gaps produce DATA_GAP; stop wins same-bar stop/target ties; stop gaps are adverse; TP1 moves stop to breakeven on later bars.
- `performanceSufficient=false` for every timeframe. `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified`, and `profitabilityClaimAllowed` are false.

The daily workflow schedule remains 23:28 UTC / 07:28 Manila. The exact-main-SHA scheduled lookup returned no daily audit for d432f9d; the verified #26 artifact belongs to the earlier b11a2a14... SHA. The connector's commit-scoped lookup cannot establish whether newer daily runs exist on other SHAs, and the repository-wide endpoint could not be accessed in this run. Do not claim #26 is necessarily the globally latest daily run without a repository-wide Actions inventory.

## Source and strategy safeguards

Re-read the main workflows and Classic research source. Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R; it enforces session/weekend and ADR gates. The seven-factor calculation still explicitly marks VWAP session anchoring, higher-timeframe RSI merge, DMI/ADX initialization and Pine indicator warmup parity unverified. Macro-On's eight-factor/NQ1! provenance gate and experimental BTC-only Lab remain separate. No deterministic source/test defect was established, so no strategy, production workflow, Pages, source settings or permissions were changed.

## PR #209 verification

PR #209 remains open and unmerged. Its current head is `c839e01ee16d93aaf9054d56ebd466f3037b7805`. Connected GitHub confirms exact-head research-safety CI run #52261959048 completed successfully (pull_request event; not scheduled market evidence). This audit's documentation update is being committed only to the existing PR branch; production main and Pages remain unchanged.

No paid feeds, secrets, live Discord trading alerts, wallet orders or automatic trading. No profitability claim is authorized.

---

# December 28, 2026 — 07:59 Manila audit refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Full 21-page Actions inventory: 2,037 unique runs; 747 scheduled successes, zero scheduled failures; 604 scheduled captures and 36 scheduled daily audits. Latest capture #610 is independently verified (all four archives, CRC/JSON/SHA-256, candle integrity); no #611 at cutoff. Latest daily audit #46 JSON verified; daily #47 is not yet observed 31 minutes after its configured 07:28 Manila schedule. Capture gaps remain 206.80–431.77 minutes in the latest five intervals. Full evidence: `research/QA_2026-12-28_0759_MANILA.md`. PR #209 documentation-only; production main and Pages unchanged. No profitability or original Pine parity claim.

---

# December 26, 2026 — 16:59 Manila connected GitHub audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Cutoff: 2026-12-26 16:59:50 Manila (08:59:50 UTC). This is a documentation-only checkpoint on PR #209; no production source, workflows, Pages, schedule, strategy settings or permissions changed.

## Complete Actions inventory and provenance

Fetched all 20 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`; GitHub reports **1,992 total**, all **1,992 unique** IDs reconciled. Events: **734 schedule, 949 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,977 success, 15 failure**. All 15 failures are non-scheduled: **7 pull_request, 8 push, zero schedule**. November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push smoke with two observations, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

## Scheduled capture and daily audit status

Strict main + event=schedule + success filtering yields **596** Capture BTC research candles runs (#2–#602) and **35** BTC paper research daily audit runs (#7–#45). No #603 or daily #46 appears in the complete inventory. Latest capture [#602 / 51890193167](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51890193167) was created 2026-12-26 03:25:49 UTC / 11:25:49 Manila; at cutoff it was **334.02 minutes old**. #601→#602 interval: **222.90 minutes**. Full capture interval distribution through #602: min **27.13m**, median **62.43m**, P90 **125.72m**, P95 **213.13m**, max **584.30m**; **595/595** intervals exceed 15 minutes. The 15-minute objective remains unmet. Daily #45 [51888393758](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51888393758) was created 03:09:22 UTC; at cutoff it was **350.47 minutes old**. Daily #46 is not due until Dec 27 07:28 Manila.

## Actual capture #602 raw archive

Re-downloaded artifact **17889392051** (`btc-research-candles-51890193167`), **153,630 B**. ZIP CRC passed; all JSON members parsed; computed SHA-256 **`5f1e05cd33d28cee506e6c840ca892706cdc6d2306738f5eda5eb1cb3c983445`** matches GitHub artifact metadata. Independent candle checks: 15m/30m/1h **2,600/1,300/650**; zero duplicate timestamps, non-increasing timestamps, interval gaps or invalid OHLCV/negative volume. All 16 capture job steps completed successfully. Compact evidence: 15m raw SHORT crossover, bear 7/7, blocked by `OUTSIDE_EU_US_SESSION`; 30m bull/bear 2/4 and 1h 1/4, both no new crossover and outside session. ADR14 **2,351.93 USDC**. No hypothetical position. Other three capture artifacts were confirmed in the run artifact inventory but were not downloaded in this checkpoint.

## Actual daily #45 JSON

Re-downloaded `btc-paper-audit-51888393758`, artifact **17889140076**, **2,510 B**. ZIP CRC passed, JSON parsed, computed SHA-256 **`9ebb17df86f63172ea3da19071460d175912f29c0c3bea83959274b3183ec7c3`** matched GitHub metadata. JSON: **4 read records**, **0 duplicate observations**. Ledger missing bars 15m/30m/1h **65/31/14**. 24h expected/observed/missing: 15m **96/4/92**, 30m **48/4/44**, 1h **24/4/20**; continuous coverage false. Hypothetical candidates/open/closed/resolved **0/0/0/0**. Illustrative cost **7 bps one-way per side**, not measured execution. Replay retains causal later-candle-open entry, deduplication, stop-first same-bar handling, adverse stop-gap pricing, TP1-to-breakeven on later bars and gap restrictions. `performanceSufficient`, `originalViprasolVerified`, `profitableStrategyVerified`, `profitabilityClaimAllowed`, `discordEligible` and `automaticTrading` remain false. Four observations and zero trades are not profitability evidence. Audit window ends before capture #602.

## Classic Macro-Off, model separation and CI

Main source still preserves Classic Macro-Off EMA9/21 crossover, seven factors, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Current implementation retains closed-candle, session, weekend, ADR and new-crossover gates; capture #602's full research unittest step passed. Macro-On eight-factor remains separate; BTC-only Lab remains experimental. Pine parity is unverified, including VWAP/session anchoring, HTF RSI merge, DMI/ADX initialization, ATR warmup and source-factor equivalence. No reproducible current-main source/test defect was found; no speculative production repair was made.

PR #209 exact-head safety CI [#51918965916](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51918965916) completed successfully for head `02f8bc6cba229857cd6fb72dde49498c8b4c50cf` (pull_request event). This is CI, not scheduled research evidence. PR #209 remains open/unmerged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.

---

# December 26, 2026 — 11:59 Manila autonomous audit refresh

PR branch audit refresh; production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Cutoff 2026-12-26 11:59:50 Manila / 03:59:50 UTC.

## Complete Actions inventory
Fetched all 20 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reports **1,987** total; all **1,987 unique** runs were reconciled. Events: **734 schedule, 944 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,972 success, 15 failure**. All 15 failures are non-scheduled (7 pull_request, 8 push, 0 schedule). #44898036259 (Nov 21) is a push smoke with two observations, not scheduled evidence; #44897289838 is the first genuine scheduled capture.

There are **596 successful main/event=schedule** Capture BTC research candles runs, #2–#602. Latest [#602 / 51890193167](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51890193167), created 2026-12-26 03:25:49 UTC / 11:25:49 Manila. #601→#602 interval is **222.90 minutes**; at cutoff #602 is 34m01s old. The 15-minute target remains unmet. Daily scheduled audits now include **35 successful runs** (#7–#45; missing run numbers are not counted as success); no scheduled failure appears in the 1,987-run inventory.

## Capture #602 actual artifacts
Run #602 completed on main at production SHA above; its capture job and all **16 steps** completed successfully. Downloaded all four actual ZIPs; ZIP CRC and JSON parsing passed, and computed SHA-256 matched GitHub artifact metadata:
- Raw candles artifact **17889392051**, 153,630 B, SHA-256 `5f1e05cd33d28cee506e6c840ca892706cdc6d2306738f5eda5eb1cb3c983445`.
- Historical-only artifact **17889073522**, 4,712 B, SHA-256 `460188cb8057cbcad372f3298ac6b58a04e8ba2ac74a78d7a30e6979696f597a`.
- Liquidity Lab artifact **17889337794**, 718 B, SHA-256 `7c8c53177355208f8df72e857a119628506357c172750938785bfce15206c455`.
- Compact evidence artifact **17889442483**, 954 B, SHA-256 `bacde0cd983e9cbcd9e3a2bac8fb28c57bc9406cbbf37232e084e8e609fdfe74`.

Raw closed candles 15m/30m/1h: **2,600/1,300/650**, zero duplicate timestamps, interval gaps, invalid OHLCV or negative volume. Historical-only archive remains excluded from prospective evidence. Compact evidence model is VIPRASOL_CLASSIC_MACRO_OFF; all original-verification, Discord and automatic-trading flags remain false. #602 observed 15m 0/7 bull vs 7/7 bear (raw SHORT but blocked OUTSIDE_EU_US_SESSION); 30m 2/7 bull vs 4/7 bear and 1h 1/7 bull vs 4/7 bear, both blocked OUTSIDE_EU_US_SESSION and NO_NEW_EMA_CROSS. ADR14 **2,351.9286 USDC**. No hypothetical entry or risk ladder.

## Daily paper audit #45 — actual JSON
[Run #45 / 51888393758](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51888393758) is a genuine main/event=schedule success, created 2026-12-26 03:09:22 UTC / 11:09:22 Manila. All **9 steps** passed. Actual `btc-paper-audit-51888393758` artifact **17889140076**, 2,510 B, downloaded and verified: ZIP CRC passed, JSON parsed, SHA-256 `9ebb17df86f63172ea3da19071460d175912f29c0c3bea83959274b3183ec7c3` matches GitHub metadata.

JSON: **4 read records**, **0 duplicate observations**; ledger missing closed bars 15m/30m/1h **65/31/14**; unique bars **4/4/4**; candidates/open/resolved/unresolved **0/0/0/0**. Separate 24h coverage: 15m **4/96** (92 missing), 30m **4/48** (44 missing), 1h **4/24** (20 missing); all continuous coverage flags false. Illustrative cost **7 bps one-way per side**, not measured execution. All performance sufficiency, original Viprasol verification, profitability, Discord and automatic-trading flags remain false. The audit window ends 2026-12-26 03:09:31 UTC, before capture #602 at 03:25:49 UTC; #602 is therefore not included. Its schedule-health section records four scheduled observations in that 24h window, zero failures, 192 current-cron theoretical opportunities, 2.08% run/opportunity ratio, largest run-creation gap 460.08m; exact missed cron slots are not verified and current cron is applied across the entire window. Zero trades / four records are not profitability evidence.

## Source, CI and safeguards
Re-read both workflows, Classic Macro-Off source, decision module and tests. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC (best-effort); daily audit cron `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. No deterministic source/test defect was found; scheduled capture and audit safety/test steps passed. Original Pine parity remains unverified (VWAP/session, HTF RSI, DMI/ADX initialization, ATR warmup). No production code, Pages, workflows, schedules, settings, credentials or trading permissions changed. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.

PR #209 exact head `a769f56b0b7d7d65ea09b60a6ca395aa0296e8cd` passed [pull_request safety CI #51887760279](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51887760279). This is PR CI, not scheduled research. PR remains open/unmerged. Production main docs remain at the older December 8 checkpoint; this refresh is committed only to the PR branch.

---

# December 26, 2026 — 07:59 Manila autonomous GitHub QA

Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Read the four required documents from main before source inspection. This checkpoint is documentation-only on PR #209 branch `audit/2026-12-20-capture576-daily39`; production code, workflows, Pages, source settings and permissions were not changed.

## Complete Actions inventory and provenance
Fetched all 20 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: **1,979 unique runs**, matching GitHub total_count. Events: **730 schedule, 940 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,964 success, 15 failure**. All failures are non-scheduled (7 pull_request, 8 push); zero scheduled failures. November 21 #44898036259 is a **push** smoke, not scheduled evidence. #44897289838 is the first genuine scheduled capture.

## Scheduled capture cadence
There are **595 successful main/event=schedule** `Capture BTC research candles` runs (#2–#601), with **594 intervals**. Full interval distribution: min **27.13m**, median **62.40m**, P90 **124.25m**, P95 **209.02m**, max **584.30m**; **594/594** exceed 15m and **331** exceed 60m. Latest #600→#601 gap: **226.40m**. Latest [#601 / 51865904161](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51865904161) was created 2026-12-25 23:42:55 UTC / Dec 26 07:42:55 Manila; at 07:59:50 Manila it was 16.92m old. The configured eight UTC cron opportunities/hour remain best-effort and do not provide a dependable 15-minute collector.

## Capture #601 actual artifact verification
Downloaded all four actual ZIP archives. ZIP CRC passed, JSON parsed and computed SHA-256 matched GitHub artifact metadata:
- Raw candles artifact **17879837453**, **153,529 B**, SHA-256 `5e1ffec3a8d3b8a16115ffc62aeee3ce3553e56f5574623dd3cec51074d6ddcb`.
- Historical-only artifact **17880330109**, **4,738 B**, SHA-256 `d33abcc2a5725436a7f1e778363857f9ba83b68a7aa2fe4f706b41b450f5a900`.
- Liquidity Lab artifact **17879513811**, **723 B**, SHA-256 `784e0c4a5e73e9a47eb615a5d915047dcde765ed38f25279c076a31023337910`.
- Compact evidence artifact **17879389686**, **928 B**, SHA-256 `f75e221affc753d21e393eb5313f08d3d16fc86e476ae4f63a60672997b6c249`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**. Independently checked ordered unique timestamps, zero interval gaps and zero invalid OHLCV/negative volume. 15m→30m reconstruction: **1,300 complete groups, zero mismatches**. 15m→1h: **649 complete groups and two partial boundary groups, zero mismatches**. Historical-only archive remains excluded from prospective evidence.

## Classic Macro-Off #601
Settings unchanged: EMA9/21 crossover, 7 factors, 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Actual forward observation: 15m bull/bear **6/0**, 30m **5/0**, 1h **6/1**. All three blocked by `OUTSIDE_EU_US_SESSION` and `NO_NEW_EMA_CROSS`; no hypothetical direction or risk ladder. ADR14 **2,366.8571 USDC**, utilization **66.5439%**. Original Pine parity remains unverified. Macro-On eight-factor and BTC-only experimental Lab remain separate.

## Latest scheduled daily paper audit
The complete inventory contains **34 successful main/event=schedule** daily audits (#7–#44), zero scheduled failures. Latest remains [#44 / 51715276403](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51715276403); **#45 was not present** by the 07:59:50 Manila cutoff, despite its configured 07:28 Manila cron (31.83m late). This is a delayed/missing observation at cutoff, not a recorded failed execution. The November 21 push smoke #44898036259 is excluded.

Re-downloaded actual #44 artifact **17821196732**, **2,514 B**. ZIP CRC passed, JSON parsed and SHA-256 matched metadata: `363ea2fa85e157aaec8eff6ee3d652b5481ca1f4a88cb208e2a2588e891ad951`.
- Read records **4**; duplicate observations **0**.
- Internal missing ledger bars: 15m **67**, 30m **32**, 1h **15**.
- 24h coverage: 15m **4/96** (92 missing), 30m **4/48** (44 missing), 1h **4/24** (20 missing); continuous coverage false.
- Hypothetical candidates/open/closed/resolved: **0/0/0/0**; trades array empty.
- Illustrative cost assumption **7 bps one-way per side**, not measured execution.
- `performanceSufficient=false`, `originalViprasolVerified=false`, `profitableStrategyVerified=false`, `profitabilityClaimAllowed=false`, `discordEligible=false`, `automaticTrading=false`.
- Audit window ended Dec 25 03:13:56 UTC and does not include #599–#601. Four observations and zero trades are not profitability evidence.

## CI, source and safety
PR #209 remains open/unmerged at prior head `9ea20fc13b27c27d72cf4e1044fa2f54fe1e0e4b`; its exact-head pull_request safety CI [#51861216759](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51861216759) succeeded. This checkpoint adds documentation only; the safety workflow's path filters do not trigger on these Markdown-only updates, so no new exact-head CI is claimed. No deterministic source/test failure justified a code repair. No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claims.

---

# December 26, 2026 — 04:00 Manila autonomous QA refresh

Production `main` remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. This refresh is documentation-only on PR #209 branch `audit/2026-12-20-capture576-daily39`; no production source, workflow, Pages, strategy settings, or permissions changed.

## Complete Actions inventory

Fetched all 20 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: **1,975 unique runs** (GitHub total_count 1,975). Events: **729 schedule, 937 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,960 success, 15 failure**. All 15 failures are non-scheduled (7 pull_request, 8 push); zero scheduled failures in this inventory.

There are **594 successful main/event=schedule** `Capture BTC research candles` runs, #7–#600. Latest #600 is [run 51839805974](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51839805974), created 2026-12-25 19:56:31 UTC / **2026-12-26 03:56:31 Manila**, completed successfully. #599→#600 elapsed **340.78 minutes**. This confirms a new capture after the previous #599 checkpoint, but does not meet the 15-minute target. The workflow's eight cron opportunities/hour remain best-effort, not a guaranteed collector.

November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a **push** smoke with two observations, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture. Push/pull_request runs are excluded from scheduled counts.

## Capture #600 artifact verification

Downloaded all four actual ZIP artifacts for #600. All ZIP CRC checks passed; each JSON parsed; SHA-256 matched the GitHub artifact digest:

- Raw candles, artifact **17869885949**, **153,508 B**, SHA-256 `0de18db0b2d6ef9f2a1af49c8758e186b7f05b72e4ed8bd59bbb20e3784d019d`.
- Historical-only, artifact **17869517070**, **4,739 B**, SHA-256 `3646f8dfe0089a9823bfc52d29f2c31f182d282eee48da14cd796d826a53697e`.
- Liquidity Lab, artifact **17869656683**, **720 B**, SHA-256 `a99c2e59a2bf3b0fd3443fd030a9aa42134d6a71b0ff39571e36f6a20a321686`.
- Compact evidence, artifact **17869229664**, **908 B**, SHA-256 `ecaaf1316bcc1ee453e5daeeadc2ea6b5b5b49ab967f5c3ee7c43f2753506685`.

Raw closed candle counts remain 15m/30m/1h **2,600/1,300/650**, each with zero duplicate timestamps, interval gaps or invalid OHLCV. Timestamp-aligned cross-timeframe reconstruction in the compact evidence reports 1,299 complete 15m→30m groups and 649 complete 30m→1h groups, one partial/non-overlap boundary in each, and zero mismatches. Historical-only recovered candles are explicitly excluded from forward observations.

The Classic Macro-Off #600 evidence has no new EMA crossover on 15m/30m/1h; scores are 3/4, 0/6 and 2/4 bull/bear respectively, all blocked by `NO_NEW_EMA_CROSS`. This is a research observation, not a profitability result or Pine-parity certification.

## Latest scheduled daily paper audit

There are **34 successful main/event=schedule** daily audits, #7–#44; no scheduled daily failure appears in the complete inventory. Latest remains #44 [run 51715276403](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51715276403). Downloaded its actual `btc-paper-audit-*` ZIP (artifact **17821196732**, **2,514 B**): ZIP CRC passed, JSON parsed, SHA-256 matched GitHub digest `363ea2fa85e157aaec8eff6ee3d652b5481ca1f4a88cb208e2a2588e891ad951`.

Audit #44 reports **4 read records**, **0 duplicate observations**; 24h coverage 15m/30m/1h **4/96, 4/48, 4/24**, with **92/44/20** unobserved bars (internal missing counts **67/32/15**). Hypothetical candidates/open/closed/resolved: **0/0/0/0**. Illustrative one-way fee hypothesis: **7 bps per side**, not measured execution cost. All performance-sufficiency, original-source verification and profitability flags remain false. Historical #42 remains `DATA_GAP`; #43 remains `OPEN`; neither has a realized exit. Daily #45 is not due until 2026-12-25 23:28 UTC / 2026-12-26 07:28 Manila.

## Source and safeguards

Main capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron remains `28 23 * * *` UTC. Source review confirms Classic Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R; Macro-On eight-factor and BTC-only experimental Lab remain separate. Original Pine parity remains unverified (including session/VWAP, HTF RSI merge, DMI/ADX and ATR warmup).

No deterministic source/test defect was established; no production repair was justified. No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claims. Next: verify daily #45 when due, monitor capture #601, investigate Actions cadence, and continue independent Macro-Off parity tests.

---

# December 26, 2026 — 00:59 Manila autonomous QA refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. PR #209 remains open and unmerged on `audit/2026-12-20-capture576-daily39`. This is a documentation-only verification refresh; no production source, workflow, Pages, cron, strategy setting or permission was changed.

## Complete Actions inventory

Fetched all 20 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reports **1,970** total and all 1,970 were reconciled. Events: **728 schedule, 933 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,955 success, 15 failure**. All 15 failures are non-scheduled: **7 pull_request and 8 push; zero scheduled failures**. Push/PR executions are not scheduled research evidence.

Historical provenance rechecked directly: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a **push** daily-audit smoke (2026-11-21), not scheduled; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

## Capture #599 and cadence

There are **593 successful main/event=schedule** `Capture BTC research candles` runs, #7–#599. Latest is [#599 / 51798183592](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51798183592), successful on main at production SHA above, created 2026-12-25 14:15:44 UTC / 22:15:44 Manila. At the 2026-12-26 00:59:50 Manila cutoff it was **164.10 minutes old**; no #600 appeared in the 1,970-run inventory. The #598→#599 interval was **460.08 minutes**. Prior full-history cadence summary through #598: minimum 27.13m, median 62.32m, P90 122.05m, P95 203.00m, maximum 584.30m; all 592 intervals exceeded 15m. Latest interval further confirms the 15-minute objective remains unmet.

## Capture #599 actual artifact verification

Downloaded all four actual archives; ZIP CRC passed, all JSON members parsed, and computed SHA-256 matched the GitHub artifact digest:

- Raw candles artifact **17852789119**, 153,465 B, SHA-256 `29e15aab3c338ae5d7bb093a6494886b9efbcf967e6aff1e853bec7059d67390`.
- Historical-only artifact **17853641323**, 4,779 B, SHA-256 `621a07432aca2d3a096de354ab24402fa54449b3c23c9df3d7b8cd7b7cf50cd7`.
- Liquidity Lab artifact **17853488115**, 730 B, SHA-256 `6e0ea6e870f4d1cd1fc7269559e4036648cc2d0e1eacda7328efc54c2c14b968`.
- Compact forward evidence artifact **17854030537**, 917 B, SHA-256 `86367de787131630dc7ff860fe1758d0044756135b0a8884f13ba88af7f2f151`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**. Independently checked each series: zero duplicate timestamps, out-of-order timestamps, interval gaps or invalid OHLCV/negative volume. Timestamp-based reconstruction: **1,299/1,300** complete 30m groups and **649/650** complete 1h groups, zero OHLCV mismatches and one partial/non-overlap boundary per timeframe. Historical-only archive explicitly sets `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`.

Classic Macro-Off forward evidence: 15m bull/bear **0/6**, 30m **1/5**, 1h **2/5**; all report `NO_NEW_EMA_CROSS`, so no hypothetical entry or risk ladder. ADR14 **2,366.8571 USDC**, utilization **66.5439%**. Original Pine parity remains false.

## Scheduled daily audit #44

There are **34 successful main/event=schedule** daily audits, #7–#44. Latest is [#44 / 51715276403](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51715276403). Downloaded actual `btc-paper-audit-51715276403` artifact **17821196732** (2,514 B); ZIP CRC passed, JSON parsed, and SHA-256 **363ea2fa85e157aaec8eff6ee3d652b5481ca1f4a88cb208e2a2588e891ad951** matched GitHub metadata.

JSON: **4 read records, 0 duplicate observations**. Ledger missing bars 15m/30m/1h **67/32/15**. Separate 24h coverage: observed **4/96, 4/48, 4/24**; missing **92/44/20** (coverage **4.17%/8.33%/16.67%**). Hypothetical candidates/open/closed/resolved **0/0/0/0**, trades array empty, and `performanceSufficient=false` for every timeframe. Illustrative fee assumption **7 bps one-way per side**, not measured execution cost. Schedule-health subreport records four successful observations, zero failures, 192 opportunities under the current cron, a **2.08%** run/opportunity ratio and gaps **459.17/344.28/249.60 minutes**; exact missed cron slots are not verified and the denominator assumes the current cron throughout the window. All profitability, original-source verification, Discord and automatic-trading flags remain false. Zero trades and four records are not profitability evidence. Earlier #42 DATA_GAP and #43 OPEN remain unresolved, not closed winners.

## CI and source boundary

Exact-head PR safety CI [#51811371866](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51811371866) completed successfully for PR head `2f01590b5778837ace100cb317265d5425206fb6`. This is pull_request verification, not scheduled market-data evidence. PR #209 remains open/unmerged. Current main capture cron remains best-effort `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron remains `28 23 * * *` UTC.

Classic Macro-Off remains EMA9/21, 7 factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor/NQ1! provenance gating and experimental BTC-only Lab remain separate. Source modules and workflows were inspected; no deterministic production source/test defect was established, so no code repair was warranted. Production main, Pages, source settings, workflows, secrets and trading permissions remain unchanged. No paid feeds, live Discord alerts, wallet orders or automatic trading. Profitability and exact original Pine parity remain unverified.

---

# December 25, 2026 — 20:59 Manila autonomous QA refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. PR #209 remains open on `audit/2026-12-20-capture576-daily39`; no production files, Pages, source settings, cron, secrets, Discord, wallets or trading permissions were changed.

## Fresh Actions inventory (all 20 pages)

Fetched all 20 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reports **1,962** total and returned **1,962** (pages 1–19 contain 100 each; page 20 contains 62). Reconciled event counts: **727 schedule, 926 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,947 success, 15 failure**. All 15 failures are non-scheduled: **7 pull_request, 8 push, 0 schedule**. Do not combine push/pull_request with scheduled evidence.

Historical provenance remains: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) was a **push** daily-audit smoke on 2026-11-21, not a scheduled execution; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) was the first genuine scheduled capture.

## Scheduled candle capture

There are **592 successful main/event=schedule** `Capture BTC research candles` executions, #2–#598. Latest is [#598 / 51740645133](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51740645133), created 2026-12-25 06:35:39 UTC / 14:35:39 Manila. Previous #597 / 51693230416 was created 00:21:45 UTC. Gap #597→#598: **373.90 minutes**. No #599 appears by the 20:59:51 Manila / 12:59:51 UTC audit cutoff; #598 was then about **6h24m** old.

The latest 268-interval sample (#330–#598) has min **27.13m**, median **69.98m**, P90 **209.02m**, P95 **320.97m**, max **584.30m**; **268/268** exceed 15m and **178/268** exceed 60m. The 15-minute objective remains unmet. Current main workflow cron is `7,12,22,27,37,42,52,57 * * * *` UTC and is explicitly best-effort.

## Capture #598 actual artifact verification

Downloaded the raw capture, historical-only, liquidity Lab and compact evidence ZIPs. All four ZIP CRC tests passed; JSON members parsed; locally computed SHA-256 matched GitHub artifact metadata:

- Raw candles artifact **17830724039**, 153,333 B, SHA-256 `8413d47f6ae53ab849f441c14a9f85eb463b546b18ce8fe7d5289b912372058f`.
- Historical-only artifact **17830508857**, 4,749 B, SHA-256 `935679aeeb75bfda682b8f6b11a060e6bce8fabedfb4cae2f82a9993c6d02568`.
- Liquidity Lab artifact **17831396014**, 722 B, SHA-256 `fd4372e00482fb95627c79d18208f2f428800e0e3a760d0e347ec21486ae36c1`.
- Compact evidence artifact **17830423139**, 925 B, SHA-256 `a304cf95f0b3c0340572a3f60e5164465e106af9d8e71b23ac29d49905c5df99`.

Independent raw OHLCV validation: 15m/30m/1h counts **2,600/1,300/650**; zero duplicate timestamps, out-of-order timestamps, interval gaps or invalid OHLCV/negative volume. Reconstructed 30m candles from 15m: **1,300 groups, zero mismatches**. Reconstructed 1h: **649 complete groups, two partial boundary groups, zero mismatches** against the 650 hourly records. Historical-only data remains excluded from forward observations.

Capture #598 Classic Macro-Off forward observation: 15m bull/bear **6/0**, 30m **6/0**, 1h **5/1**, all threshold **5/7**. All frames had no new EMA9/21 crossover and were blocked by session/crossover gates. ADR14 **2,366.8571 USDC**, utilization **31.2228%**. No hypothetical entry or risk ladder.

## Scheduled daily paper audits and actual JSON

The complete inventory contains **34 successful main/event=schedule** `BTC paper research daily audit` runs (#7–#44). There are also 10 push-triggered executions in the historical run-number sequence; exclude them. Latest is daily #44 [51715276403](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51715276403), a genuine scheduled success. The next configured daily schedule (`28 23 * * *` UTC) had not yet occurred at this cutoff.

Downloaded and inspected actual daily #42, #43 and #44 JSON ZIPs. All three ZIP CRC tests and JSON parsing passed; SHA-256 matched artifact metadata:
- #42 artifact **17623111401**, 2,801 B, digest `e37ada7bd5fe177d8f8fbf6c737fc963097fb4e93bbe15429df41b7f6c78c4f3`.
- #43 artifact **17733556035**, 2,810 B, digest `56acdb6f179e6a01e21e9a35dd018c85f4856ee9f4224d77e37da8fad1161d9a`.
- #44 artifact **17821196732**, 2,514 B, digest `363ea2fa85e157aaec8eff6ee3d652b5481ca1f4a88cb208e2a2588e891ad951`.

Each audit read **4 records** and had **0 duplicate observations**. Ledger missing bars 15m/30m/1h: #42 **66/31/14**, #43 **67/32/14**, #44 **67/32/15**. For #44's separate 24h coverage denominator, observed **4/96, 4/48, 4/24**; missing **92/44/20**, coverage **4.17%/8.33%/16.67%**, continuous coverage false. These coverage-window missing counts differ from ledger-specific missing counts.

Trade ledger:
- #42: one hypothetical 1h LONG, one executable forward bar, TP1/TP2 touched, TP3 not touched, breakeven active; outcome **DATA_GAP**, no exit price or realized R.
- #43: one hypothetical 30m LONG, one forward bar, no targets touched; outcome **OPEN**, no exit price or realized R.
- #44: zero candidates, zero open/closed/resolved trades.

No unresolved position is counted as a win. Illustrative cost assumption remains **7 bps one-way per side**, not measured execution. All `performanceSufficient`, `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified` and `profitabilityClaimAllowed` flags remain false. #44's schedule-health window reports 4 successful captures against 192 configured opportunities using the current cron for the entire window; exact missed cron slots are explicitly unverified.

## Source and strategy preservation

Re-read the four main documents and inspected current main workflows plus `capture_public_btc.py`, `collect_forward_artifacts.py`, `forward_paper_ledger.py`, `classic_macro_off.py`, `classic_decision.py`, `adr_gate.py` and `risk_ladder.py`. Classic Macro-Off remains EMA9/21, 7 factors with 5/7 minimum, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor remains separate with NQ1! provenance gating; BTC-only Lab remains experimental. UTC Hyperliquid day/session and Pine VWAP, HTF RSI, DMI/ADX and ATR initialization parity remain unverified. No deterministic source/test defect justified a production code change.

## PR #209 CI

[Exact-head CI #51781913983](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51781913983) for PR head `c6e887081a589a4dd5acd8e6f417a7c745462689` has now completed successfully. All offline test steps passed, including syntax, offline market-data/parity tests and the no-live-alert check. PR #209 remains open and unmerged. This refresh will trigger a new exact-head CI run after its documentation commits; that new run must be checked separately.

## Next

1. Verify the CI triggered by this refresh.
2. Monitor for capture #599 and record the real gap.
3. Continue exact archive and OHLCV validation.
4. Investigate an always-on/free read-only collection path only as a separate reviewed proposal; do not change the working Pages chart or current production scheduler without testable evidence.
5. Continue independent Classic Macro-Off parity; make no profitability, Discord or live-trading claim.

# December 25, 2026 — 17:16 Manila daily-ledger cross-check

Downloaded and inspected two additional actual scheduled daily-audit artifacts, in addition to #44:
- Daily #42 [run 51237547443](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51237547443), artifact **17623111401**, 2,801 B. ZIP CRC and JSON parsing passed; SHA-256 `e37ada7bd5fe177d8f8fbf6c737fc963097fb4e93bbe15429df41b7f6c78c4f3` matched artifact metadata. Four read records, zero duplicates. Missing ledger bars 15m/30m/1h **66/31/14**; unique observed bars 4 each. One 1h LONG candidate remained unresolved as **DATA_GAP** after only one executable forward bar; TP1 and TP2 touch flags were true, TP3 false, breakeven active, no exit price and no realized/net R. This is not a closed win.
- Daily #43 [run 51500880489](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51500880489), artifact **17733556035**, 2,810 B. ZIP CRC and JSON parsing passed; SHA-256 `56acdb6f179e6a01e21e9a35dd018c85f4856ee9f4224d77e37da8fad1161d9a` matched artifact metadata. Four read records, zero duplicates. Missing ledger bars 15m/30m/1h **67/32/14**; unique observed bars 4 each. One 30m LONG candidate remained **OPEN** after one executable forward bar; no target touched, no exit price and no realized/net R.
- Both audits use the same causal-entry and stop-first OHLC assumptions and illustrative **7 bps one-way per side**. All timeframe `performanceSufficient` flags, original Viprasol verification, profitability, Discord and automatic trading flags are false. These two sparse unresolved candidates do not establish a win or profitability.
- Together with #44, the three newest inspected scheduled daily JSON archives (#42–#44) all have four read records and zero duplicate observations. #42/#43 each contain one unresolved candidate; #44 contains none. Coverage remains only 4/96 15m, 4/48 30m and 4/24 1h on #44's window; the records are too sparse to support outcome statistics.


---

# December 25, 2026 — 17:10 Manila live audit refresh

## Verified Actions inventory and provenance
- Read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md`, and `research/VERIFICATION_STATUS.md` from production `main` before source inspection. Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; its project documents still carry the December 8 checkpoint. This refresh is documentation-only on PR #209.
- Fetched all 20 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reports **1,955 total** and all **1,955 unique runs** were returned. Events: **726 schedule, 920 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,940 success, 15 failure**. All 15 failures are non-scheduled: **7 pull_request and 8 push; zero schedule failures**. This corrects the prior 12:01 checkpoint's inventory (1,948) and the intervening summaries' arithmetic. [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a November 21 **push** smoke with only two observations; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture. Push/pull_request successes are not scheduled evidence.
- **592 successful main/event=schedule captures**, run numbers #2–#598, were found across the complete inventory. Across 591 intervals: min **27.13m**, median **62.27m**, P90 **122.05m**, P95 **190.30m**, max **584.30m**; **591/591** exceed 15 minutes and **328** exceed 60 minutes. Latest intervals: #591→#592 **334.20m**, #592→#593 **250.65m**, #593→#594 **363.75m**, #594→#595 **459.17m**, #595→#596 **344.28m**, #596→#597 **249.60m**, #597→#598 **373.90m**. The 15-minute objective remains unmet.
- There are **34 successful main/event=schedule** daily audits (#7–#44; push-triggered runs #14/#16/#18/#19 and other non-schedule events are excluded). No scheduled daily-audit failure appears in the full inventory.

## Capture #598 actual archive verification
[Capture #598 / run 51740645133](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51740645133) is main/event=schedule/conclusion=success, created 2026-12-25 06:35:39 UTC / 14:35:39 Manila, on production SHA above. Downloaded all four actual ZIP archives. ZIP CRC passed, JSON parsed, and locally computed SHA-256 matched GitHub artifact metadata:
- Raw candles artifact **17830724039**, **153,333 B**, SHA-256 `8413d47f6ae53ab849f441c14a9f85eb463b546b18ce8fe7d5289b912372058f`.
- Historical-only artifact **17830508857**, **4,749 B**, SHA-256 `935679aeeb75bfda682b8f6b11a060e6bce8fabedfb4cae2f82a9993c6d02568`.
- Liquidity Lab artifact **17831396014**, **722 B**, SHA-256 `fd4372e00482fb95627c79d18208f2f428800e0e3a760d0e347ec21486ae36c1`.
- Compact evidence artifact **17830423139**, **925 B**, SHA-256 `a304cf95f0b3c0340572a3f60e5164465e106af9d8e71b23ac29d49905c5df99`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**. Independent checks found unique ordered timestamps, zero interval gaps, zero invalid OHLCV and zero negative volume. Reconstructing higher timeframes from 15m found **1,300/1,300** complete 30m groups and **649 complete + 1 partial boundary** for 1h, with zero OHLCV mismatches. Historical-only data remains explicitly marked and excluded from prospective evidence.

Classic Macro-Off #598: bull/bear scores 15m **6/0**, 30m **6/0**, 1h **5/1**; no new EMA9/21 crossover. All timeframes blocked by `OUTSIDE_EU_US_SESSION` and `NO_NEW_EMA_CROSS`. ADR14 **2,366.8571 USDC**, utilization **31.2228%**. No hypothetical direction or risk ladder. Preserve EMA9/21, seven factors with 5/7 minimum, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor remains separately blocked by unverified NQ1! provenance; BTC-only Lab remains experimental.

## Daily audit #44 actual JSON and schedule-health findings
[Daily audit #44 / run 51715276403](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51715276403) is a genuine main/event=schedule/conclusion=success, created 2026-12-25 03:13:44 UTC / 11:13:44 Manila. Its actual `btc-paper-audit-51715276403` artifact **17821196732** (**2,514 B**) was downloaded. ZIP CRC passed, JSON parsed, and SHA-256 `363ea2fa85e157aaec8eff6ee3d652b5481ca1f4a88cb208e2a2588e891ad951` matched GitHub metadata.
- JSON read records **4**, duplicate observations **0**, trades array empty. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**.
- 24h expected/observed/missing: 15m **96/4/92** (4.17% coverage), 30m **48/4/44** (8.33%), 1h **24/4/20** (16.67%). Internal missing bars **67/32/15**; leading/trailing missing 15m **14/11**, 30m **6/6**, 1h **2/3**. Continuous coverage false on all timeframes.
- Fee hypothesis remains illustrative **7 bps one-way per side**, not measured execution cost. All `performanceSufficient`, `profitableStrategyVerified`, `originalViprasolVerified`, `discordEligible`, and `automaticTrading` flags are false. Four records and zero trades are not profitability evidence.
- The JSON's 24h schedule-health sub-audit records **4 successful scheduled capture runs** against **192 configured cron opportunities** (2.08% ratio), with run-creation gaps **459.17m, 344.28m, 249.60m**. It explicitly says exact missed cron slots are not verified and the current cron is applied across the whole comparison window, so this ratio is not a precise missed-slot count. Its scheduled-only run IDs are **51529949670, 51604675219, 51659292892, 51693230416**; push/manual artifacts are excluded. The daily cron remains `28 23 * * *` UTC (07:28 Manila); #44 creation was about 3h46m later. The #44 observation window ended at 03:13:56 UTC, before capture #598 at 06:35:39 UTC; do not add #598 retrospectively to #44.
- Post-rollout pilot metadata says `READY_FOR_MANUAL_EVIDENCE_REVIEW`, but only four scheduled runs and four observations were available in its 24h sample; this is not a reliability or profitability pass.

## Source, parity and safeguards
Inspected production `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, `research/classic_macro_off.py`, `research/classic_decision.py`, `research/adr_gate.py`, and `research/risk_ladder.py`. Capture cron remains best-effort `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron is `28 23 * * *` UTC. Classic Macro-Off preserves 7-factor 5/7 gates and refuses incomplete ADR history; the 8-factor Macro-On provenance gate is separate. No deterministic source/test defect justified a speculative source change. No production workflow, cron, Pages, source setting, secret, Discord permission or wallet permission changed.
- PR #209 remains open/unmerged, head `ae6642d694ff7ba2b8fbcbbe6501e0d8eaf43956`; exact-head [CI #51751855604](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51751855604) completed successfully with event=pull_request. This is PR safety CI, not scheduled market-data evidence. This audit's documentation update will trigger a new exact-head CI.
- Original Pine parity remains unverified (VWAP/session anchoring, HTF RSI/security merge, ATR warmup, DMI/ADX initialization). Profitability remains unverified. No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claims.


---

# December 25, 2026 — 12:01 Manila live audit refresh

## Verified correction and current evidence
- Production `main` remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (commit date 2026-12-07 19:32:02 UTC). Read the four required documents from main before inspecting current workflows/source. The four production documents remain at the Dec 8 checkpoint. This refresh is documentation-only on PR #209; no production source, workflow, Pages, cron, strategy setting, permission or secret changed.
- Fetched all 20 pages of the requested Actions API, deduplicating **1,948 unique runs** (GitHub total_count 1,948). Events: **725 schedule, 914 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,933 success, 15 failure**. All 15 failures are non-scheduled: 7 pull_request and 8 push; zero scheduled failures. The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a **push** smoke with two observations only; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine main/event=schedule capture. Push and pull_request runs are excluded from scheduled evidence.
- **591** successful main/event=schedule capture runs (#2–#597) appear across the complete 1,948-run inventory. Latest [#597 / 51693230416](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51693230416) is main/event=schedule/success, created 2026-12-25 00:21:45 UTC / 08:21:45 Manila. At 12:01 Manila it was about **3h39m** old; no #598 appeared in the current inventory. Latest #596→#597 creation gap was **249.60 minutes**. The 15-minute collection objective remains unmet. In the newest 1,000-run window, 272 successful scheduled captures (#326–#597) produced 271 intervals: min 27.13m, median 68.42m, P90 203m, P95 320.85m, max 584.30m; all 271 exceeded 15m. These recent-window statistics are not substituted for a full-history interval distribution.
- Downloaded actual #597 raw candle ZIP (artifact **17811883213**, 153,370 B) and compact evidence ZIP (artifact **17811564684**, 962 B). ZIP CRC passed; JSON parsed; raw archive SHA-256 `eb31505abebb68fd3b912ca5bf00fe1b5de3e8c371d4ded4b39989e7dc3d9bfc` and compact evidence SHA-256 `47f01a09f8d57c06a2f4de230b3fa764f437dbd65d4a780cf9c74fbe7eb5f65f` matched GitHub artifact metadata. (The #597 artifact listing also contains historical-only ID 17811997451, 4,726 B, digest `735eb71df1f0c6f69a9bec52df36ea1b496163d5ea556d945fce6788c8c0a56e`, and Liquidity Lab ID 17812057312, 724 B, digest `2edff30115d1ac84d0b911cccbf24a2d4854345fb7a58c4a4b3f44a003329bff`; those two were listed by metadata in this audit, not re-downloaded here.)
- Raw #597 closed bars: 15m/30m/1h **2,600/1,300/650**; each has unique timestamps, zero interval gaps, and zero invalid OHLCV/negative volume. Historical-only recovery is excluded from prospective evidence. Capture workflow runs code compilation, unit tests, public closed-candle collection, seven-factor evaluation, forward evidence and isolated Lab outputs. Capture #597's Classic Macro-Off scores are bull **5/7** and bear **1/7** on all three timeframes, but no new EMA9/21 crossover. 15m blocks on `OUTSIDE_EU_US_SESSION` and `NO_NEW_EMA_CROSS`; 30m/1h additionally block on `ADR_EXHAUSTED` (ADR14 2,419.0714 USDC, 125.2547% used). 15m ADR14 2,366.8571 USDC, 5.7883% used. No hypothetical direction or ladder. Preserve EMA9/21, seven factors/5-of-7, ADR14, ATR14×1.5 and 1R/2R/3R.
- **Important correction to the 09:59 checkpoint:** scheduled daily audit **#44 DOES exist**. [Run #51715276403](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51715276403) is main/event=schedule/conclusion=success, created 2026-12-25 03:13:44 UTC / **11:13:44 Manila**. This is a delayed successful schedule execution, not a missing run or failure. Its actual artifact `btc-paper-audit-51715276403`, artifact **17821196732**, 2,514 B, was downloaded. ZIP CRC passed, JSON parsed, and SHA-256 `363ea2fa85e157aaec8eff6ee3d652b5481ca1f4a88cb208e2a2588e891ad951` matched GitHub metadata.
- Daily #44 JSON reports **4 read records**, **0 duplicate observations**, no trades array entries, and zero hypothetical candidates/open/unresolved/resolved trades. 24h unique observed bars: 15m **4/96** (92 unobserved, 4.17% coverage), 30m **4/48** (44 unobserved, 8.33%), 1h **4/24** (20 unobserved, 16.67%). Internal missing bars are **67/32/15**; coverage is not continuous. Fees remain an illustrative **7 bps one-way per side**, not measured execution cost. All performanceSufficient, profitableStrategyVerified, originalViprasolVerified, Discord and automaticTrading flags are false. Four records and zero trades are not profitability evidence.
- Daily #44's schedule-health JSON records 4 successful scheduled captures versus 192 configured cron opportunities (2.08% run/opportunity ratio), run-creation gaps 459.17m, 344.28m and 249.60m; exact missed cron slots are explicitly unverified. Its 24h prospective collector uses four scheduled run IDs only and excludes push/manual artifacts. The configured daily cron remains `28 23 * * *` UTC (07:28 Manila); #44 arrived about 3h46m after that scheduled time.
- PR #209 remains open/unmerged at head `e194b22a0921852284ca5555b604cd58a9245b12`; exact-head research safety run [#51713789518](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51713789518) passed with event=pull_request. This is CI, not scheduled market-data evidence. Macro-On eight-factor remains separately provenance-gated; BTC-only Lab remains experimental. Original Pine parity and profitability remain unverified.

## Next
- Verify capture #598 when it appears and verify its actual archives.
- Continue investigating a dependable no-cost 15-minute collector; do not infer exact missed cron slots from run/opportunity ratios.
- Continue independent Classic Macro-Off parity tests, especially VWAP/session anchoring, lower-timeframe security alignment, ATR warmup and DMI/ADX initialization. Preserve Macro-On and Lab separation.
- No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading, production scheduler changes or profitability claims.
  
---

# December 25, 2026 — 09:59 Manila live audit refresh

## Verified delta
- Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; current source/workflows inspected. No production source, Pages, cron, strategy settings, secrets, Discord or wallet permissions changed.
- Retrieved all 20 pages of the Actions API: **1,943 unique runs** (GitHub total_count 1,943). Events: **722 schedule, 912 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,928 success, 15 failure**. All 15 failures are non-scheduled (7 PR, 8 push); zero scheduled failures. [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push smoke with two observations; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.
- **591** successful main/event=schedule captures (#2–#597). Latest [#597 / 51693230416](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51693230416) created 2026-12-25 00:21:45 UTC / 08:21:45 Manila; age at 09:59:51 Manila was **98m06s**. #596→#597 gap **249.60m**. All **590/590** capture intervals exceed 15m. Prior interval distribution through #596: min 27.13m, median 61.93m, P90 119.93m, P95 181.95m, max 584.30m. 15-minute cadence remains unmet.
- Downloaded all four actual #597 ZIPs. ZIP CRC passed, JSON parsed, independently calculated archive SHA-256 matched GitHub artifact digests: raw 153,370 B / `eb31505abebb68fd3b912ca5bf00fe1b5de3e8c371d4ded4b39989e7dc3d9bfc`; historical-only 4,726 B / `735eb71df1f0c6f69a9bec52df36ea1b496163d5ea556d945fce6788c8c0a56e`; Liquidity Lab 724 B / `2edff30115d1ac84d0b911cccbf24a2d4854345fb7a58c4a4b3f44a003329bff`; compact evidence 962 B / `47f01a09f8d57c06a2f4de230b3fa764f437dbd65d4a780cf9c74fbe7eb5f65f`. All four CRC checks passed; JSON parsed; ZIP SHA-256 matched metadata.
- Raw #597 candles: 15m/30m/1h **2,600/1,300/650**, ordered unique timestamps, zero interval gaps, zero invalid OHLCV or negative volume. Historical-only archive is explicitly excluded from prospective evidence. All 16 capture job steps succeeded.
- #597 Classic Macro-Off: bull score **5/7 on all three timeframes**, bear score 1/7; no new EMA9/21 crossover. 15m blocked by `OUTSIDE_EU_US_SESSION` and `NO_NEW_EMA_CROSS`; 30m/1h additionally `ADR_EXHAUSTED` (ADR14 2,419.0714 USDC, 125.2547% used). 15m ADR14 2,366.8571 USDC, 5.7883% used. No direction/risk ladder. Baseline unchanged: EMA9/21, 7 factors/5-of-7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and BTC-only Lab remain separate; original Pine parity remains false.
- **33** successful main/event=schedule daily audits (#7–#43); latest [#43 / 51500880489](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51500880489). No #44 appears in the current full inventory; configured 07:28 Manila opportunity has passed. Treat this as delayed/missing schedule evidence, not a failed execution. Actual #43 JSON archive (2,810 B) re-downloaded; ZIP CRC, JSON and SHA-256 pass (digest `56acdb6f179e6a01e21e9a35dd018c85f4856ee9f4224d77e37da8fad1161d9a`). It reports 4 read records, 0 duplicate observations; 24h coverage 15m 4/96 (92 missing), 30m 4/48 (44 missing), 1h 4/24 (20 missing); internal missing 67/32/14. One 30m LONG remains OPEN after one forward bar; no resolved/closed trades. Illustrative fee assumption 7 bps one-way per side, not measured. All performance-sufficiency, original parity, profitability, Discord and automatic-trading flags false.
- Latest PR #209 head `6009d444e637326c251d4747bbcc13beb0d08c9c`; exact-head safety CI [#51698337680](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51698337680) passed (pull_request event, not market-data evidence). PR remains open/unmerged.

## Next
- Verify the next scheduled capture and daily audit; investigate why daily #44 is absent.
- Continue a no-cost dependable 15-minute collection architecture investigation without speculative production cron changes.
- Continue independent Classic Macro-Off Pine parity; keep Macro-On and Lab separate. No profitability claim from sparse samples or zero closed trades.

---

# December 25, 2026 — 08:59 Manila live audit refresh

## Verified new progress
- Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. All four required main documents, both production workflows and Classic Macro-Off source were inspected. This refresh is documentation-only on PR #209; no production source, workflow, Pages, cron, strategy setting, permission or secret changed.
- Retrieved all 20 pages of Actions API and deduplicated **1,942 unique runs**. Event totals: **722 schedule, 911 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,927 success, 15 failure**. The 15 failures remain non-scheduled (7 pull_request, 8 push); no scheduled failure. #44898036259 remains a push smoke with two observations; #44897289838 is first genuine scheduled capture.
- **591** successful main/event=schedule captures (#2–#597). New latest [#597 / 51693230416](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51693230416) was created 2026-12-25 00:21:45 UTC / 08:21:45 Manila; at 08:59:51 Manila it was 38m06s old. #596→#597 gap **249.60m**. Prior 589-interval distribution: min 27.13m, median 61.93m, P90 119.93m, P95 181.95m, max 584.30m; all prior intervals exceeded 15m. New interval also exceeds 15m. No evidence the 15-minute objective is met.
- Downloaded all four actual #597 ZIPs. ZIP CRC passed, all JSON parsed, independently calculated SHA-256 matched GitHub artifact digest: raw 153,370 B / `eb31505abebb68fd3b912ca5bf00fe1b5de3e8c371d4ded4b39989e7dc3d9bfc`; historical-only 4,726 B / `735eb71df1f0c6f69a9bec52df36ea1b496163d5ea556d945fce6788c8c0a56e`; Liquidity Lab 724 B / `2edff30115d1ac84d0b911cccbf24a2d4854345fb7a58c4a4b3f44a003329bff`; compact evidence 962 B / `47f01a09f8d57c06a2f4de230b3fa764f437dbd65d4a780cf9c74fbe7eb5f65f`. All 16 capture job steps succeeded.
- Raw #597 candles: 15m/30m/1h **2,600/1,300/650**; unique ordered timestamps, zero duplicate timestamps, zero interval gaps, zero invalid OHLCV/negative volume. Historical-only archive remains excluded from forward observations.
- #597 Classic Macro-Off: score 5/7 bull on each timeframe, but no new EMA9/21 crossover. 15m blocked OUTSIDE_EU_US_SESSION and NO_NEW_EMA_CROSS; 30m/1h additionally ADR_EXHAUSTED (ADR14 2,419.0714 USDC, 125.2547% used). 15m ADR14 2,366.8571 USDC, 5.7883% used. No direction or risk ladder. Baseline unchanged: EMA9/21, 7 factors/5-of-7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and BTC-only experimental Lab remain separate. Original Pine parity remains unverified.
- **33** successful main/event=schedule daily audits (#7–#43); latest remains [#43 / 51500880489](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51500880489). Daily #44 was not present by 08:59 Manila, about 91 minutes after configured 07:28 Manila schedule; treat as delayed/missing scheduled opportunity, not a failed run. Re-downloaded actual #43 JSON archive (2,810 B); CRC/JSON/SHA-256 all pass, digest `56acdb6f179e6a01e21e9a35dd018c85f4856ee9f4224d77e37da8fad1161d9a`. It reports 4 records, 0 duplicates; 24h coverage 15m 4/96 (92 missing), 30m 4/48 (44 missing), 1h 4/24 (20 missing); internal missing 67/32/14. One 30m LONG remains OPEN after one forward bar; no closed trades. Illustrative fee assumption 7 bps one-way per side, not measured. All performance sufficiency, original parity, profitability, Discord and automatic-trading flags false.
- Latest PR #209 exact-head safety CI [#51690649387](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51690649387) **passed** for preceding head `3416f0b145304265b7fe0522a4a65fc2418506d6`. This is pull_request CI, not scheduled market-data evidence. New documentation commits below will require new exact-head CI.

## Next work
- Investigate missed/delayed daily #44 and persistent GitHub schedule latency; do not claim exact missed cron slots from run-to-opportunity ratios.
- Investigate dependable no-cost collection architecture without speculative changes to production cron.
- Continue independent original Pine parity testing; keep Macro-Off, Macro-On and Lab separate. No profitability claim from sparse samples or zero closed trades.

---

# December 25, 2026 — 07:59 Manila live audit refresh

## Verified current state
- Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (2026-12-07 19:32:02 UTC). Main's four durable documents remain at the Dec 8 checkpoint. This refresh is committed only to the existing documentation PR #209 branch; no production code/workflow/Pages/settings/permissions changed.
- Retrieved all 20 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: **1,940 unique runs**. Event counts: **721 schedule, 910 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,925 success, 15 failure**. All 15 failures are non-scheduled: **7 pull_request, 8 push**; no scheduled failure in the 20-page inventory. Historical [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke (two observations), not schedule evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains first genuine scheduled capture.
- Successful main/event=schedule capture remains **590 runs (#2–#596)**. Latest [#596 / 51659292892](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51659292892) was created Dec 24 20:12:09 UTC / Dec 25 04:12:09 Manila; at 07:59:50 Manila it was **3h47m41s old**. No #597 in the fresh inventory. #595→#596 gap **344.28m**. Across 589 intervals: min **27.13m**, median **61.93m**, P90 **119.93m**, P95 **181.95m**, max **584.30m**; **589/589** exceed 15m, **326** exceed 60m. The 15-minute objective remains unmet despite zero scheduled failures.
- Downloaded the four actual #596 ZIP archives via the GitHub artifact download endpoint. ZIP CRC and JSON parsing passed; actual archive SHA-256 matched artifact metadata: raw 153,200 B / `2c1bbea6b29c54835e80b7811a82ba3c5594301f1290b5934884e6b6ca30240a`; compact 910 B / `926e1d6f541fc76909285abf6d2c0927d49555daef86965ed9f6954a7c6458b1`; historical-only 4,704 B / `7ed44c5e108bcc5efe2f3878eb32332d896668a75d98edbf40552e3802969efa`; Lab 705 B / `7896a1099f4c8ce57761633d04be6bc71b1367ff7bbaea6afc9dd8c7c15182b3`.
- Raw closed candle checks: 15m/30m/1h **2,600/1,300/650**; zero duplicate timestamps, ordering defects, interval gaps or invalid OHLCV/negative volume. Historical-only archive remains explicitly separate and excluded from prospective evidence.
- Actual #596 Classic Macro-Off forward evidence: ADR14 **2,419.0714 USDC**, utilization **125.2547%**; 15m bull/bear **0/6**, 30m **1/5**, 1h **3/3**; no raw EMA9/21 crossover on any timeframe. All three blocked by `ADR_EXHAUSTED` and `NO_NEW_EMA_CROSS`; no hypothetical direction or ladder.
- Daily paper audit: **33 successful main/event=schedule executions (#7–#43)**, no scheduled failures. Latest [#43 / 51500880489](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51500880489), created Dec 24 03:29:59 UTC. The next configured schedule at Dec 24 23:28 UTC / Dec 25 07:28 Manila has **no #44 run by 07:59:50 Manila**; treat as a missed/delayed scheduled opportunity, not as a failed execution. The workflow cron remains `28 23 * * *` UTC.
- Downloaded actual `btc-paper-audit-51500880489` ZIP, artifact **17733556035**, 2,810 B; CRC passed, JSON parsed, SHA-256 `56acdb6f179e6a01e21e9a35dd018c85f4856ee9f4224d77e37da8fad1161d9a` matched GitHub metadata. JSON: **4 read records**, **0 duplicate observations**; 24h coverage 15m **4/96** (92 missing), 30m **4/48** (44 missing), 1h **4/24** (20 missing); internal missing **67/32/14**; continuous coverage false. Schedule reliability subreport saw 4 scheduled runs vs 192 configured cron opportunities (2.08% run/opportunity ratio); exact missed cron slots are not verified.
- Hypothetical ledger: one **OPEN 30m LONG**, entry **47,052**, stop **46,628.6414**, targets **47,475.3586 / 47,898.7172 / 48,322.0758**; one forward bar, none hit, no exit, zero resolved/closed. Other timeframes have zero candidates. Cost remains illustrative **7 bps one-way per side**, not measured execution. All performance sufficiency, original parity, profitability, Discord and automatic-trading flags false. Four observations/one open trade are not profitability evidence.
- Main source confirms Classic Macro-Off is EMA9/21, seven factors, 5/7 minimum, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor remains separate and NQ1! provenance-gated; BTC-only Lab remains experimental. Pine parity remains unverified. Capture #596 and daily #43 test/collection/upload steps all passed; no deterministic code/test failure warranted a speculative repair.
- PR #209 remains open/unmerged, branch `audit/2026-12-20-capture576-daily39`, head `1c80f8e6f91af0454e75bdc28e9c07b92157e9f1`. Exact-head safety CI [#51682856772](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51682856772) passed; it is pull_request CI, not scheduled market evidence.

## Next
Verify capture #597 and daily audit #44 if they appear; investigate the unreliable Actions schedule/coverage without changing production cron speculatively; continue independent original Pine parity checks. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


---

# PROJECT_STATE — December 25, 2026 06:59 Manila audit

## Verified delta since 00:59 checkpoint
- Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (committed 2026-12-07 19:32:02 UTC). No production source, workflow, Pages, settings or permissions changed.
- Re-fetched all 20 pages of `actions/runs?per_page=100`: GitHub total_count **1,939**, 1,939 unique IDs. Events: **721 schedule, 909 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,924 success, 15 failure**. Failures remain non-scheduled: **7 PR, 8 push, 0 schedule**.
- Scheduled main capture successes: **590** (#2–#596); scheduled main daily audits: **33** (#7–#43). #44898036259 is push smoke; #44897289838 remains first genuine scheduled capture.
- Capture interval distribution across 589 intervals: min **27.13m**, median **61.93m**, P90 **119.62m**, P95 **173.93m**, max **584.30m**; **589/589** exceed 15m and **326** exceed 60m. Latest #596 / [51659292892](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51659292892) created 2026-12-24 20:12:09 UTC / Dec 25 04:12:09 Manila; at 06:59:50 Manila it was **2h47m41s** old. No later scheduled capture.
- #596 four actual archives independently downloaded. ZIP CRC, JSON parsing and SHA-256 vs GitHub artifact digest passed:
  - Raw candles ID 17797074258, 153,200 B, `2c1bbea6b29c54835e80b7811a82ba3c5594301f1290b5934884e6b6ca30240a`.
  - Compact evidence ID 17798521224, 910 B, `926e1d6f541fc76909285abf6d2c0927d49555daef86965ed9f6954a7c6458b1`.
  - Historical-only ID 17797654570, 4,704 B, `7ed44c5e108bcc5efe2f3878eb32332d896668a75d98edbf40552e3802969efa`.
  - Liquidity Lab ID 17797968337, 705 B, `7896a1099f4c8ce57761633d04be6bc71b1367ff7bbaea6afc9dd8c7c15182b3`.
- Raw candles 15m/30m/1h **2,600/1,300/650**; timestamp order/uniqueness pass, zero interval gaps, invalid OHLCV or negative volume. Cross-timeframe reconstruction: 1,300 complete 30m groups and 650 complete 1h groups, zero mismatches. Historical-only remains excluded from forward evidence.
- #596 Classic Macro-Off: ADR14 **2,419.0714 USDC**, used **125.2547%**. Bull/bear 15m **0/6**, 30m **1/5**, 1h **3/3**. All three blocked by `ADR_EXHAUSTED` and `NO_NEW_EMA_CROSS`; no direction/risk ladder. Seven-factor Macro-Off remains distinct from eight-factor Macro-On and BTC-only experimental Lab.
- Latest actual daily #43 / [51500880489](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51500880489), artifact 17733556035, 2,810 B; ZIP CRC, JSON and SHA-256 matched GitHub digest `56acdb6f179e6a01e21e9a35dd018c85f4856ee9f4224d77e37da8fad1161d9a`. JSON: **4 records, 0 duplicates**. 24h expected/observed/missing: 15m **96/4/92**, 30m **48/4/44**, 1h **24/4/20**; internal missing **67/32/14**; coverage discontinuous. One 30m LONG remains OPEN after one forward bar: entry 47,052; stop 46,628.6414; targets 47,475.3586 / 47,898.7172 / 48,322.0758; no exit, no target, no realized R. 15m/1h no candidates. Illustrative fee **7 bps one-way per side**. All performance, parity, profitability, Discord and automatic-trading flags false.
- Daily #44 is not yet due at cutoff; configured `28 23 * * *` UTC = Dec 25 07:28 Manila.
- Current PR #209 head `a31e5a648e20ce1ce94fc2401fe2bff15a359ee7`; exact-head CI [#51674678543](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51674678543) succeeded (pull_request event, not scheduled research).
- Current production workflows retain best-effort capture cron `7,12,22,27,37,42,52,57 * * * *` UTC and daily audit cron `28 23 * * *` UTC. No deterministic source/test failure found; no speculative repair. Classic settings remain EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Pine parity and profitability remain unverified.
- Next: verify capture #597 and daily #44 when due; investigate reliable no-cost 15-minute collection without altering production schedule; continue independent Pine parity work. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.

---

# PROJECT_STATE — December 25, 2026 audit

## Production baseline
- Repository: https://github.com/Elikers/hyperliquid-btc-dashboard
- Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (unchanged; Pages must remain working).
- Documentation PR: [#209](https://github.com/Elikers/hyperliquid-btc-dashboard/pull/209), branch `audit/2026-12-20-capture576-daily39`, open and unmerged.
- Latest exact-head PR safety CI: [#51666292202](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51666292202), event=pull_request, all offline tests and safety checks passed for head `f2617efcce2322355f222c9a546ae5934d6d40e7`.
- The earlier long-form QA log is preserved in repository history and prior QA reports. This file is the current compact handoff state.

## Actions inventory (complete API pagination)
Fetched all 20 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100` (page 1–20): **1,937 unique runs**, equal to GitHub total_count.
- Events: **721 schedule, 907 pull_request, 307 push, 2 workflow_dispatch**.
- Outcomes: **1,922 success, 15 failure**.
- All 15 failures are non-scheduled: 7 pull_request and 8 push; zero scheduled failures in the returned complete inventory.
- [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259), Nov 21, is a **push** smoke, not scheduled evidence; its audit artifact contains only 2 observations and zero candidates. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

## Capture workflow
- Workflow: `.github/workflows/btc-forward-capture.yml`; cron `7,12,22,27,37,42,52,57 * * * *` UTC; best-effort GitHub Actions, not a 15-minute service.
- Successful main/event=schedule captures: **590**, run #2 through #596; 589 intervals.
- Gap distribution (minutes): min **27.13**, median **61.93**, P90 **119.93**, P95 **181.95**, max **584.30**. All 589/589 intervals exceed 15 minutes; 326 exceed 60 minutes.
- Latest: [#596 / 51659292892](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51659292892), main/event=schedule, success, created 2026-12-24 20:12:09 UTC. No later capture in the complete inventory.
- Four #596 artifacts were downloaded and independently verified. ZIP CRC and JSON parsing passed; archive SHA-256 matched GitHub artifact digest:
  - Raw candles, ID 17797074258, 153,200 B, `2c1bbea6b29c54835e80b7811a82ba3c5594301f1290b5934884e6b6ca30240a`.
  - Compact evidence, ID 17798521224, 910 B, `926e1d6f541fc76909285abf6d2c0927d49555daef86965ed9f6954a7c6458b1`.
  - Historical-only, ID 17797654570, 4,704 B, `7ed44c5e108bcc5efe2f3878eb32332d896668a75d98edbf40552e3802969efa`.
  - Liquidity Lab, ID 17797968337, 705 B, `7896a1099f4c8ce57761633d04be6bc71b1367ff7bbaea6afc9dd8c7c15182b3`.
- Raw 15m/30m/1h bars: **2,600 / 1,300 / 650**. Ordered unique timestamps, zero interval gaps, zero invalid OHLCV/negative volume. Historical-only archive remains excluded from prospective evidence.
- #596 Macro-Off output: ADR14 **2,419.0714 USDC**, utilization **125.2547%**. Scores: 15m bull/bear 0/6, 30m 1/5, 1h 3/3. All blocked by `ADR_EXHAUSTED` and `NO_NEW_EMA_CROSS`; no hypothetical direction or risk ladder.

## Daily paper audit
- Workflow: `.github/workflows/btc-paper-audit.yml`; cron `28 23 * * *` UTC.
- **33 successful main/event=schedule** daily audits (#7–#43); no scheduled failure. Latest [#43 / 51500880489](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51500880489).
- Actual `btc-paper-audit-51500880489` archive, artifact ID 17733556035, 2,810 B; ZIP CRC and JSON passed; SHA-256 matched digest `56acdb6f179e6a01e21e9a35dd018c85f4856ee9f4224d77e37da8fad1161d9a`.
- Read records **4**, duplicate observations **0**. 24h expected/observed/missing: 15m **96/4/92**, 30m **48/4/44**, 1h **24/4/20**; coverage **4.17% / 8.33% / 16.67%**. Internal missing bars **67/32/14**; continuous coverage false.
- Ledger: one hypothetical 30m LONG **OPEN**, entry 47,052; stop 46,628.6414; targets 47,475.3586 / 47,898.7172 / 48,322.0758; one forward bar, no target hit, no exit, zero resolved trades. 15m/1h candidates zero.
- Cost assumption: **7 bps one-way per side**, illustrative only, not measured fills. `performanceSufficient`, `originalViprasolVerified`, `profitableStrategyVerified`, `discordEligible`, `automaticTrading`, and `profitabilityClaimAllowed` all false.
- Two observations in the Nov 21 push smoke, four records in daily #43, or zero closed trades are not evidence of profitability.

## Strategy boundaries and safeguards
- Independent original Viprasol Classic Macro-Off research: EMA9/21 crossover; 7 factors, minimum 5/7; ADR14; ATR14 × 1.5; 1R/2R/3R.
- Macro-On eight-factor remains separate and gated by verified NQ1! provenance. BTC-only experimental Lab remains separate.
- Original Pine parity is **unverified**: VWAP/session and ADR anchoring, lower-timeframe security alignment, DMI/ADX initialization and ATR warmup remain open.
- No production source, scheduler, Pages chart, settings, permissions or trading workflow changed in this audit.
- No paid feeds, secrets, live Discord trade alerts, wallet orders, automatic trading or profitability claims.

## Next actions
1. Investigate the large gap between GitHub schedule opportunities and actual capture starts; cron is best-effort and all observed intervals miss 15 minutes.
2. Verify the next genuine scheduled capture and daily audit, including actual archive contents and provenance.
3. Continue independent Classic Macro-Off parity tests without modifying the Macro-On or Lab paths.
4. Require long, continuous, causal, fee-aware prospective evidence before performance claims.


---

# December 25, 2026 — 10:00 Manila live GitHub audit correction

## Freshly verified state
- Re-read production-main PROJECT_STATE.md, DECISIONS.md, HANDOFF.md and research/VERIFICATION_STATUS.md before inspection. Production-main durable docs are still at the December 8 checkpoint; newer December 25 QA notes are on this open PR branch, not merged to main. Main remains 759bf4d563b9e8b079cff65b416ad4d3a75213e1.
- Re-fetched all 20 pages of actions/runs?per_page=100: GitHub total_count 1,944, all 1,944 returned. Events: 722 schedule, 913 pull_request, 307 push, 2 workflow_dispatch. Outcomes: 1,929 success, 15 failure. All 15 failures are non-scheduled: 7 pull_request, 8 push; all 722 scheduled runs completed successfully. This supersedes the prior 1,943/1,928 checkpoint.
- 591 successful main/event=schedule captures through #597; first genuine scheduled capture remains https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838. November 21 #44898036259 remains a push smoke, not schedule evidence. Latest #597 / 51693230416 is main/event=schedule/success, created 2026-12-25 00:21:45 UTC / 08:21:45 Manila. At 10:00 Manila it is 98m15s old. #596→#597 gap 249.60 minutes. Latest 119 measured intervals (#478–#597): min 27.13m, median 67.67m, max 584.30m; 119/119 exceed 15m. Prior checkpoint recorded 590/590 intervals exceeding 15m. 15-minute cadence remains unmet.
- Downloaded all four actual #597 ZIP archives and independently tested ZIP CRC, JSON parsing and SHA-256 against GitHub artifact digests. All passed: raw candles 153,370 B, SHA256 eb31505abebb68fd3b912ca5bf00fe1b5de3e8c371d4ded4b39989e7dc3d9bfc; historical-only 4,726 B, 735eb71df1f0c6f69a9bec52df36ea1b496163d5ea556d945fce6788c8c0a56e; Liquidity Lab 724 B, 2edff30115d1ac84d0b911cccbf24a2d4854345fb7a58c4a4b3f44a003329bff; compact evidence 962 B, 47f01a09f8d57c06a2f4de230b3fa764f437dbd65d4a780cf9c74fbe7eb5f65f.
- Raw #597 candle validation: 15m/30m/1h 2,600/1,300/650; timestamps ordered and unique; zero interval gaps, duplicate timestamps or invalid OHLCV/negative volume. Cross-timeframe reconstruction: 30m 1,299 complete + 1 partial/non-overlap, 1h 649 complete + 1 partial/non-overlap, zero mismatches. Historical-only data excluded from forward observations. All 16 capture job steps passed.
- #597 Classic Macro-Off is 5/7 bullish and 1/7 bearish on all three timeframes, but has no new EMA9/21 crossover. 15m blocked by OUTSIDE_EU_US_SESSION and NO_NEW_EMA_CROSS; 30m/1h also by ADR_EXHAUSTED (ADR14 2,419.0714 USDC, 125.2547% used). 15m ADR14 2,366.8571 USDC, 5.7883% used. No hypothetical direction or risk ladder. Baseline remains EMA9/21, 7 factors/5-of-7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and BTC-only Lab remain separate; Pine parity unverified.
- 33 successful main/event=schedule daily audits (#7–#43); latest #43 / 51500880489, created Dec 24 03:29:59 UTC. No #44 appears in the complete inventory; its configured 23:28 UTC / 07:28 Manila opportunity on Dec 25 is not represented by a scheduled run. Treat as missing/delayed schedule evidence, not a failed execution.
- Re-downloaded actual #43 btc-paper-audit-51500880489 ZIP (2,810 B); ZIP CRC, JSON parse and SHA-256 pass; digest 56acdb6f179e6a01e21e9a35dd018c85f4856ee9f4224d77e37da8fad1161d9a. JSON: 4 read records, 0 duplicates. 24h coverage 15m 4/96 (92 missing), 30m 4/48 (44 missing), 1h 4/24 (20 missing); internal missing bars 67/32/14. One 30m LONG remains OPEN after one forward bar; no closed/resolved trades. 7 bps one-way-per-side fee remains illustrative, not measured. All performance-sufficiency, profitability, original parity, Discord and automatic-trading flags false. Tiny sample and zero closed trades are not evidence of profitability.
- Source/workflows re-read on main. Capture cron remains 7,12,22,27,37,42,52,57 * * * * UTC, best-effort; daily audit cron remains 28 23 * * * UTC. Macro-Off implementation and separate Macro-On/Lab safeguards unchanged. No deterministic code/test failure found; no production code, cron, Pages, source settings, secrets or trading permissions changed.
- PR #209 remains open/unmerged. Exact-head pull_request safety CI for prior head 24e05ae447435fbac22020b50d4677c1cfcedd13 passed in #51706070207. This is CI evidence, not scheduled capture. This audit note is a new documentation commit and requires its own exact-head CI.

## Next
- Investigate missing/delayed daily #44 and confirm its next actual scheduled execution.
- Verify capture #598 and its four actual archives when present.
- Continue no-cost collection architecture investigation without speculative production cron changes.
- Continue independent Classic Macro-Off Pine parity tests; preserve separate Macro-On eight-factor and experimental Lab.
- No profitability claim, live Discord, wallet orders or automated trading until separate verification and explicit approval.


---

# December 25, 2026 — post-daily-#44 GitHub audit

## Current repository and Actions snapshot
- Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; no production source, workflow, Pages, strategy setting, permission or secret was changed. Four requested main documents were read before inspection. Main's durable docs remain at the older December 8 checkpoint; this refresh is on the existing open PR #209 branch only.
- Fetched all 20 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: GitHub total **1,949**, all 1,949 unique. Event counts: **725 schedule, 915 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,934 success, 15 failure**. All 15 failures are non-scheduled (**7 pull_request, 8 push; zero schedule failures**). The Nov 21 run #44898036259 is a **push** smoke with only two observations; it is not scheduled evidence. First genuine scheduled capture remains #44897289838.

## Capture cadence and latest verified archive
- There are **591 successful main/event=schedule** `Capture BTC research candles` runs, #2 through #597. Across 590 intervals: min **27.13m**, median **62.27m**, P90 **119.93m**, P95 **190.13m**, max **584.30m**; **590/590** exceed 15 minutes and **327** exceed 60 minutes. Latest #596→#597 interval is **249.60m**. Latest successful capture remains [#597 / 51693230416](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51693230416), main/event=schedule, created 2026-12-25 00:21:45 UTC. No #598 appears in the complete inventory. The 15-minute target remains unmet; GitHub cron is best-effort.
- Downloaded actual raw archive `btc-research-candles-51693230416`, artifact **17811883213**, **153,370 B**. ZIP CRC passed; SHA-256 **eb31505abebb68fd3b912ca5bf00fe1b5de3e8c371d4ded4b39989e7dc3d9bfc** matches GitHub metadata. 15m/30m/1h closed bars **2,600/1,300/650**; unique and ordered timestamps, zero interval gaps, zero invalid OHLCV and negative volume. Cross-timeframe aggregation: 30m **1,299 complete + 1 partial**, 1h **649 complete + 1 partial**, zero OHLCV mismatches. Other three capture archives remain listed in GitHub metadata; this refresh independently redownloaded the raw archive only.

## Daily paper audit #44 — delayed but real scheduled execution
- Correct the prior missing-run concern: [daily #44 / 51715276403](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51715276403) is a completed successful **main/event=schedule** run, created 2026-12-25 03:13:44 UTC / **11:13:44 Manila**. Configured cron is 23:28 UTC / 07:28 Manila, so this execution was approximately **3h45m44s late**. This is a delayed schedule execution, not a failed workflow.
- Inventory contains **34 successful main/event=schedule** daily audits (#7–#44); run numbers #14, #16, #18 and #19 are absent from the scheduled series and are not to be inferred from nearby push runs. There are zero scheduled failures across the returned inventory.
- Downloaded actual `btc-paper-audit-51715276403` ZIP, artifact **17821196732**, **2,514 B**. ZIP CRC passed, JSON parsed, SHA-256 **363ea2fa85e157aaec8eff6ee3d652b5481ca1f4a88cb208e2a2588e891ad951** matches GitHub metadata. JSON member is **10,533 B**.
- Daily JSON: **4 read records**, **0 duplicate observations**. 24h expected/observed/missing: 15m **96/4/92** (4.17%), 30m **48/4/44** (8.33%), 1h **24/4/20** (16.67%). Internal missing bars **67/32/15**; leading/trailing missing: 15m **14/11**, 30m **6/6**, 1h **2/3**. Continuous coverage false for all frames. Hypothetical candidates/open/unresolved/closed/resolved **0/0/0/0/0**; trades array empty. Illustrative cost remains **7 bps one-way per side**, not measured. All `performanceSufficient` flags false; `originalViprasolVerified`, `profitableStrategyVerified`, `discordEligible`, `automaticTrading` and `profitabilityClaimAllowed` false. Zero trades and four observations are not profitability evidence.
- The audit JSON reports 4 scheduled runs within its 24h window, 4 successes, 0 failures, 192 configured opportunities under the current cron, and a 2.08% run/opportunity ratio. Exact missed cron slots are explicitly unverified; this ratio is not a precise missed-slot count and can be misleading across cron changes.

## Source, parity and CI
- Re-read main capture and daily-audit workflows, `research/classic_macro_off.py`, `research/classic_decision.py` and Macro-Off tests. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit remains `28 23 * * *` UTC. Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. The source still explicitly marks Pine parity unverified; no deterministic source/test defect was established, so no production code or schedule change was made.
- PR #209 remains open and unmerged at head `653763ebb1449887eb80b458691586d968185366`. Exact-head research-safety CI [#51721210031](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51721210031) has now **passed** (pull_request event, not scheduled market-data evidence). Any subsequent documentation commit will need its own exact-head CI.
- No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. No profitability or original Pine-parity claim.

## Next
- Verify the next genuine scheduled capture and all four of its archives when present.
- Continue investigating low-cost collector reliability and the daily schedule delay without speculative production cron edits.
- Continue independent Classic Macro-Off parity tests; keep Macro-On and Lab isolated.


## December 25, 2026 — fresh connected-GitHub audit correction

### Repository and inventory
- Production main is still `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (last commit 2026-12-07 19:32:02 UTC). Main's PROJECT_STATE, DECISIONS, HANDOFF and research/VERIFICATION_STATUS were read before inspecting current source. PROJECT_STATE/HANDOFF/VERIFICATION_STATUS on main still carry the Dec 8 checkpoint; do not confuse PR-branch documentation with production-main documentation.
- Re-fetched all 20 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub total_count **1,950**, all **1,950 unique** records returned. Event totals: **725 schedule, 916 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,935 success, 15 failure**. The 15 failures are all non-scheduled: **7 pull_request and 8 push**; no scheduled failure in the complete inventory.
- The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push smoke, not schedule evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

### Scheduled capture reconciliation
- Strict filter: workflow `Capture BTC research candles`, branch `main`, event `schedule`, conclusion `success`. The 1,950-run inventory contains **596** such captures: **324** in pages 11–20 (older window) and **272** in pages 1–10 (newer window), latest **#597 / 51693230416**. This corrects earlier checkpoint totals of 591; those totals undercounted the complete run inventory. Do not add push/PR/manual runs.
- Latest scheduled capture #597 was created **2026-12-25 00:21:45 UTC / 08:21:45 Manila**. No #598 appears in the full inventory at this audit cutoff. The latest #596→#597 interval is **249.60 minutes**; the 15-minute objective is plainly unmet. Earlier independently calculated full-history intervals also showed every observed interval above 15 minutes; retain that as historical evidence, not a fresh recomputation in this checkpoint.
- Current `.github/workflows/btc-forward-capture.yml` uses eight best-effort cron opportunities `7,12,22,27,37,42,52,57 * * * *`, concurrency group `btc-public-research-capture`, 5-minute job timeout, read-only contents permission, compileall and research unit tests before public candle collection. No schedule/source change made.

### Capture #597 artifacts and candle integrity
- GitHub lists four non-expired artifacts on run #597, all attached to main SHA `759bf4d...`: raw `btc-research-candles-51693230416` (153,370 B; artifact 17811883213; digest `eb31505abebb68fd3b912ca5bf00fe1b5de3e8c371d4ded4b39989e7dc3d9bfc`); historical-only (4,726 B; 17811997451); liquidity Lab (724 B; 17812057312); compact paper evidence (962 B; 17811564684; digest `47f01a09f8d57c06a2f4de230b3fa764f437dbd65d4a780cf9c74fbe7eb5f65f`). The previous 12:01 checkpoint downloaded and independently CRC/JSON/SHA-256 verified all four. This audit rechecked GitHub artifact metadata, not a new ZIP download.
- Previously verified raw candle counts remain 15m/30m/1h **2,600/1,300/650**, zero duplicate timestamps, interval gaps or invalid OHLCV; cross-timeframe aggregation had zero mismatches. Historical-only recovery remains excluded from prospective evidence.

### Scheduled daily paper audit reconciliation
- Strict filter: `BTC paper research daily audit`, main, event=schedule, success. The complete 1,950-run inventory contains **34** successful scheduled audits (#7–#44). Push-triggered runs #1–#6 are excluded; in particular [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is not a scheduled daily audit.
- Latest is **#44 / 51715276403**, created **2026-12-25 03:13:44 UTC / 11:13:44 Manila**, around **3h45m44s after** its configured 07:28 Manila cron (`28 23 * * *` UTC). It is a genuine schedule success, not a failure; the delay is a reliability issue.
- Actual artifact `btc-paper-audit-51715276403`, artifact 17821196732, 2,514 B, SHA-256 `363ea2fa85e157aaec8eff6ee3d652b5481ca1f4a88cb208e2a2588e891ad951`. Previous checkpoint downloaded and verified ZIP CRC, JSON parse and digest. JSON: 4 records per timeframe; 15m 4/96 (92 missing), 30m 4/48 (44 missing), 1h 4/24 (20 missing); internal missing bars 67/32/15; zero duplicates; no continuous coverage. Candidate/open/closed/unresolved/resolved hypothetical trades all zero; empty ledger is not performance evidence. Fee assumption remains illustrative 7 bps one-way per side. All performance sufficiency, profitability, original parity, Discord and automatic-trading flags remain false.

### Strategy, safety and next steps
- Preserve Classic Macro-Off EMA9/21 crossover, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and BTC-only experimental Lab remain separate. Pine parity and profitability remain unverified. No paid feeds, secrets, live Discord alerts, wallet orders or automated trading.
- No deterministic source/test defect was established; no code, cron, permissions, Pages or source settings changed. Next: investigate Actions scheduling delay and 15m coverage; verify next scheduled capture and archive bytes; continue independent Classic Macro-Off/Pine parity tests without conflating research signals with execution.
- PR #209 remains open/unmerged, branch `audit/2026-12-20-capture576-daily39`, head `3f9da607c995cf2a4006087db51065b25cc24b4a`; production main is unchanged. Earlier PR CI is not a scheduled data run. Re-check exact-head CI separately.

---

# December 25, 2026 — 14:35 Manila autonomous QA refresh

## Repository, documents and Actions provenance
- Read production-main PROJECT_STATE.md, DECISIONS.md, HANDOFF.md and research/VERIFICATION_STATUS.md before inspecting source and workflows. Production main remains 759bf4d563b9e8b079cff65b416ad4d3a75213e1 (2026-12-07 19:32:02 UTC). PR #209 remains open and unmerged; its head at this audit is e59102ae64e837b37a11d1955f180027d8b8c470. The PR's exact-head research-safety CI [#51736173752](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51736173752) completed successfully as pull_request; this is CI evidence, not scheduled market evidence.
- Fetched all 20 pages of the exact Actions API endpoint and deduplicated **1,953 unique runs** (GitHub total_count 1,953). Events: **726 schedule, 918 pull_request, 307 push, 2 workflow_dispatch**. Conclusions: **1,938 success, 15 failure**. All 15 failures are non-scheduled: **7 pull_request, 8 push; zero scheduled failures**. Historical reference [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a **push** smoke with only two observations; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine main/event=schedule capture. Push and pull_request successes are excluded from scheduled evidence.
- Successful main/event=schedule Capture BTC research candles: **592** (#2–#598). Latest [#598 / 51740645133](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51740645133), main SHA above, created **2026-12-25 06:35:39 UTC / 14:35:39 Manila**, success. #597→#598 creation gap: **373.90 minutes**. Across 591 intervals: minimum **27.13m**, median **62.27m**, P90 **122.05m**, P95 **190.13m**, maximum **584.30m**; **591/591** exceed 15 minutes and **328** exceed 60 minutes. Recent five gaps (oldest to newest): **363.75, 459.17, 344.28, 249.60, 373.90 minutes**. The 15-minute objective remains unmet despite zero scheduled failures; cron is best-effort.
- Successful main/event=schedule BTC paper research daily audit: **34** (#7–#44). Latest [#44 / 51715276403](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51715276403), created **2026-12-25 03:13:44 UTC / 11:13:44 Manila**, success. Configured 07:28 Manila run was approximately **3h45m44s late**. This is a delayed success, not a failure or missing run.

## Capture #598 — all four actual archives independently verified

Run #598's capture job and all 16 steps completed successfully. Downloaded all four actual ZIPs; ZIP CRC passed, JSON parsed where applicable, and computed archive SHA-256 exactly matched GitHub artifact metadata:

| Archive | Artifact ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 17830724039 | 153,333 | 8413d47f6ae53ab849f441c14a9f85eb463b546b18ce8fe7d5289b912372058f |
| Historical-only | 17830508857 | 4,749 | 935679aeeb75bfda682b8f6b11a060e6bce8fabedfb4cae2f82a9993c6d02568 |
| Liquidity Lab | 17831396014 | 722 | fd4372e00482fb95627c79d18208f2f428800e0e3a760d0e347ec21486ae36c1 |
| Compact paper evidence | 17830423139 | 925 | a304cf95f0b3c0340572a3f60e5164465e106af9d8e71b23ac29d49905c5df99 |

Raw closed candles: 15m/30m/1h **2,600/1,300/650**. Independently parsed closedCandles: all timestamps strictly ordered and unique, zero interval gaps, zero invalid/non-finite OHLCV or high<low. Historical-only recovery remains excluded from prospective evidence. Capture #598 Classic Macro-Off: bull scores **6/7, 6/7, 5/7** for 15m/30m/1h; no fresh EMA9/21 crossover. All three frames block on OUTSIDE_EU_US_SESSION and NO_NEW_EMA_CROSS; no hypothetical direction or risk ladder. ADR14 **2,366.8571 USDC**, current-day utilization **31.2228%**. Original source parity remains false.

## Daily audit #44 — actual JSON re-downloaded and checked

Downloaded actual btc-paper-audit-51715276403, artifact **17821196732**, **2,514 B**. ZIP CRC passed, JSON parsed, SHA-256 **363ea2fa85e157aaec8eff6ee3d652b5481ca1f4a88cb208e2a2588e891ad951** matched GitHub metadata.

JSON records **4 read observations**, **0 duplicates**, and an empty trade ledger. 24h expected/observed/missing: 15m **96/4/92** (4.17% coverage), 30m **48/4/44** (8.33%), 1h **24/4/20** (16.67%). Internal missing bars **67/32/15**; continuous coverage false for all frames. Hypothetical candidates/open/closed/resolved: **0/0/0/0**. No outcomes or realized R. Illustrative fee assumption **7 bps one-way per side**, not measured execution. All performanceSufficient flags, originalViprasolVerified, profitableStrategyVerified, profitabilityClaimAllowed, discordEligible and automaticTrading are false. Four observations and zero trades are not evidence of profitability.

The daily JSON reports 4 successful scheduled runs in its 24h window against 192 configured cron opportunities (2.08% run/opportunity ratio), largest observed run-creation gap **459.17 minutes**. It explicitly says exact missed cron slots are not verified and that run count does not prove candle coverage.

## Source, constraints and next work

Re-read main capture/daily workflows and research/classic_macro_off.py, classic_decision.py, adr_gate.py, and risk_ladder.py. Capture cron remains 7,12,22,27,37,42,52,57 * * * * UTC; daily audit remains 28 23 * * * UTC. Classic Macro-Off remains EMA9/21, 7 factors, 5/7 minimum, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. No deterministic source/test failure was established, so no speculative code, workflow or scheduler repair was made. No production main, Pages, source settings or permissions changed. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Continue investigating dependable collection cadence and Pine calculation parity; profitability remains unverified.


# December 25, 2026 — 16:10 Manila live audit refresh

## Verified new evidence
- Production `main` remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; its commit metadata is unchanged. Read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md`, and `research/VERIFICATION_STATUS.md` from main before inspecting current workflow/source. Production documents remain at the Dec 8 checkpoint. This update is documentation-only on PR #209; no production code, workflow, Pages, cron, strategy setting, secret or trading permission changed.
- Fetched all 20 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: **1,954 unique runs**, GitHub `total_count=1,954`. Event counts: **726 schedule, 919 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,939 success, 15 failure**. All 15 failures are non-scheduled (7 pull_request, 8 push); no scheduled failure appears. [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a Nov 21 **push** smoke with two observations only; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture. Push and pull_request runs are excluded from prospective evidence.
- **592 successful main/event=schedule capture runs** (#2–#598) are present. Latest [#598 / 51740645133](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51740645133) ran on main SHA `759bf4d563b9e8b079cff65b416ad4d3a75213e1`, created 2026-12-25 06:35:39 UTC / **14:35:39 Manila**, and all 16 steps passed. Recent 1,000-run-window subset #328–#598: **271 captures / 270 intervals**, min **27.13m**, median **69.52m**, P90 **209.02m**, P95 **320.97m**, max **584.30m**; all 270 intervals exceed 15m and 178 exceed 60m. Latest #597→#598 gap is **373.90m**. Overall 15-minute objective remains unmet; the subset statistics are not represented as full-history distribution.
- Downloaded all four actual #598 ZIPs. ZIP CRC passed, every JSON parsed, and locally computed archive SHA-256 matched GitHub artifact digest: raw artifact **17830724039**, **153,333 B**, `8413d47f6ae53ab849f441c14a9f85eb463b546b18ce8fe7d5289b912372058f`; historical-only **17830508857**, **4,749 B**, `935679aeeb75bfda682b8f6b11a060e6bce8fabedfb4cae2f82a9993c6d02568`; Liquidity Lab **17831396014**, **722 B**, `fd4372e00482fb95627c79d18208f2f428800e0e3a760d0e347ec21486ae36c1`; compact evidence **17830423139**, **925 B**, `a304cf95f0b3c0340572a3f60e5164465e106af9d8e71b23ac29d49905c5df99`.
- Raw #598 closed candles: 15m/30m/1h **2,600/1,300/650**, all timestamps unique and strictly ordered; zero interval gaps and zero invalid OHLCV/negative volume. Cross-timeframe reconstruction: 30m **1,300 complete groups**, 1h **649 complete + 1 partial boundary**, zero mismatches. Historical-only data remains excluded from prospective evidence.
- #598 Classic Macro-Off: bull/bear scores 15m **6/0**, 30m **6/0**, 1h **5/1**; no fresh EMA9/21 crossover. All frames blocked by `OUTSIDE_EU_US_SESSION` and `NO_NEW_EMA_CROSS`. ADR14 **2,366.8571 USDC**, current-day utilization **31.2228%**. No hypothetical direction or risk ladder. Baseline remains EMA9/21, 7 factors/5-of-7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and BTC-only Lab remain separate; Pine parity remains unverified.
- **34 successful main/event=schedule daily audits** (#7–#44) are present; latest [#44 / 51715276403](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51715276403). Run is genuine schedule/main/success, created 2026-12-25 03:13:44 UTC / 11:13:44 Manila, about 3h46m after the configured 07:28 Manila cron. Its actual `btc-paper-audit-51715276403` archive (artifact **17821196732**, 2,514 B) was downloaded again; ZIP CRC passed, JSON parsed, and SHA-256 `363ea2fa85e157aaec8eff6ee3d652b5481ca1f4a88cb208e2a2588e891ad951` matched GitHub metadata.
- Daily #44 JSON: **4 read records**, **0 duplicates**, empty trade ledger, **0 candidates/open/closed/resolved**. 24h coverage 15m **4/96** (92 missing, 4.17%), 30m **4/48** (44 missing, 8.33%), 1h **4/24** (20 missing, 16.67%); internal missing bars **67/32/15**. Illustrative cost **7 bps one-way per side**, not measured execution. All performanceSufficient/profitableStrategyVerified/originalViprasolVerified/discordEligible/automaticTrading flags false. Four records and zero trades are not profitability evidence.
- Daily #44 schedule-health JSON: 4 successful scheduled captures against 192 configured cron opportunities (2.08% run/opportunity ratio); observed run-creation gaps **459.17m, 344.28m, 249.60m**. Exact missed cron slots are not verified. The 24h audit window ends 03:13:56 UTC and therefore predates capture #598 at 06:35:39 UTC; do not mix #598 into #44's sample.
- Source inspection reconfirmed `.github/workflows/btc-forward-capture.yml` uses best-effort cron `7,12,22,27,37,42,52,57 * * * *`, read-only contents permission and a five-minute job timeout. Daily audit cron remains `28 23 * * *` UTC. Classic Macro-Off source keeps seven-factor score and incomplete-ADR blocking. Macro-On eight-factor retains separate NQ1! provenance gating; experimental Lab remains separate. No deterministic source/test defect was established; no speculative production patch made.
- PR #209 remains open/unmerged on `audit/2026-12-20-capture576-daily39`, current head before this documentation update `c0d6729ba89ce36b974103e330d2220f17bd1953`. Exact-head safety CI [#51743986330](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51743986330) completed successfully for that preceding head (pull_request event, not market-data evidence).

## Next
- Verify next actual scheduled capture and all four archives; investigate the large scheduling gaps.
- Investigate the daily workflow's several-hour delay without claiming exact missed cron slots from ratios.
- Continue independent Classic Macro-Off parity for VWAP/session boundaries, HTF RSI merge, ATR warmup and DMI/ADX initialization. Preserve Macro-On and Lab separation.
- No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading, production scheduler changes or profitability claims.


# December 25, 2026 — fresh GitHub audit correction

Audit source: connected GitHub fetch, all 20 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`, current `main` source/workflows, PR #209, and downloaded GitHub Actions ZIP artifacts. Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; this refresh is committed only to the existing audit branch.

## Actions reconciliation

GitHub reports **1,957** total workflow runs; all 20 pages returned **1,957 unique** records. Event counts: **726 schedule, 922 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,942 success, 15 failure**. All 15 failures are non-scheduled: **7 pull_request and 8 push**, with **zero scheduled failures**. The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke and must not be counted as scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

Latest capture visible in the complete inventory: [#598 / 51740645133](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51740645133), `main`, `event=schedule`, success, created 2026-12-25 06:35:39 UTC. The prior measured #597→#598 gap is **373.90 minutes**, so the 15-minute objective remains unmet. Capture cron is `7,12,22,27,37,42,52,57 * * * *` UTC; GitHub Actions cron is best-effort, not a guaranteed collector.

Latest daily audit visible in the inventory: [#44 / 51715276403](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51715276403), `main`, `event=schedule`, success, created 2026-12-25 03:13:44 UTC. Configured daily cron is `28 23 * * *` UTC. It ran about 3h46m after the configured 23:28 UTC time.

## Actual artifact checks and evidence limitations

Downloaded actual GitHub ZIPs for capture #598 and daily #44. ZIP CRC passed; JSON parsed; independently computed SHA-256 matched GitHub artifact metadata:
- Capture raw candle archive artifact **17830724039**, 153,333 bytes, SHA-256 `8413d47f6ae53ab849f441c14a9f85eb463b546b18ce8fe7d5289b912372058f`.
- Capture compact forward evidence artifact **17830423139**, 925 bytes, SHA-256 `a304cf95f0b3c0340572a3f60e5164465e106af9d8e71b23ac29d49905c5df99`.
- Daily #44 archive artifact **17821196732**, 2,514 bytes, SHA-256 `363ea2fa85e157aaec8eff6ee3d652b5481ca1f4a88cb208e2a2588e891ad951`.

Important correction to prior audit wording: the downloaded raw archive contains timeframe metadata with `closedCandles` counts (15m/30m/1h = **2,600/1,300/650**) but does **not** contain the OHLCV candle arrays. Therefore this audit verifies archive integrity, JSON validity and reported counts, but cannot independently recompute duplicate timestamps, missing intervals, OHLCV validity or cross-timeframe reconstruction from that artifact. Do not repeat those as independently verified checks without a candle-bearing source.

The compact forward evidence records 15m/30m/1h bull scores **6/7, 6/7, 5/7**; bear scores **0/7, 0/7, 1/7**; no raw EMA crossover and no direction/risk ladder. Blocking reasons are `OUTSIDE_EU_US_SESSION` and `NO_NEW_EMA_CROSS`. ADR14 is 2,366.8571 USDC and utilization 31.2228%. Source parity remains false.

## Daily #44 actual JSON

The actual `daily_forward_audit.json` contains **4 read records**, **0 duplicate observations**, and no trades:
- Missing closed bars (ledger): 15m/30m/1h **67/32/15**.
- 24-hour expected bars: **96/48/24**.
- Observed unique bars: **4/4/4**.
- Unobserved bars: **92/44/20**.
- Coverage: **4.17% / 8.33% / 16.67%**.
- Internal missing bars: **67/32/15**.
- Candidates/open/closed/resolved: **0/0/0/0**.
- Illustrative fee assumption: **7 bps one-way per side**, not measured execution cost.

All `performanceSufficient` values are false. `originalViprasolVerified`, `profitableStrategyVerified`, `discordEligible` and `automaticTrading` are false. Zero trades and a four-record sample are not profitability evidence.

The embedded 24-hour schedule audit records four scheduled captures, four successes, zero failures and zero incomplete executions, with run-creation gaps **459.17, 344.28 and 249.60 minutes**. It compares against **192** opportunities calculated using the current cron across the entire window; the JSON explicitly says exact missed cron slots are **not verified** and the comparison can be misleading across cron changes. `READY_FOR_MANUAL_EVIDENCE_REVIEW` is not a collector reliability pass.

## Source and safety

Inspected main `btc-forward-capture.yml`, `btc-paper-audit.yml`, `research/classic_macro_off.py`, `research/classic_decision.py`, `research/adr_gate.py` and `research/risk_ladder.py`. Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. VWAP/session, HTF RSI merge, ATR warmup and DMI/ADX parity remain unverified. No source/test failure justifying a production code change was established. No main, Pages, cron, source settings, permissions or trading behavior changed.

PR #209 head `6d57b924802ef4a9de69e14cba32adca18df3277` has exact-head research-safety CI success [#51759769957](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51759769957), a pull_request event, not market-data evidence. PR remains open and unmerged.

No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claims.


# December 25, 2026 — 18:59 Manila full Actions and artifact revalidation

## Actions inventory and provenance

Fetched all 20 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100` and deduplicated by run ID: **1,959 unique runs**, **1,944 success**, **15 failure**. Event counts: **726 schedule**, **924 pull_request**, **307 push**, **2 workflow_dispatch**. All 15 failures are non-scheduled (7 pull_request, 8 push); no scheduled failure in this inventory. There are **592 successful main/event=schedule captures**, #2–#598, and **34 successful main/event=schedule daily audits**, #7–#44. #44898036259 is confirmed `push` daily-audit smoke; #44897289838 is confirmed first `schedule` capture.

Latest capture #598 [run 51740645133](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51740645133) is main/schedule/success, created 2026-12-25 06:35:39 UTC (14:35:39 Manila). No #599 was present by the 18:59 Manila cutoff. Across 591 intervals: min 27.13m, median 62.27m, P90 122.05m, P95 190.13m, max 584.30m; all 591 exceed 15m. Latest #597→#598 gap is 373.90m. The configured eight-slot-per-hour GitHub cron remains best-effort, not an always-on 15-minute collector.

## Actual capture bytes: correction to prior checkpoint

Downloaded all four #598 artifacts and verified ZIP CRC, JSON parsing and SHA-256 against GitHub artifact metadata:
- Raw `btc-research-candles-51740645133`, artifact 17830724039, 153,333 B, SHA-256 `8413d47f6ae53ab849f441c14a9f85eb463b546b18ce8fe7d5289b912372058f`.
- Historical-only artifact 17830508857, 4,749 B, SHA-256 `935679aeeb75bfda682b8f6b11a060e6bce8fabedfb4cae2f82a9993c6d02568`.
- Liquidity Lab artifact 17831396014, 722 B, SHA-256 `fd4372e00482fb95627c79d18208f2f428800e0e3a760d0e347ec21486ae36c1`.
- Compact evidence artifact 17830423139, 925 B, SHA-256 `a304cf95f0b3c0340572a3f60e5164465e106af9d8e71b23ac29d49905c5df99`.

**Correction:** the previous 17:16 HANDOFF sentence saying the raw ZIP contained only metadata/counts and no OHLCV arrays was incorrect. Direct inspection shows `btc_15m.json`, `btc_30m.json` and `btc_1h.json` each contain the actual `closedCandles` arrays. Independent recomputation now passes: 2,600/1,300/650 bars; zero duplicate timestamps, non-increasing timestamps, interval gaps or invalid OHLCV. Cross-timeframe reconstruction from 15m gives 1,300 complete 30m groups and 649 complete + 1 partial 1h groups; zero OHLCV mismatches. This corrects the prior over-cautious limitation; artifact integrity and actual candle integrity are both verified for #598. Historical-only data remains isolated from prospective evidence.

## Three actual daily audit JSONs

Downloaded #42–#44 artifacts; all three ZIP CRC checks, JSON parses and SHA-256 values matched GitHub metadata:
- #42 run 51237547443, artifact 17623111401, SHA-256 `e37ada7bd5fe177d8f8fbf6c737fc963097fb4e93bbe15429df41b7f6c78c4f3`.
- #43 run 51500880489, artifact 17733556035, SHA-256 `56acdb6f179e6a01e21e9a35dd018c85f4856ee9f4224d77e37da8fad1161d9a`.
- #44 run 51715276403, artifact 17821196732, SHA-256 `363ea2fa85e157aaec8eff6ee3d652b5481ca1f4a88cb208e2a2588e891ad951`.

Each is a genuine completed main/event=schedule success, not push/PR evidence. Each JSON reports 4 read records and zero duplicate observations. Coverage and missing bars:
- #42: 15m 4/96 (92 missing), 30m 4/48 (44 missing), 1h 4/24 (20 missing); internal missing 66/31/14. One causal 1h LONG remains `DATA_GAP` after one forward bar; TP1 and TP2 touched, TP3 not, breakeven active; no exit price or realized R.
- #43: 15m 4/96 (92 missing), 30m 4/48 (44 missing), 1h 4/24 (20 missing); internal missing 67/32/14. One causal 30m LONG remains `OPEN` after one forward bar; no targets touched, no exit or realized R.
- #44: 15m 4/96 (92 missing), 30m 4/48 (44 missing), 1h 4/24 (20 missing); internal missing 67/32/15. No candidates, open or closed trades.

All three use illustrative 7 bps one-way per side, not measured execution. All performanceSufficient, originalViprasolVerified, profitableStrategyVerified, discordEligible, automaticTrading and profitabilityClaimAllowed flags remain false. OPEN and DATA_GAP are unresolved, not wins. Four-record samples and zero trades do not establish profitability. #44's window ended at 03:13:56 UTC, before #598 at 06:35:39 UTC; do not add #598 retrospectively to #44.

## Source, schedule and CI

Read main `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, Classic Macro-Off modules and their tests. Capture cron is `7,12,22,27,37,42,52,57 * * * *`; daily audit cron is `28 23 * * *` UTC. Daily #44 is a genuine scheduled success but created about 3h45m44s after the nominal 07:28 Manila schedule. The embedded 24h schedule report says four observed successes, zero failures, zero incomplete, and three large run-creation gaps; its 192 opportunities use the current cron across the whole window and exact missed slots are explicitly unverified.

Classic Macro-Off remains EMA9/21 crossover, seven factors with 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. VWAP/session, HTF RSI merge, ATR warmup and DMI/ADX Pine parity remain unverified. No deterministic source/test defect established; no source or workflow changes made.

PR #209 remains open/unmerged at head `20537cef5e75948949bf9e324947fdc769c479d3`; exact-head safety CI [#51767224448](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51767224448) completed successfully as a `pull_request` event, not scheduled market evidence. Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; Pages, source settings, cron, permissions and trading behavior unchanged. No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claims.


# December 25, 2026 — 19:59 Manila follow-up

Full 20-page Actions inventory now reconciles to **1,961 unique runs**, 1,946 success and 15 failure; events: 727 schedule, 925 pull_request, 307 push, 2 workflow_dispatch. All failures remain non-scheduled. Strict main/schedule/success totals remain 592 captures (#7–#598) and 34 daily audits (#7–#44). No #599 or #45 was present by cutoff. Latest unrelated scheduled run was the liquidity historical Lab, not capture evidence. Latest capture #598 was 5h23m51s old; #597→#598 remained 373.90m. Prior full-history 591-interval cadence statistics unchanged and all exceed 15m.

Re-downloaded all four #598 artifacts and all three daily #42–#44 archives; all seven ZIP CRC, JSON and SHA-256 checks passed. Raw #598 OHLCV arrays independently validated at 2,600/1,300/650 bars, zero duplicate/out-of-order/gapped/invalid candles, 1,300 exact 30m reconstructions and 649 complete + one partial 1h group. Daily #42 remains DATA_GAP; #43 remains OPEN; #44 has four records, zero duplicates, missing bars 92/44/20 and no trades. These do not support performance claims. See [full 19:59 report](research/QA_2026-12-25_1959_MANILA.md).

PR #209 exact-head CI for preceding head 9f11c9fa passed [#51774575369](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51774575369), pull_request only. This documentation update requires its own exact-head CI. Main, Pages, source settings, workflows, permissions and trading behavior unchanged; Classic Macro-Off baseline and Macro-On/Lab separation preserved.

# December 25, 2026 — 21:59 Manila follow-up

Fresh full Actions API reconciliation: **1,963 unique runs** across 20 pages; **1,948 success, 15 failure**. Events: **727 schedule, 927 pull_request, 307 push, 2 workflow_dispatch**. The 15 failures are all non-scheduled: 7 pull_request and 8 push; no scheduled failure was found. This corrects the prior 20:59 inventory, which was short by two PR executions and one total run. Reference provenance remains: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a November 21 push smoke with two observations; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

Strict main/event=schedule/success capture count remains **592**, through #598. No #599 was present at 21:59 Manila. Latest [#598 / 51740645133](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51740645133) was created 06:35:39 UTC, about **7h24m** before cutoff; #597→#598 remains **373.90 minutes**. The previously measured #330–#598 interval subset remains poor (268 intervals; min 27.13m, median 69.98m, P90 209.02m, P95 320.97m, max 584.30m; 268/268 exceed 15m). Do not claim 15-minute reliability. Latest scheduled daily audit remains #44 / 51715276403; #45's configured 23:28 UTC opportunity had not yet arrived at this cutoff.

Downloaded all four actual #598 archives and daily #44 archive. ZIP CRC and JSON parsing passed; each independently computed SHA-256 matched GitHub metadata: raw candles artifact 17830724039 (8413d47f6ae53ab849f441c14a9f85eb463b546b18ce8fe7d5289b912372058f), compact evidence 17830423139 (a304cf95f0b3c0340572a3f60e5164465e106af9d8e71b23ac29d49905c5df99), historical-only 17830508857 (935679aeeb75bfda682b8f6b11a060e6bce8fabedfb4cae2f82a9993c6d02568), liquidity Lab 17831396014 (fd4372e00482fb95627c79d18208f2f428800e0e3a760d0e347ec21486ae36c1), and daily #44 17821196732 (363ea2fa85e157aaec8eff6ee3d652b5481ca1f4a88cb208e2a2588e891ad951).

Independent raw OHLCV recomputation on #598: 15m/30m/1h **2,600/1,300/650** bars; zero duplicate timestamps, out-of-order timestamps, interval gaps or invalid OHLCV. Reconstructed 15m→30m: **1,300 complete, zero mismatches**; 15m→1h: **649 complete + one partial boundary, zero mismatches**. Historical-only candles remain excluded from forward observations.

Actual daily #44 JSON: **4 read records**, **0 duplicate observations**; 24h observed unique bars 4/96 (15m), 4/48 (30m), 4/24 (1h), leaving **92/44/20** unobserved. Internal missing bars are **67/32/15**; coverage is discontinuous. Candidate/open/closed/resolved trades **0/0/0/0**. Illustrative cost remains **7 bps one-way per side**, not measured execution. performanceSufficient, originalViprasolVerified, profitableStrategyVerified, discordEligible, automaticTrading and profitabilityClaimAllowed are false. Zero candidates or zero trades is not profitability evidence. Schedule-health JSON reports four scheduled successes in the 24h window, zero failures/incomplete, 192 opportunities under the current cron, a 2.08% run-to-opportunity ratio, and gaps 459.17/344.28/249.60 minutes; exact missed cron slots are explicitly unverified.

Read current main capture/daily workflows and Classic Macro-Off modules. Capture cron remains 7,12,22,27,37,42,52,57 UTC; daily audit cron remains 28 23 UTC. Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and BTC-only experimental Lab remain separate. Pine parity remains unverified. No deterministic production source/test defect was established; no production code, workflow, schedule, Pages, strategy setting or permission changed.

PR #209 remains open/unmerged at head 85011bd7a92e6ce4ddc89d67f27928ec7628548f. Exact-head [CI #51789359354](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51789359354) is now **completed successfully** (pull_request event), correcting the prior queued status. It is PR safety CI, not scheduled market evidence. Production main remains 759bf4d563b9e8b079cff65b416ad4d3a75213e1.


# December 25, 2026 — 22:59 Manila autonomous audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. All 20 pages of the requested Actions API were fetched (1,965/1,965 unique runs). Events: **728 schedule, 928 pull_request, 307 push, 2 workflow_dispatch**; conclusions: **1,950 success, 15 failure**. All 15 failures are non-scheduled (**7 pull_request, 8 push, 0 schedule**). Historical [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a Nov 21 **push** smoke; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

## Scheduled capture #599 — newly observed

There are **593 successful main/event=schedule** capture runs (#2–#599). Latest [#599 / 51798183592](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51798183592) was created 2026-12-25 14:15:44 UTC / 22:15:44 Manila on production SHA above; all 16 job steps passed. At the 22:59:50 Manila cutoff it was **44m06s old**. Previous #598 / 51740645133 was created 06:35:39 UTC; #598→#599 gap **460.08 minutes**. Across 592 intervals: min **27.13m**, median **62.37m**, P90 **122.05m**, P95 **203.00m**, max **584.30m**; **592/592** exceed 15m and **329/592** exceed 60m. Capture #599 is fresh relative to the prior cutoff, but the cadence objective remains unmet.

Downloaded all four #599 ZIPs. ZIP CRC and JSON parsing passed; locally calculated SHA-256 matched GitHub artifact digests: raw artifact **17852789119**, 153,465 B, `29e15aab3c338ae5d7bb093a6494886b9efbcf967e6aff1e853bec7059d67390`; historical-only **17853641323**, 4,779 B, `621a07432aca2d3a096de354ab24402fa54449b3c23c9df3d7b8cd7b7cf50cd7`; Liquidity Lab **17853488115**, 730 B, `6e0ea6e870f4d1cd1fc7269559e4036648cc2d0e1eacda7328efc54c2c14b968`; compact evidence **17854030537**, 917 B, `86367de787131630dc7ff860fe1758d0044756135b0a8884f13ba88af7f2f151`. Raw closed candles 15m/30m/1h: **2,600/1,300/650**; independently validated unique ordered timestamps, zero interval gaps, zero invalid OHLCV/negative volume. Historical-only recovery remains excluded from prospective evidence.

Classic Macro-Off #599: 15m bull/bear **0/6**, 30m **1/5**, 1h **2/5**; all blocked by `NO_NEW_EMA_CROSS`, no candidate or risk ladder. ADR14 **2,366.8571 USDC**, utilization **66.5439%**. Macro-On eight-factor and BTC-only experimental Lab remain separate. Pine parity remains unverified.

## Latest scheduled daily paper audit #44

There are **34 successful main/event=schedule** daily audits (#7–#44); no scheduled daily failure. Latest [#44 / 51715276403](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51715276403). Downloaded actual `btc-paper-audit-51715276403` ZIP, artifact **17821196732**, 2,514 B; CRC and JSON passed, SHA-256 `363ea2fa85e157aaec8eff6ee3d652b5481ca1f4a88cb208e2a2588e891ad951` matches GitHub metadata. JSON: **4 read records, 0 duplicate observations**; ledger missing 15m/30m/1h **67/32/15**. 24h coverage **4/96, 4/48, 4/24** (missing **92/44/20**); continuous coverage false. Hypothetical candidates/open/closed/resolved **0/0/0/0**. Fee hypothesis **7 bps one-way per side**, illustrative only. All performance-sufficiency, original-parity, profitability, Discord and automatic-trading flags false. Zero trades and four observations are not profitability evidence. Next daily cron is 23:28 UTC (Dec 26 07:28 Manila); #45 is not due at cutoff.

## Source, PR and safeguards

Re-read main capture/daily workflows and `research/classic_macro_off.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC (best-effort); daily audit cron `28 23 * * *` UTC. Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and Lab remain separate. No deterministic source/test defect established; no production source, cron, Pages, strategy setting, credentials or permissions changed.

PR #209 remains open/unmerged at head `68c640cfe45a050f519a098884757882175709cf`. Exact-head [CI #51796645223](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51796645223) is **completed successfully** (pull_request), not scheduled market evidence. This audit is appended to the existing PR documentation branch only; production main remains unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability remains unverified.


## Additional #599 timeframe-alignment check — correction

A separate alignment reconstruction found a limitation not captured by the per-timeframe integrity checks: every 15m candle `t` is offset by **900,000 ms** modulo the 30m boundary, while 30m starts are aligned to 1,800,000 ms. Thus the 15m series is internally ordered and gap-free but does **not** provide two correctly aligned constituent 15m bars for the 30m series; do not claim 15m→30m OHLCV parity from this archive. Conversely, 30m→1h reconstruction matched all **650/650** hourly candles exactly. This phase-offset finding should be investigated in the capture range/alignment logic and covered by a regression test before asserting cross-timeframe equivalence. It does not invalidate the independent within-timeframe OHLCV checks or ZIP digests. No production source change was made.

## December 25, 2026 — 23:59 Manila autonomous audit correction

- Fresh full Actions inventory: all 20 pages returned **1,968 unique runs** (1,953 success, 15 failure). Events: 728 schedule, 931 pull_request, 307 push, 2 workflow_dispatch. Failures: 7 pull_request and 8 push; **zero scheduled failures**.
- Strict main + event=schedule + success: **593 capture runs** (#2–#599) and **34 daily audits** (#7–#44). #44898036259 remains a push smoke; #44897289838 remains the first genuine scheduled capture.
- Latest capture [#599 / 51798183592](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51798183592), created 2026-12-25 14:15:44 UTC (22:15:44 Manila). At 23:59:50 Manila it was 104.10 minutes old. #598→#599 gap: 460.08 minutes. Across 592 intervals: min 27.13m, median 62.32m, P90 122.05m, P95 203.00m, max 584.30m; 592/592 exceed 15m and 329 exceed 60m. The 15-minute objective remains unmet.
- Downloaded all four #599 archives plus daily #44. All five passed ZIP CRC and JSON parsing; local SHA-256 exactly matched GitHub artifact metadata. #599 raw artifact 17852789119 (153,465 B; SHA-256 29e15aab3c338ae5d7bb093a6494886b9efbcf967e6aff1e853bec7059d67390); historical 17853641323 (4,779 B; 621a07432aca2d3a096de354ab24402fa54449b3c23c9df3d7b8cd7b7cf50cd7); liquidity 17853488115 (730 B; 6e0ea6e870f4d1cd1fc7269559e4036648cc2d0e1eacda7328efc54c2c14b968); compact evidence 17854030537 (917 B; 86367de787131630dc7ff860fe1758d0044756135b0a8884f13ba88af7f2f151). Daily #44 artifact 17821196732 (2,514 B; 363ea2fa85e157aaec8eff6ee3d652b5481ca1f4a88cb208e2a2588e891ad951).
- #599 raw candle arrays: 15m/30m/1h counts 2,600/1,300/650; each timeframe has zero duplicates, ordering violations, interval gaps or invalid OHLCV. **Correction to the prior 22:59 checkpoint:** the reported 15m/30m phase-offset defect was a false positive caused by comparing array positions rather than timestamps. Timestamp-bucket aggregation produces 1,299 complete 15m pairs, with two partial edge buckets caused by different history-window boundaries; all 1,299 complete pairs match the corresponding 30m OHLCV (zero mismatches). Do not describe this as a systematic phase offset. The 30m/1h reconstruction previously passed 649 complete groups with the boundary partial excluded.
- Daily #44 actual JSON: 4 read records, 0 duplicate observations; internal missing bars 67/32/15 for 15m/30m/1h. In the 24h window, observed 4/96, 4/48, 4/24; missing 92/44/20; continuous coverage false. Zero candidates, open trades and closed trades. Illustrative fee hypothesis 7 bps one-way per side. All performance sufficiency, original Viprasol verification, profitability, Discord and automatic-trading flags false.
- Re-downloaded daily #42 and #43 JSON artifacts. #42 has one 1h LONG in DATA_GAP after one forward bar (TP1/TP2 touched, TP3 not, breakeven active; no exit/realized R). #43 has one 30m LONG OPEN after one forward bar (no target, no exit/realized R). Neither is a closed trade. Their archives passed CRC/JSON/SHA-256 checks.
- Re-read main workflows and strategy modules. Capture cron remains 7,12,22,27,37,42,52,57 * * * *; daily audit cron 28 23 * * * UTC. Macro-Off remains EMA9/21, seven factors with 5/7 minimum, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and BTC-only experimental Lab remain separate. No deterministic source/test failure was established; no production code or schedule change made.
- PR #209 remains open/unmerged at head a7ce4bf2d629e59d8744d72ba46cf6162a711a18. Exact-head safety CI #51803897563 passed (pull_request event, not scheduled research evidence). Production main remains 759bf4d563b9e8b079cff65b416ad4d3a75213e1; these documentation corrections are confined to the existing PR branch.
- No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claims.

### Additional timestamp-bucket verification correction — December 25, 23:59 Manila

A second independent aggregation of the #599 raw ZIP confirms **all 650 hourly candles reconstruct exactly from 1,300 half-hour candles** (650 complete timestamp-keyed groups, zero missing groups, zero OHLCV mismatches). The earlier statement that 649 complete groups plus a partial boundary applied is also superseded. Together with the 1,299 complete 15m→30m pairs, this means the raw three-timeframe dataset is internally consistent on every complete timestamp-aligned group; the two partial 15m buckets are only at the 15m history-window edges. No production data-alignment defect is established.


## December 26, 2026 — 01:59 Manila autonomous QA refresh

Production `main` remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (last commit 2026-12-07 19:32:02 UTC). The four requested baseline documents were read from main; main documentation remains stale at the Dec 8 checkpoint. This refresh is confined to existing open PR #209; no production source, workflow, Pages, cron, strategy setting or permission changed.

### Complete Actions inventory

Fetched all 20 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reports **1,971** total and all 1,971 were reconciled. Events: **728 schedule, 934 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,956 success, 15 failure**. Failure set: **7 pull_request, 8 push, zero schedule**. No scheduled failure was found.

Historical provenance rechecked: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is the Nov 21 **push** daily-audit smoke (two observations; not scheduled); [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture. Push/PR/manual executions are excluded from prospective evidence.

### Capture cadence

There are **593 successful main/event=schedule** captures, #7–#599. Latest [#599 / 51798183592](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51798183592) is main/schedule/success at production SHA above, created 2026-12-25 14:15:44 UTC / 22:15:44 Manila. At 2026-12-26 01:59:51 Manila it was **224.12 minutes old**; no #600 appeared. #598→#599 gap: **460.08 minutes**. The 15-minute collection objective remains unmet. The current schedule is eight best-effort cron opportunities per hour, not an always-on 15-minute service.

### Capture #599 actual artifact verification

Downloaded all four actual ZIPs; each passed ZIP CRC, JSON parsing and SHA-256 comparison against GitHub artifact metadata:

- Raw candles artifact **17852789119**, 153,465 B, SHA-256 `29e15aab3c338ae5d7bb093a6494886b9efbcf967e6aff1e853bec7059d67390`.
- Historical-only artifact **17853641323**, 4,779 B, SHA-256 `621a07432aca2d3a096de354ab24402fa54449b3c23c9df3d7b8cd7b7cf50cd7`.
- Liquidity Lab artifact **17853488115**, 730 B, SHA-256 `6e0ea6e870f4d1cd1fc7269559e4036648cc2d0e1eacda7328efc54c2c14b968`.
- Compact evidence artifact **17854030537**, 917 B, SHA-256 `86367de787131630dc7ff860fe1758d0044756135b0a8884f13ba88af7f2f151`.

Raw candle arrays: 15m/30m/1h **2,600/1,300/650**; zero duplicate timestamps, internal interval gaps or invalid OHLCV. Timestamp-keyed reconstruction: 1,299 complete 15m→30m groups and 650 complete 30m→1h groups, zero OHLCV mismatches. Historical-only candles remain excluded from prospective evidence.

### Daily paper audit #44

Latest genuine scheduled daily audit is [#44 / 51715276403](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51715276403). There are **34 successful main/event=schedule** daily audits (#7–#44); no scheduled daily failure. Its actual `btc-paper-audit-51715276403` ZIP (artifact **17821196732**, 2,514 B, SHA-256 `363ea2fa85e157aaec8eff6ee3d652b5481ca1f4a88cb208e2a2588e891ad951`) passed ZIP CRC and JSON parsing.

JSON: **4 read records, 0 duplicate observations**; internal missing ledger bars 15m/30m/1h **67/32/15**. 24h expected/observed/missing: 15m **96/4/92**, 30m **48/4/44**, 1h **24/4/20**; continuous coverage false. Hypothetical candidates/open/closed/resolved **0/0/0/0**. Historical #42 remains DATA_GAP and #43 remains OPEN; neither has a realized exit/R. Fee assumption is illustrative **7 bps one-way per side**, applied to entry and exit notional; not measured execution. All performanceSufficient, profitability, original Viprasol verification, Discord and automatic-trading flags remain false. Zero trades/four observations do not establish profitability. Daily #45 is not yet due (configured 23:28 UTC / 07:28 Manila).

### Strategy and CI

Classic Macro-Off settings remain EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and BTC-only experimental Lab remain separate. Source still blocks absent a new EMA crossover; Pine parity remains unverified for VWAP/session boundaries, HTF RSI merge, DMI/ADX initialization and ATR warmup. No deterministic code defect justified speculative production changes.

PR #209 remains open/unmerged at head `0fe8aebee7667047f247445b6731400ad2b87356`. Exact-head [CI #51818695082](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51818695082) passed (pull_request event, not scheduled research evidence). This audit's documentation update will trigger a new PR CI run; it is not yet verified. No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claims.

## December 26, 2026 — 02:59 Manila verification

Fresh connected-GitHub inventory: all 20 pages of actions/runs?per_page=100 fetched and **1,973/1,973 unique runs** reconciled: **728 schedule, 936 pull_request, 307 push, 2 workflow_dispatch**; **1,958 success, 15 failure**. All 15 failures remain non-scheduled (7 pull_request, 8 push); zero scheduled failures. Historical provenance unchanged: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke with only two observations, while [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

There are **593 successful main/event=schedule captures** through #599. Latest [#599 / 51798183592](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51798183592) was created 2026-12-25 14:15:44 UTC / 22:15:44 Manila; at the 2026-12-26 02:59:50 Manila cutoff it was **284.1 minutes old**. No #600 exists. Latest capture interval #598→#599 was **460.08 minutes**. The configured eight best-effort cron opportunities/hour do not provide a 15-minute service; cadence remains unmet.

Re-downloaded all four actual #599 capture ZIPs and daily #44 btc-paper-audit-51715276403 ZIP. All five passed ZIP CRC and JSON parsing; SHA-256 exactly matched GitHub artifact metadata. Capture archive digests: raw **29e15aab3c338ae5d7bb093a6494886b9efbcf967e6aff1e853bec7059d67390**; historical-only **621a07432aca2d3a096de354ab24402fa54449b3c23c9df3d7b8cd7b7cf50cd7**; liquidity Lab **6e0ea6e870f4d1cd1fc7269559e4036648cc2d0e1eacda7328efc54c2c14b968**; compact evidence **86367de787131630dc7ff860fe1758d0044756135b0a8884f13ba88af7f2f151**. Daily #44 digest **363ea2fa85e157aaec8eff6ee3d652b5481ca1f4a88cb208e2a2588e891ad951**.

Independent raw candle checks: 15m/30m/1h **2,600/1,300/650** bars; zero duplicate timestamps, internal interval gaps, invalid OHLCV or negative volume. Timestamp-keyed reconstruction: 15m→30m **1,299 complete groups**, 30m→1h **650 complete groups**, zero OHLCV mismatches. Historical-only archive remains excluded from prospective observations.

Latest scheduled daily audit remains #44 / 51715276403 (34 successful main/event=schedule daily audits #7–#44). Actual JSON: **4 records, 0 duplicates**; internal missing ledger bars 15m/30m/1h **67/32/15**; 24h expected/observed/missing **96/4/92, 48/4/44, 24/4/20**. Candidates/open/closed/resolved **0/0/0/0**. Historical #42 DATA_GAP and #43 OPEN remain unresolved. Fee hypothesis is illustrative **7 bps one-way per side**, not measured. All performanceSufficient and profitability flags false. Daily #45 is scheduled 2026-12-26 07:28 Manila and is not yet due at this cutoff.

Source review reconfirmed Macro-Off EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and BTC-only Lab remain separate. Original Pine parity remains unverified (VWAP/session, HTF RSI merge, DMI/ADX initialization, ATR warmup). No deterministic source defect justified a production change.

PR #209 remains open/unmerged at head 676b3519f04bdd0988ac38c859d98629b88e6919. Exact-head [CI #51826051802](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51826051802) passed (pull_request event, not scheduled research). Production main remains 759bf4d563b9e8b079cff65b416ad4d3a75213e1; Pages, workflows, source settings and permissions unchanged. No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claims.

# December 26, 2026 — 05:59 Manila scheduled-cadence follow-up

Fresh cutoff: 2026-12-26 05:59:51 Manila (2026-12-25 21:59:51 UTC). Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. All four required main-branch documents were re-read before this follow-up; `DECISIONS.md` remains unchanged. The latest PR #209 documentation head `5f3ef6d446a1bfeef34290c091f3b61dfec57586` has passing exact-head research-safety CI [#51840399508](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51840399508), but PR #209 remains open/unmerged and production main documentation remains at the Dec 8 checkpoint.

## Complete Actions inventory

Fetched all 20 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`; GitHub total_count and unique returned IDs both **1,976**. Events: **729 schedule, 938 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,961 success, 15 failure**. All 15 failures are non-scheduled (**7 pull_request, 8 push**); no scheduled failure in the complete returned inventory. Historical [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a Nov 21 push smoke (two observations), not scheduled research; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

There are **594 successful main/event=schedule** `Capture BTC research candles` runs, #7–#600. Latest is [#600 / 51839805974](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51839805974), created **2026-12-25 19:56:31 UTC / Dec 26 03:56:31 Manila**, commit main SHA above. At cutoff it was **123.33 minutes old**; no #601 appeared. #599→#600 interval was **340.78 minutes**. Across 593 intervals, minimum **27.13m**, maximum **584.30m**; all 593 exceed the 15-minute objective. The best-effort cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; actual Actions delivery is not a 15-minute collection service.

## Capture #600 actual artifact integrity and source evidence

Downloaded all four actual ZIPs again; CRC passed, all JSON parsed, and computed archive SHA-256 matched GitHub artifact metadata:
- Raw `btc-research-candles-51839805974`, artifact **17869885949**, **153,508 B**, SHA-256 `0de18db0b2d6ef9f2a1af49c8758e186b7f05b72e4ed8bd59bbb20e3784d019d`.
- Lab `btc-liquidity-forward-51839805974`, artifact **17869656683**, **720 B**, SHA-256 `a99c2e59a2bf3b0fd3443fd030a9aa42134d6a71b0ff39571e36f6a20a321686`.
- Historical-only `btc-historical-candles-51839805974`, artifact **17869517070**, **4,739 B**, SHA-256 `3646f8dfe0089a9823bfc52d29f2c31f182d282eee48da14cd796d826a53697e`.
- Compact evidence `btc-paper-evidence-51839805974`, artifact **17869229664**, **908 B**, SHA-256 `ecaaf1316bcc1ee453e5daeeadc2ea6b5b5b49ab967f5c3ee7c43f2753506685`.

Raw closed bars 15m/30m/1h: **2,600/1,300/650**. Independent timestamp checks found zero duplicates, gaps, out-of-order timestamps or invalid OHLCV. Timestamp-aligned 15m reconstruction yielded **1,299** complete 30m groups and **649** complete 1h groups, one partial/non-overlap boundary each and zero OHLCV mismatches. Historical-only archive contains 96/48/24 bars and explicitly marks `historicalOnly=true`, `recoveredCandlesAreForwardObservations=false`; it is excluded from prospective evidence.

Classic Macro-Off capture #600 scores: 15m bull/bear **3/4**, 30m **0/6**, 1h **2/4**; no new EMA9/21 crossover on any timeframe, so no hypothetical direction or risk ladder. ADR14 **2,366.8571 USDC**, utilization **66.5439%**. Macro-On eight-factor remains separate; experimental BTC-only Lab remains separate and marks prospective observations without knowing future outcomes. Original Pine parity remains unverified.

## Scheduled daily paper audit #44

There are **34** completed main/event=schedule `BTC paper research daily audit` runs (#11–#44), all successful; no newer #45 appears by cutoff (configured cron `28 23 * * *` UTC / 07:28 Manila). Actual [daily #44 / 51715276403](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51715276403) archive `btc-paper-audit-51715276403`, artifact **17821196732**, **2,514 B**, was downloaded again; CRC/JSON passed and SHA-256 `363ea2fa85e157aaec8eff6ee3d652b5481ca1f4a88cb208e2a2588e891ad951` matched metadata.

JSON: **4 read records**, **0 duplicate observations**; unique ledger bars 15m/30m/1h **4/4/4**; ledger missing **67/32/15**. Separate 24h coverage: **4/96, 4/48, 4/24**, missing **92/44/20**, all continuous coverage false. Hypothetical candidates/open/closed/resolved **0/0/0/0**, trades array empty, and `performanceSufficient=false` all frames. Cost hypothesis remains **7 bps one-way per side**, illustrative not measured. Stop-first same-bar, adverse stop-gap, later-candle causal entry, TP1-to-breakeven and data-gap restrictions remain in the JSON assumptions. `originalViprasolVerified`, `profitableStrategyVerified`, `profitabilityClaimAllowed`, Discord and automatic-trading flags remain false. Zero trades and four observations are not profitability evidence.

## Source, workflows and safety

Re-read `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, and Classic Macro-Off decision/factor/ADR/risk modules from main. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron remains `28 23 * * *` UTC. Classic baseline remains EMA9/21, 7 factors with 5/7 threshold, ADR14, ATR14×1.5, targets 1R/2R/3R. The source explicitly labels computed factor/Pine parity unverified and keeps macro-off separate from the eight-factor macro-on path and experimental Lab. No deterministic production code/test defect was established; no source, cron, Pages, strategy settings, permissions or secrets changed. No paid feeds, live Discord alerts, wallet orders or automatic trading.


# December 26, 2026 — 06:59 Manila autonomous QA refresh

Production `main` remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. This checkpoint is documentation-only on PR #209 branch `audit/2026-12-20-capture576-daily39`; no production source, workflow, Pages, strategy settings or permissions changed.

## Complete Actions API reconciliation

Fetched all 20 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reports **1,977 unique runs**. Events: **729 schedule, 939 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,962 success, 15 failure**. All 15 failures are non-scheduled: **7 pull_request and 8 push**; no scheduled failures appear in this inventory. This corrects the prior 05:59 count (1,976; 938 pull_request) after one additional PR run.

There are **594 successful main/event=schedule** `Capture BTC research candles` executions, #7–#600. Latest [#600 / 51839805974](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51839805974) is completed success on main, created **2026-12-25 19:56:31 UTC / Dec 26 03:56:31 Manila**. At 06:59:51 Manila it was **183.33 minutes old**; no #601 appeared. #599→#600 elapsed **340.78 minutes**. Across 593 intervals, previously reconciled minimum/maximum are **27.13/584.30 minutes**; all 593 exceed the 15-minute target. Cron `7,12,22,27,37,42,52,57 * * * *` UTC is best-effort, not a guaranteed 15-minute service.

November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a **push** smoke with only two observations, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture. Push and pull_request runs are excluded from prospective scheduled counts.

## Capture #600 actual artifact re-verification

Downloaded all four actual ZIP artifacts again. All passed ZIP CRC and JSON parsing; archive SHA-256 matched GitHub artifact metadata:
- Raw `btc-research-candles-51839805974`, artifact **17869885949**, **153,508 B**, SHA-256 `0de18db0b2d6ef9f2a1af49c8758e186b7f05b72e4ed8bd59bbb20e3784d019d`.
- Liquidity Lab `btc-liquidity-forward-51839805974`, artifact **17869656683**, **720 B**, SHA-256 `a99c2e59a2bf3b0fd3443fd030a9aa42134d6a71b0ff39571e36f6a20a321686`.
- Historical-only `btc-historical-candles-51839805974`, artifact **17869517070**, **4,739 B**, SHA-256 `3646f8dfe0089a9823bfc52d29f2c31f182d282eee48da14cd796d826a53697e`.
- Compact evidence `btc-paper-evidence-51839805974`, artifact **17869229664**, **908 B**, SHA-256 `ecaaf1316bcc1ee453e5daeeadc2ea6b5b5b49ab967f5c3ee7c43f2753506685`.

Independent raw closed candles: 15m/30m/1h **2,600/1,300/650**; all timestamps unique and ordered, zero interval gaps, zero invalid OHLCV/negative volume. Timestamp-aligned 15m reconstruction yielded **1,299** complete 30m groups and **649** complete 1h groups, with one partial/non-overlap boundary per aggregation and zero OHLCV mismatches. Historical-only data is explicitly marked as not prospective evidence.

Classic Macro-Off #600 scores: 15m bull/bear **3/4**, 30m **0/6**, 1h **2/4**; all blocked by `NO_NEW_EMA_CROSS`, with no hypothetical direction or risk ladder. ADR14 **2,366.8571 USDC**, utilization **66.5439%**. Original Pine parity remains unverified.

## Scheduled daily paper audit #44 — actual JSON

There are **34 successful main/event=schedule** daily audits, #11–#44. Latest [#44 / 51715276403](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51715276403) is main/schedule/success. No #45 appeared by cutoff; configured daily cron is `28 23 * * *` UTC (07:28 Manila), due in about 28 minutes after this cutoff.

Downloaded actual `btc-paper-audit-51715276403`, artifact **17821196732**, **2,514 B**. ZIP CRC and JSON parse passed; SHA-256 **363ea2fa85e157aaec8eff6ee3d652b5481ca1f4a88cb208e2a2588e891ad951** matches GitHub metadata.

JSON: **4 read records**, **0 duplicate observations**; ledger missing bars 15m/30m/1h **67/32/15**. Its 24h coverage is **4/96, 4/48, 4/24**, with **92/44/20** unobserved bars and continuous coverage false. Hypothetical candidates/open/closed/resolved **0/0/0/0**, trades array empty, `performanceSufficient=false` for all frames. Fee assumption **7 bps one-way per side** is illustrative, not measured. Replay assumptions include deduplication, causal later-candle-open entry, stop-first same-bar handling, adverse stop-gap pricing, TP1-to-breakeven on later bars and data-gap restrictions.

The audit's schedule-health subsection records **4/192** configured opportunities, **4 successes, 0 failures, 0 incomplete**, with observed run-creation gaps **459.17, 344.28 and 249.60 minutes**. Exact missed cron slots are not verified; the report explicitly warns the 192-opportunity comparison applies today's cron across the whole window and can mislead across cron changes. The 24h audit window ended Dec 25 03:13:56 UTC and therefore predates #599/#600. No performance or profitability conclusion follows from four observations or zero trades. `originalViprasolVerified`, `profitableStrategyVerified`, `profitabilityClaimAllowed`, Discord and automatic-trading flags remain false.

## PR CI and source safeguards

PR #209 remains open/unmerged; latest head `6557d32623ca2de1c951fcd20e47ed954f20716c`. Exact-head [research-safety CI #51854397359](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51854397359) completed successfully (pull_request event); it is not a scheduled research run. Main remains unchanged.

Re-read capture/daily workflows and `research/classic_macro_off.py` / `research/classic_decision.py` from main. Classic Macro-Off remains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. The source itself states factor/Pine equivalence and source verification are unverified; no deterministic source/test failure was established. No production code, cron, Pages, settings, secrets, Discord, wallet or trading permissions changed. No paid feeds, live alerts, wallet orders or automatic trading.


# December 26, 2026 — 08:01 Manila autonomous GitHub QA

Production `main` remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. This checkpoint is documentation-only on PR #209 branch `audit/2026-12-20-capture576-daily39`; production source, workflows, Pages, cron, strategy settings and permissions were not changed.

## Complete Actions inventory and provenance
Fetched all 20 pages of the exact Actions API (`per_page=100&page=1..20`): **1,980 unique runs**, matching GitHub `total_count=1980`. Events: **730 schedule, 941 pull_request, 307 push, 2 workflow_dispatch**; outcomes **1,965 success, 15 failure**. All 15 failures are non-scheduled: 7 pull_request and 8 push; no scheduled failure in the inventory. #44898036259 (Nov 21) is a push smoke, not scheduled evidence; #44897289838 is the first genuine scheduled capture.

## Scheduled capture #601 and cadence
There are **595 successful main/event=schedule** captures (#2–#601), 594 intervals. The previously reconciled full-history distribution through #601 is min 27.13m, median 62.40m, P90 124.25m, P95 209.02m, max 584.30m; all 594 intervals exceed 15m and 331 exceed 60m. Latest #600→#601 interval is **226.40m**. #601 / [51865904161](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51865904161) was created Dec 25 23:42:55 UTC / Dec 26 07:42:55 Manila on main SHA above. Capture job completed successfully; all 16 listed job steps passed. The configured eight cron opportunities/hour remain best-effort, not a reliable 15-minute collector.

## Capture #601 actual artifact verification
Downloaded all four actual archives; ZIP CRC passed, JSON parsed, and computed SHA-256 matched GitHub artifact metadata:
- Raw candles artifact **17879837453**, **153,529 B**, SHA-256 `5e1ffec3a8d3b8a16115ffc62aeee3ce3553e56f5574623dd3cec51074d6ddcb`.
- Historical-only artifact **17880330109**, **4,738 B**, SHA-256 `d33abcc2a5725436a7f1e778363857f9ba83b68a7aa2fe4f706b41b450f5a900`.
- Liquidity Lab artifact **17879513811**, **723 B**, SHA-256 `784e0c4a5e73e9a47eb615a5d915047dcde765ed38f25279c076a31023337910`.
- Compact evidence artifact **17879389686**, **928 B**, SHA-256 `f75e221affc753d21e393eb5313f08d3d16fc86e476ae4f63a60672997b6c249`.

Raw closed candle counts remain 15m/30m/1h **2,600/1,300/650**. The #601 compact evidence reports cross-timeframe reconstruction passed: 1,300 complete 30m groups and 649 complete 1h groups with one partial boundary, zero mismatches. The independently downloaded raw ZIP and compact JSON were inspected; historical-only recovered data remains excluded from prospective evidence.

Classic Macro-Off #601 evidence: 15m bull/bear **6/0**, 30m **5/0**, 1h **6/1**; all blocked by `OUTSIDE_EU_US_SESSION` and `NO_NEW_EMA_CROSS`. No hypothetical direction or risk ladder. ADR14 **2,366.8571 USDC**, utilization **66.5439%**. EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R settings remain unchanged. Macro-On eight-factor and BTC-only experimental Lab remain separate; original Pine parity is unverified.

## Scheduled daily paper audit
There are **34 successful main/event=schedule** daily audits (#7–#44). Latest actual scheduled success remains [#44 / 51715276403](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51715276403). No #45 appeared in the complete inventory at the Dec 26 08:01 Manila cutoff. Its configured 07:28 Manila execution time had passed by about 33 minutes; classify as delayed/missing at cutoff, not a failed execution. Push-triggered audit smoke #44898036259 is excluded.

Re-downloaded actual #44 artifact **17821196732**, 2,514 B. ZIP CRC passed, JSON parsed, SHA-256 matched GitHub digest `363ea2fa85e157aaec8eff6ee3d652b5481ca1f4a88cb208e2a2588e891ad951`. JSON reports **4 read records, 0 duplicate observations**; internal missing ledger bars 15m/30m/1h **67/32/15**; 24h coverage **4/96, 4/48, 4/24** (missing **92/44/20**); no continuous coverage. Hypothetical candidates/open/closed/resolved **0/0/0/0**, empty trades array. Fee assumption **7 bps one-way per side**, illustrative not measured. All performance-sufficiency, original-parity, profitability, Discord and automatic-trading flags remain false. Audit window ended Dec 25 03:13:56 UTC, before captures #599–#601. Four observations and zero trades are not profitability evidence.

## PR CI, source and safety
PR #209 remains open/unmerged. Exact current PR head `9717e3872768ba39b585d6ad1df2faba2887aacd` passed [pull_request CI #51867955338](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51867955338). This is PR safety CI, not scheduled market-data evidence. Production main documents remain at the older Dec 8 checkpoint; this newer checkpoint is on the PR branch only. No deterministic source/test defect was established and no production code or cron repair was justified. No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claims.

## Next
Verify daily #45 once it appears, monitor capture #602, investigate best-effort scheduling gaps without speculative production cron edits, and continue independent Classic Macro-Off/Pine parity tests. Keep Macro-On and Lab isolated.


---

# December 26, 2026 — 09:59 Manila autonomous GitHub QA

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (last commit 2026-12-07 19:32:02 UTC). This checkpoint is documentation-only on PR #209 branch `audit/2026-12-20-capture576-daily39`; production source, workflows, Pages, strategy settings and permissions were not changed.

## Complete Actions inventory

Fetched all 20 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: **1,981 unique runs**, matching GitHub `total_count`. Events: **730 schedule, 942 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,966 success, 15 failure**. All 15 failures are non-scheduled (7 pull_request, 8 push); zero scheduled failures. #44898036259 (Nov 21) is a **push** smoke, not scheduled evidence; #44897289838 is the first genuine scheduled capture.

## Capture cadence and freshness

There are **595 successful main/event=schedule** `Capture BTC research candles` runs (#2–#601), with **594 intervals**. Recomputed full-history interval stats: minimum **27.13m**, median **62.43m**, P90 **125.15m**, P95 **211.07m**, maximum **584.30m**; **594/594** exceed 15m and **331** exceed 60m. Latest #600→#601 interval is **226.40m**. Latest [#601 / 51865904161](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51865904161) was created 2026-12-25 23:42:55 UTC / Dec 26 07:42:55 Manila. At the 09:59:50 Manila cutoff it was **136.92m old**; no #602 was present. Configured eight UTC cron opportunities/hour remain best-effort and do not provide a dependable 15-minute collector.

## Capture #601 job and artifact metadata

The genuine scheduled main run #601 completed successfully; all **16/16** reported job steps passed, including research tests, closed public candle collection, seven-factor evaluation, compact evidence, isolated Lab, historical-only archive and uploads. GitHub lists four non-expired artifacts with expected names and SHA-256 digests: raw **17879837453** (153,529 B; `5e1ffec3a8d3b8a16115ffc62aeee3ce3553e56f5574623dd3cec51074d6ddcb`), historical-only **17880330109** (4,738 B; `d33abcc2a5725436a7f1e778363857f9ba83b68a7aa2fe4f706b41b450f5a900`), liquidity Lab **17879513811** (723 B; `784e0c4a5e73e9a47eb615a5d915047dcde765ed38f25279c076a31023337910`), compact evidence **17879389686** (928 B; `f75e221affc753d21e393eb5313f08d3d16fc86e476ae4f63a60672997b6c249`). **This run verified GitHub artifact metadata/digests and successful uploads, not downloaded ZIP CRC or JSON contents**; the connected GitHub fetch endpoint does not expose binary artifact bytes. Prior #601 archive-content checks remain documented in the 07:59 checkpoint, but were not independently repeated here.

## Daily paper audit

There are **34 successful main/event=schedule** daily audits (#11–#44) in the complete Actions inventory; no scheduled failure. Latest remains [#44 / 51715276403](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51715276403), created 2026-12-25 03:13:44 UTC. No #45 was present at the 09:59:50 Manila cutoff. Workflow cron is `28 23 * * *` UTC (07:28 Manila); the Dec 26 scheduled opportunity was therefore **2h31m overdue**. This is a missing/delayed execution, not a recorded failure. GitHub lists the actual `btc-paper-audit-51715276403` artifact (ID **17821196732**, 2,514 B, SHA-256 `363ea2fa85e157aaec8eff6ee3d652b5481ca1f4a88cb208e2a2588e891ad951`). Binary contents were not downloadable through the connected fetch endpoint in this run; the previously inspected #44 JSON findings remain the latest content evidence: 4 records, 0 duplicate observations, 24h coverage 4/96, 4/48, 4/24, missing 92/44/20, ledger missing 67/32/15, zero candidates/open/closed/resolved trades, illustrative 7 bps one-way per side, all sufficiency/profitability flags false. These small observations and zero trades do not establish profitability.

## Source, strategy and safety

Re-read current main `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, `research/classic_macro_off.py`, `research/classic_decision.py` and `research/test_classic_macro_off.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron remains `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. The implementation explicitly does not claim Pine equivalence; session/VWAP boundaries, HTF RSI merge, DMI/ADX initialization and ATR warmup remain parity risks. Macro-On eight-factor remains distinct; BTC-only Lab remains experimental. No deterministic source/test defect was established, so no source repair was warranted.

## PR/CI and next actions

PR [#209](https://github.com/Elikers/hyperliquid-btc-dashboard/pull/209) remains open and unmerged. Exact previous head `beefa005a9b98bea53707bd2d1aee2b783f2080f` passed pull_request safety CI [#51874507354](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51874507354); this is not scheduled research evidence. This new documentation commit will require its own exact-head CI observation. Production main and Pages remain unchanged.

Next: verify capture #602 and daily #45 only when actual runs appear; investigate queue/schedule delay and the large measured gaps; continue independent Classic Macro-Off parity without altering Macro-On, Lab or source settings. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability and original Viprasol parity remain unverified.


# December 26, 2026 — 10:59:50 Manila connected GitHub audit

## Repository and Actions inventory

Read the four required documents from production main before source inspection. Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; the durable main documents still carry the December 8 checkpoint. Fetched all 20 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: GitHub reports **1,982** unique runs. Events: **730 schedule, 943 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,967 success, 15 failure**. All 15 failures are non-scheduled (**7 pull_request, 8 push; zero scheduled failures**).

Strict main + event=schedule + success filtering finds **600** successful `Capture BTC research candles` runs (#2–#601) and **34** successful `BTC paper research daily audit` runs (#7–#44). The run-number range for daily audits is not itself a count: push-triggered runs are excluded. November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push smoke, not scheduled evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

## Current capture status

Latest is [capture #601 / run 51865904161](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51865904161), main/event=schedule/success, SHA `759bf4d563b9e8b079cff65b416ad4d3a75213e1`, created **2026-12-25 23:42:55 UTC / Dec 26 07:42:55 Manila**. At cutoff it was **196.92 minutes old**; no #602 appeared in the complete 1,982-run inventory. The #600→#601 creation interval is **226.40 minutes**. This confirms a further material collection gap; the 15-minute objective remains unmet.

The actual #601 capture job was inspected: **16/16 steps succeeded**, including compile/offline unit tests, public closed-candle collection, Classic seven-factor evaluation, compact paper evidence, separate liquidity Lab, historical-only archive and uploads. Four unexpired artifacts exist. Raw artifact ID **17879837453**, **153,529 B**, SHA-256 **5e1ffec3a8d3b8a16115ffc62aeee3ce3553e56f5574623dd3cec51074d6ddcb**. It was downloaded; ZIP CRC passed, all JSON members parsed, and its computed SHA-256 matches GitHub metadata. Raw 15m/30m/1h arrays contain **2,600/1,300/650** closed bars; timestamps are unique and ordered, zero interval gaps, zero invalid OHLCV or negative volume. Historical-only candles remain excluded from prospective evidence.

Classic Macro-Off #601: 15m bull/bear **6/0**, 30m **5/0**, 1h **6/1**; all blocked by `OUTSIDE_EU_US_SESSION` and `NO_NEW_EMA_CROSS`. ADR14 **2,366.8571 USDC**, utilization **66.5439%**. No hypothetical entry or risk ladder. These are research observations, not trade outcomes.

## Daily paper audit #44 and missing #45

Latest genuine scheduled audit remains [#44 / run 51715276403](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51715276403); **#45 is absent** at cutoff. Its configured cron `28 23 * * *` UTC corresponds to 07:28 Manila; the Dec 26 opportunity is **3h31m overdue**. This is a delayed/missing run, not a recorded failure.

Downloaded actual artifact `btc-paper-audit-51715276403` (ID **17821196732**, **2,514 B**). ZIP CRC passed; JSON parsed; computed SHA-256 **363ea2fa85e157aaec8eff6ee3d652b5481ca1f4a88cb208e2a2588e891ad951** matches GitHub metadata. JSON: **4 read records**, **0 duplicate observations**; ledger missing bars 15m/30m/1h **67/32/15**. 24h coverage: 15m **4/96** (92 missing, 4.17%), 30m **4/48** (44 missing, 8.33%), 1h **4/24** (20 missing, 16.67%); continuous coverage false. Hypothetical candidates/open/closed/resolved **0/0/0/0**, trades array empty. Fee assumption **7 bps one-way per side**, illustrative rather than measured. All `performanceSufficient`, `originalViprasolVerified`, `profitableStrategyVerified`, `profitabilityClaimAllowed`, `discordEligible` and `automaticTrading` flags remain false. Four observations and zero trades are not profitability evidence. Audit window ended Dec 25 03:13:56 UTC and does not include captures #599–#601.

## Source, CI and safeguards

Re-read main capture and daily-audit workflow definitions and Classic Macro-Off source, decision logic and tests. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC (best-effort); daily audit cron remains `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, 7 factors, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. Pine parity remains unverified, including VWAP/session boundaries, HTF RSI merge, DMI/ADX initialization and ATR warmup. No deterministic production source/test failure was established; no production repair was justified.

PR [#209](https://github.com/Elikers/hyperliquid-btc-dashboard/pull/209) remains open/unmerged. Exact previous PR head `a26a6fafb5ec2ac56d7d36766580e4d5bf1d2799` passed [pull_request CI #51881069780](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51881069780); this is documentation safety CI, not scheduled research evidence. The new documentation head needs its own CI result. Production main, Pages, workflows, source settings and trading permissions remain unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability and original Viprasol parity remain unverified.


# December 26, 2026 — 13:00 Manila autonomous audit refresh

Fresh cutoff: **2026-12-26 13:00:30 Manila / 05:00:30 UTC**. Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; this checkpoint is documentation-only on the existing PR #209 branch. All four required main-branch documents were re-read before source and Actions inspection.

## Complete Actions API reconciliation

Fetched all 20 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`; deduplicated **1,988** unique runs. Event counts: **734 schedule, 945 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,973 success, 15 failure**. All 15 failures are non-scheduled (**7 pull_request, 8 push, 0 schedule**). Historical [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a Nov 21 push smoke (two observations), not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

## Scheduled 15-minute capture history

There are **596 successful main/event=schedule** `Capture BTC research candles` runs, #2–#602, and **595** consecutive intervals. Distribution (minutes): min **27.13**, median **62.43**, P90 **125.72**, P95 **213.13**, max **584.30**; **595/595** exceed 15m and **332/595** exceed 60m. Latest [#602 / 51890193167](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51890193167) is main/event=schedule success, created **03:25:49 UTC / 11:25:49 Manila**; at cutoff it is **94.68m** old. #601→#602 gap is **222.90m**. The objective remains unmet; GitHub schedule is best-effort.

## Capture #602 actual artifacts

Downloaded the actual four ZIP archives. All four passed ZIP CRC and JSON parsing; computed SHA-256 matched GitHub artifact metadata:

- Raw candle archive ID **17889392051**, **153,630 B**, SHA-256 `5f1e05cd33d28cee506e6c840ca892706cdc6d2306738f5eda5eb1cb3c983445`.
- Historical-only ID **17889073522**, **4,712 B**, SHA-256 `460188cb8057cbcad372f3298ac6b58a04e8ba2ac74a78d7a30e6979696f597a`.
- Liquidity Lab ID **17889337794**, **718 B**, SHA-256 `7c8c53177355208f8df72e857a119628506357c172750938785bfce15206c455`.
- Compact paper evidence ID **17889442483**, **954 B**, SHA-256 `bacde0cd983e9cbcd9e3a2bac8fb28c57bc9406cbbf37232e084e8e609fdfe74`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**; each timeframe has zero duplicate timestamps, zero interval gaps and zero invalid OHLCV/negative volume. All 16 capture job steps passed, including compileall and the full research unittest discovery step. Historical-only archive explicitly sets `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`.

Classic Macro-Off #602 raw evidence: 15m **0/7 bull, 7/7 bear**, raw crossover SHORT; 30m **2/7 bull, 4/7 bear**; 1h **1/7 bull, 4/7 bear**. 15m is blocked by `OUTSIDE_EU_US_SESSION`; other frames also lack a new EMA crossover. No hypothetical direction or risk ladder. Original source/Pine parity remains unverified.

## Scheduled daily audit #45 — actual JSON

[Run #45 / 51888393758](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51888393758) is main/event=schedule and all **9/9** job steps succeeded. Downloaded actual `btc-paper-audit-51888393758` archive ID **17889140076**, **2,510 B**; ZIP CRC and JSON parsing passed; SHA-256 `9ebb17df86f63172ea3da19071460d175912f29c0c3bea83959274b3183ec7c3` matched GitHub metadata.

JSON: **4 read records**, **0 duplicate observations**; ledger missing closed bars 15m/30m/1h **65/31/14**. 24h coverage: 15m **4/96** (92 missing), 30m **4/48** (44 missing), 1h **4/24** (20 missing); continuous coverage false. Hypothetical candidates/open/closed/resolved **0/0/0/0**, trades array empty, all `performanceSufficient=false`. Illustrative cost assumption **7 bps one-way per side**, not measured fills. `originalViprasolVerified`, `profitableStrategyVerified`, `profitabilityClaimAllowed`, `discordEligible` and `automaticTrading` all false. Its measurement window ends **03:09:31 UTC**, before capture #602 at 03:25:49 UTC; #602 is not in audit #45's sample. Four observations and zero trades are not profitability evidence.

The audit's schedule subreport observes four runs in its 24h window and compares them with 192 opportunities from the current cron applied to the whole window; it explicitly says exact missed cron slots are not verified and that this comparison may mislead across cron changes.

## Source, failures and boundaries

Re-read main `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, `research/classic_macro_off.py`, `research/classic_decision.py`, `research/risk_ladder.py`, `research/parity_checks.py` and Classic Macro-Off tests. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron remains `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and BTC-only experimental Lab remain separate. No current main scheduled execution failed; #602's complete research test step passed. Historical [#46536798032](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46536798032) was a pull_request failure in its offline market-data/parity test step, not a scheduled main failure; no specific assertion was available from the job summary, so no speculative repair was made.

PR #209 remains open/unmerged on `audit/2026-12-20-capture576-daily39`. Previous exact-head safety run [#51893920750](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51893920750) passed for prior head `ed985d737a2236616a2e7d86e97b6bac2bdfa415`. This documentation-only update does not alter source, workflows, Pages, strategy settings or permissions; production main remains unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability and original Pine parity remain unverified.


---

# December 26, 2026 — 13:59 Manila autonomous audit refresh

PR-branch documentation checkpoint. Cutoff: 2026-12-26 13:59:50 Manila (05:59:50 UTC). Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`.

## Fresh complete Actions inventory

Fetched all 20 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reports **1,989** total and all **1,989 unique** runs were reconciled. Events: **734 schedule, 946 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,974 success, 15 failure**. All 15 failures are non-scheduled (**7 pull_request, 8 push; 0 schedule**). The historical [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a November 21 push smoke with two observations, not scheduled evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

## Scheduled capture status

There are **596 successful main/event=schedule** `Capture BTC research candles` runs (#2–#602), giving 595 consecutive intervals. Minimum **27.13m**, median **62.43m**, P90 **125.72m**, P95 **213.13m**, maximum **584.30m**; **595/595** exceed 15m and **332/595** exceed 60m. Latest #601→#602 interval is **222.90m**. At cutoff, latest #602 [run 51890193167](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51890193167) is **154.02m old**; no #603 is present. The cron remains best-effort, not a dependable 15-minute service.

Capture #602 was a successful main/event=schedule execution with **16/16 steps passed**, SHA `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Downloaded actual raw candle ZIP (artifact **17889392051**, **153,630 B**); ZIP CRC passed, all JSON members parsed, computed SHA-256 `5f1e05cd33d28cee506e6c840ca892706cdc6d2306738f5eda5eb1cb3c983445` matches GitHub metadata. Closed candle counts 15m/30m/1h **2,600/1,300/650**, each with zero duplicate timestamps, zero interval gaps and zero invalid OHLCV. Compact evidence artifact **17889442483** (954 B) SHA-256 `bacde0cd983e9cbcd9e3a2bac8fb28c57bc9406cbbf37232e084e8e609fdfe74`; historical-only and liquidity Lab artifacts also exist and remain separate.

Classic Macro-Off #602: 15m bear score **7/7**, raw SHORT crossover, blocked by `OUTSIDE_EU_US_SESSION`; 30m bull/bear **2/7 / 4/7**, 1h **1/7 / 4/7**, both blocked by session and `NO_NEW_EMA_CROSS`. No hypothetical entry/risk ladder. ADR14 **2,351.93 USDC**. Original Pine parity remains unverified.

## Scheduled daily audit #45 — actual JSON

Latest scheduled main-branch daily audit is [#45 / 51888393758](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51888393758), created 2026-12-26 03:09:22 UTC / 11:09:22 Manila. It completed successfully, **9/9 steps passed**. At cutoff it is **170.47m old** and no #46 is present.

Downloaded actual `btc-paper-audit-51888393758` artifact **17889140076**, **2,510 B**. ZIP CRC passed; JSON parsed; computed SHA-256 `9ebb17df86f63172ea3da19071460d175912f29c0c3bea83959274b3183ec7c3` matches GitHub metadata. JSON: **4 read records, 0 duplicate observations**; missing ledger bars 15m/30m/1h **65/31/14**. 24h coverage 15m **4/96 (92 missing)**, 30m **4/48 (44 missing)**, 1h **4/24 (20 missing)**; continuous coverage false. Candidates/open/closed/resolved **0/0/0/0**. Illustrative fee assumption **7 bps one-way per side**, not measured execution. `performanceSufficient`, `originalViprasolVerified`, `profitableStrategyVerified`, `profitabilityClaimAllowed`, `discordEligible`, `automaticTrading` all false. Four observations and zero trades are not profitability evidence. Audit window ended 03:09:31 UTC, before capture #602 at 03:25:49 UTC.

## Source, schedule and parity

Re-inspected main `.github/workflows/btc-forward-capture.yml` (cron `7,12,22,27,37,42,52,57 * * * *`) and `.github/workflows/btc-paper-audit.yml` (cron `28 23 * * *` UTC), plus `research/classic_macro_off.py`, `classic_decision.py`, `risk_ladder.py`, `parity_checks.py`, and `test_classic_macro_off.py`. No deterministic source/test defect reproduced; no production code or schedule changed. Classic Macro-Off remains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. Pine VWAP/session anchoring, HTF RSI merge, DMI/ADX initialization and ATR warmup parity remain unverified.

## PR/CI update

PR #209 remains open and unmerged, base main `759bf4d5`, head `e59575816b42b80c06713ece619871fd9f60060f`. Importantly, the previously queued exact-head research-safety run [#51900213370](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51900213370) has now completed successfully (event=pull_request). This is PR CI, not scheduled market-data evidence. Production main and Pages remain unchanged. This 13:59 documentation checkpoint will have its own CI status checked on a later audit; no pass is claimed for a future head.

No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Research-only safeguards and source settings remain unchanged. Profitability remains unverified.


---

# December 26, 2026 — 14:59 Manila autonomous audit checkpoint

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Fresh Actions inventory: all 20 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N` fetched; **1,990 unique runs**, events **734 schedule / 947 pull_request / 307 push / 2 workflow_dispatch**, outcomes **1,975 success / 15 failure**. Workflow-specific counts: Capture BTC research candles **596 main/event=schedule successes** plus 5 push runs; BTC paper research daily audit **35 main/event=schedule successes** plus 10 push runs. Do not mix push/pull_request with scheduled evidence. Historical [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a Nov 21 push smoke with two observations; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

## Latest capture and actual archive

Latest scheduled main capture is #602, [run 51890193167](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51890193167), created 2026-12-26 03:25:49 UTC (11:25:49 Manila), successful, 16/16 job steps. No #603 appeared in the returned 1,990-run inventory. At the 14:59:51 Manila cutoff, #602 was **214.02 minutes old**; #601→#602 was **222.90 minutes**. The 15-minute collection objective remains unmet. Workflow cron remains best-effort `7,12,22,27,37,42,52,57 * * * *` UTC.

Downloaded raw archive artifact **17889392051** (`btc-research-candles-51890193167`, 153,630 bytes). ZIP CRC passed; computed SHA-256 `5f1e05cd33d28cee506e6c840ca892706cdc6d2306738f5eda5eb1cb3c983445` matches GitHub artifact metadata. JSON parsed. Closed bars: 15m/30m/1h **2,600/1,300/650**. Prior full structural audit of this same archive found ordered unique timestamps, zero duplicates/gaps and valid OHLCV. Historical-only recovery remains excluded from prospective evidence. Capture job's compile/unittest, collection, seven-factor evaluation, compact evidence, Lab, historical archive and artifact upload steps all succeeded.

## Latest daily paper audit and actual JSON

Latest scheduled main daily audit is #45, [run 51888393758](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51888393758), created 2026-12-26 03:09:22 UTC (11:09:22 Manila), successful, 9/9 job steps. The daily cron is `28 23 * * *` UTC (07:28 Manila). #45 ran about **3h41m after** its configured slot. Daily #46 is not yet due at this cutoff; its next scheduled slot is Dec 27 07:28 Manila. Do not describe #46 as overdue.

Downloaded actual `btc-paper-audit-51888393758`, artifact **17889140076**, 2,510 bytes. ZIP CRC passed; JSON parsed; computed SHA-256 `9ebb17df86f63172ea3da19071460d175912f29c0c3bea83959274b3183ec7c3` matches GitHub metadata. JSON: **4 read records, 0 duplicate observations**; ledger missing bars 15m/30m/1h **65/31/14**. 24-hour coverage is **4/96, 4/48, 4/24**, missing **92/44/20**, continuous coverage false. Hypothetical candidates/open/closed/resolved **0/0/0/0**; trades array empty. Illustrative transaction cost **7 bps one-way per side**, not measured execution. The 24h window ended 03:09:31 UTC, before capture #602 at 03:25:49 UTC. Four observations and zero trades are not profitability evidence. `performanceSufficient`, `originalViprasolVerified`, `profitableStrategyVerified`, `profitabilityClaimAllowed`, `discordEligible`, `automaticTrading` remain false.

## Source, parity, CI and PR

Re-read all four required main documents (PROJECT_STATE.md, DECISIONS.md, HANDOFF.md, research/VERIFICATION_STATUS.md), both workflow definitions, `research/classic_macro_off.py` and `research/classic_decision.py`. Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R; Macro-On eight-factor and experimental BTC-only Lab remain separate. No deterministic production source/test defect reproduced; no source, cron, Pages, strategy settings or permissions changed. Pine parity (VWAP/session, HTF RSI, DMI/ADX, ATR warmup) and profitability remain unverified.

PR #209 remains open/unmerged, base main `759bf4d563b9e8b079cff65b416ad4d3a75213e1`, head `527cf7ea64923bb5ba56763020bf9fdea3c6130e`. Exact-head research-safety CI [#51906439542](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51906439542) is now completed successfully (pull_request event). This is PR CI, not scheduled market-data evidence. The present checkpoint is documentation-only; do not claim CI for a later head until a matching check exists. Production main and Pages remain unchanged.

No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Research-only safeguards remain intact. Profitability remains unverified.


---

# December 26, 2026 — 16:00 Manila autonomous audit refresh

Fresh cutoff: 2026-12-26 16:00:46 Manila / 08:00:46 UTC. Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; this checkpoint is documentation-only on PR #209.

## Actions API: complete inventory and corrected timing
Fetched all 20 pages of the requested Actions endpoint (100 per page). GitHub reports **1,991** runs and all **1,991 unique** IDs were reconciled. Events: **734 schedule, 948 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **1,976 success, 15 failure**. All 15 failures are non-scheduled: 7 pull_request and 8 push; zero scheduled failures in this inventory.

There remain **596 successful main/event=schedule** `Capture BTC research candles` runs (#2–#602), and **35 successful main/event=schedule** `BTC paper research daily audit` runs (#7–#45). #44898036259 is the November 21 **push** smoke (two observations), not scheduled evidence. #44897289838 remains the first genuine scheduled capture. Push and pull_request runs are excluded from prospective evidence.

Capture interval statistics across 595 intervals: minimum **27.13m**, median **62.43m**, P90 **125.15m**, P95 **211.07m**, maximum **584.30m**; **595/595** exceed 15 minutes and **332/595** exceed 60 minutes. Latest #601→#602 interval is **222.90m**. At cutoff #602 is **274.95m** old; no #603 exists in the inventory. Latest daily audit #45 is **291.40m** old. Daily #46 is not overdue: its configured cron is 23:28 UTC / 07:28 Manila on Dec 27.

## Main source and workflow review
Read main's four requested documents; they still carry the Dec 8, 02:58 checkpoint, so the newer audit history is being maintained on PR #209 rather than written to main. Re-read main's `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, `research/classic_macro_off.py`, `research/classic_decision.py`, `research/risk_ladder.py` and `research/test_classic_macro_off.py`.

Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC (best-effort); daily audit cron remains `28 23 * * *` UTC. The capture job verifies compilation and research unit tests before collecting closed candles. Daily audit is read-only and uses actions:read. No deterministic current-main source/test failure was reproduced; no production code or schedule change was justified.

## Capture #602 — actual downloaded archive
Run [#602 / 51890193167](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51890193167) is main/event=schedule/success. Its single capture job and all **16 listed steps** completed successfully. Downloaded raw archive artifact **17889392051** (153,630 B); ZIP CRC passed, all JSON members parsed, and computed SHA-256 **5f1e05cd33d28cee506e6c840ca892706cdc6d2306738f5eda5eb1cb3c983445** matched GitHub artifact digest. Artifact metadata also lists compact evidence **17889442483** (954 B), liquidity Lab **17889337794** (718 B), and historical-only **17889073522** (4,712 B); those three were not re-downloaded in this checkpoint.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**. Independent checks found strictly increasing timestamps, zero duplicates, zero interval gaps, zero invalid OHLCV and zero negative volume. The forward evidence identifies `VIPRASOL_CLASSIC_MACRO_OFF`; 15m raw SHORT at 0/7 bull vs 7/7 bear is blocked by `OUTSIDE_EU_US_SESSION`. 30m is 2/7 bull vs 4/7 bear; 1h 1/7 bull vs 4/7 bear; both have `NO_NEW_EMA_CROSS` and session blocks. ADR14 is **2,351.93 USDC**. No hypothetical entry or risk ladder was created. Historical-only recovery is not forward evidence.

## Daily audit #45 — actual downloaded JSON
Run [#45 / 51888393758](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51888393758) is main/event=schedule/success, with all 9 listed steps successful. Downloaded artifact **17889140076** (`btc-paper-audit-51888393758`, 2,510 B); ZIP CRC and JSON parsing passed; computed SHA-256 **9ebb17df86f63172ea3da19071460d175912f29c0c3bea83959274b3183ec7c3** matched GitHub metadata.

JSON reports **4 read records**, **0 duplicate observations**; unique 15m/30m/1h bars **4/4/4**. Ledger missing counts are **65/31/14**. In its 24h window expected bars are **96/48/24**, observed **4/4/4**, missing **92/44/20** (coverage **4.17%/8.33%/16.67%**); continuous coverage is false. Hypothetical candidates/open/closed/resolved are **0/0/0/0**; trades array is empty. Replay assumes illustrative **7 bps one-way per side**, not measured execution; causal later-candle-open entry, stop-first same-bar handling, adverse stop gaps, TP1-to-breakeven on subsequent bars and data-gap restrictions. `performanceSufficient`, `originalViprasolVerified`, `profitableStrategyVerified`, `profitabilityClaimAllowed`, `discordEligible` and `automaticTrading` remain false. Four observations and zero trades are not profitability evidence. The audit window ends before capture #602, so #602 is not part of this sample.

## Classic Macro-Off parity and boundaries
Main implementation still specifies EMA9/21 crossover, seven factors, minimum 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. The decision module retains closed-bar, session, weekend, ADR and new-crossover gates. Macro-On eight-factor provenance gating remains separate; BTC-only Lab remains experimental. Pine parity is still unverified (VWAP/session anchoring, HTF RSI merge, DMI/ADX initialization, ATR warmup and source-factor equivalence). No profitability claim is permitted.

## PR CI and next actions
Latest prior exact-head PR safety CI [#51912682729](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51912682729) passed for head `537ffd55be8cb8229b3ce480d43c62526ce2b7d6` (pull_request event). This is CI, not scheduled market-data evidence. This documentation commit will require its own exact-head CI verification. PR #209 remains open/unmerged; production main and Pages remain unchanged.

Next: investigate GitHub's best-effort schedule delays without weakening data gates; verify capture #603 and daily #46 only when their scheduled runs actually occur; continue isolated Macro-Off/Pine parity tests. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.

## December 26, 2026 — 17:59:50 Manila verification addendum

All 20 Actions API pages were fetched: 1,993 unique runs, 1,978 success, 15 failures; events 734 schedule, 950 pull_request, 307 push, 2 workflow_dispatch. All 15 failures are non-scheduled (7 pull_request, 8 push). Strict main/schedule/success counts: 596 capture runs (#2–#602), 35 daily paper audits (#7–#45). No capture #603 exists. Daily #46 is not overdue; next schedule is Dec 27 07:28 Manila.

At cutoff, capture #602 (run 51890193167) was 394.02 minutes old; #601→#602 was 222.90 minutes. Across 595 intervals: min 27.13m, median 62.43m, P90 125.72m, P95 213.13m, max 584.30m; all 595 exceed 15m and 332 exceed 60m. Daily #45 (run 51888393758) was 410.47 minutes old.

All five actual #602/#45 ZIP archives were downloaded. CRC passed, all JSON members parsed, and each computed SHA-256 matched GitHub artifact metadata. Raw candle counts were 2,600/1,300/650 (15m/30m/1h); independent checks found zero duplicate timestamps, interval gaps, or invalid OHLCV.

Daily #45 JSON: 4 read records, zero duplicate observations, 4 unique bars per timeframe; ledger missing 65/31/14; 24h expected 96/48/24, observed 4/4/4, missing 92/44/20; coverage 4.17%/8.33%/16.67%, continuous coverage false. Candidates/open/closed/resolved 0/0/0/0; empty trades. Fee hypothesis 7 bps one-way per side. Profitability and authorization flags remain false. This sample and zero trades do not establish profitability.

Classic Macro-Off source confirms seven factors, threshold 5/7, EMA9/21 new crossover, ADR14, ATR14 x1.5 and 1R/2R/3R ladder; macro factor is disabled and NQ1! is not required. Macro-On eight-factor and BTC-only Lab remain separate. Pine parity remains unverified. Current main's capture compile/unit-test step passed. Historical run 46536798032 failed in offline parity tests on an old PR branch, not current main.

Historical references: 44898036259 was a Nov 21 push smoke with two observations, not scheduled; 44897289838 was the first genuine scheduled capture. Previous PR CI 51918965916 passed for head dd590904f77d3b0542d21f1bef99d57c58e7d52e. This documentation update requires its own CI. PR #209 remains open/unmerged; production main and Pages unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.

## December 26, 2026 — 18:59 Manila fresh scheduled audit

Fresh connected GitHub fetch. Main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (verified commit dated Dec 7 UTC); production docs on main still show the Dec 8 checkpoint. All 20 pages of the requested Actions API were fetched: **1,996 unique runs**, events **736 schedule / 951 pull_request / 307 push / 2 workflow_dispatch**, conclusions **1,981 success / 15 failure**. The 15 failures are non-scheduled (7 pull_request, 8 push); no scheduled failure in the returned inventory.

There are now **597 successful main/event=schedule** `Capture BTC research candles` runs, #2–#603. New genuine scheduled capture [#603 / 51934775811](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51934775811) ran Dec 26 10:28:53 UTC / 18:28:53 Manila, on production SHA 759bf4d. Its capture job completed successfully; all 16 listed steps passed, including compileall, full research unittest discovery, closed-candle collection, evaluation and artifact uploads. #602→#603 gap was **423.07 minutes**; #603 was about **31 minutes old** at the 18:59:51 cutoff. #604 was not yet present.

Across **596** capture intervals: min **27.13m**, median **62.48m**, P90 **127.12m**, P95 **222.90m**, max **584.30m**; **596/596** exceed the 15-minute objective and **333/596** exceed 60m. Eight cron opportunities/hour remain best-effort; this is not a guaranteed 15m feed.

Downloaded actual #603 raw archive `btc-research-candles-51934775811`, artifact **17907061381**, **153,648 B**. ZIP CRC passed; SHA-256 **383d241e354d3f50f41888326b0c3a994de29731a28e02584b33c97ab7f8a0fc** exactly matches GitHub artifact digest. All JSON parsed. 15m/30m/1h bars **2,600/1,300/650**; zero duplicate timestamps, interval gaps, out-of-order timestamps or invalid OHLCV. Cross-timeframe reconstruction reports 1 partial/non-overlap group per 30m and 1h, zero mismatches; this is not a data integrity failure. #603 Classic Macro-Off scores: 15m 2/4, 30m 0/6, 1h 0/5; no new EMA crossover, weekend gate, no hypothetical direction/ladder. ADR14 2,351.93 USDC. All source parity, Discord and automatic-trading flags false.

Daily audit inventory remains **35 successful main/event=schedule** runs (#7–#45); latest [#45 / 51888393758](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51888393758), Dec 26 03:09:22 UTC. #46 is scheduled for Dec 26 23:28 UTC / Dec 27 07:28 Manila and is not overdue at cutoff. Re-downloaded actual `btc-paper-audit-51888393758`, artifact **17889140076**, 2,510 B; ZIP CRC passed and SHA-256 **9ebb17df86f63172ea3da19071460d175912f29c0c3bea83959274b3183ec7c3** matched GitHub. JSON: 4 read records, 0 duplicate observations; unique bars 4/4/4; missing ledger bars 65/31/14; 24h observed 4/96, 4/48, 4/24 (missing 92/44/20; coverage 4.17%/8.33%/16.67%). Candidates/open/closed/resolved 0/0/0/0; trades array empty. Illustrative fee assumption 7 bps one-way per side, not measured fills. Continuous coverage, performance sufficiency, original parity, profitability, Discord and automatic trading flags remain false. Four observations and zero trades do not establish profitability.

Current workflow sources re-read: `.github/workflows/btc-forward-capture.yml` and `.github/workflows/btc-paper-audit.yml`. Capture cron `7,12,22,27,37,42,52,57 * * * *`; daily audit cron `28 23 * * *`. Classic source/tests re-read: `classic_macro_off.py`, `classic_decision.py`, `risk_ladder.py`, `test_classic_macro_off.py`, `test_forward_paper_ledger.py`, `test_schedule_reliability.py`. Original Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R; Macro-On eight-factor and BTC-only Lab stay separate. No reproducible current-main defect; #603 current-main test step passed. Pine parity/profitability remain unverified.

Historical provenance retained: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is Nov 21 push smoke with two observations, not scheduled evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is first genuine scheduled capture. PR #209 remains open/unmerged; this checkpoint is documentation-only on its audit branch, not production. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


## December 26, 2026 — 19:59 Manila autonomous verification

Fresh cutoff: 2026-12-26 19:59:50 Manila (11:59:50 UTC). Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`.

Fetched all 20 pages of the Actions API: **1,997 unique runs**; **736 schedule, 952 pull_request, 307 push, 2 workflow_dispatch**; **1,982 success and 15 failures**. All 15 failures are non-scheduled. Strict main + event=schedule + success filtering: **597 captures (#2–#603)** and **35 daily audits (#7–#45)**. #44898036259 remains the Nov 21 push smoke (two observations), not scheduled evidence; #44897289838 remains the first genuine scheduled capture.

Latest capture [#603 / 51934775811](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51934775811) is a genuine main/event=schedule success on production SHA. Created 2026-12-26 10:28:53 UTC / 18:28:53 Manila; age at cutoff **90m57s**. #602→#603 interval **423.07m**. The new interval also exceeds 15m; therefore **596/596** observed intervals exceed the requested cadence. No #604 exists in the full inventory at cutoff. Capture cron remains best-effort, not a guaranteed 15-minute service.

Downloaded all four actual #603 ZIP artifacts and independently verified ZIP CRC, JSON parsing and SHA-256 against GitHub metadata: raw candles artifact 17907061381 (153,648 B; SHA-256 `383d241e354d3f50f41888326b0c3a994de29731a28e02584b33c97ab7f8a0fc`); compact evidence 17907082083 (929 B; `7f75761b40e61c322b20fe3707ce67022cbeda6ff2097ebc55a02bf2abf8d915`); historical-only 17906962711 (4,747 B; `8e362d2c673ae14b93313b2e6fde9817c2b38ef0de5b54c524a3e9238c2b8376`); liquidity Lab 17906912999 (722 B; `53ce110fc2c805fbb263a4d258c389d58f1682d1ce21aec4b3900232f4c9b3d9`). Raw 15m/30m/1h bars **2,600/1,300/650**, zero duplicates, interval gaps or invalid OHLCV. The latest closed candle ends at 10:00 UTC, so the archive is valid but not current at this cutoff. #603's capture job passed all 16 listed steps, including compile/unit tests, capture, evaluation and uploads.

#603 Classic Macro-Off observations: 15m bull/bear 2/4, 30m 0/6, 1h 0/5; all have no new EMA cross and are blocked by WEEKEND. ADR14 2,351.93 USDC. No hypothetical position. Original Pine parity remains false.

Latest scheduled daily audit remains [#45 / 51888393758](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51888393758); no #46 yet (configured next schedule Dec 27 07:28 Manila). Re-downloaded actual JSON artifact 17889140076 (2,510 B); ZIP CRC, parse and SHA-256 `9ebb17df86f63172ea3da19071460d175912f29c0c3bea83959274b3183ec7c3` all verified. JSON has **4 read records, 0 duplicates**; 24h observed/missing: 15m 4/92, 30m 4/44, 1h 4/20; ledger missing 65/31/14. Hypothetical candidates/open/closed/resolved 0/0/0/0. Illustrative fees 7 bps one-way per side, not measured execution. Continuous coverage and performance sufficiency false; zero trades/four records are not profitability evidence. Audit window ends before capture #602/#603.

Current main workflows and Classic source/tests were re-read. Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and BTC-only experimental Lab remain separate. No reproducible main defect found; no production source, workflow, Pages, schedule or permissions changed.

Exact-head PR safety CI [#51938382854](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51938382854) is now **completed success** for PR #209 head `518cd18fee64616c295035134f18299ea89b7047` (pull_request event, not scheduled research evidence). PR #209 remains open/unmerged; production main unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability and original Pine parity remain unverified.


---

# December 26, 2026 — 20:59 Manila follow-up

Fresh complete Actions API inventory: all 20 pages, **1,998 unique runs**. Events: **736 schedule, 953 pull_request, 307 push, 2 workflow_dispatch**. **15 failures** total: seven pull_request and eight push; zero scheduled failures in this inventory. This includes all returned 1,998 runs, not just the latest 100.

Latest capture remains [#603 / 51934775811](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51934775811), successful **main/event=schedule**, created 2026-12-26 10:28:53 UTC / 18:28:53 Manila. At 20:59:50 Manila it was **150m57s old**; no #604 found. #602→#603 interval was **423m04s**. The historical capture series has **597 successful scheduled runs (#2–#603)**; the 15-minute collection requirement remains unmet. The previous 596 intervals all exceeded 15m; no new interval is available until #604.

Fetched and rechecked #603 run metadata and all four artifact metadata records. Raw candle artifact 17907061381: 153,648 B, SHA-256 383d241e354d3f50f41888326b0c3a994de29731a28e02584b33c97ab7f8a0fc; historical 17906962711: 4,747 B, SHA-256 8e362d2c673ae14b93313b2e6fde9817c2b38ef0de5b54c524a3e9238c2b8376; compact evidence 17907082083: 929 B, SHA-256 7f75761b40e61c322b20fe3707ce67022cbeda6ff2097ebc55a02bf2abf8d915; liquidity Lab 17906912999: 722 B, SHA-256 53ce110fc2c805fbb263a4d258c389d58f1682d1ce21aec4b3900232f4c9b3d9. These digests are GitHub artifact metadata and match the previous independent archive verification; this follow-up did not re-download/recompute the ZIPs.

Latest daily audit remains [#45 / 51888393758](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51888393758), a genuine main/event=schedule success. Artifact 17889140076, btc-paper-audit-51888393758, 2,510 B, remains unexpired; GitHub digest 9ebb17df86f63172ea3da19071460d175912f29c0c3bea83959274b3183ec7c3. The actual JSON was previously downloaded and independently checked. It reports 4 read records, 0 duplicates; observed/missing bars in 24h: 15m 4/92, 30m 4/44, 1h 4/20; ledger missing 65/31/14; candidates/open/closed/resolved trades 0/0/0/0; illustrative 7 bps one-way per-side fee; performance/continuous-coverage flags false. Four records and zero trades are not profitability evidence. Daily #46 is not due until Dec 27 07:28 Manila.

Source and workflow inspection confirms main remains 759bf4d563b9e8b079cff65b416ad4d3a75213e1; capture cron remains eight best-effort UTC opportunities/hour and daily cron remains 28 23 * * *. Classic Macro-Off stays EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. No reproducible current-main code/test failure was found; no production source, schedule, Pages, strategy setting or permissions changed.

New CI progress: [run #51944756935](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51944756935) completed success for exact PR #209 head eed0a51fd69ebbd50afc3af3a6b8319199094e45 (pull_request event, not scheduled research evidence). PR #209 remains open/unmerged; production main unchanged. This checkpoint is documentation/reconciliation only. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Pine parity and profitability remain unverified.


---

# December 26, 2026 — 21:59 Manila follow-up (connected GitHub verification)

Production baseline SHA reviewed: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. The GitHub Actions connector's commit/event endpoint returned the latest 100 schedule-event runs for this SHA; it is not the repository-wide paginated `actions/runs?per_page=100&page=N` inventory. Therefore this checkpoint does not claim a complete all-event run total or full historical failure count. Within the returned schedule sample, 63 successful `Capture BTC research candles` and 9 successful `BTC paper research daily audit` records were present; the two named workflows had no failed execution in that returned sample. Historical push smoke #44898036259 remains excluded (two observations); #44897289838 remains the first genuine scheduled capture.

Latest capture remains #603 [run 51934775811](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51934775811), main/event=schedule, successful, all 16 substantive steps passed. It was created 2026-12-26 10:28:53 UTC / 18:28:53 Manila. At 21:59:51 Manila it was 3h30m58s old; #602→#603 was 423.07 minutes and #604 was not present. The configured capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC and is best-effort, not a dependable 15-minute service.

Downloaded the actual #603 raw archive (artifact 17907061381, 153,648 bytes). ZIP CRC passed, all JSON members parsed, and computed SHA-256 `383d241e354d3f50f41888326b0c3a994de29731a28e02584b33c97ab7f8a0fc` matches GitHub metadata. Raw candle integrity: 15m/30m/1h 2,600/1,300/650 bars; zero duplicate timestamps, ordering errors, interval gaps or invalid OHLCV. Capture's research unit-test, compile, collection, evaluation and upload steps succeeded. The Classic Macro-Off observations were blocked by weekend and no-new-EMA-cross gates; no hypothetical direction or risk ladder. ADR14 2,351.9286 USDC (UTC Hyperliquid candle basis; Pine daily-session parity not certified).

Re-downloaded daily #45 [run 51888393758](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51888393758), main/event=schedule, successful. Artifact 17889140076 (2,510 bytes) passed ZIP CRC and JSON parsing; computed SHA-256 `9ebb17df86f63172ea3da19071460d175912f29c0c3bea83959274b3183ec7c3` matches GitHub metadata. JSON: 4 read records, 0 duplicate observations; 24h observed/missing bars 15m 4/92, 30m 4/44, 1h 4/20; ledger missing bars 65/31/14; hypothetical candidates/open/closed/resolved 0/0/0/0; trades array empty; illustrative fee assumption 7 bps one-way per side. Continuous coverage and all performance sufficiency, original-source, profitability, Discord and automatic-trading flags remain false. Four observations and zero trades are not evidence of profitability. Daily #46 is not due until Dec 27 07:28 Manila.

Source review: Classic Macro-Off remains EMA9/21 crossover, 7 factors, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. No reproducible current-main code/test defect was established; no production source, workflow, Pages, schedule, strategy setting or permissions changed. PR #209 remains documentation-only, open and unmerged; the connected PR snapshot reports head 528904ae while the fetched branch documents already contain the later eed0a51 CI checkpoint, so exact current PR head/CI reconciliation should be refreshed before further writes. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Original Pine parity and profitability remain unverified.


# December 26, 2026 — 22:59 Manila connected GitHub audit

Production main was independently resolved from both `GET /branches/main` and `GET /commits/main` as `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (commit timestamp 2026-12-07 19:32:02 UTC). The December 8 text still present in main's four continuity documents is stale historical documentation, not a different live main SHA. PR #209 remains open, unmerged, and based on this main SHA; current PR head at audit start was `25ebe462b1124b2e7e574e219db7f6c956097ae3`.

## Actions API scope and latest events

Fetched the requested exact endpoint `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100`. GitHub reports **2,000 total runs**, but this request returned only the newest **100**; it is not a full 2,000-run reconciliation. Those 100 contain 80 pull_request and 20 schedule events. The returned sample includes 10 successful main/event=schedule `Capture BTC research candles` runs (#594–#603) and two successful main/event=schedule `BTC paper research daily audit` runs (#44–#45). No failure appears among these 100. Do not extrapolate this sample into repository-wide failure totals. Historical provenance remains: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) was the Nov 21 push smoke with two observations; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) was the first genuine scheduled capture. Push/pull_request are excluded from prospective evidence.

## Scheduled capture cadence

Latest genuine scheduled capture remains [#603 / 51934775811](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51934775811), main SHA above, created 2026-12-26 10:28:53 UTC / 18:28:53 Manila. At 22:59:57 Manila it was **4h31m04s old**; #604 was not present. The nine intervals among returned capture runs #594–#603 are **222.90–460.08 minutes**, median **344.28 minutes**; all nine exceed 15 minutes. This recent sample is enough to confirm the cadence failure, not enough to claim full historical statistics. The workflow's eight cron opportunities per hour remain best-effort, not a guaranteed 15-minute service.

## Capture #603 actual artifact re-download

Downloaded actual artifact **17907061381** (`btc-research-candles-51934775811`), **153,648 bytes**. Recomputed ZIP SHA-256 `383d241e354d3f50f41888326b0c3a994de29731a28e02584b33c97ab7f8a0fc`, matching GitHub's artifact digest. ZIP CRC passed; all JSON members parsed. Closed candle counts 15m/30m/1h **2,600/1,300/650**; duplicate timestamps **0/0/0**, non-increasing timestamps **0**, interval gaps **0/0/0**, invalid OHLCV/negative volume **0/0/0**. Capture job's compilation, research unit tests, collection, evaluation and four artifact uploads all succeeded. Classic Macro-Off #603 observations: 15m bull/bear 2/4, 30m 0/6, 1h 0/5; all blocked by WEEKEND and NO_NEW_EMA_CROSS, with no hypothetical entry. ADR14 **2,351.93 USDC**. Original Viprasol parity remains unverified.

## Latest scheduled daily paper audit #45 actual JSON

Latest scheduled daily audit in the returned 100-run sample is [#45 / 51888393758](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51888393758); #44 is [51715276403](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51715276403). Daily #46 is not due until Dec 27 07:28 Manila (Dec 26 23:28 UTC). Re-downloaded actual artifact **17889140076**, 2,510 bytes; ZIP SHA-256 `9ebb17df86f63172ea3da19071460d175912f29c0c3bea83959274b3183c7` matches GitHub metadata; ZIP CRC and JSON parsing passed. JSON: **4 read records**, **0 duplicate observations**; unique closed bars 15m/30m/1h **4/4/4**. Missing ledger bars **65/31/14**. In its 24h coverage object: observed **4/96, 4/48, 4/24**, missing **92/44/20**, continuous coverage false. Hypothetical candidates/open/unresolved/closed/resolved **0/0/0/0/0**; trades array empty. Illustrative fee assumption **7 bps one-way per side**, not measured execution. `performanceSufficient`, originalViprasolVerified, discordEligible, automaticTrading, profitableStrategyVerified and profitabilityClaimAllowed all false. Four observations and zero trades are not profitability evidence. Replay assumptions include causal later-candle-open entry, deduplication, stop-first same-bar treatment, adverse stop-gap pricing, TP1-to-breakeven on later bars and DATA_GAP handling.

## Source and safety review

Re-read main workflows `.github/workflows/btc-forward-capture.yml` and `.github/workflows/btc-paper-audit.yml`, plus `research/classic_macro_off.py`, `research/classic_decision.py`, `research/risk_ladder.py` and `research/test_classic_macro_off.py`. Macro-Off remains EMA9/21, 7 factors, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and BTC-only experimental Lab remain separate. Current capture #603 research compile/unit-test step passed; no reproducible source/test defect justified a code change. Pine parity remains unverified, including VWAP/session anchoring, HTF RSI merge, DMI/ADX initialization and ATR warmup. No source, cron, Pages, strategy setting, credential, Discord, wallet or trading permission changed.

## PR CI status

The previous exact-head PR safety check [#51958120719](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51958120719) completed successfully for head `25ebe462b1124b2e7e574e219db7f6c956097ae3`. This is pull_request CI, not scheduled market-data evidence. This checkpoint is being added to PR #209 only; production main remains unchanged. Re-run CI on the resulting new documentation head before treating that head as CI-verified.

No paid feeds, secrets, live Discord trade alerts, wallet orders or automatic trading were introduced. No profitability claim is authorized.


---

# December 27, 2026 — 00:59 Manila audit checkpoint

Production main confirmed from `refs/heads/main`: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Repository Actions API currently reports 2,002 runs. I fetched pages 1–10 (1,000 of 2,002; 1,002 older runs remain outside this inspection window). All 1,000 inspected executions completed successfully; event mix was 341 schedule, 646 pull_request, 13 push. This bounded sample has no failures; do not extrapolate that to all 2,002 historical runs.

## New genuine scheduled capture #604

[Run #604 / 51976422742](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51976422742) is a real `event=schedule`, `main` success on the production SHA, created 2026-12-26 16:36:52 UTC / Dec 27 00:36:52 Manila. Its research compile/unit-test, public candle collection, Classic evaluation, compact evidence, Lab observation and four artifact uploads all passed. This corrects the previous checkpoint's “#604 not observed” status.

Downloaded and independently verified actual raw archive artifact **17923031825**, 153,404 B. ZIP CRC passed, all JSON members parsed, and SHA-256 matched GitHub metadata: `4e1e7a72986dc82fc41dc50f97d0c50f87d33058ae76737ebb3410b781aedd35`. 15m/30m/1h closed candles: **2,600/1,300/650**; duplicates **0/0/0**, interval gaps **0/0/0**, out-of-order timestamps **0/0/0**, invalid OHLCV/negative volume **0/0/0**. Cross-timeframe reconstruction passed: 1,300 complete 30m groups and 649 complete + one partial 1h boundary, no mismatches.

Other #604 artifacts were downloaded and independently checked too: compact evidence artifact **17922943286** (915 B), SHA-256 `362bbcbcfdd494befa7938ffd6e0287c23c25b82bff30ca7beb3af8354c40158`; historical-only artifact **17922593450** (4,637 B), SHA-256 `1a269ef1f1536424b5c7c858557016c77233a35f4882cb4fc955a391219ade21`; Lab artifact **17922913222** (718 B), SHA-256 `e5e7a4942a09851a84e9a70127175fdc3b74c03c165169f9f643565f6d6b79fc`. All ZIP CRC checks passed and JSON parsed.

Classic Macro-Off #604: 15m bull/bear 4/7 and 2/7; 30m 5/7 and 0/7; 1h 4/7 and 1/7. No fresh EMA crossover; all timeframes blocked by `WEEKEND` and `NO_NEW_EMA_CROSS`. ADR14 2,351.93 USDC, utilization 62.46%. No hypothetical direction or risk ladder. All source-verification, Discord, automatic-trading and profitability permissions remain false.

## Capture cadence

In the inspected 1,000-run window, 261 successful main/event=schedule capture runs were present (#344–#604), with 260 consecutive intervals: minimum 27.13 min, median 73.53 min, P90 251.93 min, maximum 584.30 min; 260/260 exceed the 15-minute target and 182 exceed 60 minutes. Latest #603→#604 interval: **368.00 minutes**. At the 00:59 Manila cutoff, #604 was about 23 minutes old. It is a meaningful new capture but does not repair the 15-minute cadence failure. The other 739? No: this count is only the inspected 1,000-run window and must not be described as the full repository capture total.

## Scheduled daily paper audit #45

[Run #45 / 51888393758](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51888393758) is confirmed `event=schedule`, not push or PR. Daily #44 / 51715276403 is also a genuine scheduled success. Downloaded #45 JSON artifact **17889140076**, 2,510 B; ZIP CRC and JSON parsing passed; SHA-256 matched GitHub metadata: `9ebb17df86f63172ea3da19071460d175912f29c0c3bea83959274b3183ec7c3`.

#45 sample: **4 read records**, **0 duplicate observations**. 24h coverage: 15m **4/96** (92 missing), 30m **4/48** (44 missing), 1h **4/24** (20 missing). Ledger-specific missing counts **65/31/14**. Hypothetical candidates/open/unresolved/closed/resolved: **0/0/0/0/0**. Fee hypothesis remains **7 bps one-way per side**, not measured execution. `performanceSufficient`, `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified` and `profitabilityClaimAllowed` remain false. Zero trades and four observations are not profitability evidence. The push smoke #44898036259 (Nov 21) remains excluded from scheduled evidence; first scheduled capture #44897289838 remains the provenance anchor. Daily #46 is not yet due at this cutoff; configured cron is 23:28 UTC / 07:28 Manila.

## Source and constraints

Re-read production `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, `research/classic_macro_off.py`, `research/classic_decision.py` and `research/risk_ladder.py`. Macro-Off remains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and BTC-only experimental Lab remain separate. No reproducible source/test defect was established; #604's complete research job passed. No production source, cron, Pages, strategy setting, secrets, Discord, wallet or trading permission changed. Pine parity and profitability remain unverified.

This checkpoint is appended to PR #209 only; production main remains unchanged. Exact-head CI must be checked for the new documentation commit before calling that head CI-verified. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


## December 27, 2026 — daily audit #44 artifact integrity supplement

Also downloaded the actual scheduled #44 archive from [run #51715276403](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51715276403): artifact **17821196732**, `btc-paper-audit-51715276403`, 2,514 B. ZIP CRC and JSON parsing passed; computed SHA-256 `363ea2fa85e157aaec8eff6ee3d652b5481ca1f4a88cb208e2a2588e891ad951` matched GitHub artifact metadata. JSON: 4 read records, 0 duplicate observations; missing closed bars 15m/30m/1h **67/32/15**; candidates/open/unresolved/closed/resolved **0/0/0/0/0**; illustrative fee 7 bps one-way per side; all performance, original-parity, Discord, automatic-trading and profitability flags false. #44 and #45 are both confirmed schedule events. Their sparse four-record windows do not establish profitability.


## December 27, 2026 — complete Actions pagination correction

The earlier checkpoint's 1,000-run partial inventory is superseded. Re-fetched all pages 1–21 of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`; final response reports **2,004** runs (20 pages × 100 plus 4 on page 21), all 2,004 returned records reconciled. Event totals: **738 schedule, 956 pull_request, 308 push, 2 workflow_dispatch**. Outcomes: **1,989 success, 15 failure**, no in-progress run. All 15 failures are non-scheduled: **7 pull_request and 8 push; zero schedule failures**. Page 21 adds two older failed Pages push runs and two successful manual Pages deployments. This is the current complete API inventory at the 00:59 Manila audit cutoff; GitHub total had increased from 2,002 during pagination as new PR runs were created.

Across the same fully paginated inventory, successful scheduled `Capture BTC research candles` executions total **599**, and genuine scheduled `BTC paper research daily audit` executions total **35**. These exclude push, pull_request and workflow_dispatch. #44898036259 remains a push smoke with two observations; #44897289838 remains the first genuine scheduled capture. No scheduled workflow failure was found.

Recent capture cadence analysis uses the 261 scheduled captures #344–#604 in the newest 1,000-run window: 260 intervals, min **27.13m**, median **73.53m**, P90 **251.93m**, max **584.30m**; all 260 exceed 15m, 182 exceed 60m. Latest #603→#604 is **368.00m**. This is a recent-window interval analysis, not a claim that all historical gaps were recalculated in this correction. The 15-minute target remains unmet.


# December 27, 2026 — 01:59 Manila connected GitHub audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Cutoff: 2026-12-27 01:59:51 Manila / 2026-12-26 17:59:51 UTC. Documentation-only refresh on PR #209; no production source, workflows, Pages, schedules, settings or permissions changed.

## Current Actions evidence and provenance

Fetched the requested Actions API and reconciled the newest 1,000 unique run records returned by pages 1–10. GitHub reported total_count **2,005** at the first page. This is a recent-window sample, not a full-history reconciliation: pages 11–21 were not re-fetched in this pass. The sample contains **340 schedule, 648 pull_request, 12 push** runs; all 1,000 returned records were successful. Strict current-main/event=schedule/success filtering finds **260** Capture BTC research candles runs (#345–#604) and **20** BTC paper research daily audits (#26–#45). The 15 historical failures in the previous full reconciliation remain classified as non-scheduled (7 pull_request, 8 push); this newest-window sample cannot independently refresh that all-history failure count.

November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a **push** smoke with two observations, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

## Capture #604 and cadence

[Capture #604 / 51976422742](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51976422742) is a genuine main/event=schedule success on production SHA above, created **2026-12-26 16:36:52 UTC / 2026-12-27 00:36:52 Manila**. All 16 substantive job steps passed, including compile/unit tests, closed-candle collection, Classic evaluation and four artifact uploads. It was **83.0 minutes old** at this audit cutoff; #605 was not present in the fetched current-main schedule results. #603→#604 gap: **368.00 minutes**. Recent 260-run window #345–#604 has 260 intervals, min **27.13m**, median **73.53m**, P90 **251.93m**, max **584.30m**; all 260 exceed 15m and 182 exceed 60m. GitHub Actions cron remains best-effort and the 15-minute target is unmet.

## Capture #604 actual artifact verification

Downloaded all four actual ZIP archives and independently tested ZIP CRC, JSON parsing and SHA-256 against GitHub artifact metadata; all passed:

- Raw candles artifact **17923031825**, **153,404 B**, SHA-256 `4e1e7a72986dc82fc41dc50f97d0c50f87d33058ae76737ebb3410b781aedd35`.
- Compact evidence artifact **17922943286**, **915 B**, SHA-256 `362bbcbcfdd494befa7938ffd6e0287c23c25b82bff30ca7beb3af8354c40158`.
- Liquidity Lab artifact **17922913222**, **718 B**, SHA-256 `e5e7a4942a09851a84e9a70127175fdc3b74c03c165169f9f643565f6d6b79fc`.
- Historical-only artifact **17922593450**, **4,637 B**, SHA-256 `1a269ef1f1536424b5c7c858557016c77233a35f4882cb4fc955a391219ade21`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**; all timestamps unique, strictly increasing and interval-continuous; zero invalid OHLCV or negative volume. Cross-timeframe alignment reconstruction is not newly certified in this pass. Historical-only bars remain excluded from prospective evidence.

Classic Macro-Off #604: 15m bull/bear **4/2**, 30m **5/0**, 1h **4/1**, each out of seven. ADR14 **2,351.93 USDC**, utilization **62.46%**. All three frames are blocked by `WEEKEND` and `NO_NEW_EMA_CROSS`; no candidate or risk ladder. The 30m 5/7 score alone is not an entry.

## Scheduled daily paper audit #45 — actual JSON

[Daily audit #45 / 51888393758](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51888393758) is a main/event=schedule success. Downloaded actual artifact **17889140076**, **2,510 B**; ZIP CRC passed, JSON parsed and SHA-256 `9ebb17df86f63172ea3da19071460d175912f29c0c3bea83959274b3183ec7c3` matched GitHub metadata. JSON contains **4 read records**, **0 duplicate observations**, **0 candidates**, **0 open**, **0 closed**, **0 resolved** hypothetical trades. Internal missing ledger bars 15m/30m/1h **65/31/14**. The 24h window expected/observed/missing: 15m **96/4/92**, 30m **48/4/44**, 1h **24/4/20**; coverage fractions **4.17%/8.33%/16.67%**, all continuous-coverage flags false. Illustrative cost is **7 bps one-way per side**, not measured execution. Replay assumptions include causal later-candle-open entry, deduplication, stop-first same-bar handling, adverse stop-gap pricing, TP1-to-breakeven on subsequent bars and data-gap restrictions. Performance sufficiency, original Viprasol verification, profitability authorization, Discord eligibility and automatic trading all remain false. Four records and zero trades are not profitability evidence.

Daily #46 is not yet due at this cutoff; workflow cron is 23:28 UTC / 07:28 Manila on Dec 27.

## Source, parity and safeguards

Re-read production capture/daily workflow definitions and Classic source. Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor remains separate and provenance-gated; BTC-only Lab remains experimental. Pine parity is unverified, including VWAP/session boundaries, HTF RSI merging, DMI/ADX initialization, ATR warmup and factor equivalence. No deterministic current-main source/test defect was found; #604's compile/test step passed, so no speculative source repair was made. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.

PR #209 remains open/unmerged on `audit/2026-12-20-capture576-daily39`. Exact-head CI status for the newest documentation commit must be checked after these updates; previous CI results do not certify a new head. Production main and Pages remain unchanged.


# December 27, 2026 — 04:59 Manila autonomous QA refresh

Production main confirmed at `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. All four required production documents were read first; they still carry the Dec 8 checkpoint. This update is documentation-only on PR #209's existing branch. No production source, workflow, Pages, strategy setting or permission changed.

## Fresh scheduled capture #605

[Run #605 / 52003954453](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52003954453) is a successful **main / event=schedule** execution on production SHA above, created 2026-12-26 20:25:55 UTC (Dec 27 04:25:55 Manila). All 16 substantive capture steps passed, including compile/unit tests, candle collection, seven-factor evaluation and all four artifact uploads. At the 04:59:51 Manila cutoff it was 33m56s old. Capture #604→#605 interval is **229.05 minutes**; 15-minute cadence remains unmet.

GitHub artifact metadata lists four unexpired archives and their SHA-256 digests:
- Raw `btc-research-candles-52003954453`, artifact **17933374734**, **153,348 B**, digest `c4435cbede8738d43b58833c61fdfa08b1c115b7e1cbb7af9465d64249aec53e`.
- Historical-only `btc-historical-candles-52003954453`, **17934435103**, **4,635 B**, digest `e0a56b190453b613fff15590274365e162d2624a20d7f19a14fe5e14c87d5389`.
- Liquidity Lab `btc-liquidity-forward-52003954453`, **17933926242**, **722 B**, digest `0e2c5ff61ea0203d81cedd6f401ffc4508973122020e365a3f0ba7d238429636`.
- Compact evidence `btc-paper-evidence-52003954453`, **17933578761**, **914 B**, digest `0bfc646d18ad17340043a17574e15cbefa7a126ce84a7a70e4369ad19e6a3976`.

The connected GitHub fetch returned artifact metadata but does not expose binary ZIP download bytes. Therefore these are GitHub-reported artifact digests, **not independently recomputed ZIP hashes** in this checkpoint; candle counts, duplicate/gap/invalid-OHLCV checks and JSON member contents for #605 remain pending. Do not carry #604's integrity results forward as #605 verification.

## Actions and scheduled provenance

The requested Actions endpoint was queried. The newest 1,000-run window contains 339 schedule, 649 pull_request and 12 push events; all 1,000 in that window report success. Strict main/event=schedule filtering in that window finds **260 captures (#346–#605)** and **19 daily audits (#27–#45)**. Older-page retrieval exposed the previously classified 15 historical failures (7 pull_request, 8 push; no scheduled failures observed); connector pagination did not yield a reliable single consolidated all-pages total in this checkpoint, so no new repository-wide total is asserted.

November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a **push** smoke with two observations, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

## Daily paper audit

Latest successful main/event=schedule daily audit remains **#45 / 51888393758**. Its artifact metadata remains available: `btc-paper-audit-51888393758`, artifact **17889140076**, **2,510 B**, GitHub digest `9ebb17df86f63172ea3da19071460d175912f29c0c3bea83959274b3183ec7c3`. Its actual JSON was independently inspected and verified in the prior checkpoint, not downloaded anew here. Previously verified contents: 4 read records, 0 duplicates; 24h missing bars 92/44/20 (15m/30m/1h), internal missing 65/31/14; candidates/open/closed/resolved 0/0/0/0; illustrative 7 bps one-way-per-side fee; performance sufficiency, original parity, profitability, Discord and automatic-trading flags false. Daily #46 was not yet present; scheduled cron is 23:28 UTC / 07:28 Manila.

## Source, parity and safeguards

Re-read capture and daily workflows plus `research/classic_macro_off.py`, `research/classic_decision.py` and `research/risk_ladder.py`. Capture cron remains best-effort `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit `28 23 * * *` UTC. Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. Pine parity and profitability remain unverified. No reproducible current-main test failure was found; #605's tests passed. No code repair was justified.

PR #209 remains open/unmerged. Previous exact-head CI [#51986629799](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51986629799) passed for prior head `6931df86301be40ef44527b0bef8dbb60c5789e8`; it does not certify this new documentation head. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


# December 27, 2026 — 05:59 Manila audit refresh

Fresh connected-GitHub checkpoint. Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; the PR #209 branch remains separate and unmerged.

## Capture #605 — actual scheduled execution and artifact integrity

[Run #605 / 52003954453](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52003954453) is a successful `event=schedule` execution on `main`, created 2026-12-26 20:25:55 UTC (Dec 27 04:25:55 Manila). #604 was created 16:36:52 UTC; #604→#605 gap is **229.05 minutes**. At the 05:59 Manila audit cutoff, #605 was about **93m55s** old; #606 was not present in the newest Actions page. The 15-minute objective remains unmet.

Downloaded the four actual #605 ZIPs and independently computed SHA-256; all matched GitHub artifact digests. ZIP CRC passed for all four:

- Raw `btc-research-candles-52003954453`, artifact **17933374734**, **153,348 B**, SHA-256 `c4435cbede8738d43b58833c61fdfa08b1c115b7e1cbb7af9465d64249aec53e`.
- Historical-only, artifact **17934435103**, **4,635 B**, SHA-256 `e0a56b190453b613fff15590274365e162d2624a20d7f19a14fe5e14c87d5389`.
- Liquidity Lab, artifact **17933926242**, **722 B**, SHA-256 `0e2c5ff61ea0203d81cedd6f401ffc4508973122020e365a3f0ba7d238429636`.
- Compact evidence, artifact **17933578761**, **914 B**, SHA-256 `0bfc646d18ad17340043a17574e15cbefa7a126ce84a7a70e4369ad19e6a3976`.

Raw candle JSON contains **2,600/1,300/650** closed 15m/30m/1h bars. Each timeframe has zero duplicate timestamps, strictly increasing timestamps, zero interval gaps and zero invalid OHLCV/negative volume. The candidate evidence reports cross-timeframe reconstruction passed: **1,299** complete 30m groups plus one partial/non-overlap, **649** complete 1h groups plus one partial/non-overlap, zero mismatches. Historical-only archive remains excluded from forward evidence.

Classic Macro-Off #605: 15m bull/bear **2/3**, 30m **5/0**, 1h **5/0**; no new EMA9/21 crossover. All three are blocked by `WEEKEND` and `NO_NEW_EMA_CROSS`. ADR14 **2,351.928571 USDC**, utilization **62.4594%**. No hypothetical direction or risk ladder. The separate eight-factor Macro-On candidate is blocked by `NQ1_MACRO_UNVERIFIED`; BTC-only Lab remains separate and experimental. No profitability inference.

## Daily paper audit #45 — actual JSON rechecked

Latest actual main/event=schedule daily audit in the current Actions sample remains [#45 / 51888393758](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51888393758). Daily #46 was not yet due at this cutoff (configured cron 23:28 UTC / 07:28 Manila).

Downloaded `btc-paper-audit-51888393758`, artifact **17889140076**, **2,510 B**. ZIP CRC and JSON parsing passed; independently computed SHA-256 `9ebb17df86f63172ea3da19071460d175912f29c0c3bea83959274b3183ec7c3` matched GitHub metadata. JSON: **4 read records**, **0 duplicate observations**. 24h coverage: 15m **4/96** (92 missing), 30m **4/48** (44 missing), 1h **4/24** (20 missing); internal missing **65/31/14**, with leading/trailing gaps also present. Ledger missing **65/31/14**. Candidates/open/unresolved/closed/resolved **0/0/0/0/0**. Fee hypothesis **7 bps one-way per side**, illustrative, not measured execution. `performanceSufficient=false`, `originalViprasolVerified=false`, `profitableStrategyVerified=false`, `profitabilityClaimAllowed=false`, `discordEligible=false`, `automaticTrading=false`. Four observations and zero trades are not profitability evidence.

## Actions provenance and CI correction

Latest Actions API page reports **2,008** total repository runs; its newest page includes #605 as schedule/success/main. This checkpoint does not claim all 2,008 were freshly paginated and reconciled. The historical 15 known failures remain seven pull_request and eight push; no scheduled failure was identified in the previously reconciled inventory. November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a **push** smoke with two observations, not schedule evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

Correction: exact-head PR safety CI **passed** for PR #209 head `a27fae909b5ef9ed674cc3d9eda5b3de6d9bf40f` in [run #52008057611](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52008057611), event=pull_request. This certifies the existing documentation head, not production trading performance.

## Source, parity and safeguards

Main source re-read: `research/classic_macro_off.py`, `research/classic_decision.py`, `research/risk_ladder.py`. Classic Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and BTC-only experimental Lab remain separate. VWAP/session anchoring, HTF RSI merge, DMI/ADX initialization, ATR warmup and full independent Pine parity remain unverified. No reproducible production code/test failure was found; #605 completed successfully, so no speculative source or scheduler change was made. Production Pages, source settings, secrets, alerts and trading permissions unchanged. No paid feeds, live Discord alerts, wallet orders or automatic trading.


# December 27, 2026 — 06:59 Manila connected-GitHub QA refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. The four required documents were read from main before inspecting workflows and source. Main's copies still carry the Dec 8 checkpoint; this refresh is appended to the existing documentation-only PR #209 branch. No production source, workflow, Pages, strategy settings or permissions changed.

## Current main-commit scheduled Actions sample

GitHub's connected workflow-run lookup for the exact main SHA returned its latest 100 `event=schedule` executions. Within those 100: **64** `Capture BTC research candles` runs and **9** `BTC paper research daily audit` runs were returned; all **73/73** were completed successfully. Latest capture remains #605 / [52003954453](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52003954453); latest daily audit remains #45 / [51888393758](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51888393758). No #606 or daily #46 appears in this returned sample. This is a 100-run commit/event-scoped sample, **not** a complete repository-wide pagination reconciliation. The latest 15-minute capture objective remains unmet: #604 at 16:36:52 UTC to #605 at 20:25:55 UTC was **229.05 minutes**; at 06:59:51 Manila, #605 was about **153m56s** old.

The older complete Actions inventory recorded **15** failures, all non-scheduled (**7 pull_request, 8 push; zero scheduled failures observed**). The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke with two observations, not scheduled evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture. Do not mix push/pull_request results into schedule success counts.

## Capture #605 — independent archive recheck

Downloaded all four actual #605 ZIPs again. All ZIP CRC checks passed, every JSON member parsed, and independently computed SHA-256 matched GitHub artifact metadata:

- Raw candles artifact **17933374734**, **153,348 B**, `c4435cbede8738d43b58833c61fdfa08b1c115b7e1cbb7af9465d64249aec53e`.
- Historical-only artifact **17934435103**, **4,635 B**, `e0a56b190453b613fff15590274365e162d2624a20d7f19a14fe5e14c87d5389`.
- Liquidity Lab artifact **17933926242**, **722 B**, `0e2c5ff61ea0203d81cedd6f401ffc4508973122020e365a3f0ba7d238429636`.
- Compact evidence artifact **17933578761**, **914 B**, `0bfc646d18ad17340043a17574e15cbefa7a126ce84a7a70e4369ad19e6a3976`.

Raw closed candles contain **2,600/1,300/650** 15m/30m/1h bars. Each timeframe has zero duplicate timestamps, strict ordering, zero interval gaps and zero invalid OHLCV/negative volume. Cross-timeframe reconstruction: **1,299** complete 30m groups plus one partial/non-overlap; **649** complete 1h groups plus one partial/non-overlap; zero mismatches. Macro-Off forward observation: 15m bull/bear **2/3**, 30m **5/0**, 1h **5/0**; ADR14 **2,351.93 USDC**, utilization **62.46%**. All frames were blocked by **WEEKEND** and **NO_NEW_EMA_CROSS**; no hypothetical direction or risk ladder. Macro-On's eight-factor output remains separately NQ1!-provenance blocked; BTC-only Lab remains experimental.

## Daily audit #45 — actual JSON re-downloaded

Downloaded actual `btc-paper-audit-51888393758` artifact **17889140076** (**2,510 B**). ZIP CRC passed, JSON parsed, and computed SHA-256 `9ebb17df86f63172ea3da19071460d175912f29c0c3bea83959274b3183ec7c3` matched GitHub metadata.

JSON: **4 read records**, **0 duplicate observations**. In its 24-hour coverage window, unique observed bars were **4/96 (15m), 4/48 (30m), 4/24 (1h)**; missing **92/44/20**. Internal missing bars in the replay ledger were **65/31/14**; leading/trailing gaps also exist, and all three timeframes report non-continuous coverage. Hypothetical candidates/open/unresolved/closed/resolved were **0/0/0/0/0**; trades array empty. Illustrative fee assumption is **7 bps one-way per side**, not measured execution. All `performanceSufficient`, `originalViprasolVerified`, `profitableStrategyVerified`, `profitabilityClaimAllowed`, `discordEligible` and `automaticTrading` flags remain false. The JSON's prior 24h schedule-health sample had 4 successful scheduled runs, zero failures, and run-creation gaps **460.08 / 340.78 / 226.40 minutes**; configured-opportunity ratio is not proof of exact missed cron slots. Four records and zero trades do not establish profitability.

## Source and safeguards

Re-read `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, `research/classic_macro_off.py`, `research/classic_decision.py` and `research/risk_ladder.py`. Capture cron remains best-effort `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit remains `28 23 * * *` UTC. Classic Macro-Off stays EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. No reproducible source/test failure was found; #605's compile/unit-test step passed, so no code repair was justified. Original Pine parity and profitability remain unverified. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.

PR #209 remains documentation-only and unmerged. This checkpoint does not certify exact-head CI for the newly updated documentation commits. Production main and Pages remain unchanged.


## December 27, 2026 — 07:59 Manila autonomous QA refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Current Actions API reports 2,011 total runs. This check inspected the latest 100 runs (21 schedule, 79 pull_request; all 100 successful) and the latest relevant main/schedule records. It is not a complete 2,011-run pagination, so no new repository-wide failure total is claimed. Current main documents remain stale at the December 8 checkpoint; this refresh is documentation-only on PR #209.

### Scheduled capture #606

[Capture #606 / run 52027669990](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52027669990) is a completed successful **main/event=schedule** run on main SHA above, created 2026-12-26 23:52:43 UTC / 2026-12-27 07:52:43 Manila. All 16 substantive job steps passed, including compile/unit tests, candle collection, Classic evaluation and four artifact uploads. #605 was created 20:25:55 UTC; #605→#606 is **206.80 minutes**. Other recent intervals: #602→#603 **423.07m**, #603→#604 **368.00m**, #604→#605 **229.05m**. Capture #606 was about 7m07s old at the 07:59:50 Manila cutoff. The 15-minute cadence remains unmet.

Downloaded all four actual #606 ZIP archives. ZIP CRC and JSON parsing passed; independently computed SHA-256 matched GitHub artifact metadata:

- Raw candles artifact **17942971446**, **153,300 B**, SHA-256 `0ef053f36045bd018c2ec01dad81678caa1692376dfd465e55c653c41274a663`.
- Historical-only artifact **17943185795**, **4,602 B**, SHA-256 `9544563ce3126b415509e0bc4e2a27548b8b139a4821f1499e800f58f68810cd`.
- Liquidity Lab artifact **17942427778**, **730 B**, SHA-256 `ae393a3bacb14618241560e3fd527c6b350edd441482011ac3528376a09fc262`.
- Compact evidence artifact **17943205720**, **955 B**, SHA-256 `0c45bda40e01e99ceea0df69dfbcc0860f9c79a98ef802b1c1ffc42603f096fc`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**, zero duplicate timestamps, out-of-order timestamps, interval gaps or invalid OHLCV. Cross-timeframe reconstruction: **1,299** complete 30m groups and **649** complete 1h groups, one partial/non-overlap boundary each, zero mismatches. Historical-only archive remains excluded from forward observations.

Classic Macro-Off #606: 15m bull/bear **1/4**, 30m **1/5**, 1h **1/5**; ADR14 **2,351.93 USDC**, utilization **62.46%**. 1h has a raw SHORT crossover, but candidate remains blocked by outside-session and weekend gates. No hypothetical entry or risk ladder was produced. Original Pine parity remains false.

### Daily paper audit status

Latest observed scheduled daily audit remains [#45 / run 51888393758](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51888393758), main/event=schedule success. The configured daily cron is `28 23 * * *` UTC (07:28 Manila). No #46 appeared in the latest 100-run Actions response by 07:59:50 Manila, **31m50s after the nominal opportunity**. Treat as delayed/not yet observed, not a failed execution; prior audit history documents delayed run creation.

Re-downloaded the actual `btc-paper-audit-51888393758` ZIP, CRC-tested and parsed JSON; computed SHA-256 **`9ebb17df86f63172ea3da19071460d175912f29c0c3bea83959274b3183ec7c3`** matches GitHub metadata. JSON: **4 read records**, **0 duplicate observations**; missing closed bars **65/31/14** for 15m/30m/1h; unique observed bars **4/4/4**; 24h expected **96/48/24**, so missing **92/44/20**. Ledger-specific internal missing counts are **65/31/14**. Hypothetical candidates/open/closed/resolved **0/0/0/0**. Fee assumption **7 bps one-way per side**, illustrative only. All `performanceSufficient`, `originalViprasolVerified`, `profitableStrategyVerified`, `profitabilityClaimAllowed`, `discordEligible` and `automaticTrading` flags remain false. Four records and zero trades are not profitability evidence.

### Source and safety

Re-read main workflows and Classic source. Capture schedule remains best-effort `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit remains `28 23 * * *` UTC. Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor/NQ1! provenance gating and BTC-only experimental Lab remain separate. No deterministic source/test failure was found; no production source, workflow, Pages, strategy setting or permission was changed. #44898036259 remains a November 21 **push** smoke with two observations; #44897289838 remains the first genuine scheduled capture. Push/pull_request results are excluded from prospective evidence. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability remains unverified.


---

# December 27, 2026 — 08:59 Manila audit refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Read all four required main documents (PROJECT_STATE.md, DECISIONS.md, HANDOFF.md, research/VERIFICATION_STATUS.md), then rechecked current main workflows and Classic source. Main documents still contain the older Dec 8 checkpoint; this refresh is recorded on the existing documentation PR #209 branch, not production main.

## Fresh Actions window and provenance

Fetched four pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: 400 unique latest runs, with 96 schedule and 304 pull_request events; all 400 were successful and no failures appeared in this 400-run window. This is a recent window, not a full 2,012-run repository reconciliation. Within it, there are 60 successful main/event=schedule **Capture BTC research candles** runs (#547–#606). The 59 intervals have min **31.77m**, median **229.05m**, P90 **421.30m**, max **584.30m**; **59/59** exceed 15m and 42 exceed 60m. Latest captures: #603 10:28:53 UTC, #604 16:36:52 UTC, #605 20:25:55 UTC, #606 23:52:43 UTC (Dec 26 UTC). Latest #605→#606 interval is **206.80m**. The 15-minute objective remains unmet.

There are **9** successful main/event=schedule daily audit runs in this recent window (#37–#45); latest is #45. No #46 is present. The configured daily schedule is `28 23 * * *` UTC (07:28 Manila). At the 08:59 Manila cutoff, the Dec 27 opportunity was **91m51s** past its nominal time without a visible #46 run. Classify as delayed/not observed, not a failed execution. No #46 artifact was available for inspection.

November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a **push** smoke with only two observations, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture. Push and pull_request runs are excluded from prospective counts. Historical 15 failures (7 PR, 8 push) remain from the previous broader inventory; they were not rediscovered in this latest 400-run window.

## Capture #606 actual archive verification

[Capture #606 / 52027669990](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52027669990) completed successfully on main/event=schedule, SHA above, created 2026-12-26 23:52:43 UTC / Dec 27 07:52:43 Manila. Compile, research tests, collection, Classic evaluation and all four artifact uploads passed.

Downloaded all four actual ZIPs. ZIP CRC tests passed; JSON parsed; independently computed archive SHA-256 matched GitHub artifact metadata:

- Raw candles artifact **17942971446**, 153,300 B, SHA-256 `0ef053f36045bd018c2ec01dad81678caa1692376dfd465e55c653c41274a663`.
- Historical-only artifact **17943185795**, 4,602 B, SHA-256 `9544563ce3126b415509e0bc4e2a27548b8b139a4821f1499e800f58f68810cd`.
- Liquidity Lab artifact **17942427778**, 730 B, SHA-256 `ae393a3bacb14618241560e3fd527c6b350edd441482011ac3528376a09fc262`.
- Compact evidence artifact **17943205720**, 955 B, SHA-256 `0c45bda40e01e99ceea0df69dfbcc0860f9c79a98ef802b1c1ffc42603f096fc`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**, with zero duplicate timestamps, out-of-order timestamps, interval gaps or invalid OHLCV. Historical-only data is explicitly excluded from forward observations. Lab artifact is marked prospective, but remains experimental, has unknown future outcome, and does not authorize profitability claims or trading.

Classic Macro-Off #606: 15m bull/bear **1/4**, 30m **1/5**, 1h **1/5**; ADR14 **2,351.93 USDC**, utilization **62.46%**. 1h raw SHORT crossover is blocked by outside-session and weekend gates; no candidate or risk ladder. Original Pine parity remains unverified.

## Daily audit #45 actual JSON

[Daily #45 / 51888393758](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51888393758) remains the latest observed scheduled daily run. Re-downloaded actual `btc-paper-audit-51888393758` ZIP (artifact **17889140076**, 2,510 B); CRC passed, JSON parsed, SHA-256 `9ebb17df86f63172ea3da19071460d175912f29c0c3bea83959274b3183ec7c3` matched GitHub metadata.

JSON: **4 read records**, **0 duplicate observations**; unique bars 15m/30m/1h **4/4/4**; internal missing **65/31/14**. 24h expected **96/48/24**, observed **4/4/4**, missing **92/44/20**; leading/internal/trailing gaps are 13/65/14 (15m), 6/31/7 (30m), 2/14/4 (1h). Hypothetical candidates/open/closed/resolved **0/0/0/0**; trades array empty. Illustrative fee hypothesis **7 bps one-way per side**, not measured execution. All performanceSufficient, originalViprasolVerified, profitableStrategyVerified, profitabilityClaimAllowed, discordEligible and automaticTrading flags remain false. Four observations and zero trades are not profitability evidence.

## Source, CI and safeguards

Re-read main `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, `research/classic_macro_off.py`, `research/classic_decision.py` and `research/risk_ladder.py`. Capture cron remains best-effort `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit remains `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor with NQ1! provenance gate and BTC-only experimental Lab remain separate. No deterministic production source/test failure was established; no production source, workflow, Pages, strategy setting or permissions changed.

PR #209 remains open/unmerged. Exact-head CI for documentation head `fe5ee955611e73644f29fbfc4593948faddbeb2f` completed successfully: [run #52028628825](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52028628825), all offline-test job steps passed. New documentation updates below will create a newer head and require a new exact-head CI run.

No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Original Viprasol parity and profitability remain unverified.


# December 27, 2026 — 10:59 Manila audit refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Fresh Actions API page 1 reports 2,016 total workflow runs; this audit inspected the latest 100, not a fresh all-pages reconciliation. Latest returned runs include scheduled daily audit #46 [run 52045752510](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52045752510), main/event=schedule, created 2026-12-27 02:40:35 UTC (10:40:35 Manila). It is a genuine scheduled success, but arrived about 3h12 after the Dec 27 07:28 Manila nominal opportunity (23:28 UTC Dec 26). The earlier statement that #46 was still absent is superseded.

Downloaded actual `btc-paper-audit-52045752510` ZIP, artifact **17950226605**, **2,552 B**. ZIP CRC passed; JSON parsed; independently computed SHA-256 `751e49095e60c21a40c26a80d604d96425eb7d0a7bbf448cf3effd02f8c5087a` matches GitHub artifact metadata. JSON: **5 read records, 0 duplicate observations**. 24h unique bars: 15m **5/96** (91 missing; 2 leading, 78 internal, 11 trailing; 5.21% coverage); 30m **5/48** (43 missing; 0 leading, 37 internal, 6 trailing; 10.42%); 1h **5/24** (19 missing; 0 leading, 16 internal, 3 trailing; 20.83%). All timeframes report zero hypothetical candidates, zero resolved and unresolved trades, and `performanceSufficient=false`. Trades array is empty. Cost assumption remains illustrative **7 bps one-way per side**, not measured execution. Original Viprasol verification, Discord eligibility, automatic trading and profitability authorization remain false.

The audit JSON's 24h scheduled-capture sample contains **5 successful scheduled runs**, zero failed and zero incomplete, with run-creation gaps **423.07, 367.98, 229.05 and 206.80 minutes**. Only 5/192 configured cron opportunities were observed (2.60%); this is a run/opportunity ratio, not proof of exact missed slots. Capture #606 [run 52027669990](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52027669990) remains the latest capture in the latest Actions page; no #607 was returned. The 15-minute objective remains unmet. Daily #46's five observations and zero trades do not establish profitability.

Source re-read: capture cron remains best-effort `7,12,22,27,37,42,52,57 * * * *` UTC; daily cron `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor/NQ1! provenance gate and BTC-only Lab remain separate. No deterministic production code/test defect established; no production source, workflow, Pages, strategy settings or permissions changed. November 21 #44898036259 remains a push smoke, not scheduled evidence; #44897289838 remains the first genuine scheduled capture.

PR #209 remains open/unmerged on `audit/2026-12-20-capture576-daily39`. Prior exact-head CI [#52035193193](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52035193193) passed for previous head `47f58947c46aae594a56150dc704409cd0c81b37`; this documentation update creates a newer head and requires its own exact-head CI. Production main and Pages unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Pine parity and profitability remain unverified.


# December 27, 2026 — 11:59 Manila autonomous verification

This checkpoint is appended to PR #209 only. Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; no production files, workflows, Pages, strategy settings or permissions were changed. The current production `PROJECT_STATE.md`, `HANDOFF.md`, and `research/VERIFICATION_STATUS.md` still contain the Dec 8 checkpoint; this is a documentation-staleness issue, not evidence that main itself reverted. `DECISIONS.md` still records D-001 through D-014 and was re-read.

## New scheduled capture #607

[Run #607 / 52049796118](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52049796118) is returned by the connected GitHub scheduled-run lookup for production main SHA above. Its capture job completed successfully: compile/research unit tests, closed-candle collection, seven-factor evaluation, forward evidence, isolated Lab, historical archive and all four uploads passed. Artifact metadata identifies all four as main-branch artifacts at the same SHA:

- Raw candles artifact **17951504900**, **153,160 B**, SHA-256 `d500980cd7136cf293d085a41432a212c7a75c0df9291af2ed161d87bc52633e`.
- Historical-only artifact **17952057187**, **4,578 B**, SHA-256 `b3068f5990800552a77e8163e674839ca6ef184880f8b259d6e1fc57f0c667c8`.
- Liquidity Lab artifact **17951702844**, **721 B**, SHA-256 `4c7a6bb3aa98bc183a49754e7b166830af46f1eb27bad5fcb008ad1d5749344d`.
- Compact evidence artifact **17952057196**, **930 B**, SHA-256 `d82b2036d0b6a763bda93ddf6c16834ad129cc4261c6059480dfe370cc235b9e`.

All four actual ZIPs were downloaded. ZIP CRC checks returned no corrupt members; every JSON member parsed; independently computed ZIP SHA-256 matched each GitHub artifact digest. Raw candle counts remain 15m/30m/1h **2,600/1,300/650**, with zero duplicate timestamps, non-increasing timestamps, interval gaps or invalid OHLCV/negative volume. Compact evidence records no new EMA9/21 crossover on any timeframe; scores 15m **0/5 bear**, 30m **1/5 bear**, 1h **0/6 bear**; weekend/out-of-session gates block any candidate. ADR14 **2,361.43 USDC**, utilization **14.31%**. No hypothetical direction or risk ladder. Original Viprasol parity remains false.

The raw archive #607 was created at 2026-12-27 03:20:10 UTC; #606 raw archive at 2026-12-26 23:52:59 UTC. Their creation interval is about **207.2 minutes**, still far beyond 15 minutes. This is artifact-creation timing, not a substitute for exact run-start timing.

## Daily scheduled audit #46 — actual JSON

[Run #46 / 52045752510](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52045752510) is confirmed main/event=schedule, successful, with all audit job steps completed. Actual artifact **17950226605**, `btc-paper-audit-52045752510`, **2,552 B**, was downloaded. ZIP CRC passed, JSON parsed, and computed SHA-256 `751e49095e60c21a40c26a80d604d96425eb7d0a7bbf448cf3effd02f8c5087a` matches GitHub metadata.

JSON reports **5 read records**, **0 duplicate observations**. 24h unique bars: 15m **5/96** (91 missing; 2 leading, 78 internal, 11 trailing; 5.21%); 30m **5/48** (43 missing; 0 leading, 37 internal, 6 trailing; 10.42%); 1h **5/24** (19 missing; 0 leading, 16 internal, 3 trailing; 20.83%). Continuous coverage is false on every timeframe. Hypothetical candidates/open/closed/resolved/unresolved are **0/0/0/0/0**, trades array empty. Fee hypothesis remains **7 bps one-way per side**, illustrative and not measured. All performance-sufficiency, originalViprasolVerified, profitableStrategyVerified, profitabilityClaimAllowed, discordEligible and automaticTrading flags remain false. Five observations and zero trades do not establish profitability.

The audit's schedule-health sample contains five successful scheduled captures, zero failed/incomplete, and run-creation gaps **423.07, 367.98, 229.05 and 206.80 minutes**. It compares 5 observed runs with 192 opportunities under the current cron (2.60% run/opportunity ratio); exact missed cron slots are explicitly unverified, and the current cron is applied to the full window, so this is not an exact missed-slot count.

## Source and separation

Production capture cron remains best-effort `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor/NQ1! provenance gate and BTC-only experimental Lab remain separate. Pine parity is unverified (VWAP/session anchoring, HTF RSI merge, DMI/ADX initialization, ATR warmup and full factor equivalence). No reproducible production code/test defect was established; no production repair was justified.

## Provenance and scope correction

The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a **push** smoke with two observations, not scheduled research. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture. Push/pull_request runs must remain excluded from prospective evidence. Earlier PR notes saying #607 or #46 were absent are superseded by this checkpoint. This audit did not perform a fresh all-pages reconciliation of every Actions event/failure; it verified the recent scheduled chain through #607 and actual #46/#607 artifacts.

No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Production main and Pages are untouched. Profitability remains unverified.


## December 27, 2026 — 12:59 Manila CI verification follow-up

Fresh connected GitHub check confirms PR #209 head `ce55b54ba8d78ea3a32278ffd4746e9382d35f27` passed exact-head research-safety CI in [run #52054011865](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52054011865), event=pull_request, conclusion=success. This is documentation PR validation, not a scheduled market-data execution. PR #209 remains open/unmerged; production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`.

Latest strict main/event=schedule research executions remain capture #607 [52049796118](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52049796118) and daily audit #46 [52045752510](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52045752510). No #608 or daily #47 appeared in the latest 300 Actions records checked at this cutoff. Re-downloaded capture #607's four ZIPs; CRC/JSON checks passed and computed SHA-256 matched GitHub metadata: raw 153,160 B `d500980cd7136cf293d085a41432a212c7a75c0df9291af2ed161d87bc52633e`; historical 4,578 B `b3068f5990800552a77e8163e674839ca6ef184880f8b259d6e1fc57f0c667c8`; Lab 721 B `4c7a6bb3aa98bc183a49754e7b166830af46f1eb27bad5fcb008ad1d5749344d`; compact evidence 930 B `d82b2036d0b6a763bda93ddf6c16834ad129cc4261c6059480dfe370cc235b9e`. Candle counts remain 2,600/1,300/650 with zero duplicate timestamps, interval gaps or non-increasing timestamps; cross-timeframe reconstruction has zero mismatches.

Daily #46 actual JSON artifact 17950226605, 2,552 B, ZIP CRC and JSON passed; SHA-256 `751e49095e60c21a40c26a80d604d96425eb7d0a7bbf448cf3effd02f8c5087a` matches GitHub metadata. It contains 5 records, zero duplicate observations, 24h coverage 5/96, 5/48, 5/24 (missing 91/43/19), zero hypothetical candidates/open/closed/resolved trades, and illustrative 7 bps one-way cost. All performance/profitability/authorization flags remain false. Schedule report shows five successful scheduled captures against 192 configured opportunities; exact missed cron slots are unverified; largest observed run-creation gap 423.07 minutes. The 15-minute objective remains unmet.

Source/workflow settings unchanged: capture cron remains best-effort; daily audit schedule remains unchanged. Classic Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R; Macro-On eight-factor and experimental Lab remain separate. Original Pine parity and profitability remain unverified. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


---

# December 27, 2026 — 14:59 Manila fresh scheduled inventory and artifact recheck

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Cutoff 2026-12-27 14:59:51 Manila (06:59:51 UTC). Documentation-only checkpoint on PR #209; no production source, workflows, Pages, cron, strategy settings or permissions changed.

## Complete main/schedule inventory

Fetched all 8 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?event=schedule&branch=main&per_page=100&page=N`. GitHub reports **743** scheduled main runs and all 743 returned IDs were inspected. Strict name filtering found **601 successful Capture BTC research candles** runs (#2–#607) and **36 successful BTC paper research daily audit** runs (#7–#46). No failed scheduled run appears in this complete filtered inventory. Separately, the unfiltered Actions endpoint reports **2,020 total runs**; its latest 100 contain 76 pull_request and 24 schedule events, with no failure in that latest page. Do not infer all-time failures from that page.

Capture intervals across 600 consecutive successful scheduled captures: minimum **27.13m**, median **62.55m**, P90 **132.38m**, maximum **584.30m**; **600/600** exceed 15 minutes and **337** exceed 60 minutes. Latest #606→#607 interval **207.10m**. Latest capture #607 / [52049796118](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52049796118) created 2026-12-27 03:19:49 UTC / 11:19:49 Manila; at cutoff it was **3h40m02s old** and no #608 appeared. Latest daily #46 / [52045752510](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52045752510) created 02:40:35 UTC / 10:40:35 Manila; no #47 appeared. Daily nominal cron is 23:28 UTC / 07:28 Manila, so #46 was created about 3h12m after the nominal clock time. #44898036259 remains a **push** smoke, not scheduled evidence; #44897289838 remains the first genuine scheduled capture.

## Capture #607 — all four actual archives re-downloaded

Run #607 is main/event=schedule/success on production SHA above. Downloaded all four actual ZIP archives this turn; ZIP CRC passed, JSON members parsed, and computed SHA-256 matched GitHub artifact metadata:

- Raw candles ID **17951504900**, **153,160 B**, SHA-256 `d500980cd7136cf293d085a41432a212c7a75c0df9291af2ed161d87bc52633e`.
- Historical-only ID **17952057187**, **4,578 B**, SHA-256 `b3068f5990800552a77e8163e674839ca6ef184880f8b259d6e1fc57f0c667c8`.
- Liquidity Lab ID **17951702844**, **721 B**, SHA-256 `4c7a6bb3aa98bc183a49754e7b166830af46f1eb27bad5fcb008ad1d5749344d`.
- Compact evidence ID **17952057196**, **930 B**, SHA-256 `d82b2036d0b6a763bda93ddf6c16834ad129cc4261c6059480dfe370cc235b9e`.

Raw candles: 15m/30m/1h **2,600/1,300/650**; each has zero duplicate timestamps, interval gaps or non-increasing timestamps. Forward evidence has no new EMA crossover; all three timeframes are blocked by weekend/session and no-new-cross gates. ADR14 **2,361.43 USDC**, utilization **14.31%**. No hypothetical position or ladder. Historical-only and Lab outputs remain separately labelled and excluded from Classic forward evidence.

## Daily #46 — actual JSON re-downloaded

Artifact `btc-paper-audit-52045752510`, ID **17950226605**, **2,552 B**, CRC and JSON parse passed, SHA-256 matches metadata: `751e49095e60c21a40c26a80d604d96425eb7d0a7bbf448cf3effd02f8c5087a`. JSON: **5 read records**, **0 duplicate observations**. 24h coverage 15m **5/96** (91 missing; 78 internal), 30m **5/48** (43 missing; 37 internal), 1h **5/24** (19 missing; 16 internal). Continuous coverage false for all frames. Hypothetical candidates/open/closed/resolved **0/0/0/0**. Illustrative cost **7 bps one-way per side**, not measured execution. Causal later-candle entry, deduplication, stop-first, adverse stop-gap, TP1-to-breakeven and data-gap rules remain recorded. All performance/profitability/authorization flags false. The JSON's 5 observed captures / 192 configured opportunities is an observed-run ratio, not proof of exact missed cron slots. Five records and zero trades are not profitability evidence.

## Source, parity, CI and safeguards

Re-read all four main documents, capture/daily workflow YAML, `research/classic_macro_off.py` and `research/classic_decision.py`. Classic Macro-Off remains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor (NQ1! provenance gated) and BTC-only experimental Lab remain separate. Original Pine parity remains unverified (VWAP/session, HTF RSI merge, DMI/ADX initialization, ATR warmup). No deterministic production source/test defect was established; no production repair or schedule change made. PR #209 head `29384f173d2a461a713bf89a7bff6120038cd2a2` has exact-head pull_request safety CI [#52060055488](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52060055488) success. PR remains open/unmerged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability remains unverified.


---

# December 27, 2026 — 16:59 Manila full scheduled inventory and artifact re-verification

Cutoff: 2026-12-27 16:59:51 Manila (08:59:51 UTC). Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. This is a documentation-only update on PR #209; production source, workflows, Pages, cron, strategy settings and permissions are unchanged.

## Complete scheduled-main Actions inventory

Fetched all 8 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?event=schedule&branch=main&per_page=100&page=N`. GitHub reported **743** scheduled main runs; all 743 returned records were inspected. Strict workflow-name filtering found **601** `Capture BTC research candles` executions (#2–#607) and **36** `BTC paper research daily audit` executions (#7–#46). All 743 conclusions were success; no failed scheduled execution appears in this complete filtered inventory. Daily run numbers #14, #16, #18 and #19 are absent from scheduled evidence and must not be assumed to be schedule runs. The all-events endpoint reports **2,021** total executions; this checkpoint does not claim an all-history failure count for push/PR events.

Capture intervals across 600 consecutive successful scheduled captures: minimum **27.13m**, median **62.55m**, P90 **131.52m**, P95 **226.40m**, maximum **584.30m**; **600/600** exceed 15 minutes and **337/600** exceed 60 minutes. Latest #606→#607 interval is **207.10m**. Latest capture #607 / [52049796118](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52049796118) was created 2026-12-27 03:19:49 UTC / 11:19:49 Manila, approximately **5h40m02s** before this cutoff; no #608 appeared. Latest daily #46 / [52045752510](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52045752510) was created 02:40:35 UTC / 10:40:35 Manila. Daily #47 is not yet due at this cutoff; its cron is 23:28 UTC / 07:28 Manila on Dec 28. #44898036259 is confirmed **event=push**; #44897289838 is confirmed **event=schedule**, both on main. Push/PR successes are excluded from prospective evidence.

## Capture #607 — all four actual ZIPs independently re-downloaded

Run #607 is completed success, main, event=schedule, production SHA above. All four actual archives were downloaded this turn. ZIP CRC passed; JSON members parsed; computed SHA-256 matched the GitHub artifact API digest:

- Raw candles artifact **17951504900**, **153,160 B**, SHA-256 `d500980cd7136cf293d085a41432a212c7a75c0df9291af2ed161d87bc52633e`.
- Historical-only artifact **17952057187**, **4,578 B**, SHA-256 `b3068f5990800552a77e8163e674839ca6ef184880f8b259d6e1fc57f0c667c8`.
- Liquidity Lab artifact **17951702844**, **721 B**, SHA-256 `4c7a6bb3aa98bc183a49754e7b166830af46f1eb27bad5fcb008ad1d5749344d`.
- Compact evidence artifact **17952057196**, **930 B**, SHA-256 `d82b2036d0b6a763bda93ddf6c16834ad129cc4261c6059480dfe370cc235b9e`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**; each has unique strictly increasing timestamps, zero interval gaps, and no observed malformed OHLCV in the parsed records. Classic observation: ADR14 **2,361.43 USDC**, utilization **14.31%**; scores 15m 0/7 bull, 5/7 bear; 30m 1/7 bull, 5/7 bear; 1h 0/7 bull, 6/7 bear. No new EMA crossover; weekend/session gates block all timeframes. No hypothetical direction or risk ladder. Original Viprasol parity flag remains false. Historical-only and Lab outputs remain separate.

## Daily #46 — actual paper JSON independently re-downloaded

Artifact `btc-paper-audit-52045752510`, ID **17950226605**, **2,552 B**. ZIP CRC passed, JSON parsed, SHA-256 matches GitHub metadata: `751e49095e60c21a40c26a80d604d96425eb7d0a7bbf448cf3effd02f8c5087a`.

JSON records **5** read observations, **0** duplicate observations. 24h coverage: 15m **5/96** (91 missing; 78 internal), 30m **5/48** (43 missing; 37 internal), 1h **5/24** (19 missing; 16 internal). Continuous coverage is false for all frames. Hypothetical candidates/open/closed/resolved **0/0/0/0**; trades array empty. Illustrative fee hypothesis **7 bps one-way per side**, not measured execution. Replay assumptions include deduplication, causal later-candle-open entry, stop-first same-bar handling, adverse stop-gap pricing, TP1-to-breakeven on subsequent bars and data-gap restrictions. All performance/profitability/authorization flags remain false. Five observations and zero trades are not profitability evidence. JSON schedule health records 5 observed scheduled captures against 192 configured opportunities; this is not an exact missed-cron-slot count.

## Workflows, source, parity and CI

Re-read all four production-main documents, both workflow YAML files, `research/classic_macro_off.py` and `research/classic_decision.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC (best-effort); daily cron remains `28 23 * * *` UTC. Capture #607's 16 steps and daily #46's 9 steps all succeeded. Classic Macro-Off remains EMA9/21, 7 factors, 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor (NQ1! provenance-gated) and BTC-only experimental Lab remain separate. Pine parity remains unverified: VWAP/session boundaries, HTF RSI merge, DMI/ADX initialization and ATR warmup. No deterministic production source/test failure was established; no code or scheduler repair was warranted. PR #209 prior head `785d08c94f429f2acdce126c216aea5fac14f898` passed exact-head pull_request safety CI [#52072300426](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52072300426). This new documentation head requires its own CI. PR #209 remains open/unmerged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability remains unverified.


---

# December 27, 2026 — 17:59 Manila verification follow-up

Fresh Actions reconciliation: fetched all eight pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?event=schedule&branch=main&per_page=100&page=N`; 743 unique scheduled main runs were returned (601 Capture BTC research candles, 36 BTC paper research daily audit, 106 other scheduled research runs). All 743 concluded success; no scheduled failures or incomplete runs were present in this inventory. The November 21 push smoke [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains excluded; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

No newer capture or daily audit appeared. Latest capture remains [#607 / 52049796118](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52049796118), main/event=schedule, created 2026-12-27 03:19:49 UTC (11:19:49 Manila). At this 17:59 Manila cutoff it was about 400 minutes old; #606→#607 was 207.1 minutes. Latest daily remains [#46 / 52045752510](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52045752510), main/event=schedule, created 02:40:35 UTC (10:40:35 Manila). Capture #608 and daily #47 were not present. The 600 capture intervals retain min 27.13m, median 62.55m, P90 131.52m, P95 226.40m, max 584.30m; all 600 exceed 15m and 337 exceed 60m.

Re-downloaded all four #607 ZIPs and daily #46 ZIP. All five ZIP CRC checks passed, all JSON members parsed, and SHA-256 matched GitHub artifact metadata. Capture artifact hashes: raw `d500980cd7136cf293d085a41432a212c7a75c0df9291af2ed161d87bc52633e`; historical `b3068f5990800552a77e8163e674839ca6ef184880f8b259d6e1fc57f0c667c8`; Lab `4c7a6bb3aa98bc183a49754e7b166830af46f1eb27bad5fcb008ad1d5749344d`; compact evidence `d82b2036d0b6a763bda93ddf6c16834ad129cc4261c6059480dfe370cc235b9e`. Daily #46 JSON hash: `751e49095e60c21a40c26a80d604d96425eb7d0a7bbf448cf3effd02f8c5087a`. Raw candle counts remain 2,600/1,300/650 (15m/30m/1h), with zero duplicate timestamps, interval gaps or invalid OHLCV.

Daily #46 actual JSON remains five read records, zero duplicate observations; observed 24h coverage 5/96, 5/48, 5/24, missing 91/43/19 and internal missing 78/37/16. Hypothetical candidates/open/closed/resolved are 0/0/0/0. Illustrative one-way fee assumption remains 7 bps per side, not measured execution. All performance, profitability, original Viprasol verification, Discord and automatic-trading flags remain false. Five observations and zero trades do not prove profitability.

PR #209 exact-head safety CI is now confirmed successful: [run #52085128532](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52085128532), event=pull_request, head `6f6b34724caf4a6fd89c071e52bc89d77d222aa7`. This verifies the preceding documentation head only; the commits adding this follow-up require their own exact-head CI. PR #209 remains open/unmerged. Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1` and Pages unchanged.

Classic Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and BTC-only experimental Lab remain separate. Pine parity remains unverified (VWAP/session, HTF RSI merge, DMI/ADX initialization, ATR warmup). No deterministic production defect was established; no strategy, scheduler, Pages, secrets, Discord alerts, wallet orders or trading permissions changed. The 15-minute collection objective remains unmet; investigate a dependable no-cost collector. Profitability remains unverified.


## December 27, 2026 — 19:59 Manila fresh GitHub audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Read the four required main documents before source/Actions review. The first 100-run Actions API page reports 2,025 total repository runs and contains 25 schedule runs (13 capture, 3 daily audit, 3 historical archive, 3 liquidity Lab ledger, 3 standalone Lab), all completed successfully; the other 75 are successful pull_request safety runs. This is a latest-page finding, not a new all-history failure reconciliation. Push smoke #44898036259 remains excluded from schedule evidence; #44897289838 remains the first genuine scheduled capture.

Latest capture is #608 / 52095329016, main/event=schedule/success, created 2026-12-27 10:31:35 UTC (18:31:35 Manila). It is the newest capture in the latest Actions page; #609 is not present. Previous #607 / 52049796118 was created 03:19:49 UTC, so #607→#608 is 431.77 minutes (7h11m). At 19:59 Manila, #608 is about 88 minutes old. The configured capture cron remains best-effort eight opportunities/hour; actual cadence is not 15-minute reliable. Do not convert this into an exact missed-cron-slot count.

Downloaded all four actual #608 archives (IDs 17970004789 raw, 17970222459 historical-only, 17970990294 Lab, 17970736035 compact evidence). ZIP CRC checks passed; JSON parsed; independently computed SHA-256 matched each GitHub artifact digest: raw 152,959 B `dbb84eab39caa16782af7be8f14817ef2e61795ed0df9d060517220c613f5123`; historical 4,519 B `bc6983835722276a331c085386580dbba23b090b2137b1fcf593018fe6c28f76`; Lab 716 B `e1283d6964e149e6cd25b71b16ea2877662ec7825dc511717799bf38ec330211`; compact 906 B `45b0d77a773be7f902eac8b250b7c4706e6acd2210532d209b4aafab9b889e42`. Raw closed candles: 15m/30m/1h 2,600/1,300/650; zero duplicate timestamps, out-of-order timestamps, interval gaps or invalid OHLCV. Cross-timeframe reconstruction: 30m 1,300 complete groups, 1h 649 complete + 1 partial boundary, zero mismatches. Historical-only archive explicitly marks recovered candles as not forward observations.

#608 Classic Macro-Off research evidence: bull scores 6/7 (15m), 6/7 (30m), 5/7 (1h); no raw EMA9/21 crossover and no hypothetical direction. Weekend/no-new-crossover blocked candidates. ADR14 2,361.43 USDC; utilization 34.00%. Macro-On eight-factor separately remains blocked for unverified NQ1! provenance. BTC-only Lab is separate. Original Viprasol parity, Discord eligibility and automatic trading remain false.

Latest genuine scheduled daily paper audit remains #46 / 52045752510 (created 2026-12-27 02:40:35 UTC). Its actual JSON archive 17950226605 (2,552 B) was downloaded again; ZIP CRC passed, JSON parsed, SHA-256 matched GitHub digest `751e49095e60c21a40c26a80d604d96425eb7d0a7bbf448cf3effd02f8c5087a`. It records 5 read records, 0 duplicate observations; 24h coverage 5/96, 5/48, 5/24; missing 91/43/19; internal missing bars 78/37/16; continuous coverage false. No hypothetical candidates, open, closed, resolved or unresolved trades. Illustrative one-way cost is 7 bps per side, not measured execution. All performance sufficiency, profitability, original parity, Discord and automatic-trading flags are false. #47 is not yet due at this cutoff (next nominal daily schedule Dec 28 07:28 Manila).

No reproducible source/test failure was identified; no production code/workflow/Pages/settings change was made. Classic Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. Pine parity remains unverified (VWAP/session boundaries, HTF RSI merge, DMI/ADX initialization, ATR warmup). No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


# December 27, 2026 — 20:59 Manila fresh Actions and artifact audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (commit date 2026-12-07T19:32:02Z). Re-read the four required documents from main before auditing. The current PR #209 branch is `audit/2026-12-20-capture576-daily39`; it remains open and unmerged.

## Complete scheduled-run inventory

Fetched all eight pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?branch=main&event=schedule&per_page=100&page=N`. GitHub reports **745 scheduled executions**; all **745 unique** runs were reconciled. Event is schedule by filter. No failed scheduled execution appears. Of these, **602** are successful main/event=schedule `Capture BTC research candles` runs (601 intervals), **35** are successful main/event=schedule `BTC paper research daily audit` runs, and **108** are other scheduled workflows. This is not an all-event failure count. Push and pull_request executions are excluded. November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push smoke, not schedule evidence; first genuine scheduled capture remains [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838).

Across the 601 consecutive capture intervals: minimum **27.13m**, median **62.55m**, P90 **132.38m**, maximum **584.30m**; **601/601** exceed 15 minutes and **338** exceed 60 minutes. Latest capture is [#608 / 52095329016](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52095329016), created 2026-12-27 10:31:35 UTC / 18:31:35 Manila. Prior #607 / 52049796118 was 03:19:49 UTC / 11:19:49 Manila, giving **431.77 minutes** between captures. At 20:59 Manila, #608 is ~148 minutes old; no #609 appeared in the filtered 745-run inventory. The 15-minute objective remains unmet; GitHub cron is best-effort.

## Capture #608 actual artifacts

Downloaded all four actual GitHub ZIPs, ran ZIP CRC checks, parsed every JSON member, and independently computed archive SHA-256. Each digest matches GitHub artifact metadata:

- Raw candles artifact **17970004789**, 152,959 B, SHA-256 `dbb84eab39caa16782af7be8f14817ef2e61795ed0df9d060517220c613f5123`.
- Historical-only artifact **17970222459**, 4,519 B, SHA-256 `bc6983835722276a331c085386580dbba23b090b2137b1fcf593018fe6c28f76`.
- Liquidity Lab artifact **17970990294**, 716 B, SHA-256 `e1283d6964e149e6cd25b71b16ea2877662ec7825dc511717799bf38ec330211`.
- Compact evidence artifact **17970736035**, 906 B, SHA-256 `45b0d77a773be7f902eac8b250b7c4706e6acd2210532d209b4aafab9b889e42`.

Raw closed candle counts are 15m/30m/1h **2,600/1,300/650**. All timestamps are ordered, unique and interval-continuous; zero invalid OHLCV or negative volume. Cross-timeframe reconstruction reports 1,300 complete 30m groups and 649 complete plus one partial 1h boundary, zero mismatches. Historical-only recovery is explicitly not prospective forward evidence.

Classic Macro-Off forward observation in #608: 15m bull/bear **6/0**, 30m **6/0**, 1h **5/0**; no new EMA crossover and weekend gate blocked all candidates. ADR14 **2,361.43 USDC**, utilization **34.00%**. No hypothetical direction or risk ladder. The separate research-candidates record labels Macro-On as blocked by unverified NQ1! provenance and Pine parity; BTC-only Lab remains a distinct experimental model.

## Latest scheduled daily paper audit #46

Latest actual scheduled audit remains [#46 / 52045752510](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52045752510), created 2026-12-27 02:40:35 UTC. Downloaded actual artifact `btc-paper-audit-52045752510`, ID **17950226605**, 2,552 B. ZIP CRC passed; JSON parsed; SHA-256 `751e49095e60c21a40c26a80d604d96425eb7d0a7bbf448cf3effd02f8c5087a` matches GitHub metadata. Daily #47 is not yet due; next nominal schedule is Dec 28 07:28 Manila.

The JSON has **5 read records**, **0 duplicate observations**. 24-hour unique coverage: 15m **5/96** (91 missing, 5.21%); 30m **5/48** (43 missing, 10.42%); 1h **5/24** (19 missing, 20.83%). Internal missing bars: **78/37/16**. Continuous coverage is false on all frames. Hypothetical candidates **0**, open/closed/resolved/unresolved **0**, trades array empty; performanceSufficient is false for every timeframe. Illustrative fee hypothesis **7 bps one-way per side**, not measured execution. Assumptions include deduplication, causal later-candle-open entry, stop-first same-bar resolution, adverse stop-gap pricing, TP1-to-breakeven on later bars and data-gap restrictions. All profitability, original parity, Discord and automatic-trading flags remain false. The five-observation/zero-trade sample is not profitability evidence.

## Source, PR and safeguards

Re-inspected current-main capture/daily workflows and `research/classic_macro_off.py` / `research/classic_decision.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit remains `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and BTC-only Lab remain separate. Pine parity remains unverified (VWAP/session boundaries, HTF RSI merge, DMI/ADX initialization, ATR warmup). No deterministic production source/test defect was found; no production code, workflow, Pages or source setting changed.

PR #209 remains open/unmerged. Exact-head safety CI [#52105455126](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52105455126) passed for head `7a38858854aee58cc41983babd38f8f9f3bbde57` (pull_request event; not scheduled research). This checkpoint is appended to the existing PR branch; production main remains unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability and original Viprasol verification remain unauthorized/unverified.


# December 27, 2026 — 21:59 Manila autonomous QA refresh

## Production and Actions provenance

Read production-main PROJECT_STATE.md, DECISIONS.md, HANDOFF.md and research/VERIFICATION_STATUS.md before inspecting source. Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (2026-12-07 19:32:02 UTC). Queried the exact Actions API endpoint with per_page=100 and reconciled all 21 pages: **2,027 unique runs**. Events: **745 schedule, 307 push, 973 pull_request, 2 workflow_dispatch**. Outcomes: **2,012 success, 15 failure**. Failures: **0 schedule, 8 push, 7 pull_request** (the two oldest push failures are Pages deployments). Strict main/event=schedule/success filters: **602 Capture BTC research candles**, **36 BTC paper research daily audit**, **107 other scheduled workflows**; no scheduled failure. The November 21 #44898036259 is a push smoke and is excluded; #44897289838 is the first genuine scheduled capture.

## Capture cadence and latest run

Latest successful scheduled main capture remains [#608 / 52095329016](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52095329016), created 2026-12-27 10:31:35 UTC / 18:31:35 Manila on production main. No #609 is present at the 21:59 Manila cutoff. #607→#608 was **431.77 minutes**; #608 was about **208 minutes old** at cutoff. The prior 601-interval distribution remains min **27.13m**, median **62.55m**, P90 **132.38m**, P95 **226.40m**, max **584.30m**; **601/601** intervals exceed 15m. GitHub cron is best-effort and fails the 15-minute collection objective.

## Capture #608 actual artifact integrity

Downloaded all four actual ZIPs; ZIP CRC passed, JSON parsed, and computed SHA-256 matched GitHub artifact metadata:

- Raw candles, artifact **17970004789**, **152,959 B**, SHA-256 `dbb84eab39caa16782af7be8f14817ef2e61795ed0df9d060517220c613f5123`.
- Historical-only, **17970222459**, **4,519 B**, SHA-256 `bc6983835722276a331c085386580dbba23b090b2137b1fcf593018fe6c28f76`.
- Liquidity Lab, **17970990294**, **716 B**, SHA-256 `e1283d6964e149e6cd25b71b16ea2877662ec7825dc511717799bf38ec330211`.
- Compact evidence, **17970736035**, **906 B**, SHA-256 `45b0d77a773be7f902eac8b250b7c4706e6acd2210532d209b4aafab9b889e42`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**, ordered unique timestamps, zero interval gaps and zero invalid OHLCV/negative volume. Historical-only remains explicitly excluded from prospective forward observations.

Classic Macro-Off #608: 15m bull/bear **6/0**, 30m **6/0**, 1h **5/0**; no new EMA crossover. ADR14 **2,361.43 USDC**, utilization **34.00%**. Weekend and no-new-crossover gates blocked all candidates; no hypothetical entry or risk ladder.

## Latest actual scheduled daily paper audit #46

[Daily #46 / 52045752510](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52045752510), genuine main/event=schedule/success. Actual `btc-paper-audit-52045752510` artifact **17950226605**, **2,552 B**: ZIP CRC passed, JSON parsed, SHA-256 matched GitHub metadata: `751e49095e60c21a40c26a80d604d96425eb7d0a7bbf448cf3effd02f8c5087a`.

JSON reports **5 read records**, **0 duplicate observations**. 24h expected/observed/missing: 15m **96/5/91** (5.21%), 30m **48/5/43** (10.42%), 1h **24/5/19** (20.83%); internal missing **78/37/16**; continuous coverage false for every timeframe. Hypothetical candidates/open/closed/resolved **0/0/0/0**; trades array empty. Illustrative fees **7 bps one-way per side**, not measured execution. Replay assumptions retain causal later-candle-open entry, deduplication, stop-first same-bar handling, adverse stop-gap pricing, TP1-to-breakeven on later bars and data-gap restrictions. All performance, original-parity, profitability, Discord and automatic-trading flags remain false. Five observations and zero trades are not profitability evidence. Daily #47 is not yet due; next configured run is Dec 28 07:28 Manila.

## Source, strategy, PR and safety

Re-read current-main capture/daily workflows and Classic Macro-Off/decision modules. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit remains `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor (including NQ1! provenance gate) and experimental BTC-only Lab remain separate. Pine parity remains unverified (VWAP/session boundaries, HTF RSI merge, DMI/ADX initialization, ATR warmup). No deterministic source/test defect was found; no production source, workflow, Pages or strategy setting changed.

PR #209 remains open/unmerged on `audit/2026-12-20-capture576-daily39`, head `9cd197b28862ea58b9394fdb067f6639553cccc6`. Exact-head safety CI [#52112471162](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52112471162) completed success (pull_request event, not scheduled research). This checkpoint is documentation-only on the existing PR branch; production main unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability and original Viprasol verification remain unverified.


---

# December 28, 2026 — 00:59 Manila connected GitHub audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Audit cutoff: 2026-12-28 00:59:50 Manila (2026-12-27 16:59:50 UTC). Read all four requested documents from main first; main documents still end at the Dec 8 refresh. This checkpoint is documentation-only on existing PR #209; production source, workflows, Pages, cron and strategy settings remain unchanged.

## Complete Actions inventory and event provenance

Fetched all 21 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`; GitHub total_count **2,028**, all **2,028** unique run IDs reconciled. Events: **745 schedule, 974 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **2,013 success, 15 failure**; all 15 failures are non-scheduled (**7 pull_request, 8 push, 0 schedule**). Strict main + event=schedule + success counts: **602 Capture BTC research candles**, **36 BTC paper research daily audit**, and **107 other scheduled workflows**. No scheduled failure found. November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) was explicitly re-fetched and confirmed **event=push** (not scheduled); first capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) was confirmed **event=schedule**. Push/pull_request/dispatch are excluded from prospective capture evidence.

## Capture cadence and latest run

Latest successful scheduled main capture remains [#608 / 52095329016](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52095329016), created 2026-12-27 10:31:35 UTC / 18:31:35 Manila, production SHA above. The full inventory contains no #609. #607→#608 gap is **431.77 minutes**; at this audit cutoff #608 is **388.25 minutes old**. The previously reconciled 601-interval series has median **62.55m**, P90 **132.38m**, P95 **229.05m**, maximum **584.30m**, and **601/601** intervals exceed 15m. Capture #608's job was re-fetched: all 16 steps, including compile/unit tests, closed-candle collection, evaluation and all uploads, concluded success. The 15-minute collection target remains unmet; best-effort cron success is not a continuous collector.

## Capture #608 actual archive re-download and integrity

Re-downloaded all four GitHub artifacts and independently checked ZIP CRC, JSON parsing, exact byte size and SHA-256 against artifact metadata; all four passed:

- Raw candles artifact **17970004789**, **152,959 B**, SHA-256 `dbb84eab39caa16782af7be8f14817ef2e61795ed0df9d060517220c613f5123`.
- Historical-only **17970222459**, **4,519 B**, SHA-256 `bc6983835722276a331c085386580dbba23b090b2137b1fcf593018fe6c28f76`.
- Liquidity Lab **17970990294**, **716 B**, SHA-256 `e1283d6964e149e6cd25b71b16ea2877662ec7825dc511717799bf38ec330211`.
- Compact evidence **17970736035**, **906 B**, SHA-256 `45b0d77a773be7f902eac8b250b7c4706e6acd2210532d209b4aafab9b889e42`.

Raw closed bars 15m/30m/1h: **2,600/1,300/650**. Independently recomputed: zero duplicate timestamps, zero interval gaps, zero out-of-order timestamps, zero invalid OHLCV or negative volume. Rebuilt 15m→30m: **1,300 complete groups, zero mismatches**. 15m→1h: **649 complete groups, one partial boundary, zero mismatches**. Historical-only archive remains excluded from prospective evidence.

Classic Macro-Off #608: 15m bull/bear **6/0**, 30m **6/0**, 1h **5/0**, no new EMA9/21 crossover; ADR14 **2,361.43 USDC**, utilization **34.00%**. Weekend and no-new-crossover gates blocked all candidates; no hypothetical entry/risk ladder.

## Latest actual scheduled daily audit #46

[Daily #46 / 52045752510](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52045752510) was explicitly re-fetched and confirmed **main/event=schedule/success**. Re-downloaded actual artifact **17950226605**, `btc-paper-audit-52045752510`, **2,552 B**; ZIP CRC, JSON parse and SHA-256 all passed. SHA-256: `751e49095e60c21a40c26a80d604d96425eb7d0a7bbf448cf3effd02f8c5087a`.

JSON: **5 read records**, **0 duplicate observations**. In 24h, expected/observed/missing: 15m **96/5/91** (5.21%), 30m **48/5/43** (10.42%), 1h **24/5/19** (20.83%). Internal missing **78/37/16**; continuous coverage false for all frames. Hypothetical candidates/open/closed/resolved **0/0/0/0**, trades array empty. Illustrative fee hypothesis **7 bps one-way per side**, not measured execution. Causal later-candle-open entry, deduplication, stop-first same-bar, adverse stop-gap, TP1-to-breakeven on later bars and data-gap restrictions remain stated assumptions. `performanceSufficient`, `originalViprasolVerified`, `profitableStrategyVerified`, `discordEligible`, `automaticTrading`, and `profitabilityClaimAllowed` are all false. Five records and zero trades are not profitability evidence. Daily #47 has not yet run; configured 07:28 Manila schedule is still in the future at cutoff.

## Source, strategy and safety

Re-read main `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, `research/classic_macro_off.py` and `research/classic_decision.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit remains `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. Pine parity remains unverified (VWAP/session anchoring, HTF RSI merge, DMI/ADX initialization and ATR warmup). No deterministic production code/test failure established; no speculative repair made.

PR #209 remains open/unmerged on `audit/2026-12-20-capture576-daily39`; production main and Pages unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability and original Viprasol parity remain unverified.


## December 28, 2026 — 01:59 Manila fresh scheduled-capture checkpoint

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. This checkpoint is documentation-only on PR #209. All four required documents were read from main; DECISIONS remains the stable authorization boundary. Current main capture and daily workflow definitions and Classic Macro-Off/decision/ledger/collector source were inspected.

### New genuine scheduled capture #609

[Run #609 / 52142121721](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52142121721) is completed success, `event=schedule`, branch `main`, production SHA above, created 2026-12-27 17:04:18 UTC / **2026-12-28 01:04:18 Manila**. All 16 job steps succeeded, including compile/unit tests, closed-candle collection, seven-factor evaluation and four artifact uploads. Previous #608 was created 2026-12-27 10:31:35 UTC; #608→#609 interval is **392m43s**. At this checkpoint #609 is about 55m33s old; no #610 is present in the latest 100-run API page. This is a meaningful scheduled success, but it does not meet 15-minute cadence.

GitHub reports **2,030 total** Actions runs. The latest 100-run page contains #609 and no scheduled failure; the prior full reconciliation was 2,028 total / 745 scheduled successes. #609 adds one verified scheduled capture, making the known scheduled total **at least 746**, not a newly completed all-history pagination. Do not claim a fresh complete inventory or all-history failure count from the first page. The latest scheduled daily audit remains #46 [52045752510](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52045752510); daily #47 is not yet due at 01:59 Manila (configured 07:28 Manila / 23:28 UTC).

### #609 artifact metadata

GitHub lists four unexpired artifacts for #609, all tied to main SHA above:

- Raw candles: ID **17988697728**, 152,920 bytes, metadata digest `sha256:69c988114f6fcf74781215116c74064ebe94a41079bd99ef30b1c0d48bda800d`.
- Historical-only: ID **17989635413**, 4,543 bytes, digest `sha256:37c24fe23e0b179cf8def7f78167f83964bfda9b4be4ec83ce62609b85cade36`.
- Liquidity Lab: ID **17989511184**, 707 bytes, digest `sha256:b0976470efe247e7752bb86922e4c67c53db83497811013fa7e99f5b7754a4d9`.
- Compact paper evidence: ID **17989221261**, 895 bytes, digest `sha256:63dd1a97b15c76fc874a107fefea5e0497de6a7238efa9dfa4614eb80ea729be`.

The connected GitHub fetch returned artifact metadata only; binary ZIP contents were not downloaded in this checkpoint. Therefore ZIP CRC, JSON parsing, internal candle counts, duplicate/gap checks and independently recomputed hashes for #609 remain **pending**, despite successful uploads and GitHub-provided digests. Do not label #609 archives independently integrity-verified yet.

### Daily audit and strategy safeguards

Daily #46 remains the latest completed scheduled JSON inspected in the previous checkpoint; its low sample/coverage and empty trade ledger remain insufficient for performance claims. 7 bps one-way per-side costs remain illustrative, not measured. No new daily JSON is available yet. Preserve the November 21 push smoke [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) as push-only, and first genuine scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838).

Classic Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Source inspection confirms the separate seven-factor path and separate eight-factor Macro-On provenance gate. Experimental BTC-only Lab remains isolated. Pine parity remains unverified (including VWAP/session, HTF RSI merge, DMI/ADX initialization and ATR warmup). No deterministic production source/test failure was established; no code, schedule, Pages, source settings, credentials, alerts or trading permissions changed. No paid feeds, live Discord alerts, wallet orders or automatic trading.

### Next actions

1. Independently download and inspect all four #609 ZIPs; verify CRC, JSON schema, hashes, candle coverage and cross-timeframe reconstruction.
2. Verify #610 and actual scheduled interval distribution; GitHub cron remains best-effort, not a guaranteed 15-minute collector.
3. Inspect daily #47's real `btc-paper-audit-*` JSON after its scheduled execution; verify event= schedule provenance, coverage, duplicates, ledger and flags.
4. Continue independent original Classic Macro-Off Pine parity tests. Profitability remains unverified.


# December 28, 2026 — 02:59 Manila audit checkpoint

Production main verified at `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (capture #609 head SHA). All four required main documents were fetched before inspection. Current scheduled run lookup for that main SHA returned capture #609 (run ID 52142121721), capture #608 (52095329016), and daily audit #46 (52045752510); no #610 or daily #47 was present by 02:59 Manila. This lookup is a recent-run/commit-scoped view, not a newly paginated all-history 21-page census, so prior total-count claims are not refreshed here.

## Capture #609 — independently downloaded artifact

Run [#609 / 52142121721](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52142121721) is a genuine `schedule` success on `main`, SHA above. All 16 job steps succeeded. Four artifacts were listed and the raw candle ZIP was downloaded and independently checked: ZIP CRC passed, JSON parsed, file size 152,920 bytes, computed SHA-256 `69c988114f6fcf74781215116c74064ebe94a41079bd99ef30b1c0d48bda800d` matched GitHub artifact metadata. Other artifacts were present with metadata digests but were not downloaded in this checkpoint:

- Raw candles: artifact 17988697728, 152,920 B, SHA-256 `69c988114f6fcf74781215116c74064ebe94a41079bd99ef30b1c0d48bda800d`.
- Historical-only: 17989635413, 4,543 B, SHA-256 `37c24fe23e0b179cf8def7f78167f83964bfda9b4be4ec83ce62609b85cade36`.
- Liquidity Lab: 17989511184, 707 B, SHA-256 `b0976470efe247e7752bb86922e4c67c53db83497811013fa7e99f5b7754a4d9`.
- Compact paper evidence: 17989221261, 895 B, SHA-256 `63dd1a97b15c76fc874a107fefea5e0497de6a7238efa9dfa4614eb80ea729be`.

Raw closed candles: 15m/30m/1h = 2,600/1,300/650. All timestamps are ordered and unique; zero interval gaps and zero invalid OHLCV/negative-volume records. Independently reconstructed 30m and 1h bars from 15m: 1,300 and 650 complete groups respectively, zero mismatches. Historical-only data remains excluded from prospective evidence.

Capture #608→#609 interval is 392.72 minutes. At the 02:59 Manila cutoff #609 was about 115 minutes old; #610 was not observed. The 15-minute objective remains unmet; a successful scheduled job does not imply a reliable cadence.

## Daily audit #46 actual JSON recheck

Downloaded `btc-paper-audit-52045752510`, artifact 17950226605 (2,552 B). ZIP CRC passed; JSON parsed; SHA-256 `751e49095e60c21a40c26a80d604d96425eb7d0a7bbf448cf3effd02f8c5087a` matched GitHub metadata. JSON: 5 read records, 0 duplicate observations; unique observed bars 15m/30m/1h = 5/5/5; missing bars = 91/43/19 of expected 96/48/24; internal gaps = 78/37/16; continuous coverage false. Hypothetical candidates/open/closed/resolved/unresolved = 0/0/0/0/0. Fee assumption = 7 bps one-way per side, illustrative not measured. `performanceSufficient`, `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified` and `profitabilityClaimAllowed` are false. Five observations and an empty ledger are not profitability evidence. Daily #47 was not present in the scheduled-run lookup at cutoff; configured Manila schedule is 07:28.

## Strategy and safety

Capture #609 Macro-Off forward record: 15m bull 5/7, 30m bull 7/7, 1h bull 5/7; no new EMA crossover on any timeframe. Weekend/no-new-crossover blocks all hypothetical directions and ladders. ADR14 = 2,361.43 USDC; utilization = 45.44%. Classic settings remain EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and BTC-only Lab remain separate. Original Pine parity remains unverified (VWAP/session, HTF RSI merge, DMI/ADX initialization and ATR warmup outstanding). No deterministic source/test failure was established; no production code, scheduler, Pages or settings changed. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.

Historical provenance: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is the November 21 push smoke, not scheduled evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.


---

# December 28, 2026 — 03:59 Manila connected GitHub audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Fresh cutoff: 2026-12-28 03:59 Manila (2026-12-27 19:59 UTC). This is a documentation-only checkpoint on PR #209; no production source, workflows, Pages, strategy settings or permissions changed.

## Fresh Actions evidence

The exact requested all-event endpoint reports `total_count=2,032`; the first two 100-run pages were inspected, but a fresh 21-page all-event reconciliation was not completed. Separately, all **8 pages** of `event=schedule&per_page=100` were fetched and all **746 unique scheduled runs** reconciled: **746 success, 0 failure**. Strict main + schedule filtering: **603 Capture BTC research candles**, **36 BTC paper research daily audits**, and 107 other scheduled executions. No scheduled failed or incomplete execution appears in these 746 records.

November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

## Capture cadence

All 603 successful main/event=schedule captures were sorted by creation time. Across **602 intervals**: minimum **27.13m**, median **62.57m**, P90 **132.98m**, P95 **249.60m**, maximum **584.30m**; **602/602** exceed 15 minutes and **339** exceed 60 minutes. Latest #608→#609 gap is **392.72m**. Capture #609 is the latest observed; #610 was absent at cutoff. At cutoff #609 was about **175m old**. The 15-minute objective remains unmet; GitHub cron is best-effort.

## Capture #609 actual artifacts

[Run #609 / 52142121721](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52142121721) is production `main`, `event=schedule`, SHA `759bf4d563b9e8b079cff65b416ad4d3a75213e1`, created 2026-12-27 17:04:18 UTC. All 16 job steps succeeded. Downloaded all four actual ZIPs; ZIP CRC passed, JSON members parsed, actual byte sizes matched, and independently computed SHA-256 matched GitHub artifact metadata:

- Raw candles artifact **17988697728**, 152,920 B, SHA-256 `69c988114f6fcf74781215116c74064ebe94a41079bd99ef30b1c0d48bda800d`.
- Historical-only artifact **17989635413**, 4,543 B, SHA-256 `37c24fe23e0b179cf8def7f78167f83964bfda9b4be4ec83ce62609b85cade36`.
- Liquidity Lab artifact **17989511184**, 707 B, SHA-256 `b0976470efe247e7752bb86922e4c67c53db83497811013fa7e99f5b7754a4d9`.
- Compact evidence artifact **17989221261**, 895 B, SHA-256 `63dd1a97b15c76fc874a107fefea5e0497de6a7238efa9dfa4614eb80ea729be`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**; zero duplicate timestamps, gaps, out-of-order timestamps or invalid OHLCV/negative volume. Independently aggregated 15m→30m and 15m→1h OHLCV matched all **1,300/1,300** and **650/650** actual candles. Historical-only archive remains excluded from prospective forward observations.

Classic Macro-Off forward record: no new EMA crossover; weekend block on all timeframes. Bull scores 15m/30m/1h **5/7, 7/7, 5/7**; bear scores **0/7, 0/7, 1/7**. ADR14 **2,361.43 USDC**, utilization **45.44%**. No candidate or risk ladder. Record explicitly sets original Viprasol verification, Discord eligibility and automatic trading false.

## Latest scheduled daily audit #46

[Run #46 / 52045752510](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52045752510) remains latest; #47 is not yet due (configured 23:28 UTC / 07:28 Manila). Downloaded actual `btc-paper-audit-52045752510` artifact **17950226605**, 2,552 B. ZIP CRC passed, JSON parsed, and SHA-256 `751e49095e60c21a40c26a80d604d96425eb7d0a7bbf448cf3effd02f8c5087a` matched GitHub metadata.

JSON: **5 read records**, **0 duplicate observations**. 24h unique bars 15m/30m/1h **5/96, 5/48, 5/24**; missing **91/43/19**; coverage **5.21%/10.42%/20.83%**; internal gaps **78/37/16**; continuous coverage false for all timeframes. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**. Illustrative one-way cost **7 bps per side**, not measured execution. `performanceSufficient`, `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified`, and `profitabilityClaimAllowed` remain false. Five observations and zero trades do not demonstrate profitability.

## Source and strategy preservation

Inspected both production workflow YAMLs plus `research/classic_macro_off.py`, `research/classic_decision.py`, and `research/forward_paper_ledger.py`. Classic Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor/NQ1! provenance gate and BTC-only experimental Lab remain separate. No deterministic source/test failure found; no production code change made. Original Pine parity remains unverified (VWAP/session boundaries, HTF RSI merge, DMI/ADX initialization, ATR warmup).

PR #209 remains open/unmerged. Current head before this documentation append was `635c18786ebd69de368ee11683d67ea77af42cd1`; exact-head safety CI [#52156458385](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52156458385) passed for that prior head. New documentation head requires its own CI confirmation. Production main and Pages remain unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability remains unverified.


## December 28, 2026 — 05:02 Manila independent artifact follow-up

Re-fetched all 21 pages of GET /actions/runs?per_page=100&page=N (2,033 total run records). Across the complete inventory, 746 event=schedule runs were reconciled; all 746 concluded success and zero scheduled failures/incomplete runs were found. Main-branch scheduled workflow counts: Capture BTC research candles 603, BTC paper research daily audit 36, and 107 other scheduled research executions. Push and pull_request remain excluded. #44898036259 remains a November 21 push smoke; #44897289838 remains the first genuine scheduled capture.

Latest capture remains #609 / 52142121721 (main, schedule, success). #608→#609 interval 392.72 minutes. At 05:02 Manila #609 was about 238 minutes old; #610 was absent. Recent #598–#609 interval sample: all 11 intervals exceeded 15 minutes (min 206.80m, median 340.78m, max 460.08m); this is a recent sample, not the full-history distribution. The 15-minute objective remains unmet.

Downloaded all four actual #609 ZIPs (artifacts 17988697728, 17989635413, 17989511184, 17989221261). All ZIP CRC checks passed, all JSON members parsed, actual sizes matched GitHub artifact metadata, and independently calculated SHA-256 digests matched all four GitHub digests. Raw 15m/30m/1h bars 2,600/1,300/650 each have unique ordered timestamps, zero interval gaps, and zero invalid OHLCV/negative volume. For this #609 archive, the 15m timestamps are aligned to 30m and 1h boundaries (first timestamp modulo 30m and 1h is zero); independent aggregation exactly reproduced 1,300/1,300 30m and 650/650 1h OHLCV records. This archive-specific result supersedes the older #599 phase-offset warning for #609 only; it does not prove every historical capture had the same alignment.

Re-downloaded and parsed scheduled daily audit #46 / 52045752510 artifact 17950226605. Five records, zero duplicates; unique coverage 5/96, 5/48, 5/24; unobserved closed bars 91/43/19; internal ledger gaps 78/37/16; continuous coverage false. Hypothetical candidates/open/closed/resolved/unresolved 0/0/0/0/0. Illustrative fee assumption 7 bps one-way per side. performanceSufficient, originalViprasolVerified, discordEligible, automaticTrading, profitableStrategyVerified, and profitabilityClaimAllowed all remain false. Daily #47 is scheduled for 07:28 Manila and was not yet due at this 05:02 cutoff. Five records and zero trades are not profitability evidence.

Production main remains 759bf4d563b9e8b079cff65b416ad4d3a75213e1. Capture and daily workflows were inspected: capture cron remains best-effort 7,12,22,27,37,42,52,57 UTC; daily audit cron remains 28 23 UTC. Capture #609 job completed successfully, all 16 steps passed. Exact-head PR safety CI #52163903252 passed for documentation head fdd329c8f740ebb92ad0cf19472330ca9ec0e15b (pull_request, not market-data evidence). PR #209 remains open/unmerged; production Pages and source settings unchanged.

Classic Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor/NQ1! provenance and BTC-only experimental Lab remain separate. Original Pine parity and profitability remain unverified. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


# December 28, 2026 — 05:59 Manila audit refresh

Fresh cutoff: 2026-12-28 05:59 Manila (2026-12-27 21:59 UTC). Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`.

## Full Actions inventory and schedule provenance

Fetched all 21 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: GitHub reports **2,035** total and all 2,035 returned records were inspected. Main/event=schedule successes: **747**, with **0 scheduled failures** and no incomplete scheduled run in this inventory. Workflow counts: Capture BTC research candles **604**, BTC paper research daily audit **36**, BTC historical-only archive audit **36**, BTC single liquidity entry-swap historical Lab **36**, BTC prospective liquidity Lab paper ledger **35**. Push and pull_request runs are excluded. November 21 #44898036259 is a push smoke only; #44897289838 remains the first genuine scheduled capture.

Latest capture is #610 / [52173644328](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52173644328), completed **main/event=schedule**, success, SHA above, created 2026-12-27 21:24:01 UTC / 2026-12-28 05:24:01 Manila. All 16 job steps passed. Previous #609 was created 17:04:18 UTC; interval **259.72 minutes**. At cutoff #610 was about 35m50s old; #611 was not present. Recent gaps #607→#608 **431.77m**, #608→#609 **392.72m**, #609→#610 **259.72m**. The 15-minute collection objective remains unmet despite successful scheduled jobs.

## Capture #610 actual artifact integrity

Downloaded all four actual ZIP archives; ZIP CRC passed, every JSON member parsed, actual sizes and independently calculated SHA-256 matched GitHub artifact metadata:

- Raw candles `btc-research-candles-52173644328`, artifact **18001950496**, **153,062 B**, SHA-256 `76d00515e2f81c85bf22d964f9ca3c204433c041103302419281a9ca2a93c891`.
- Historical-only `btc-historical-candles-52173644328`, artifact **18000624141**, **4,601 B**, SHA-256 `ae2e776a49178c861050f1889e66136fc6b23fbd9b579fce4fac574f01e3129a`.
- Liquidity Lab `btc-liquidity-forward-52173644328`, artifact **18001607265**, **720 B**, SHA-256 `938530ab73c6d7a69f5116ddaf4a7f751a42e8d7aec32bd74dc412fe33d1ecc5`.
- Compact evidence `btc-paper-evidence-52173644328`, artifact **18001726601**, **937 B**, SHA-256 `2706b953826bfef1ded8917614a0e5a4429583ac11785814049289597c222df4`.

Raw closed candle counts 15m/30m/1h **2,600/1,300/650**. Each frame has unique ordered timestamps, zero interval gaps, zero invalid OHLCV and no negative volume. The 15m sample begins at 19:15 UTC while 30m/1h begin at 19:00 UTC, and 15m ends later; independent aggregation yields 1,299 complete 30m groups and 649 complete 1h groups, with two partial boundary groups per target timeframe and **zero mismatches** among complete groups. Do not mislabel expected partial capture-window boundaries as data corruption. Historical-only archive explicitly sets `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`.

Classic Macro-Off compact evidence: 15m raw SHORT crossover, 2/7 bull and 5/7 bear, blocked by WEEKEND; 30m 2/7 bull and 5/7 bear, no new crossover and weekend-blocked; 1h 4/7 bull and 2/7 bear, no new crossover and weekend-blocked. No hypothetical direction or risk ladder. ADR14 **2,361.43 USDC**, utilization **53.74%**. This is research evidence, not Pine parity or profitability certification.

## Latest scheduled daily paper audit

Latest actual scheduled daily run remains #46 / [52045752510](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52045752510); #47 is configured for 2026-12-28 07:28 Manila (23:28 UTC) and was not yet due at cutoff. Re-downloaded `btc-paper-audit-52045752510`, artifact **17950226605**, **2,552 B**; ZIP CRC and JSON parsing passed; SHA-256 `751e49095e60c21a40c26a80d604d96425eb7d0a7bbf448cf3effd02f8c5087a` matches GitHub metadata.

Actual JSON: **5 read records**, **0 duplicate observations**. 24h unique coverage 15m/30m/1h **5/96, 5/48, 5/24**; missing **91/43/19**; internal missing bars **78/37/16**; continuous coverage false. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; trades array empty. Illustrative fee **7 bps one-way per side**, not measured fills. All `performanceSufficient`, `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified` and `profitabilityClaimAllowed` flags remain false. Five records and zero trades are not evidence of profitability.

## CI, source and safeguards

The existing PR #209 exact-head safety workflow [#52171034854](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52171034854) passed for prior documentation head `5f780c527daeda9672717d742a93ddaffc751679` (event=pull_request, not a scheduled capture). This new documentation commit will require its own exact-head CI. PR #209 remains open/unmerged. Main source and workflows were inspected; capture cron remains best-effort `7,12,22,27,37,42,52,57 * * * *`, daily audit cron `28 23 * * *` UTC. No reproducible production source/test failure was established; no strategy, scheduler, Pages, permissions or production code changed.

Classic Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor/NQ1! provenance and BTC-only experimental Lab remain separate. VWAP/session, HTF RSI merge, DMI/ADX initialization, ATR warmup and independent original-Pine parity remain unverified. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability remains unverified.


# December 28, 2026 — 06:59 Manila autonomous QA refresh

## Fresh GitHub inventory and provenance

Read production-main `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md` and `research/VERIFICATION_STATUS.md` before inspecting the current main commit, workflows and evaluator. Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Fetched all **21 pages** of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100`: **2,036 unique runs**. Strict `head_branch=main`, `event=schedule`, completed-success filtering yields **747 successful scheduled runs**: Capture BTC research candles **604**, BTC paper research daily audit **36**, historical-only archive audit **36**, single liquidity entry-swap historical Lab **36**, prospective liquidity Lab paper ledger **35**. **Zero scheduled failures or incomplete scheduled runs** were found. The final page contains old push/workflow_dispatch runs; they are not schedule evidence. November 21 #44898036259 remains a push smoke, while #44897289838 is the first genuine scheduled capture.

## Latest capture #610 and cadence

Latest successful main/event=schedule capture is [#610 / 52173644328](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52173644328), created 2026-12-27 21:24:01 UTC / Dec 28 05:24:01 Manila, on the unchanged production SHA. Its capture job completed successfully; all 13 substantive steps plus setup/teardown completed successfully. No #611 was present at the 06:59 Manila cutoff; #610 was about **95 minutes old**. Recent intervals #605→606 **206.80m**, #606→607 **207.10m**, #607→608 **431.77m**, #608→609 **392.72m**, #609→610 **259.72m**. The 15-minute objective remains unmet; best-effort GitHub cron is not an always-on collector.

Downloaded all four actual #610 archives and independently verified ZIP CRC, JSON parsing, byte sizes and SHA-256 against GitHub artifact metadata; all passed:

- Raw candles artifact **18001950496**, **153,062 B**, SHA-256 `76d00515e2f81c85bf22d964f9ca3c204433c041103302419281a9ca2a93c891`.
- Historical-only artifact **18000624141**, **4,601 B**, SHA-256 `ae2e776a49178c861050f1889e66136fc6b23fbd9b579fce4fac574f01e3129a`.
- Liquidity Lab artifact **18001607265**, **720 B**, SHA-256 `938530ab73c6d7a69f5116ddaf4a7f751a42e8d7aec32bd74dc412fe33d1ecc5`.
- Compact evidence artifact **18001726601**, **937 B**, SHA-256 `2706b953826bfef1ded8917614a0e5a4429583ac11785814049289597c222df4`.

Raw candles: 15m/30m/1h **2,600/1,300/650**; unique ordered timestamps, zero interval gaps, zero invalid OHLCV/negative volume. Cross-timeframe reconstruction: **1,299 complete 30m + one partial**, **649 complete 1h + one partial**, zero mismatches. Macro-Off 15m had a raw SHORT crossover and 5/7 bearish factors but was blocked by WEEKEND; 30m had no new crossover and was weekend-blocked; 1h had no new crossover and was weekend-blocked. No candidate or risk ladder. Macro-On remains separately blocked by unverified NQ1! provenance; BTC-only Lab remains experimental.

## Latest scheduled daily audit #46

Latest actual main/event=schedule daily audit remains [#46 / 52045752510](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52045752510). #47 is not yet due at this cutoff; configured cron is 23:28 UTC / 07:28 Manila. Re-downloaded actual `btc-paper-audit-52045752510`, artifact **17950226605**, **2,552 B**; ZIP CRC passed, JSON parsed, SHA-256 `751e49095e60c21a40c26a80d604d96425eb7d0a7bbf448cf3effd02f8c5087a` matches GitHub metadata.

JSON: **5 read records**, **0 duplicate observations**, no trades. 24h unique bars 15m/30m/1h **5/96, 5/48, 5/24**; missing **91/43/19**; internal missing **78/37/16**; coverage **5.21%/10.42%/20.83%**; continuous coverage false. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**. Illustrative fee assumption **7 bps one-way per side**, not measured execution. All performance-sufficiency, original-parity, profitability, Discord and automatic-trading flags remain false. Zero trades and five observations are not profitability evidence. The JSON's independent schedule audit records five observed scheduled captures in its 24h window, largest run-creation gap **423.07m**; exact missed cron slots are not verified.

## CI, source and safeguards

PR #209 remains open/unmerged, head `603a5312d1bf5b748301e9e6b439b602759073c6`. Exact-head [safety CI #52178074053](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52178074053) completed successfully with `event=pull_request`; it is not scheduled research evidence. This checkpoint's documentation commits will need their own exact-head CI. Main capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron remains `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Original Pine parity (VWAP/session boundaries, HTF RSI merge, DMI/ADX initialization, ATR warmup) remains unverified. No deterministic production source/test failure was established; no code, schedule, Pages, strategy settings, secrets or permissions changed. No paid feeds, live Discord alerts, wallet orders or automatic trading. Profitability remains unverified.


## December 28, 2026 — 08:59 Manila fresh audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; the four required documents were read from main before source inspection. All 21 pages of the requested Actions API were fetched: **2,038 unique workflow runs**, **747 event=schedule runs**, all 747 completed successfully; **zero scheduled failures/incomplete runs**. The 15 total failures in the complete inventory are non-scheduled only (**7 pull_request, 8 push**). Push smoke [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is not scheduled evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture. Strict main/event=schedule provenance is retained.

### Capture #610 and current gap

Latest capture remains [#610 / 52173644328](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52173644328), event=schedule, main, production SHA, created **2026-12-27 21:24:01 UTC / Dec 28 05:24:01 Manila**. At 08:59 Manila it was **215.83 minutes old**; #611 was not present. The #609→#610 creation gap was **259.72 minutes**. The 15-minute collection objective remains unmet; the workflow uses best-effort GitHub cron.

Downloaded all four actual #610 ZIPs and independently verified ZIP CRC, JSON parsing, actual byte size and SHA-256 against GitHub artifact metadata; all passed:
- Raw candles artifact **18001950496**, 153,062 B, SHA-256 `76d00515e2f81c85bf22d964f9ca3c204433c041103302419281a9ca2a93c891`.
- Historical-only artifact **18000624141**, 4,601 B, SHA-256 `ae2e776a49178c861050f1889e66136fc6b23fbd9b579fce4fac574f01e3129a`.
- Liquidity Lab artifact **18001607265**, 720 B, SHA-256 `938530ab73c6d7a69f5116ddaf4a7f751a42e8d7aec32bd74dc412fe33d1ecc5`.
- Compact evidence artifact **18001726601**, 937 B, SHA-256 `2706b953826bfef1ded8917614a0e5a4429583ac11785814049289597c222df4`.

Raw 15m/30m/1h candles: **2,600/1,300/650**, unique and ordered, zero per-timeframe interval gaps, zero invalid OHLCV/negative volume. Independent 15m→higher timeframe reconstruction: **1,299 complete 30m groups + one partial boundary**, **649 complete 1h groups + one partial boundary**, zero OHLCV mismatches. Classic Macro-Off #610: 15m raw SHORT crossover, bearish 5/7, blocked by WEEKEND; 30m bearish 2/7, no new crossover; 1h bull 4/7/bear 2/7, no new crossover. No hypothetical direction or risk ladder. ADR14 **2,361.43 USDC**, utilization **53.74%**. Macro-On remains separate and blocked by unverified NQ1! provenance; BTC-only Lab remains experimental.

### Daily audit #46 and overdue #47

Latest actual main/event=schedule daily audit remains [#46 / 52045752510](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52045752510). Its actual `btc-paper-audit-52045752510` ZIP (artifact **17950226605**, 2,552 B) was downloaded again; ZIP CRC passed, JSON parsed, SHA-256 `751e49095e60c21a40c26a80d604d96425eb7d0a7bbf448cf3effd02f8c5087a` matched metadata.

JSON reports **5 read records**, **0 duplicate observations**. 24h coverage expected/observed/missing: 15m **96/5/91**, 30m **48/5/43**, 1h **24/5/19**; internal gaps **78/37/16**; coverage **5.21%/10.42%/20.83%**; continuous coverage false. Ledger missing counts are 78/37/16. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**. Illustrative fee assumption **7 bps one-way per side**, not measured execution. Performance sufficiency, original parity, profitability, Discord eligibility and automatic trading remain false. Five observations and zero trades are not profitability evidence.

Daily #47's configured cron was **2026-12-27 23:28 UTC / Dec 28 07:28 Manila**. It was still absent at 08:59 Manila, **91.85 minutes after** the scheduled opportunity. This is delayed/not observed, not a confirmed failed execution. Do not classify it as failure until GitHub reports a failed or incomplete run.

### Source, PR and safety

Re-read main capture and daily-audit workflows and Classic Macro-Off decision/factor/ADR/risk source. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily cron `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Original Pine parity remains unverified (VWAP/session anchor, HTF RSI merge, DMI/ADX initialization, ATR warmup). No reproducible production code/test failure was established; no production code, workflow schedule, Pages, strategy settings, secrets or trading permissions changed.

PR #209 remains open/unmerged at head `a8d9061d1635cb031b27242689f46107a99365b3`; exact-head [safety CI #52191998767](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52191998767) completed successfully with `event=pull_request`. New documentation commits from this checkpoint require their own exact-head CI. Production main and Pages remain unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability remains unverified.


# December 28, 2026 — 09:59 Manila connected GitHub audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. All four required project documents were read from main before inspection. Full Actions inventory fetched across 21 pages: **2,040 unique runs**. Events: **748 schedule, 983 pull_request, 307 push, 2 workflow_dispatch**; outcomes **2,025 success, 15 failure**. All 15 failures are non-scheduled (7 pull_request, 8 push); **zero scheduled failures**. November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push smoke and is excluded; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains first genuine scheduled capture.

## Capture #611 — new actual scheduled evidence

[Run #611 / 52202358299](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52202358299) is main/event=schedule, completed success at 2026-12-28 01:27:29 UTC / 09:27:29 Manila, SHA `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. All 16 job steps passed, including compile/unit-test gate, closed public candle collection, seven-factor evaluation, paper evidence and four uploads. This is scheduled capture workflow run #611 (run number, not a count of successful captures); push and pull_request executions are excluded.

The latest capture interval #610→#611 is **243.47 minutes** (4h03m29s), so the 15-minute objective remains unmet. #611 was 32m23s old at the 09:59 Manila cutoff. Do not infer exact missed cron slots from the run gap.

Downloaded all four actual #611 ZIPs and checked ZIP CRC, JSON parsing, actual size and SHA-256 against GitHub artifact metadata; all passed:
- Raw candles artifact **18012064406**, **153,074 B**, SHA-256 `2e56208975e25fa097f066ef1d4375968b78081705e85bddea411844cbfc80c5`.
- Historical-only artifact **18013555476**, **4,622 B**, SHA-256 `05105d5c060e26bd4b9e5c3419ddb38930add3331437e50a97650896dc202ef4`.
- Liquidity Lab artifact **18013076412**, **723 B**, SHA-256 `baf76ac2abcb3ae32e7ecc72e3b756b66b3660c73f1edfa511b1ab4d3762a026`.
- Compact paper evidence artifact **18012812504**, **971 B**, SHA-256 `248f625c2705c3a15a3faa876fc06aed3d79fbd04814c375e063839572c5001a`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**, timestamp duplicates **0**, out-of-order intervals **0**, interval gaps **0**, invalid OHLCV **0**. Candle windows: 15m 2026-11-30 23:15Z through 2026-12-28 01:00Z; 30m 23:00Z through 00:30Z; 1h 23:00Z through 00:00Z. Cross-timeframe reconstruction reports 1,299 complete 30m groups and 649 complete 1h groups, one partial boundary each, zero mismatches.

Classic Macro-Off #611 evidence: 15m bear 6/7, no new crossover; 30m bear 5/7, no new crossover; 1h raw SHORT crossover, bear 5/7. All are blocked by weekend/session gates; 15m/30m also have no new crossover. No hypothetical trade or risk ladder was generated. ADR14 is 2,375.142857 USDC (UTC Hyperliquid daily scope, Pine session parity not certified). The eight-factor Macro-On output is separately blocked by unverified NQ1! provenance; BTC-only Lab remains separate and experimental. Original Viprasol parity remains false.

## Daily audit #46 and delayed #47

The complete inventory contains **36** successful main/event=schedule daily audits (#7–#46); push-triggered daily runs are not included. Latest is [#46 / 52045752510](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52045752510). No scheduled #47 execution or #47 artifact is present at the 09:59 Manila cutoff, more than 2.5 hours after the configured 07:28 Manila schedule. This is delayed/not observed, not a confirmed failed run.

Re-downloaded actual `btc-paper-audit-52045752510` artifact **17950226605** (**2,552 B**). ZIP CRC passed, JSON parsed, SHA-256 `751e49095e60c21a40c26a80d604d96425eb7d0a7bbf448cf3effd02f8c5087a` matches GitHub metadata. JSON reports **5 read records**, **0 duplicates**, unique 24h bars 15m/30m/1h **5/96, 5/48, 5/24**, missing **91/43/19**, internal gaps **78/37/16**, coverage **5.21%/10.42%/20.83%**. Hypothetical candidates/open/closed/resolved/unresolved are all **0**; trades array empty. Illustrative cost assumption **7 bps one-way per side**, not measured execution. All performance-sufficiency, originalViprasolVerified, profitableStrategyVerified, Discord, automaticTrading and profitabilityClaimAllowed flags remain false. Five observations and zero trades are not profitability evidence.

## Source and safeguards

Re-read current main capture/daily workflow definitions, `research/classic_macro_off.py` and `research/classic_decision.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron remains `28 23 * * *` UTC. Classic Macro-Off stays EMA9/21, 7 factors, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. No deterministic production source/test failure was established, so no source, cron, Pages, strategy settings or permissions changed.

PR #209 remains open/unmerged on `audit/2026-12-20-capture576-daily39`; exact-head safety CI for preceding head `e516a4824fae30304e023cef0790bcbd15c278b7` passed in [run #52199315452](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52199315452). This audit is documentation-only; production main and Pages unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Pine parity and profitability remain unverified.


# December 28, 2026 — 10:59 Manila audit refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Audit cutoff 2026-12-28 10:59:52 Manila (02:59:52 UTC). Four required main documents and current capture/daily workflow definitions were re-read before inspecting all 21 pages of the Actions API.

## Actions inventory and provenance

GitHub reports **2,045** total Actions runs; all 2,045 returned across 21 pages were deduplicated and inspected. Events: **749 schedule, 987 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **2,030 success, 15 failure**. All 15 failures are non-scheduled (**7 pull_request, 8 push**); no scheduled failure was found. There are **605 successful main/event=schedule** Capture BTC research candles runs in the inspected inventory. The first genuine scheduled capture remains [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke, not scheduled evidence.

The latest scheduled capture is [#611 / 52202358299](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52202358299), main SHA above, created 2026-12-28 01:27:29 UTC / 09:27:29 Manila. All 16 steps passed. The prior #610→#611 creation gap is **243.47 minutes**; at the 10:59 Manila cutoff #611 was about **92.4 minutes** old and #612 was not present. Recent scheduled capture intervals remain far above the 15-minute objective. The workflow cron is `7,12,22,27,37,42,52,57 * * * *` UTC and is explicitly best-effort, not a guaranteed collector.

## Capture #611 actual artifact integrity

Downloaded all four actual artifact ZIPs. All ZIP CRC checks passed, each contained JSON parsed, and computed SHA-256 matched the GitHub artifact metadata:

- Raw candles `btc-research-candles-52202358299`, artifact **18012064406**, **153,074 B**, SHA-256 `2e56208975e25fa097f066ef1d4375968b78081705e85bddea411844cbfc80c5`.
- Historical-only `btc-historical-candles-52202358299`, artifact **18013555476**, **4,622 B**, SHA-256 `05105d5c060e26bd4b9e5c3419ddb38930add3331437e50a97650896dc202ef4`.
- Liquidity Lab `btc-liquidity-forward-52202358299`, artifact **18013076412**, **723 B**, SHA-256 `baf76ac2abcb3ae32e7ecc72e3b756b66b3660c73f1edfa511b1ab4d3762a026`.
- Compact evidence `btc-paper-evidence-52202358299`, artifact **18012812504**, **971 B**, SHA-256 `248f625c2705c3a15a3faa876fc06aed3d79fbd04814c375e063839572c5001a`.

Raw closed candle counts are 15m/30m/1h **2,600/1,300/650**. Each timeframe has unique ordered timestamps, zero interval gaps and zero invalid OHLCV/negative volume. Cross-timeframe reconstruction in compact evidence: 30m **1,299 complete groups + 1 partial boundary**, 1h **649 complete groups + 1 partial boundary**, zero mismatches. Historical-only recovery remains explicitly excluded from prospective observations.

Classic Macro-Off compact evidence: 15m bull/bear **0/6**, 30m **1/5**, 1h **1/5**; 1h raw crossover SHORT but blocked by outside-EU/US-session and weekend filters. No hypothetical direction or risk ladder was authorized. ADR14 **2,375.142857 USDC**. Original Viprasol parity remains false; Macro-On eight-factor/NQ1! gating and BTC-only experimental Lab remain separate.

## Daily paper audit #47 — newly completed

The prior 09:59 report's overdue warning is superseded: actual [daily #47 / 52213352820](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52213352820) completed successfully on **main/event=schedule** at 2026-12-28 02:58:27 UTC / 10:58:27 Manila. It is not a push or PR smoke. Actual artifact `btc-paper-audit-52213352820`, ID **18017012788**, **2,531 B**, SHA-256 `135f7234c8bcb894d5dfd8a56ff8d08d8317725522a00e646b1886c246de2bf3`; downloaded ZIP passed CRC and JSON parsing, and hash matches GitHub metadata.

JSON reports **5 read records, 0 duplicate observations**. 24-hour coverage: 15m **5/96 observed, 91 missing** (84 internal, 1 leading, 6 trailing; **5.21%**); 30m **5/48, 43 missing** (40 internal, 0 leading, 3 trailing; **10.42%**); 1h **5/24, 19 missing** (18 internal, 0 leading, 1 trailing; **20.83%**). Hypothetical candidates/open/closed/resolved/unresolved are **0/0/0/0/0**; trades array empty; every `performanceSufficient` is false. Illustrative fee hypothesis is **7 bps one-way per side**, not measured execution. The report lists five scheduled captures in its 24h window and largest creation gap **431.77 minutes**. Exact missed cron slots are not verified; the current cron's 192 nominal opportunities are a comparison, not a verified missed-slot count. Five observations and zero trades are not profitability evidence.

## Source, safeguards and next work

Current main capture workflow runs compileall and the research unit-test suite before public closed-candle collection; daily audit does likewise before read-only artifact collection. Daily cron is `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5, targets 1R/2R/3R. Macro-On eight-factor and BTC-only Lab remain separate. No deterministic production source/test defect was established; no production code, scheduler, Pages, source settings, secrets, Discord alerts, wallet orders or trading permissions changed. PR #209 remains open/unmerged and its current head is `37ea927b84f600b9a3eae5ebf80aadc3f5d14eda`; this checkpoint is being added to that documentation branch, not main. Original Pine parity and profitability remain unverified.


### Daily schedule dispatch timing note — Dec 28 10:59 Manila
The daily workflow's configured cron is 23:28 UTC (07:28 Manila). Scheduled run #47 was created at 02:58:27 UTC (10:58:27 Manila), approximately **3h30m after the nominal cron time**. It is a completed genuine schedule-event success, not a failure; however, the late creation is an operational scheduling-delay observation and should not be represented as on-time execution.


# December 28, 2026 — 11:59 Manila connected GitHub audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Fresh Actions API inventory: GitHub reports **2,050** total runs. All 21 pages were fetched: pages 2–21 contained 1,950 older runs (916 pull_request, 725 schedule, 307 push, 2 workflow_dispatch; 1,935 success, 15 failure). The newest page was separately checked; the latest schedule inventory totals 751 schedule events. The 15 historical failures are non-scheduled (7 pull_request and 8 push); no scheduled failure was found. Reference [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push smoke, excluded from scheduled evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

Latest verified capture remains **#611 / 52202358299**, main + event=schedule + success, created 2026-12-28 01:27:29 UTC (09:27:29 Manila). No #612 is present by the 11:59 Manila cutoff. #610→#611 is **243.47 minutes**; capture cadence remains far from 15 minutes. The #611 artifact inventory still contains the four expected archives (raw 153,074 B, historical 4,622 B, Lab 723 B, compact evidence 971 B); previous actual ZIP/CRC/JSON/SHA-256 verification is retained, with no new capture to re-verify this run.

Latest scheduled daily paper audit remains **#47 / 52213352820**, created 2026-12-28 02:58:27 UTC (10:58:27 Manila), main + event=schedule + success. Its actual artifact `btc-paper-audit-52213352820` (artifact 18017012788, 2,531 B) was previously downloaded and passed ZIP CRC, JSON parsing and SHA-256 verification. JSON: 5 read records, 0 duplicate observations; expected/observed/missing bars 15m 96/5/91, 30m 48/5/43, 1h 24/5/19; internal gaps 84/40/18; zero hypothetical candidates/open/closed/resolved/unresolved trades; illustrative 7 bps one-way per-side fee; all performance/profitability flags false. The nominal 07:28 Manila schedule was about 3h30 late. This is a delayed successful run, not a failed execution. Five records and zero trades are not profitability evidence.

Additional fresh scheduled research activity: historical-only archive audit #39 / 52215314162 and prospective liquidity Lab paper ledger #38 / 52214961687 both completed successfully on main. No production code/test failure was established. Classic Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R; Macro-On eight-factor and experimental Lab remain separate. Original Pine parity and profitability remain unverified. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.

The four required production-main documents were read at the start of this audit. Main documentation still reflects the Dec 8 checkpoint; this fresh checkpoint is appended on the existing open documentation PR #209 branch, not directly to main. Production Pages and source settings remain unchanged.


## December 28, 2026 — 12:59 Manila (04:59 UTC) — fresh connected GitHub audit

Freshly re-read all four required documents from production main before inspecting source and Actions. Production main remains 759bf4d563b9e8b079cff65b416ad4d3a75213e1. Fetched all 21 pages of GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100: GitHub total_count 2,051; 2,036 success and 15 failure. Event totals reconcile to 751 schedule, 990 pull_request, 308 push, 2 workflow_dispatch. All 15 failures are non-scheduled (7 pull_request, 8 push); no scheduled failure in the complete returned inventory. The November 21 #44898036259 remains a push smoke, not scheduled evidence; #44897289838 remains the first genuine scheduled capture.

Successful main/event=schedule capture count remains 605 through #611. Latest is #611 / 52202358299, created 2026-12-28 01:27:29 UTC (09:27:29 Manila), on production main SHA above. No #612 is present by 04:59 UTC; #610→#611 was 243.47 minutes and #611 is 212.3 minutes old at cutoff. This is a delayed/missing observation, not a failed run. The workflow's current cron remains 7,12,22,27,37,42,52,57 UTC and explicitly best-effort; 15-minute collection is not achieved.

Downloaded all four actual #611 ZIPs again. ZIP CRC passed, JSON parsed, and independently calculated SHA-256 matched GitHub artifact metadata: raw candles ID 18012064406, 153,074 B, digest 2e56208975e25fa097f066ef1d4375968b78081705e85bddea411844cbfc80c5; historical-only ID 18013555476, 4,622 B, digest 05105d5c060e26bd4b9e5c3419ddb38930add3331437e50a97650896dc202ef4; liquidity Lab ID 18013076412, 723 B, digest baf76ac2abcb3ae32e7ecc72e3b756b66b3660c73f1edfa511b1ab4d3762a026; compact evidence ID 18012812504, 971 B, digest 248f625c2705c3a15a3faa876fc06aed3d79fbd04814c375e063839572c5001a. Raw 15m/30m/1h candles 2,600/1,300/650, ordered, zero duplicates, zero interval gaps, zero invalid OHLCV; cross-timeframe reconstruction remains zero mismatch (1,299 complete 30m groups + one boundary; 649 complete 1h groups + one boundary).

Latest actual scheduled daily paper audit remains #47 / 52213352820, created 2026-12-28 02:58:27 UTC (10:58:27 Manila), approximately 3h30 after its nominal 07:28 Manila schedule. Daily #48 is not due until 2026-12-29 07:28 Manila. Re-downloaded actual btc-paper-audit-52213352820, artifact 18017012788, 2,531 B; ZIP CRC, JSON and SHA-256 all pass (135f7234c8bcb894d5dfd8a56ff8d08d8317725522a00e646b1886c246de2bf3). JSON has 5 source records, 0 duplicate observations; 24h coverage 5/96, 5/48, 5/24 (5.21%, 10.42%, 20.83%), missing 91/43/19; internal missing 84/40/18. Ledger-specific missing bars 84/40/18. Hypothetical candidates/open/closed/resolved/unresolved are all 0; trades array empty. Illustrative fee is 7 bps one-way per side, not measured execution. Five observed captures, zero trades and incomplete coverage are not profitability evidence. performanceSufficient, originalViprasolVerified, discordEligible, automaticTrading, profitableStrategyVerified and profitabilityClaimAllowed remain false. The 24h audit reports five scheduled captures, largest creation gap 431.77 minutes, 192 current-cron opportunities (comparison only; exact missed cron slots not verified).

Production capture and daily-audit workflow definitions were inspected. All 16 steps of capture #611 and all daily #47 audit steps succeeded, including compileall and unittest discovery. Classic Macro-Off source settings remain EMA9/21, 7 factors with 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. The actual #611 1h SHORT crossover (1/7 bull, 5/7 bear) was blocked by session/weekend; 15m and 30m had no new crossover. Macro-On eight-factor/NQ1! provenance gate and experimental BTC-only Lab remain separate. Original Pine parity and profitability remain unverified. No deterministic code/test failure established; no production code, cron, Pages, source settings or permissions changed.

PR #209 remains open/unmerged on audit/2026-12-20-capture576-daily39 at head e6cc55622c06661a104e6b99eb78c3f029a80b18. Exact-head safety CI #52221049541 completed successfully (pull_request event). This is PR CI, not scheduled research. Main documentation remains at the older production checkpoint; this audit update is on the PR branch only. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


## PR head / CI correction — December 28, 2026 12:59 Manila

After the two documentation commits above, PR #209 head advanced from e6cc55622c06661a104e6b99eb78c3f029a80b18 to d03e27541a18006214272623563711f82d279853. The earlier passing run #52221049541 is exact-head CI for the preceding e6cc commit only. A fresh pull_request workflow-run lookup for the current d03e head returned no run. Therefore CI for the newly updated documentation head is PENDING, not passed. PR #209 remains open and unmerged; production main is unchanged.


---

# December 28, 2026 — 13:59 Manila connected GitHub audit

Production `main` remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. This checkpoint is documentation-only on PR #209; production source, workflows, Pages, schedule and trading permissions were not changed.

## Complete Actions inventory and provenance

Fetched all 21 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`; GitHub reports **2,053 total**, all **2,053 unique** returned IDs reconciled. Events: **751 schedule, 993 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **2,038 success, 15 failure**. All 15 failures are non-scheduled: **7 pull_request, 8 push, zero schedule**. November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke with two observations, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

Strict main + event=schedule + success counts: **605** Capture BTC research candles (#7–#611), **37** BTC paper research daily audits (#7–#47), **37** historical-only archive audits, **36** prospective liquidity Lab ledgers and **36** single-liquidity historical Lab runs. Latest capture remains [#611 / 52202358299](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52202358299), created 2026-12-28 01:27:29 UTC / 09:27:29 Manila. At 13:59:51 Manila it was **272.37 minutes old**; no #612 is present. #610→#611 was **243.47 minutes**. The 15-minute collection objective remains unmet; GitHub cron is best-effort. Latest daily audit is [#47 / 52213352820](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52213352820), created 02:58:27 UTC / 10:58:27 Manila. Daily #48 is not due until Dec 29 07:28 Manila.

## Capture #611 actual archive integrity

Downloaded all four actual ZIPs again. Every ZIP CRC passed, JSON parsed, and computed SHA-256 matched GitHub artifact metadata:

- Raw candles artifact **18012064406**, **153,074 B**, SHA-256 `2e56208975e25fa097f066ef1d4375968b78081705e85bddea411844cbfc80c5`.
- Historical-only artifact **18013555476**, **4,622 B**, SHA-256 `05105d5c060e26bd4b9e5c3419ddb38930add3331437e50a97650896dc202ef4`.
- Liquidity Lab artifact **18013076412**, **723 B**, SHA-256 `baf76ac2abcb3ae32e7ecc72e3b756b66b3660c73f1edfa511b1ab4d3762a026`.
- Compact paper evidence artifact **18012812504**, **971 B**, SHA-256 `248f625c2705c3a15a3faa876fc06aed3d79fbd04814c375e063839572c5001a`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**. Independent timestamp/OHLCV checks: zero duplicates, gaps, out-of-order timestamps or invalid OHLCV/negative volume. Cross-timeframe reconstruction: 30m **1,299 complete groups + 1 partial boundary**, 1h **649 complete groups + 1 partial boundary**, zero mismatches. Historical-only recovered candles remain excluded from prospective observations.

Classic Macro-Off evidence: 15m bear **6/7**, no new crossover; 30m bear **5/7**, no new crossover; 1h bear **5/7** with raw SHORT crossover. The 1h SHORT is blocked by outside-session and weekend gates. ADR14 **2,375.14 USDC**; UTC Hyperliquid day scope, Pine session parity not certified. No hypothetical direction/risk ladder was authorized. Macro-On eight-factor/NQ1! provenance gate and experimental BTC-only Lab remain separate.

## Daily #47 actual JSON

Downloaded actual `btc-paper-audit-52213352820` artifact **18017012788**, **2,531 B**. ZIP CRC passed, JSON parsed, SHA-256 `135f7234c8bcb894d5dfd8a56ff8d08d8317725522a00e646b1886c246de2bf3` matched GitHub artifact metadata. JSON: **5 read records**, **0 duplicate observations**. 24h expected/observed/missing: 15m **96/5/91**, 30m **48/5/43**, 1h **24/5/19**; internal gaps **84/40/18**; coverage **5.21%/10.42%/20.83%**. Continuous coverage false. Hypothetical candidates/open/closed/resolved **0/0/0/0**; trades array empty. Illustrative fee hypothesis **7 bps one-way per side**, not measured execution. Replay assumptions retain causal later-candle-open entry, first capture per closed bar, stop-first same-bar resolution, adverse stop-gap pricing, TP1-to-breakeven on later bars and data-gap restrictions. All performance-sufficiency, originalViprasolVerified, profitableStrategyVerified, profitabilityClaimAllowed, Discord and automaticTrading flags remain false. Five observations and zero trades are not profitability evidence.

Daily cron is `28 23 * * *` UTC (07:28 Manila). #47 was created at 10:58:27 Manila, approximately **3h30m late**; this is a delayed successful run, not a failure.

## Source, parity and CI

Re-read main capture/daily workflows and Classic Macro-Off, decision, factors, ADR and risk-ladder modules. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC. Classic baseline remains EMA9/21, 7 factors, 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Original Pine parity remains unverified, including VWAP/session anchoring, HTF RSI merge, DMI/ADX initialization and ATR warmup. No deterministic production source/test failure was found; no speculative source repair was made.

PR #209 remains open and unmerged. Exact current head `ac99835f4d5f7595502f0306b75b649c546de562` passed research-safety CI in [#52228483221](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52228483221), event=pull_request (not scheduled research evidence). This checkpoint will create a new documentation head and therefore requires its own subsequent exact-head CI verification. Production main and Pages remain unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading; profitability remains unverified.


# December 28, 2026 — 14:59 Manila follow-up

Production `main` remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. The latest Actions API response reports 2,054 total runs; this turn independently fetched page 1 (100 newest runs), not all 21 pages, so no new complete-inventory totals are asserted. Page 1 adds one newer completed successful PR safety run, [#52236085511](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52236085511), on exact PR #209 head `434a77677948be3c42d63697c7289ac5f8a501f0`. This is `pull_request` CI, not scheduled research evidence.

Latest genuine scheduled capture visible in the fresh Actions page remains [#611 / 52202358299](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52202358299), created 2026-12-28 01:27:29 UTC / 09:27:29 Manila. At the 14:59:51 Manila cutoff it was 332.37 minutes old; no #612 appears in the newest 100-run page. Latest genuine scheduled daily audit visible remains [#47 / 52213352820](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52213352820), created 02:58:27 UTC / 10:58:27 Manila. Daily #48 is due Dec 29 07:28 Manila, not overdue.

The current GitHub artifact inventory still lists four unexpired #611 archives (raw 153,074 B; historical-only 4,622 B; liquidity Lab 723 B; compact evidence 971 B) and the #47 JSON archive (2,531 B). Their GitHub SHA-256 metadata remains available; this follow-up checked metadata, not a fresh ZIP download. Prior actual ZIP/JSON/CRC/SHA verification and sample/coverage findings remain those documented in the 13:59 checkpoint; no new prospective sample is claimed.

Fresh `main` commit lookup confirms production SHA `759bf4d563b9e8b079cff65b416ad4d3a75213e1` is still the signed Dec 7 commit. Production `PROJECT_STATE.md`, `HANDOFF.md` and `research/VERIFICATION_STATUS.md` remain stale relative to the current work. PR #209 carries the working documentation branch and remains open/unmerged; its exact-head safety CI has now passed at [#52236085511](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52236085511). This CI run is not a capture or daily audit.

Main-branch source inspection reconfirmed separate Macro-Off seven-factor and Macro-On eight-factor decision paths, explicit research-only flags, incomplete Pine parity notes, and unchanged EMA9/21, 5/7, ADR14, ATR14×1.5, 1R/2R/3R baseline. No reproducible source/test defect was established, so no strategy, scheduler, Pages or production code was changed. The 15-minute cadence remains unmet; profitability and original Pine parity remain unverified. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


# December 28, 2026 — 16:59 Manila audit: scheduled capture #612

Production `main` remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Read the four required state/decision/handoff/verification documents from main before inspecting current workflows and Classic source. Fetched all 21 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: **2,056 unique runs** (pages 1–20: 100 each; page 21: 56). Events: **752 schedule, 995 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **2,041 success, 15 failure**; all 15 failures are non-scheduled (**7 pull_request, 8 push**). No scheduled failures in the full returned inventory. The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push smoke, not scheduled evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

## New scheduled capture #612

[Capture #612 / 52259714757](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52259714757) is a completed **main/event=schedule** success on production SHA, created **2026-12-28 08:47:09 UTC / 16:47:09 Manila**. All 16 job steps passed, including research compile/unit tests, candle collection, evaluation and four artifact uploads. Previous #611 was created 01:27:29 UTC; #611→#612 gap is **439.67 minutes (7h19m40s)**. At 16:59:50 Manila, #612 was 12m41s old. This is a new valid scheduled success, but the 15-minute collection objective remains badly unmet; current best-effort cron is not a dependable 15-minute service.

Downloaded all four actual #612 ZIPs. ZIP CRC passed, JSON parsed, and computed archive SHA-256 matched GitHub artifact digest metadata:
- Raw `btc-research-candles-52259714757`, artifact **18036060922**, **153,158 B**, SHA-256 `829cf9e6250aa08b40c5db11c1a27714c692b9ca62bccf4332fdf712004478dd`.
- Historical-only artifact **18033794912**, **4,731 B**, SHA-256 `0d7e4dbe748b697864ad65cf75725281e3a9eb98c7556ce91330da052a6ab280`.
- Liquidity Lab artifact **18035871378**, **735 B**, SHA-256 `0daa033f8e0cc501d75430cfb329dca1d960e5ec2150de67864c49d61fef972d`.
- Compact Classic evidence artifact **18033904703**, **946 B**, SHA-256 `88d660f4f84fade94d39316bed0f956d1d169ce72fb45bc4300d77e7a8a105bd`.

Raw closed candles: **2,600/1,300/650** for 15m/30m/1h. Independently checked unique timestamps, ordering, interval continuity, OHLC bounds and nonnegative volume: zero duplicates, missing intervals, out-of-order timestamps or invalid OHLCV. Cross-timeframe reconstruction reports 1,299 complete 30m groups plus one partial boundary and 649 complete 1h groups plus one partial boundary, zero mismatches. Historical archive explicitly sets `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`; it is excluded from prospective evidence.

Classic Macro-Off #612: 15m bull/bear **2/4**, 30m **0/6**, 1h **0/7**; no new EMA9/21 crossover on any timeframe. ADR14 **2,375.14 USDC**, used **74.27%**. No hypothetical direction or risk ladder. Macro-On remains separately blocked by unverified NQ1! provenance and Pine parity; BTC-only Lab remains experimental. No profitability or original-source parity claim.

## Latest scheduled daily audit #47

The full 21-page inventory contains **37** successful main/event=schedule daily audits through [#47 / 52213352820](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52213352820); no newer daily audit is present. Its actual `btc-paper-audit-52213352820` ZIP, artifact **18017012788**, **2,531 B**, was downloaded again; ZIP CRC passed, JSON parsed, SHA-256 `135f7234c8bcb894d5dfd8a56ff8d08d8317725522a00e646b1886c246de2bf3` matched GitHub metadata.

JSON: **5 read records, 0 duplicate observations**. 24h unique coverage **5/96 (15m), 5/48 (30m), 5/24 (1h)**; missing **91/43/19**; internal gaps **84/40/18**; coverage **5.21%/10.42%/20.83%**. Ledger missing counts are **84/40/18**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**. Illustrative cost hypothesis **7 bps one-way per side**, not measured execution. Causal later-candle entry, stop-first same-bar, adverse stop-gap, TP1-to-breakeven on later bars and data-gap restrictions remain documented. All `performanceSufficient`, `originalViprasolVerified`, `profitableStrategyVerified`, `profitabilityClaimAllowed`, Discord and automatic-trading flags remain false. Five observations and zero trades are not profitability evidence. Daily cron remains 23:28 UTC / 07:28 Manila; #47 was created at 02:58:27 UTC / 10:58:27 Manila (about 3h30m after nominal schedule). #48 is due Dec 29 07:28 Manila and is not overdue at this cutoff.

## Source, strategy and PR

Re-read main capture and daily workflow definitions and `classic_macro_off.py`, `classic_decision.py`, `factors.py`, `adr_gate.py`, `risk_ladder.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily cron `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. Pine VWAP/session anchoring, HTF RSI merge, DMI/ADX initialization and ATR warmup remain unverified. Capture #612 and daily #47 jobs completed their safety/test steps; no deterministic source/test failure was established, so no speculative code or cron change was made.

PR #209 remains open/unmerged at `ce4f994fb5349249a6aebcefc42a09b4040a4307`; exact-head [research-safety CI #52244166620](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52244166620) passed with `event=pull_request`, not scheduled research evidence. This checkpoint creates a new docs head and needs its own exact-head CI. Production main, Pages, source settings and permissions remain unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


# December 28, 2026 — 19:00 Manila connected GitHub audit

## Reconciled Actions inventory and provenance

Fetched the requested `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100` endpoint across all **21 pages** (pages 1–20: 100 each; page 21: 58), deduplicating all **2,058** returned run IDs. Event counts: **752 schedule, 997 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **2,043 success, 15 failure**. All 15 failures are non-scheduled: **7 pull_request and 8 push; zero scheduled failures** in the complete returned inventory. Scheduled workflow successes: capture **606**, daily paper audit **37**, historical-only audit **37**, prospective liquidity Lab ledger **36**, single liquidity historical Lab **36**. Nine successful daily-audit runs were push-triggered and one daily-audit push run failed; neither group counts as scheduled evidence.

The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture. Push and pull_request runs are excluded from prospective capture and daily audit counts.

## Latest scheduled capture #612

[Capture #612 / 52259714757](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52259714757) is main/event=schedule/success on production SHA `759bf4d563b9e8b079cff65b416ad4d3a75213e1`, created **2026-12-28 08:47:09 UTC / 16:47:09 Manila**. All 16 steps passed. Prior #611 / 52202358299 was created 01:27:29 UTC; the #611→#612 gap is **439.67 minutes**. At the 19:00 Manila cutoff, #612 was about **132.85 minutes** old. The eight-slot UTC cron remains best-effort and does not satisfy a 15-minute collection objective.

Downloaded all four actual #612 ZIPs. ZIP CRC passed, JSON parsed, and computed archive SHA-256 matched GitHub artifact metadata:

- Raw `btc-research-candles-52259714757`, artifact **18036060922**, **153,158 B**, SHA-256 `829cf9e6250aa08b40c5db11c1a27714c692b9ca62bccf4332fdf712004478dd`.
- Historical-only artifact **18033794912**, **4,731 B**, SHA-256 `0d7e4dbe748b697864ad65cf75725281e3a9eb98c7556ce91330da052a6ab280`.
- Liquidity Lab artifact **18035871378**, **735 B**, SHA-256 `0daa033f8e0cc501d75430cfb329dca1d960e5ec2150de67864c49d61fef972d`.
- Compact Classic evidence artifact **18033904703**, **946 B**, SHA-256 `88d660f4f84fade94d39316bed0f956d1d169ce72fb45bc4300d77e7a8a105bd`.

Raw closed candles are **2,600/1,300/650** for 15m/30m/1h. Numeric-string OHLCV values were normalized for validation. Each timeframe has zero duplicate timestamps, internal interval gaps and invalid OHLCV/negative volume. Cross-timeframe reconstruction reports 1,299 complete 30m groups plus one partial boundary and 649 complete 1h groups plus one partial boundary, with zero mismatches. Historical recovery remains explicitly `historicalOnly=true` and excluded from prospective evidence.

Classic Macro-Off #612: 15m bull/bear **2/4**, 30m **0/6**, 1h **0/7**; no new EMA9/21 crossover on any timeframe. ADR14 **2,375.14 USDC**, utilization **74.27%**. No hypothetical direction or risk ladder.

## Latest scheduled daily paper audit #47

[Daily #47 / 52213352820](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52213352820) is main/event=schedule/success; it remains the latest daily audit in the complete inventory. Its actual `btc-paper-audit-52213352820` ZIP, artifact **18017012788**, **2,531 B**, was downloaded and inspected. ZIP CRC passed, JSON parsed, and SHA-256 `135f7234c8bcb894d5dfd8a56ff8d08d8317725522a00e646b1886c246de2bf3` matched GitHub metadata.

JSON: **5 read records, 0 duplicate observations**. 24-hour expected/observed/missing bars: 15m **96/5/91**, 30m **48/5/43**, 1h **24/5/19**; internal gaps **84/40/18**; coverage **5.21%/10.42%/20.83%**. Ledger unique bars **5/5/5**, ledger missing **84/40/18**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; trades array empty. Illustrative cost hypothesis **7 bps one-way per side**, not measured execution. Entry uses a later causally observed candle open; stop-first same-bar, adverse stop-gap, TP1-to-breakeven on subsequent bars and data-gap restrictions remain explicit. All performance sufficiency, original parity, profitability, Discord and automatic-trading flags remain false. Five observations and zero trades are not profitability evidence.

The daily workflow's configured schedule is 23:28 UTC / 07:28 Manila; #47 was created at 02:58:27 UTC / 10:58:27 Manila, about 3h30m after the nominal time. Daily #48 is due December 29 at 07:28 Manila and is not overdue at this cutoff.

## Source and safeguards

Inspected main capture and daily workflows and `classic_macro_off.py`, `classic_decision.py`, `factors.py`, `adr_gate.py`, and `risk_ladder.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily cron remains `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor/NQ1! provenance-gated logic and experimental BTC-only Lab remain separate. VWAP/session anchoring, HTF RSI merging, DMI/ADX initialization and ATR warmup parity remain unverified. Capture #612 and daily #47 safety/test steps passed; no deterministic production code/test defect was established, so no speculative code or cron changes were made.

## Repository, PR and safety

Production main is `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; the December 8 production documentation checkpoint remains stale and is not overwritten directly. PR #209 remains open/unmerged on `audit/2026-12-20-capture576-daily39`. Exact-head CI [#52271593264](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52271593264) passed for preceding head `e33d2d4445e92f27c5fc25215cf9bcf862244a69` with event=pull_request; this is CI, not market evidence. The new documentation commits require their own exact-head CI. Production Pages, source settings and permissions remain unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability remains unverified.


# December 28, 2026 — 19:59 Manila follow-up

Fresh connected GitHub follow-up. Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. The Actions endpoint currently reports `total_count=2059`; its newest page shows the latest capture as #612, run [52259714757](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52259714757), main/event=schedule/success. A commit-specific schedule query for this SHA also returns #612 as the newest capture and #47 as the newest daily audit; no #613 or #48 is present in that query. #612 was created 2026-12-28 08:47:09 UTC (16:47:09 Manila), making it 192m42s old at this 19:59:51 Manila cutoff. The #611→#612 interval remains 439m40s; cadence objective remains unmet. #48 is not yet due (configured 07:28 Manila on Dec 29).

The #612 job's 16 substantive steps all completed successfully. GitHub lists four unexpired artifacts: raw candles 153,158 B (two-day expiry), historical-only 4,731 B, liquidity Lab 735 B, and compact paper evidence 946 B. Artifact SHA-256 metadata is available from GitHub; this follow-up did not download ZIP bytes, so it does not newly certify CRC or recompute hashes. The previous 19:00 checkpoint's structural candle and artifact inspection remains the last documented byte-level validation.

Daily #47 [52213352820](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52213352820) remains the newest current-main scheduled daily audit returned by the commit-specific query. Its artifact is listed as unexpired, 2,531 B, with GitHub digest metadata; this follow-up did not redownload its JSON. Retain the prior documented five-record sample, coverage deficits and zero-trade limitations; no profitability inference is permitted.

New exact-head PR CI has completed: [run #52281205499](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52281205499), event=pull_request, success, testing PR #209 head `f36169585945ef8f0ae45e1078ff3856b62c2a9a`. This is documentation safety CI, not scheduled market evidence. PR #209 remains open and unmerged. The latest API total_count is 2,059, but a complete all-page reconciliation was not completed in this follow-up; do not carry forward a fresh all-event failure count as if newly recomputed.

Main workflow source confirms capture cron `7,12,22,27,37,42,52,57 * * * *` UTC and daily audit cron `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, 7 factors, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. No strategy, scheduler, Pages, permissions or trading behavior changed. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Pine parity and profitability remain unverified.


## December 28, 2026 — 20:59 Manila fresh full Actions + artifact audit

Fresh cutoff 2026-12-28 20:59:51 Manila (12:59:51 UTC). Re-read the four required documents from production main and inspected current main SHA `759bf4d563b9e8b079cff65b416ad4d3a75213e1`, source and workflow definitions. Fetched all 21 pages of the requested Actions endpoint, deduplicated **2,060 unique runs**: 752 schedule, 999 pull_request, 307 push, 2 workflow_dispatch; 2,045 success and 15 failure. No scheduled failures. All failures are non-scheduled. Workflow totals: capture 606 successful schedule plus 5 successful push; daily paper audit 37 successful schedule, 9 successful push and 1 failed push. Never count push/pull_request as scheduled research.

Latest scheduled main capture remains #612 [52259714757](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52259714757), created 2026-12-28 08:47:09 UTC / 16:47:09 Manila. No #613 in the full inventory at cutoff; capture age 252m42s. Recent creation gaps: #607→608 431.77m, #608→609 392.72m, #609→610 260.72m, #610→611 243.47m, #611→612 439.67m. The 15-minute objective is decisively unmet; cron is best-effort.

Downloaded all four actual #612 ZIPs and checked ZIP CRC, JSON parsing, and SHA-256 against GitHub artifact metadata. Raw 153,158 B, SHA-256 `829cf9e6250aa08b40c5db11c1a27714c692b9ca62bccf4332fdf712004478dd`; historical-only 4,731 B, `0d7e4dbe748b697864ad65cf75725281e3a9eb98c7556ce91330da052a6ab280`; liquidity Lab 735 B, `0daa033f8e0cc501d75430cfb329dca1d960e5ec2150de67864c49d61fef972d`; compact evidence 946 B, `88d660f4f84fade94d39316bed0f956d1d169ce72fb45bc4300d77e7a8a105bd`. All ZIP CRCs passed. Raw 15m/30m/1h = 2,600/1,300/650; zero duplicates, out-of-order timestamps, interval gaps or invalid OHLCV. Cross-timeframe reconstruction findings remain as recorded in prior checkpoint. #612 forward observation: no new EMA cross on any timeframe; 15m bull/bear 2/4, 30m 0/6, 1h 0/7; no hypothetical ladder. Original-source parity remains false.

Latest scheduled daily audit remains #47 [52213352820](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52213352820); #48 is not yet due (07:28 Manila Dec 29). Downloaded and parsed actual `btc-paper-audit-52213352820` ZIP (2,531 B), CRC passed and SHA-256 `135f7234c8bcb894d5dfd8a56ff8d08d8317725522a00e646b1886c246de2bf3` matched GitHub digest. JSON: 5 read records, 0 duplicate observations; 15m/30m/1h unique bars 5/5/5, coverage 5.21%/10.42%/20.83%, unobserved bars 91/43/19, internal missing 84/40/18. Candidates/open/closed/resolved/unresolved all zero; trades array empty. Illustrative 7 bps one-way per side only. All performance sufficiency, originalViprasolVerified, Discord, automaticTrading, profitableStrategyVerified and profitabilityClaimAllowed flags false. Five observations and zero trades are not profitability evidence. Daily JSON's schedule sub-audit records five scheduled runs in its prior 24h window, 192 configured cron opportunities (not an exact missed-slot proof), largest observed gap 431.77m.

Reference provenance unchanged: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a Nov 21 push smoke with two observations, not scheduled evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture. Exact-head PR #209 check [#52290569019](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52290569019) passed for head `89846492e86fa3ceeb9e83141aea3d12a7beb9fd`; event=pull_request, not market evidence. Main and Pages unchanged. Classic Macro-Off remains EMA9/21, 5/7 of seven factors, ADR14, ATR14×1.5, 1R/2R/3R; Macro-On eight-factor and experimental Lab remain separate. No paid feeds, secrets, live Discord alerts, wallet orders, or automatic trading. No source defect was established and no strategy changes were made. Pine parity and profitability remain unverified.


---

# December 28, 2026 — 21:59 Manila artifact recheck

Fresh connected GitHub inspection. Production main is still `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Re-read main PROJECT_STATE.md, DECISIONS.md, HANDOFF.md and research/VERIFICATION_STATUS.md; re-read capture/daily workflow definitions and Classic Macro-Off source modules. The repository's latest commit search still identifies 759bf4d as main's newest commit (2026-12-07 19:32:02 UTC); the durable audit branch is separate.

## Latest scheduled run inventory (main SHA, event=schedule)

The connected GitHub commit-scoped workflow query returned 100 scheduled runs. Within that returned window: 56 are `Capture BTC research candles`, 11 are `BTC paper research daily audit`, and there are zero failed or non-success scheduled conclusions. This is a bounded 100-run result, not a repository-wide all-events Actions inventory. Latest capture is #612 [52259714757](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52259714757); no #613 appears in the returned window. Latest daily audit remains #47 [52213352820](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52213352820); #48 is not yet due at this cutoff (configured 07:28 Manila, Dec 29).

Capture #612 artifact creation was 2026-12-28 08:47:38–08:47:43 UTC (16:47:38–16:47:43 Manila), making the raw archive 5h12m08s old at the 21:59:51 Manila cutoff. The latest observed capture remains #612; 15-minute continuity remains unmet. The immediately preceding #611→#612 interval was 439.67 minutes. GitHub cron is best-effort, not an always-on service.

## Fresh byte-level artifact recheck

Downloaded all four #612 ZIPs and the #47 daily audit ZIP again. All five ZIP CRC tests passed, all JSON members parsed, and each computed archive SHA-256 matched the GitHub artifact digest:

- Raw capture artifact 18036060922, 153,158 B, `829cf9e6250aa08b40c5db11c1a27714c692b9ca62bccf4332fdf712004478dd`.
- Historical-only artifact 18033794912, 4,731 B, `0d7e4dbe748b697864ad65cf75725281e3a9eb98c7556ce91330da052a6ab280`.
- Liquidity Lab artifact 18035871378, 735 B, `0daa033f8e0cc501d75430cfb329dca1d960e5ec2150de67864c49d61fef972d`.
- Compact paper evidence artifact 18033904703, 946 B, `88d660f4f84fade94d39316bed0f956d1d169ce72fb45bc4300d77e7a8a105bd`.
- Daily JSON artifact 18017012788, 2,531 B, `135f7234c8bcb894d5dfd8a56ff8d08d8317725522a00e646b1886c246de2bf3`.

Raw #612 candle validation: 15m/30m/1h = 2,600/1,300/650; zero duplicate timestamps, interval gaps, or invalid OHLCV. Historical archive explicitly says `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`. Liquidity Lab is explicitly prospective but experimental; it does not certify Viprasol.

## Daily #47 JSON recheck

Actual `daily_forward_audit.json`: 5 read records, 0 duplicate observations, 0 candidates, 0 open, 0 closed, 0 resolved and 0 unresolved hypothetical trades; trades array empty. Ledger missing counts are 84/40/18 for 15m/30m/1h. Separate 24-hour coverage reports expected 96/48/24, observed unique 5/5/5, unobserved 91/43/19 and coverage 5.21%/10.42%/20.83%. These are different scopes (ledger missing versus full 24h unobserved). Cost assumption is illustrative 7 bps one-way per side, not measured fills. `performanceSufficient`, `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified` and `profitabilityClaimAllowed` remain false. Five observations and zero trades are not profitability evidence.

The daily JSON's 24-hour schedule audit records five scheduled runs, zero failures, 192 theoretical opportunities under the current cron, and a largest observed run-creation gap of 431.77 minutes. It explicitly does not verify exact missed cron slots; the configured-opportunity count applies today's cron across the whole window and can mislead across cron changes.

## Strategy and safety

Main source remains Classic Macro-Off EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. The original Pine parity remains unverified (notably VWAP/session anchoring, HTF RSI merge, DMI/ADX initialization and ATR warmup). Macro-On eight-factor and BTC-only experimental Lab remain separate. No deterministic source/test defect was identified. No source, cron, Pages, strategy settings, secrets, Discord permissions, wallet orders or trading permissions changed. Push smoke #44898036259 remains push-only with two observations; first genuine scheduled capture remains #44897289838.


## December 29, 2026 — 00:00 Manila fresh audit

Production main was resolved from `GET /branches/main` to `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. The four required production documents were read first. Important: the four files on production main still carry the December 8 checkpoint; the December 28 checkpoint exists on this open PR branch, not on main.

### Complete Actions API inventory

Fetched all 21 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reports **2,064** total and all 2,064 records were reconciled (20×100 + 64). Events: **753 schedule, 1,002 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **2,049 success, 15 failure**. All 15 failures are non-scheduled (**7 pull_request, 8 push, 0 schedule**). Scheduled failures: zero.

There are **606 successful main/event=schedule** `Capture BTC research candles` runs through #612 and **37 successful main/event=schedule** `BTC paper research daily audit` runs through #47. Push and pull_request executions are excluded from these counts. November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke (two observations), not scheduled evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

### Latest capture #612

[Run #612 / 52259714757](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52259714757) is main/event=schedule/success, created Dec 28 16:47:09 Manila. At the Dec 29 00:00 cutoff it was 7h12m42s old; no #613 was present. Recent #611→#612 gap is **439.67 minutes**; preceding observed gaps include 243.47m, 260.72m, 392.72m and 431.77m. The 15-minute objective remains unmet; GitHub cron is best-effort.

Downloaded all four #612 artifacts and independently verified ZIP CRC, JSON parsing and SHA-256 against GitHub artifact metadata:
- raw `btc-research-candles-52259714757`: 153,158 bytes, SHA-256 `829cf9e6250aa08b40c5db11c1a27714c692b9ca62bccf4332fdf712004478dd`;
- historical-only: 4,731 bytes, SHA-256 `0d7e4dbe748b697864ad65cf75725281e3a9eb98c7556ce91330da052a6ab280`;
- liquidity Lab: 735 bytes, SHA-256 `0daa033f8e0cc501d75430cfb329dca1d960e5ec2150de67864c49d61fef972d`;
- compact Classic evidence: 946 bytes, SHA-256 `88d660f4f84fade94d39316bed0f956d1d169ce72fb45bc4300d77e7a8a105bd`.

Raw candle files contain 2,600 15m, 1,300 30m and 650 1h bars; no duplicate timestamps, internal interval gaps or invalid OHLCV. Cross-timeframe reconstruction passed (1,299 complete 30m groups and 649 complete 1h groups; zero mismatches; one partial boundary each). Historical recovery is not forward evidence. No new EMA crossover in #612.

### Latest daily paper audit #47

[Run #47 / 52213352820](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52213352820) is a genuine main/event=schedule success, created Dec 28 10:58:27 Manila. Its `btc-paper-audit-52213352820` ZIP (2,531 bytes) was downloaded; ZIP CRC, JSON parsing and SHA-256 matched GitHub metadata (`135f7234c8bcb894d5dfd8a56ff8d08d8317725522a00e646b1886c246de2bf3`).

Actual JSON: 5 read records, 0 duplicate observations; 5 unique closed bars per timeframe. 24h expected/observed/unobserved bars: 15m 96/5/91, 30m 48/5/43, 1h 24/5/19. Internal gaps: 84/40/18. Coverage: 5.21%/10.42%/20.83%. Hypothetical candidates/open/closed/resolved/unresolved trades: all zero; trades array empty. Illustrative cost remains **7 bps one-way per side**, not measured execution. Replay assumptions include causal later-candle entry, stop-first same-bar resolution, adverse stop-gap pricing, TP1-to-breakeven on subsequent bars and DATA_GAP restrictions. All performance sufficiency, originalViprasolVerified, discordEligible, automaticTrading, profitableStrategyVerified and profitabilityClaimAllowed flags are false. Five observations and zero trades are not profitability evidence.

Daily #47 follows #46 / 52045752510 (Dec 27 10:40 Manila) and #45 / 51888393758 (Dec 26 11:09 Manila). The daily workflow cron is 23:28 UTC (07:28 Manila); the next Dec 29 scheduled opportunity is not yet due at this 00:00 cutoff. Do not infer a missed run before its scheduled time.

### Source and safety

Inspected both production workflows and Classic modules. Original Classic Macro-Off remains EMA9/21 crossover, seven factors with 5/7 threshold, ADR14, ATR14×1.5, targets 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. Factor calculations still explicitly disclaim exact Pine equivalence: VWAP/session anchoring, higher-timeframe request.security merge, DMI/ADX and ATR initialization require independent parity checks. No source/test failure was reproduced, so no speculative production code change was made.

PR #209 remains open/unmerged; its current pre-update head `e5a3f6613044f63a7dfc971e3d68ba4ada550496` passed exact-head pull_request safety CI [#52321314291](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52321314291). This is CI, not scheduled market evidence. This checkpoint is being added to the existing PR branch only; production main and Pages remain unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability and original Pine parity remain unverified.


# December 29, 2026 — 00:59 Manila CI and artifact recheck

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Re-read the four required documents from main, inspected the main capture and daily workflows and Classic Macro-Off source. Re-fetched all 21 pages of `actions/runs?per_page=100`: **2,065 unique runs** (753 schedule, 1,003 pull_request, 307 push, 2 workflow_dispatch); **2,050 success and 15 failure**. All 15 failures are non-scheduled (7 PR, 8 push); zero scheduled failures in this inventory. There remain **606** successful main/event=schedule capture runs and **37** successful main/event=schedule daily audits. Push smoke [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is excluded; first scheduled capture is [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838).

Latest capture remains [#612 / 52259714757](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52259714757), main/event=schedule success, created Dec 28 08:47:09 UTC. No #613 is present by Dec 28 16:59:51 UTC / Dec 29 00:59:51 Manila; capture age **8h12m42s**. Recent preceding gaps include #607→#608 431.77m, #608→#609 392.72m, #609→#610 259.72m, #610→#611 243.47m and #611→#612 439.67m. Cron remains best-effort; the 15-minute target is unmet.

Re-downloaded all four #612 archives and daily #47 archive. ZIP CRC passed, JSON parsed and computed SHA-256 matched GitHub artifact metadata. Raw archive **18036060922**, 153,158 B, digest `829cf9e6250aa08b40c5db11c1a27714c692b9ca62bccf4332fdf712004478dd`; historical-only **18033794912**, 4,731 B, `0d7e4dbe748b697864ad65cf75725281e3a9eb98c7556ce91330da052a6ab280`; Lab **18035871378**, 735 B, `0daa033f8e0cc501d75430cfb329dca1d960e5ec2150de67864c49d61fef972d`; Classic compact evidence **18033904703**, 946 B, `88d660f4f84fade94d39316bed0f956d1d169ce72fb45bc4300d77e7a8a105bd`. Raw closed bars 2,600/1,300/650 (15m/30m/1h), ordered, zero duplicates, interval gaps or invalid OHLCV. Classic Macro-Off #612 has bull/bear 2/4, 0/6, 0/7; no new EMA9/21 crossover; ADR14 2,375.14 USDC, 74.27% used. Separate research_candidates.json remains Macro-On eight-factor and blocked by unverified NQ1! provenance; the Classic compact evidence is explicitly seven-factor Macro-Off. Macro-On and experimental Lab remain separate.

Daily [#47 / 52213352820](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52213352820) is still latest genuine scheduled audit. Re-downloaded JSON archive **18017012788**, 2,531 B, digest `135f7234c8bcb894d5dfd8a56ff8d08d8317725522a00e646b1886c246de2bf3`; CRC and JSON passed. It contains 5 read records, 0 duplicate observations; coverage 5/96 (15m), 5/48 (30m), 5/24 (1h); unobserved 91/43/19, internal missing 84/40/18; no hypothetical candidates/open/closed/resolved/unresolved trades. Fee assumption 7 bps one-way per side, illustrative only. All profitability, parity, Discord and automatic-trading flags false. The 5-record sample and empty trades array are not evidence of profitability. Daily #48 is not yet due at this cutoff (23:28 UTC / 07:28 Manila).

New meaningful CI result: exact latest documentation head `9f5e9b82b33018494391f4f4ce26b20e6d4ab795` passed [PR safety CI #52332201849](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52332201849), event=pull_request, success. This is CI verification, not scheduled market research. PR #209 remains open and unmerged. Classic settings remain EMA9/21, 5/7 of seven factors, ADR14, ATR14×1.5, 1R/2R/3R. Pine parity (VWAP/session, HTF RSI merge, DMI/ADX and ATR warmup) remains unverified. No deterministic production defect was established; no production source, cron, Pages, settings, secrets, paid feeds, Discord, wallet or automatic-trading changes.


# December 29, 2026 — 01:59 Manila scheduled QA recheck

Fresh Actions API page reports **2,066 total runs**. Latest visible event is PR safety run [#52342932515](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52342932515), completed success for documentation head `a829baf10bc32f407512e571553539feb43fb360`. This is pull_request CI, not scheduled market evidence. The PR remains open/unmerged; production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`.

Latest successful main/event=schedule capture remains [#612 / 52259714757](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52259714757), created Dec 28 08:47:09 UTC / 16:47:09 Manila. At Dec 29 01:59:51 Manila it is **9h12m42s old**; no #613 is present. Latest successful scheduled daily paper audit remains [#47 / 52213352820](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52213352820). Daily #48 is scheduled Dec 29 07:28 Manila and is not yet due. Do not call the run missing before its scheduled time.

Re-read all four required main documents, both production workflows, Classic Macro-Off and decision-gate modules. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC (best-effort); daily audit cron remains `28 23 * * *` UTC. Classic remains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. No production source/test defect was established; no source, workflow, Pages, settings or permissions changed.

Downloaded all four #612 archives and the actual #47 audit archive again. All five ZIP CRC checks and JSON parsing passed; computed SHA-256 matched GitHub artifact metadata. Capture #612 raw candles: 2,600/1,300/650 closed bars (15m/30m/1h), ordered, no duplicate timestamps, no interval gaps. Classic Macro-Off: 15m bull/bear 2/4, 30m 0/6, 1h 0/7; no new EMA crossover. ADR14 2,375.14 USDC; utilization 74.27%. The separate candidate JSON remains Macro-On eight-factor and blocked for unverified NQ1! provenance.

Actual daily #47 JSON: 5 records, 0 duplicate observations; 24h observed 5/96, 5/48, 5/24; unobserved 91/43/19; internal gaps 84/40/18; zero hypothetical candidates, open or closed trades; empty trades array. Illustrative fees remain 7 bps one-way per side, not measured execution. All performance sufficiency, originalViprasolVerified, profitability, Discord and automatic-trading flags remain false. This sparse sample and zero trades are not profitability evidence.

Historical provenance controls remain: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke and excluded; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Original Pine parity and profitability remain unverified.


## December 29, 2026 — exact-head CI confirmation

The 01:59 checkpoint documentation head `60b98d46a75c91cb46b9c853064a2aea1f3b3488` passed exact-head research safety CI [#52353510590](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52353510590), completed success, event=pull_request. This is CI only, not a scheduled market-data capture. The Actions API now reports 2,067 runs; the complete paginated inventory has 753 schedule, 1,005 pull_request, 307 push and 2 workflow_dispatch executions, with 2,052 success and 15 failure. The 15 failures remain non-scheduled; no scheduled failure was found. Main/event=schedule successful capture and daily audit totals remain 606 and 37 respectively. Latest capture remains #612 and latest daily remains #47; no new scheduled evidence was created by this CI run. PR #209 remains open/unmerged; production main and Pages remain unchanged.


## December 29, 2026 — 05:59 Manila full Actions and artifact audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Re-read the four required documents from main before this audit; main's documentation remains older than this PR branch. Fetched all 21 pages of the requested Actions API: GitHub reports **2,070** unique runs. Events: **754 schedule, 1,007 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **2,055 success, 15 failure**. The 15 failures are **7 pull_request and 8 push**; none is scheduled. Separately fetched all eight pages of main/event=schedule runs: **754/754 completed successfully**, including **607** successful scheduled `Capture BTC research candles` runs and **37** successful scheduled `BTC paper research daily audit` runs. This is a complete current inventory, not a 100-run sample.

Historical provenance remains explicit: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is the Nov 21 **push** smoke and excluded from scheduled evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture. No push or pull_request run is counted as prospective capture evidence.

## Capture #613 actual evidence

[Capture #613 / 52368809744](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52368809744) is main/event=schedule/success, created 2026-12-28 19:28:39 UTC (Dec 29 03:28:39 Manila), head SHA `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. It remains the latest capture; #614 is not present in the complete scheduled inventory at the 05:59 Manila cutoff. #612→#613 is **641.50 minutes**; #613 is **151.30 minutes** old at cutoff. Across all **606** consecutive capture intervals: minimum **27.13m**, median **62.60m**, P90 **139.70m**, maximum **641.50m**; **606/606** exceed 15 minutes and **343** exceed 60 minutes. The configured eight-per-hour cron is best-effort and has not achieved a 15-minute collection cadence.

Downloaded all four #613 artifacts again and independently verified ZIP CRC, JSON parsing, byte size and SHA-256 against GitHub artifact metadata:

- Raw candles artifact **18080752857**, 152,988 B, SHA-256 `59f84b33e97a98a091eef6a1adf5c05ad36090f6387637539f1f8d454ff5b84d`.
- Historical-only artifact **18081401346**, 4,762 B, SHA-256 `f40ece0fa5e6d164ebb3c4745a3c61c1b133098ddc9ce30d10f71464c64e8388`.
- Liquidity Lab artifact **18081760635**, 720 B, SHA-256 `ab4cd0bc6dc8f9d8feedbb73c27f05b67a621df00908bfe0987520ca1a52d846`.
- Classic evidence artifact **18081136968**, 903 B, SHA-256 `e47cb0fe3a70a2c51d13be42a948f2787baf629c068a809464e14cc57413fd55`.

Raw closed candles 15m/30m/1h are **2,600/1,300/650**. Each series is ordered with unique timestamps and zero internal interval gaps; ZIP CRC and JSON checks pass. Latest 15m bar ends 2026-12-28 19:14:59.999 UTC, so at audit cutoff it is about 2h45m old. Historical-only recovery is excluded from forward evidence.

Classic Macro-Off #613 observation: 15m bull/bear **2/3**, 30m **2/3**, 1h **1/5**; all blocked by `NO_NEW_EMA_CROSS`. ADR14 **2,375.14 USDC**, utilization **74.27%**. No hypothetical entry/risk ladder. The separate Macro-On eight-factor candidate remains blocked by unverified NQ1! provenance; BTC-only Lab remains experimental and separate.

## Latest scheduled daily audit and actual JSON

Latest remains [daily audit #47 / 52213352820](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52213352820), main/event=schedule/success. Re-downloaded artifact **18017012788**, `btc-paper-audit-52213352820`, 2,531 B; ZIP CRC and JSON pass; SHA-256 `135f7234c8bcb894d5dfd8a56ff8d08d8317725522a00e646b1886c246de2bf3` matches metadata. Its 24h window ended before capture #613, so it does not include #613. Daily #48 is scheduled for Dec 29 07:28 Manila and is not yet due at this cutoff.

Actual JSON: **5** read records, **0** duplicate observations. Expected/observed/unobserved bars: 15m **96/5/91**, 30m **48/5/43**, 1h **24/5/19**. Internal gaps **84/40/18**. Hypothetical candidates/open/closed/resolved/unresolved trades: **0/0/0/0/0**; `trades=[]`. Illustrative fee assumption **7 bps one-way per side**, not measured execution. Causal later-candle entry, stop-first same-bar handling, adverse stop-gap pricing, TP1-to-breakeven and data-gap restrictions remain in the replay assumptions. `performanceSufficient`, `profitableStrategyVerified`, `originalViprasolVerified`, `discordEligible`, `automaticTrading` and `profitabilityClaimAllowed` remain false. Five records and zero trades are not profitability evidence.

## Source and safety

Production capture workflow still configures cron `7,12,22,27,37,42,52,57 * * * *` UTC and runs compileall plus research unit tests before collection. Daily audit cron remains `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. Original Pine parity (VWAP/session anchoring, HTF RSI merge, DMI/ADX initialization, ATR warmup) and profitability remain unverified. No deterministic production source/test failure was established, so no production code or schedule change was made.

The preceding documentation head `8d126ef306c1ef3addba367d192bf6dc5eaab6ff` passed exact-head PR safety CI [#52374584755](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52374584755). This is pull_request CI, not a scheduled market-data run. PR #209 remains open/unmerged; production main and Pages are unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


---

# December 29, 2026 — 06:59 Manila verification checkpoint

Fresh connected GitHub checks confirm production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Re-read all four required documents from main and inspected both workflow YAML files plus `research/classic_macro_off.py` and `research/classic_decision.py`. The capture workflow still uses eight best-effort cron slots per hour; the daily audit remains scheduled at 23:28 UTC. No source/settings changes were warranted.

The latest 100 scheduled executions for the production main SHA were inspected. Latest capture remains [#613 / 52368809744](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52368809744), main/event=schedule/success; no #614 appears in that returned scheduled window. Its single capture job and all listed steps, including compile/unit tests, candle collection, evaluation and artifact uploads, succeeded. The latest daily audit in that window remains [#47 / 52213352820](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52213352820), main/event=schedule/success; its safety tests, artifact collection and upload steps succeeded. Daily #48 is scheduled for 07:28 Manila and is not yet due at this cutoff. The latest-100 query is a windowed check, not a new complete all-history inventory.

Re-downloaded all four #613 artifacts and the #47 daily JSON archive. ZIP CRC checks passed and all JSON members parsed. Computed SHA-256 values match GitHub artifact metadata: raw candles `59f84b33e97a98a091eef6a1adf5c05ad36090f6387637539f1f8d454ff5b84d`; historical-only `f40ece0fa5e6d164ebb3c4745a3c61c1b133098ddc9ce30d10f71464c64e8388`; liquidity Lab `ab4cd0bc6dc8f9d8feedbb73c27f05b67a621df00908bfe0987520ca1a52d846`; Classic evidence `e47cb0fe3a70a2c51d13be42a948f2787baf629c068a809464e14cc57413fd55`; daily audit #47 `135f7234c8bcb894d5dfd8a56ff8d08d8317725522a00e646b1886c246de2bf3`. Raw #613 contains 2,600/1,300/650 ordered unique 15m/30m/1h candles. Its last 15m close is 2026-12-28 19:14:59.999 UTC. Classic Macro-Off has no new EMA9/21 crossover on any timeframe; 15m bull/bear 2/3, 30m 2/3, 1h 1/5; ADR14 2,375.14 USDC and utilization 74.27%. No hypothetical entry.

Daily #47 JSON still reports 5 records, zero duplicate observations, unique closed bars 5/5/5, missing bars 91/43/19, internal gaps 84/40/18, no candidates/open/closed/resolved/unresolved trades and an empty trade list. Fee hypothesis is 7 bps per side, not measured execution. All performance, original parity, Discord and automatic-trading authorization flags remain false. Sparse data and zero trades are not profitability evidence.

**New verified CI progress:** exact PR-head safety run [#52394861093](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52394861093) completed successfully for documentation head `4bb4c6b95c99f3b6212bafcdc8e64b854bcf35ac` (pull_request event). This is CI evidence, not a scheduled capture or profitability evidence. PR #209 remains open/unmerged; production main and Pages remain unchanged.

The 15-minute collection objective remains unmet; #612→#613 was 641.50 minutes, and no #614 is present in the latest scheduled window. Classic Macro-Off remains EMA9/21, 5/7 of seven factors, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. Original Pine parity and profitability remain unverified. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading were introduced.


# December 29, 2026 — 07:59 Manila autonomous audit

Fresh cutoff: 2026-12-29 07:59:51 Manila (2026-12-28 23:59:51 UTC). Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Re-read all four required documents from main before inspecting workflows/source. No production source or workflow change was made.

## Complete Actions inventory

Fetched all 21 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reports **2,072** total; all **2,072** unique runs were reconciled. Events: **754 schedule, 1,009 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **2,057 success, 15 failure**. All 15 failures are non-scheduled: **7 pull_request and 8 push**; **zero scheduled failures**. Historical reference [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a November 21 push smoke, not scheduled evidence. First genuine scheduled capture remains [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838).

The 754 scheduled main runs comprise **607 Capture BTC research candles**, **37 BTC paper research daily audits**, **37 historical-only archive audits**, **36 prospective liquidity Lab ledgers**, and **37 single-entry-swap historical Lab runs**. Every scheduled run in the complete inventory concluded success. This does not imply the intended cadence was met.

## Capture continuity

Latest capture remains [#613 / 52368809744](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52368809744), main/event=schedule/success, created 2026-12-28 19:28:39 UTC (2026-12-29 03:28:39 Manila). No #614 was present at cutoff. The latest #612→#613 gap was **641.50 minutes**; #613 was already **271.20 minutes old** at cutoff. Across all 607 captures / 606 intervals: minimum **27.13m**, median **62.60m**, P90 **139.70m**, maximum **641.50m**; **606/606** intervals exceed 15m and **343** exceed 60m. The latest 15m closed candle ended 2026-12-28 19:14:59.999 UTC (2026-12-29 03:14:59.999 Manila), approximately **284.9 minutes** before cutoff. The 15-minute objective remains unmet.

Main `.github/workflows/btc-forward-capture.yml` was inspected: cron is `7,12,22,27,37,42,52,57 * * * *` UTC, with explicit best-effort wording; permissions are read-only contents. It runs compileall and the research unit suite before sampling. Do not claim this cron guarantees continuous 15m collection.

## Capture #613 actual artifacts

Downloaded four actual archives and independently checked ZIP CRC, JSON parsing and SHA-256 against GitHub artifact metadata; all passed:

- Raw `btc-research-candles-52368809744`, artifact **18080752857**, **152,988 B**, SHA-256 `59f84b33e97a98a091eef6a1adf5c05ad36090f6387637539f1f8d454ff5b84d`.
- Historical-only artifact **18081401346**, **4,762 B**, SHA-256 `f40ece0fa5e6d164ebb3c4745a3c61c1b133098ddc9ce30d10f71464c64e8388`.
- Classic evidence artifact **18081136968**, **903 B**, SHA-256 `e47cb0fe3a70a2c51d13be42a948f2787baf629c068a809464e14cc57413fd55`.
- Liquidity Lab artifact **18081760635**, **720 B**, SHA-256 `ab4cd0bc6dc8f9d8feedbb73c27f05b67a621df00908bfe0987520ca1a52d846`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**. Last closes are 2026-12-28 19:14:59.999Z / 19:14:59.999Z / 18:59:59.999Z respectively. The three timeframes have unique, ordered historical timestamps; these historical window counts are not forward sample sizes. Historical-only recovery explicitly says `recoveredCandlesAreForwardObservations=false`.

Classic Macro-Off #613: 15m bull/bear **2/3**, 30m **2/3**, 1h **1/5**; no new EMA9/21 crossover on any timeframe. ADR14 **2,375.14 USDC**, utilization **74.27%**. No hypothetical entry or ladder. Source explicitly labels Pine parity unverified.

## Daily audit #48 — overdue/not observed at cutoff

Main `.github/workflows/btc-paper-audit.yml` schedules at `28 23 * * *` UTC and collects a 24-hour window, max 250 artifacts. Latest actual main/event=schedule daily audit remains [#47 / 52213352820](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52213352820), created 2026-12-28 02:58:27 UTC. The next scheduled opportunity (2026-12-28 23:28 UTC / 2026-12-29 07:28 Manila) had passed by **31m51s** at cutoff, but no #48 was present in the complete scheduled-run inventory. Record this as **not observed / potentially delayed**, not as a failed workflow execution. No #48 artifact exists to inspect yet.

Downloaded actual `btc-paper-audit-52213352820`, artifact **18017012788**, **2,531 B**. ZIP CRC and JSON parse passed; SHA-256 matches GitHub digest `135f7234c8bcb894d5dfd8a56ff8d08d8317725522a00e646b1886c246de2bf3`. Audit JSON: **5 read records**, **0 duplicate observations**. Coverage window 2026-12-27 02:58:38.586Z to 2026-12-28 02:58:38.586Z: 15m **5/96 observed, 91 unobserved** (1 leading, 84 internal, 6 trailing; 5.21%); 30m **5/48, 43 unobserved** (0 leading, 40 internal, 3 trailing; 10.42%); 1h **5/24, 19 unobserved** (0 leading, 18 internal, 1 trailing; 20.83%). Ledger reports internal missing 84/40/18, zero duplicates, zero candidates, zero open/closed/resolved/unresolved trades, empty `trades` array. Fee hypothesis **7 bps one-way per side**, explicitly illustrative and not measured. Flags `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified`, `profitabilityClaimAllowed` all false; `hasEnoughSamplesForProfitClaim=false`. Sparse observations and zero trades are not profitability evidence.

## Strategy, source and CI safeguards

Inspected `research/classic_macro_off.py` and `research/classic_decision.py`. Preserve EMA9/21, 7-factor denominator, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor remains separate and provenance-gated; BTC-only experimental Lab remains separate. VWAP/session anchoring, HTF RSI merge, DMI/ADX initialization and ATR warmup still require independent Pine parity verification. No deterministic production code/test defect was established; no speculative repair made.

Latest exact PR-head CI [#52404184294](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52404184294) passed for prior documentation head `78a60fb0ea0f0fbd0f662a5e3f8debb731776ec2` (pull_request event). This is not scheduled capture evidence. PR #209 remains open/unmerged; production main and Pages unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading introduced. Profitability remains unverified.


# December 29, 2026 — 08:59 Manila autonomous QA refresh

Fresh cutoff: 2026-12-29 08:59:51 Manila (00:59:51 UTC). Re-read the four required documents from production main before inspecting source and scheduled runs. Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; no production changes were made.

## Fresh Actions and scheduled provenance

The repository-wide Actions endpoint now reports **2,073 total runs**. Independently fetched all eight pages of main/event=schedule runs: **754 unique scheduled executions**, all completed successfully: 607 Capture BTC research candles, 37 BTC paper research daily audits, 37 historical-only archive audits, 36 prospective liquidity Lab ledgers, and 37 single liquidity entry-swap historical Lab runs. This is a complete reconciliation of the scheduled subset, not a fresh 21-page reconciliation of every event. The current first page contains a newer successful PR safety run #52413262157; PR/push activity is not scheduled market evidence.

Historical provenance remains: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is the Nov 21 **push** smoke, not a scheduled daily audit; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

## Capture continuity — no #614

Latest successful main/event=schedule capture remains [#613 / 52368809744](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52368809744), created 2026-12-28 19:28:39 UTC / Dec 29 03:28:39 Manila. At the 08:59:51 Manila cutoff it was **331.2 minutes old**; #614 was not present in the complete scheduled-run pages. Across 607 successful captures (606 intervals), minimum **27.13m**, median **62.62m**, P90 **138.95m**, P95 **251.93m**, maximum **641.50m**; **606/606** intervals exceed 15m and 343 exceed 60m. The 15-minute collection objective remains unmet.

## Capture #613 actual archives re-downloaded

Downloaded the raw candle, compact Classic evidence and daily #47 archives through the connected GitHub artifact download. Raw archive (artifact 18080752857, 152,988 B) SHA-256 `59f84b33e97a98a091eef6a1adf5c05ad36090f6387637539f1f8d454ff5b84d`; compact Classic evidence (18081136968, 903 B) SHA-256 `e47cb0fe3a70a2c51d13be42a948f2787baf629c068a809464e14cc57413fd55`; daily #47 (18017012788, 2,531 B) SHA-256 `135f7234c8bcb894d5dfd8a56ff8d08d8317725522a00e646b1886c246de2bf3`. All three ZIP CRC checks passed and JSON members parsed; hashes match GitHub artifact digest metadata. The other two #613 archive digests were independently read from GitHub metadata in this run but not downloaded in this specific check.

Raw closed candles remain 15m/30m/1h **2,600/1,300/650** with unique, ordered, continuous timestamps and valid OHLCV. Classic Macro-Off #613: 15m bull/bear 2/3, 30m 2/3, 1h 1/5; all blocked by `NO_NEW_EMA_CROSS`, no hypothetical direction or risk ladder. ADR14 2,375.142857 USDC, 74.2692% utilization; UTC daily data is not certified as Pine daily-session parity. Original Viprasol verification remains false.

## Daily paper audit #48 overdue/not observed

Latest successful main/event=schedule daily audit remains [#47 / 52213352820](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52213352820). The workflow cron is `28 23 * * *` UTC (07:28 Manila). At 08:59:51 Manila, the Dec 29 scheduled opportunity was about **91.9 minutes overdue**, but no #48 run or `btc-paper-audit-*` JSON artifact was present. This is a delayed/missing observation, not a confirmed failed execution; do not invent results.

Actual #47 JSON: **5 read records, 0 duplicate observations**; 24h observed unique bars 15m/30m/1h **5/96, 5/48, 5/24**; unobserved **91/43/19**, internal gaps **84/40/18**, coverage **5.21%/10.42%/20.83%**. Ledger missing counts **84/40/18**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**, empty trades array. Cost hypothesis **7 bps one-way per side**, not measured execution. Causal later-open entry, stop-first same-bar handling, adverse stop-gap pricing, TP1-to-breakeven and data-gap restrictions remain documented. All performance sufficiency, original parity, profitability, Discord and automatic-trading flags false. Sparse observations and zero trades are not profitability evidence.

## Source and safeguards

Inspected main capture and daily workflows plus `research/classic_macro_off.py`, `research/classic_decision.py`, `research/forward_paper_ledger.py` and `research/collect_forward_artifacts.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC, best-effort; capture runs compile and unit-test research code before collection. Daily cron remains `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. Pine parity remains unverified for VWAP/session anchoring, HTF RSI merging, DMI/ADX initialization and ATR warmup. No deterministic code/test failure was established; no source, cron, Pages, settings, credentials or trading permissions changed.

PR #209 remains open/unmerged on `audit/2026-12-20-capture576-daily39`. Previous head `b99beb731f6ecc21359468ed87742ff95f30c78a` passed PR safety CI [#52413262157](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52413262157) (pull_request event, not scheduled market evidence). This documentation checkpoint requires its own exact-head CI. Production main and Pages remain unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability remains unverified.


## December 29, 2026 — 09:59 Manila follow-up

Fresh GitHub Actions API inventory: `total_count=2,074`; all 21 pages (2,074 unique runs) were fetched. Event counts: **754 schedule, 1,011 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **2,059 success, 15 failure**. All 15 failures are non-scheduled (7 pull_request, 8 push); no scheduled failure appears. The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push smoke, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

The latest 100 main/event=schedule runs contain 56 successful captures, 11 successful daily audits and 33 other successful scheduled research runs. Latest capture remains [#613 / 52368809744](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52368809744), created **2026-12-28 19:28:39 UTC / Dec 29 03:28:39 Manila**. At the **09:59:50 Manila** cutoff it was **391m11s old**; no #614 appeared. #612→#613 was **641.50 minutes**. The 15-minute cadence remains unmet.

Downloaded the four actual #613 archives again. All ZIP CRC checks passed; all JSON members parsed. Computed archive SHA-256 matched GitHub metadata: raw candles artifact **18080752857**, 152,988 B, `59f84b33e97a98a091eef6a1adf5c05ad36090f6387637539f1f8d454ff5b84d`; historical-only **18081401346**, 4,762 B, `f40ece0fa5e6d164ebb3c4745a3c61c1b133098ddc9ce30d10f71464c64e8388`; Classic evidence **18081136968**, 903 B, `e47cb0fe3a70a2c51d13be42a948f2787baf629c068a809464e14cc57413fd55`; Liquidity Lab **18081760635**, 720 B, `ab4cd0bc6dc8f9d8feedbb73c27f05b67a621df00908bfe0987520ca1a52d846`. Raw candle counts remain 2,600/1,300/650 for 15m/30m/1h. The latest closed 15m bar ended **03:14:59 Manila**, stale by roughly **6h45m** at cutoff. Classic Macro-Off #613 reports bull/bear 2/3 (15m), 2/3 (30m), 1/5 (1h), all blocked by `NO_NEW_EMA_CROSS`; no risk ladder.

Latest actual scheduled daily audit remains [#47 / 52213352820](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52213352820). Downloaded actual `btc-paper-audit-52213352820` artifact **18017012788**, 2,531 B; ZIP CRC passed, JSON parsed, archive SHA-256 **135f7234c8bcb894d5dfd8a56ff8d08d8317725522a00e646b1886c246de2bf3** matched GitHub metadata. JSON: **5 read records, 0 duplicates**; observed unique bars **5/96, 5/48, 5/24**; missing **91/43/19**, internal gaps **84/40/18**, coverage **5.21%/10.42%/20.83%**. Ledger missing counts **84/40/18**; candidates/open/closed/resolved/unresolved **0/0/0/0/0**, empty trades array. Illustrative cost **7 bps per side**, not measured execution. Causal-entry, stop-first, adverse-gap, TP1-to-breakeven and data-gap assumptions remain explicit. Performance sufficiency, original parity, profitability, Discord and automatic trading flags remain false. Zero trades and sparse bars are not profitability evidence.

Daily workflow cron is `28 23 * * *` UTC (07:28 Manila). At 09:59 Manila on Dec 29, the expected #48 was not in the complete Actions inventory and no #48 JSON artifact existed. This is a delayed/missing observation, not a confirmed failed run; do not fabricate results. Latest exact-head PR safety CI [#52421714977](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52421714977) passed for prior docs head `698eafdac171f3550f38605ea8408502028594f7` (pull_request event, not scheduled market evidence). This follow-up requires its own exact-head CI. PR #209 remains open/unmerged; production main and Pages unchanged.

Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. Pine parity remains unverified. No deterministic code/test failure was established; no source, schedule, Pages, settings, secrets, Discord or wallet permissions changed. No paid feeds, live alerts, wallet orders or automatic trading. Profitability remains unverified.


# December 29, 2026 — 10:59 Manila autonomous QA refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Re-read the four required main documents, current capture/daily workflow definitions, and Classic Macro-Off, decision, forward-ledger and ledger-test source before this checkpoint.

## Fresh repository-wide Actions inventory

Fetched all 21 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`; GitHub reports **2,076** and all 2,076 unique runs were returned. Events: **755 schedule, 1,012 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **2,061 success, 15 failure**. All 15 failures are non-scheduled: seven pull_request and eight push; **zero scheduled failures**. Scheduled workflow counts: **608** successful main/event=schedule captures, **37** daily paper audits, **37** historical-only archive audits, **36** prospective liquidity Lab ledgers and **37** single-entry-swap historical Lab runs. Push and pull_request runs are excluded from scheduled research counts.

November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push-triggered smoke, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

## New capture #614 — verified scheduled success and artifacts

[#614 / 52434163404](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52434163404) is a completed main/event=schedule success on production SHA, created 2026-12-29 02:34:50 UTC / 10:34:50 Manila. All substantive capture job steps passed, including compileall/unit tests, closed-candle collection, seven-factor evaluation, forward evidence generation and uploads. This is a real scheduled execution, not a PR/push smoke.

The #613→#614 creation gap is **426.18 minutes (7h06m11s)**, so the 15-minute objective remains unmet. #614's actual 15m candle closed at 10:29:59 Manila and was captured around 4m59s later. Raw closed candles are 15m/30m/1h **2,600/1,300/650**; independently checked unique ordered timestamps, OHLC bounds and nonnegative volume. Raw ZIP artifact **18106264846**, **152,959 B**, SHA-256 `de53026c34facf90e74da3c32ba3000c761a328cfb34ab112d3d94eb9003be36`. Historical-only artifact **18107028997**, **4,665 B**, SHA-256 `91c7b8f4ecffa98371d62a0d8e7b14a65d44c644a691be722bf896567d7300c5`. Liquidity Lab artifact **18108162917**, **719 B**, SHA-256 `847a410a392ed141e2e764db128677a68c57532b0b0e3abcc9618cdf4c834e28`. Compact Classic evidence artifact **18108555904**, **941 B**, SHA-256 `5f2dfcfd60c7b52d98b58e6b7c91d46117954b890f719a13477fa5dc82884d70`. All four actual ZIPs passed CRC; JSON members parsed and calculated SHA-256 matched GitHub artifact metadata.

Classic Macro-Off #614 has bull/bear scores 15m **4/1**, 30m **6/0**, 1h **5/1**, but every timeframe is blocked by `OUTSIDE_EU_US_SESSION` and `NO_NEW_EMA_CROSS`; no hypothetical direction or risk ladder. ADR14 **2,288.3571 USDC**, UTC Hyperliquid candle basis; Pine daily/session parity remains uncertified. `originalViprasolVerified=false`, `discordEligible=false`, `automaticTrading=false`. Macro-On eight-factor remains separately gated on NQ1! provenance; BTC-only Lab remains experimental.

## Daily paper audit remains #47; #48 not found

The latest successful main/event=schedule daily audit in the fetched 2,076-run inventory remains [#47 / 52213352820](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52213352820). The configured daily cron `28 23 * * *` UTC (07:28 Manila) has passed, but no #48 scheduled run or `btc-paper-audit-*` artifact is present. This is a missing/delayed observation, not a recorded failed workflow.

Re-downloaded actual artifact **18017012788**, **2,531 B**, SHA-256 `135f7234c8bcb894d5dfd8a56ff8d08d8317725522a00e646b1886c246de2bf3`; ZIP CRC passed and JSON parsed. It contains **5 read records, 0 duplicates**. 24h coverage: 15m **5/96** (91 unobserved, 84 internal), 30m **5/48** (43 unobserved, 40 internal), 1h **5/24** (19 unobserved, 18 internal); coverage **5.21%/10.42%/20.83%**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; trades array empty. Fee assumption **7 bps one-way per side**, illustrative, not measured. Replay retains causal later-candle entry, deduplication, stop-first same-bar, adverse stop-gap, TP1-to-breakeven on subsequent bars and data-gap quarantine. All performance, profitability, original parity, Discord and automatic-trading flags false. Five observations and zero trades are not profitability evidence.

## Strategy/source safeguards and PR status

Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. Pine parity remains unverified for VWAP/session anchoring, HTF RSI merging, DMI/ADX initialization and ATR warmup. No deterministic production source/test failure was established; no production code, schedule, Pages, source settings, secrets or trading permissions changed.

PR #209 remains open/unmerged on `audit/2026-12-20-capture576-daily39`; exact-head safety CI [#52429776031](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52429776031) passed for the prior branch head `9f90e3b74fab1b49b8a5b1e573a756f82700184e` (pull_request event, not scheduled market evidence). This checkpoint requires a new exact-head CI check. Production main and Pages remain unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability remains unverified.


# December 29, 2026 — 11:01 Manila autonomous QA refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. The four required project documents were read from main before source/workflow inspection. The main documents are materially stale (their latest checkpoint is Dec 8); this update is confined to PR #209's existing documentation branch.

## Complete Actions inventory

Fetched the 21 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: GitHub reports **2,077** total runs; 2,000 were returned across pages 1–20 and the final page returned 77, covering the full inventory. Events: **755 schedule, 1,013 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **2,062 success, 15 failure**. All 15 failures are non-scheduled (**7 pull_request, 8 push, 0 schedule**). Scheduled main runs: capture **608**, daily paper audit **37**, historical-only archive audit **37**, prospective liquidity Lab **36**, single-entry-swap historical Lab **37**; all 755 completed successfully. The Nov 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke and is excluded; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

## Capture #614 and cadence

Latest actual capture is [#614 / 52434163404](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52434163404), a successful **main/event=schedule** run on production SHA, created 2026-12-29 02:34:50 UTC / 10:34:50 Manila. Its job and all 16 listed steps succeeded. #613→#614 gap is **426.18 minutes (7h06m11s)**. Across **607** intervals among 608 successful scheduled captures: min **27.13m**, median **62.62m**, P90 **139.70m**, P95 **259.72m**, max **641.50m**; **607/607** exceed 15m and **344** exceed 60m. At the latest Actions inventory timestamp 03:01:21 UTC / 11:01:21 Manila, #614 was about 26.5 minutes old. The 15-minute objective remains unmet; GitHub cron is best-effort.

Downloaded all four actual #614 ZIPs. ZIP CRC passed, JSON members parsed, and computed SHA-256 matched GitHub artifact metadata:

- Raw candles, artifact **18106264846**, **152,959 B**, SHA-256 `de53026c34facf90e74da3c32ba3000c761a328cfb34ab112d3d94eb9003be36`.
- Historical-only, artifact **18107028997**, **4,665 B**, SHA-256 `91c7b8f4ecffa98371d62a0d8e7b14a65d44c644a691be722bf896567d7300c5`.
- Liquidity Lab, artifact **18108162917**, **719 B**, SHA-256 `847a410a392ed141e2e764db128677a68c57532b0b0e3abcc9618cdf4c834e28`.
- Classic evidence, artifact **18108555904**, **941 B**, SHA-256 `5f2dfcfd60c7b52d98b58e6b7c91d46117954b890f719a13477fa5dc82884d70`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**; independently checked timestamps, ordering, expected interval continuity, numeric OHLC bounds and nonnegative volume: **zero duplicates, zero gaps, zero invalid OHLCV**. Historical recovery is explicitly marked historical and excluded from forward observations.

Classic Macro-Off #614: 15m bull/bear **4/1**, 30m **6/0**, 1h **5/1**; all have `NO_NEW_EMA_CROSS` and `OUTSIDE_EU_US_SESSION`, no hypothetical direction and no risk ladder. ADR14 **2,288.3571 USDC**; UTC Hyperliquid daily-session basis is not Pine session parity. The separate research-candidate artifact keeps the eight-factor Macro-On diagnostic blocked by unverified NQ1! provenance. BTC-only Lab remains experimental and separate.

## Latest scheduled daily paper audit #47; #48 absent

Latest actual successful main/event=schedule daily audit remains [#47 / 52213352820](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52213352820), created Dec 28 02:58:27 UTC. The configured cron is `28 23 * * *` UTC (07:28 Manila); the Dec 29 #48 scheduled opportunity has passed by the latest Actions timestamp, but **#48 is not present** and no #48 artifact exists. This is a delayed/missing observation, not a recorded failed run; no scheduled execution failure was found.

Downloaded actual `btc-paper-audit-52213352820` artifact **18017012788**, **2,531 B**. ZIP CRC passed, JSON parsed and SHA-256 `135f7234c8bcb894d5dfd8a56ff8d08d8317725522a00e646b1886c246de2bf3` matched GitHub metadata. JSON: **5 read records, 0 duplicate observations**. 24h coverage 15m **5/96** (91 unobserved; 84 internal), 30m **5/48** (43 unobserved; 40 internal), 1h **5/24** (19 unobserved; 18 internal). Ledger-specific missing counts are **84/40/18**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; trades array empty. Cost hypothesis **7 bps one-way per side**, illustrative and not measured execution. Replay assumptions retain causal later-candle entry, stop-first same-bar handling, adverse stop-gap pricing, TP1-to-breakeven on later bars and data-gap restrictions. `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified` and `profitabilityClaimAllowed` are false; performanceSufficient is false for all timeframes. Five observations and zero trades are not profitability evidence.

## Source, safeguards and next work

Main capture workflow cron remains `7,12,22,27,37,42,52,57 * * * *` UTC and runs compileall plus unit tests before collection. Daily audit cron remains `28 23 * * *` UTC. Capture #614 and daily #47 jobs show their safety/test steps succeeded; no deterministic source/test failure was established, so no speculative production code repair was made. Classic Macro-Off baseline remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. Original Pine parity and profitability remain unverified. PR #209 remains open/unmerged; this is documentation-only. Production main, Pages, workflows, strategy settings, secrets and trading permissions remain unchanged. No paid feeds, live Discord alerts, wallet orders or automatic trading.


## December 29, 2026 — 12:02 Manila follow-up

A fresh latest-run check at 2026-12-29 04:01:51 UTC / 12:01:51 Manila found no newer scheduled capture or daily audit. Capture #614 / 52434163404 remains latest and is now **87m01s old**; #615 is not present. Daily #47 / 52213352820 remains latest; #48 remains absent, approximately **4h34m past** the configured 07:28 Manila opportunity. These are delayed/missing observations, not failed scheduled executions; the 21-page inventory still has zero schedule-event failures.

The new documentation head `4ece5e2f5e5650710ca6c02dded275255a0fa956` triggered exact-head PR safety CI [#52445527378](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52445527378), event=pull_request, currently **in_progress** at this check. This is CI, not scheduled market-data evidence. PR #209 remains open/unmerged and production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`.


## December 29, 2026 — 12:59 Manila follow-up

Fresh Actions audit cutoff: **2026-12-29 12:59:51 Manila** (04:59:51 UTC). Fetched all **21 pages** of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100`; GitHub reports **2,082** runs (20 full pages plus 82 on page 21). Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Re-read the four required main documents, both workflow definitions and `research/classic_macro_off.py`. Historical provenance controls remain: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) was a **push** smoke, while [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) was the first genuine **schedule** capture.

### Daily audit #48 — now found, real scheduled execution

Correction to the 12:02 checkpoint: daily #48 **did run**. [Run #48 / 52450971306](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52450971306) is completed success, **event=schedule**, branch main, production SHA above. Created 2026-12-29 04:44:16 UTC / **12:44:16 Manila**; its job completed at 12:44:53 Manila. This is a delayed scheduled execution relative to the configured 07:28 Manila cron, not a push smoke and not a failed run.

Downloaded actual `btc-paper-audit-52450971306` artifact **18116025981**, **2,485 B**. ZIP CRC passed; `daily_forward_audit.json` parsed; SHA-256 **`d20d4322687ae46cc06f59d710995822f6407b6c18f89170205908d9394bf9a5`** matches GitHub artifact metadata. JSON reports **3 read records**, **0 duplicate observations**. In its 24-hour window, unique closed bars 15m/30m/1h are **3/96, 3/48, 3/24**; unobserved **93/45/21**; coverage **3.125% / 6.25% / 12.5%**. Leading/internal/trailing missing bars: 15m **16/69/8**, 30m **7/34/4**, 1h **3/16/2**. Ledger missing counts are **69/34/16**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; trades array empty. Illustrative fee assumption **7 bps one-way per side**, not measured execution. All `performanceSufficient`, `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified` and `profitabilityClaimAllowed` flags are false. Three observations and zero trades are not profitability evidence.

The JSON's scheduled-run audit identifies only **3** successful scheduled captures in the 24-hour window, no failures or incomplete executions, with creation gaps **641.50m** and **426.18m**. It compares 3 observed runs against 192 current-cron opportunities (1.5625%); exact missed cron slots are explicitly **not verified**, and current cron applied across the full window can be misleading if schedules changed. This confirms severe prospective data sparsity despite the daily workflow itself succeeding.

### Capture #614 and archive integrity

Latest scheduled capture remains [#614 / 52434163404](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52434163404), completed success on main/event=schedule at **10:35:06 Manila**. No #615 appears in the 21-page inventory. At cutoff #614 was **144m45s** old. The #613→#614 creation gap was **426.18m**; #612→#613 was **641.50m**. 15-minute collection objective remains unmet.

Re-downloaded all four #614 artifacts. ZIP CRC passed, JSON members parsed, and computed SHA-256 matched GitHub metadata:

- Raw candles artifact **18106264846**, **152,959 B**, SHA-256 `de53026c34facf90e74da3c32ba3000c761a328cfb34ab112d3d94eb9003be36`.
- Historical-only artifact **18107028997**, **4,665 B**, SHA-256 `91c7b8f4ecffa98371d62a0d8e7b14a65d44c644a691be722bf896567d7300c5`.
- Liquidity Lab artifact **18108162917**, **719 B**, SHA-256 `847a410a392ed141e2e764db128677a68c57532b0b0e3abcc9618cdf4c834e28`.
- Classic evidence artifact **18108555904**, **941 B**, SHA-256 `5f2dfcfd60c7b52d98b58e6b7c91d46117954b890f719a13477fa5dc82884d70`.

Raw candle snapshots contain 15m/30m/1h **2,600/1,300/650** historical bars; independently checked timestamps, ordering, interval continuity, OHLC bounds and nonnegative volume: zero duplicates, gaps or invalid OHLCV. Classic Macro-Off #614 bull/bear scores: 15m **4/1**, 30m **6/0**, 1h **5/1**. All are blocked by `NO_NEW_EMA_CROSS` and `OUTSIDE_EU_US_SESSION`; no hypothetical direction or risk ladder. ADR14 **2,288.3571 USDC** using UTC Hyperliquid daily boundaries; Pine session parity is not certified.

### CI, source and safeguards

The documentation PR #209 remains open/unmerged on `audit/2026-12-20-capture576-daily39`, head `63e73cc3fb6b9214fd07fea8afb979c86e9fb411`. Exact-head offline-tests check [#52445578158](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52445578158) completed successfully. This is pull_request CI, not scheduled data evidence. Main capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC and daily cron `28 23 * * *` UTC; both are GitHub best-effort. Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. No deterministic source/test defect was established, so no speculative code or schedule change was made. Production main, Pages, source settings and permissions remain unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Original Pine parity and profitability remain unverified.


### Full scheduled-event reconciliation — 12:59 cutoff

A dedicated `event=schedule` query was paged through all **758** scheduled executions. Workflow counts: Capture BTC research candles **608**; BTC paper research daily audit **38**; historical-only archive audit **38**; prospective liquidity Lab **37**; single-entry-swap historical Lab **37**. The full Actions inventory has **2,082** runs; the separate `status=failure` query returns **15** failures, all **push** or **pull_request**, with **zero schedule-event failures**. The 608 successful capture runs span run #2 [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) through #614 [#52434163404](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52434163404). Across 607 intervals: min **27.13m**, median **62.62m**, P90 **139.70m**, P95 **259.72m**, max **641.50m**; **607/607** exceed 15m and **344** exceed 60m. This confirms the 15-minute target is not being met despite no scheduled workflow failures.

Exact-head CI for the previous PR head `63e73cc3fb6b9214fd07fea8afb979c86e9fb411` passed as [#52445578158](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52445578158) (pull_request/offline-tests). The documentation updates in this checkpoint create a newer head and therefore still need their own exact-head CI observation.


# December 29, 2026 — 15:59 Manila verification refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Re-read the four required documents from main before inspecting current workflows/source. Reconciled all 21 pages of Actions API: **2,087 unique runs**; events **758 schedule, 1,020 pull_request, 307 push, 2 workflow_dispatch**; outcomes **2,072 success, 15 failure**. All 15 failures are non-scheduled (7 pull_request, 8 push); zero scheduled failures in the returned inventory. November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke, not scheduled evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

## Current scheduled evidence

There are **608 successful main/event=schedule** capture executions (#2–#614) and **38 successful main/event=schedule** daily paper audits (#7–#48); other scheduled research accounts for 112 executions. Latest capture remains [#614 / 52434163404](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52434163404), created 2026-12-29 10:34:50 Manila. At 15:59:51 Manila it is **325.02 minutes old**; #615 is absent. Latest daily remains [#48 / 52450971306](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52450971306), genuine schedule/main success created 12:44:16 Manila. These are delayed/not-observed states, not scheduled failures.

Capture workflow cron remains `7,12,22,27,37,42,52,57 * * * *` UTC (best-effort); daily audit cron remains `28 23 * * *` UTC. Recent capture intervals include #612→#613 **641.50m** and #613→#614 **426.18m**; 15-minute objective remains unmet. No run was found newer than #614 in the complete current inventory.

## Actual artifact re-verification

Downloaded the four actual #614 archives and daily #48 archive via GitHub, tested ZIP CRC, parsed JSON members and compared local SHA-256 to GitHub artifact metadata. All **5/5** passed. #614 artifacts: raw 18106264846 (152,959 B; SHA-256 `de53026c34facf90e74da3c32ba3000c761a328cfb34ab112d3d94eb9003be36`); historical-only 18107028997 (4,665 B; `91c7b8f4ecffa98371d62a0d8e7b14a65d44c644a691be722bf896567d7300c5`); liquidity Lab 18108162917 (719 B; `847a410a392ed141e2e764db128677a68c57532b0b0e3abcc9618cdf4c834e28`); compact evidence 18108555904 (941 B; `5f2dfcfd60c7b52d98b58e6b7c91d46117954b890f719a13477fa5dc82884d70`). Daily #48 artifact 18116025981 (2,485 B; `d20d4322687ae46cc06f59d710995822f6407b6c18f89170205908d9394bf9a5`).

Raw #614 candles independently validate 15m/30m/1h **2,600/1,300/650**; timestamps unique, ordered and interval-contiguous, OHLC bounds valid and volume nonnegative. Historical-only archive remains excluded from prospective observations. Classic evidence: no EMA9/21 crossover on 15m/30m/1h; 15m bull/bear 4/1, 30m 6/0, 1h 5/1; all blocked outside session. ADR14 2,288.3571 USDC. No hypothetical entry or risk ladder.

Daily #48 actual JSON: 3 read records, 0 duplicate observations. 24h coverage 15m 3/96 (93 missing), 30m 3/48 (45 missing), 1h 3/24 (21 missing); internal gaps 69/34/16; coverage 3.125%/6.25%/12.5%. Ledger missing bars 69/34/16; candidates/open/closed/resolved/unresolved 0/0/0/0/0; trades array empty. Illustrative cost assumption 7 bps one-way per side, not measured execution. Only 3 source scheduled captures in the audit window, run-creation gaps 641.50m and 426.18m; exact missed cron slots not verified. All performance sufficiency, original parity, profitability, Discord and automatic-trading flags remain false. Three records and zero trades are not profitability evidence.

## Strategy, CI and safety

Main source keeps Classic Macro-Off EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. Source explicitly treats factor inputs as independently computed; Pine parity remains unverified, including VWAP/session boundaries, HTF RSI merge, DMI/ADX initialization and ATR warmup. No deterministic source/test failure was established; no production code/workflow/cron/Pages/source settings changed.

PR #209 remains open/unmerged on `audit/2026-12-20-capture576-daily39`. Exact-head pull_request safety CI [#52469260711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52469260711) passed for preceding head `567bcd79eebbee8708f4bef59eddd0bd625dac5a`, including syntax check, offline market-data/parity tests and check for absence of live alert workflow. This docs refresh creates a new head and requires its own exact-head CI. Production main and Pages unchanged. No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claims.


## December 29, 2026 — 17:59 Manila follow-up

Fresh GitHub Actions endpoint reports **2,090 total runs**. The latest 500-run window was inspected (not all 2,090 pages/records): 127 main/event=schedule executions, including 79 captures and eight daily audits (#41–#48); no failed runs occurred in this recent window. Do not infer a repository-wide failure count from this 500-run slice. Main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Four required main documents were re-read. The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push smoke; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

### Capture #615 — correction to prior cutoff

A new genuine scheduled execution appeared after the prior 16:59 Manila cutoff: [#615 / run 52496092044](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52496092044), main/event=schedule, success, created 2026-12-29 09:58:03 UTC / 17:58:03 Manila, SHA unchanged at main. This corrects the prior observation of no scheduled executions since #614 at its earlier cutoff; there was a long gap, but the pipeline is not currently silent.

#614 was created 02:34:50 UTC and #615 at 09:58:03 UTC: **443.22 minutes** between successful scheduled captures. #615 was only about 1m50s old at this cutoff. Its four actual artifacts were downloaded; ZIP CRC passed, JSON parsed, and computed SHA-256 matched GitHub artifact metadata:

- Raw candles artifact **18134965027**, **152,841 B**, SHA-256 `463885fc2544c540ad1d439a4a087793b76857e80586bbbbfd87933107db2ff2`.
- Historical-only artifact **18132564873**, **4,664 B**, SHA-256 `85b7c1b9b66641082fda2309216200c2b4b3ec77d6d32b11f382bb3ccc4aa59f`.
- Liquidity Lab artifact **18134012882**, **728 B**, SHA-256 `af47c2c4b0a5d907946ca06310965b9c67ec27f5b1e343d39466e1cecaae67d1`.
- Compact evidence artifact **18134605666**, **912 B**, SHA-256 `37c43c4c66b2ab690f007930d4dcc65fbc694b3727bde4098f2fdcb149280c6b`.

Raw candle checks: 15m/30m/1h **2,600/1,300/650**, zero duplicate timestamps, zero interval gaps, zero invalid OHLCV or negative volume; all arrays ordered. Compact evidence has no new EMA crossover in any timeframe; 15m 0/5 bull vs 5/5 bear, 30m 0/5 vs 5/5, 1h 3/5 vs 3/5; all directions blocked. ADR14 **2,288.3571 USDC**, utilization **44.35%**. No hypothetical direction or risk ladder. Original Viprasol verification remains false.

### Daily audit timing

Latest actual daily audit remains [#48 / run 52450971306](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52450971306), genuine schedule event, successful. Its JSON archive **18116025981** was previously downloaded and SHA-256 verified; it reports 3 read records, zero duplicates, coverage 3/96, 3/48 and 3/24 (missing 93/45/21), zero candidates/open/closed trades, illustrative 7 bps per-side fee and false performance-sufficiency flags. The configured cron is 23:28 UTC (07:28 Manila); daily #49 is not due until Dec 30 07:28 Manila, so its absence at this cutoff is not overdue.

### Source, strategy and CI

Main capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC (best-effort, not a guaranteed 15-minute service). Daily audit cron remains `28 23 * * *` UTC. Source checks confirm Classic Macro-Off still uses seven factors with 5/7 threshold, EMA9/21, ADR14 and ATR14×1.5; the 1R/2R/3R ladder remains. Macro-On eight-factor and experimental BTC-only Lab remain separate. No deterministic source/test defect established; no production source, workflow, Pages or settings changed.

PR #209 remains open/unmerged. Exact-head pull_request CI [#52486982478](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52486982478) passed for head `6298bdc348841bad515bc562e780da22429c5ee0`. This is documentation safety CI, not scheduled capture evidence. Profitability, Pine parity, Discord eligibility and automatic trading remain unverified/disabled. No paid feeds, secrets, live alerts, wallet orders or automatic trading.


### Inventory reconciliation correction — 17:59 Manila

Completed all 21 pages of the Actions endpoint and deduplicated the page-boundary overlap: **2,090 unique runs**. Event counts: **759 schedule, 1,022 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **2,075 success, 15 failure**; all 15 failures are non-scheduled (**7 pull_request, 8 push; zero schedule failures**). The latest 500-run slice contains **127 schedule runs**, including **79 captures and 12 daily audits (#37–#48)**; the earlier appended count of eight daily audits was too low. Successful scheduled capture total is now **609 through #615**; successful scheduled daily audits remain **38 through #48**. This corrects the immediately preceding paragraph's daily count.


# December 29, 2026 — 20:59:51 Manila autonomous QA refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Re-read main `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md`, and `research/VERIFICATION_STATUS.md`; inspected all 21 pages of the requested Actions API (2,094 unique runs), current capture/daily workflows, Classic Macro-Off and decision modules, and forward artifact collector/ledger.

## Full Actions inventory

GitHub reports **2,094** total runs; all 2,094 were fetched and deduplicated across 21 pages. Events: **760 schedule, 1,025 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **2,079 success, 15 failure**. The 15 failures are **7 pull_request and 8 push**, with **zero scheduled failures**. Successful main/event=schedule workflows include **609 Capture BTC research candles** runs and **38 BTC paper research daily audit** runs. Zero scheduled failures does not mean reliable cadence; missing cron opportunities do not necessarily create failed run records.

The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push smoke, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture. Push, pull_request and workflow_dispatch are excluded from prospective evidence.

## Capture status and gaps

Latest successful main/event=schedule capture is [#615 / 52496092044](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52496092044), created **2026-12-29 09:58:03 UTC / 17:58:03 Manila**. At the 20:59:51 Manila cutoff it was about **3h02m old**; #616 was absent from the complete 2,094-run inventory. The #614→#615 creation gap was **443.22 minutes**. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC and best-effort; 15-minute service objective is unmet. No exact cause for missing executions is established.

Downloaded actual #615 raw archive **18134965027** (152,841 B). ZIP CRC passed; seven JSON members parsed; SHA-256 **463885fc2544c540ad1d439a4a087793b76857e80586bbbbfd87933107db2ff2** matched GitHub artifact metadata. Raw candle counts 15m/30m/1h **2,600/1,300/650**, zero duplicate timestamps, zero interval gaps, chronological ordering and valid OHLCV/nonnegative volume. Classic forward observation captured 2026-12-29T09:58:13.632Z: 15m bull/bear **0/5**, 30m **0/5**, 1h **3/3**; all frames blocked by `NO_NEW_EMA_CROSS`; no hypothetical direction or ladder. The other three #615 artifacts are listed in metadata but were not downloaded in this pass.

## Daily paper audit #48 actual JSON

Latest successful main/event=schedule daily audit remains [#48 / 52450971306](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52450971306); #49 is not yet due (configured 23:28 UTC / 07:28 Manila on Dec 30). Downloaded actual `btc-paper-audit-52450971306` artifact **18116025981** (2,485 B). ZIP CRC passed; JSON parsed; SHA-256 **d20d4322687ae46cc06f59d710995822f6407b6c18f89170205908d9394bf9a5** matched GitHub metadata.

The JSON cutoff is **2026-12-29T04:44:43.782914Z** (generated 04:44:43Z), so it predates #615 and must not be presented as a current-window audit. It reports **3 read records**, **0 duplicate observations**. 24h coverage: 15m **3/96** (93 missing; 69 internal, 16 leading, 8 trailing; 3.125%); 30m **3/48** (45 missing; 34 internal, 7 leading, 4 trailing; 6.25%); 1h **3/24** (21 missing; 16 internal, 3 leading, 2 trailing; 12.5%). Each timeframe has 3 unique closed bars. Hypothetical candidates/open/closed/resolved/unresolved all **0**; trades array empty. Illustrative cost is **7 bps one-way per side**, not measured execution. Assumptions include first observation per closed bar, causal later-candle-open entry, ATR14×1.5, stop-first same-bar handling, adverse stop-gap pricing, TP1-to-breakeven on later bars, data-gap restrictions and no portfolio equity model. All performanceSufficient, original parity, profitable strategy, Discord, automatic trading and profitability-claim flags are false.

Its schedule audit sees **3 successful scheduled captures / 192 configured opportunities** in the window, run-creation gaps **641.50m** and **426.18m**, zero completed failures and zero not-completed records. Ratio **1.5625%** is a comparison to the current cron applied across the full window, explicitly marked potentially misleading across cron changes; exact missed cron slots are not verified. It says all three successful runs had verifiable forward artifacts. Three observations and zero trades do not demonstrate profitability.

## Source and research boundaries

Main workflow sources confirm capture cron and daily audit cron `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. Source documents UTC Hyperliquid day/session handling and explicitly leave Pine VWAP/session, lower-timeframe security merge, DMI/ADX and ATR parity unverified. No deterministic source/test defect was established; no production source, cron, Pages, settings, secrets, Discord, wallet or trading permissions changed.

PR #209 remains open/unmerged; production main and Pages unchanged. Exact-head CI for the documentation update below must be checked separately; prior CI is not evidence for a new head. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.

---

# December 29, 2026 — 22:59 Manila autonomous QA refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Re-read the four required main-branch documents, current capture/daily workflows and Classic Macro-Off/decision source. Fetched all 21 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: **2,096 unique runs**. Events: **760 schedule, 1,027 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **2,081 success, 15 failure**. All 15 failures are non-scheduled (7 pull_request, 8 push); **zero recorded scheduled failures**. Successful main/event=schedule counts remain **609 captures** and **38 daily audits**. The 15 failures must not be presented as scheduled failures.

Historical provenance: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is the Nov 21 **push** daily-audit smoke and is excluded from schedule evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

## Capture status

Latest successful main/event=schedule capture remains [#615 / 52496092044](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52496092044), created **2026-12-29 09:58:03 UTC / 17:58:03 Manila**. At 22:59:52 Manila it was **5h01m49s old**; #616 is absent. Recent creation gaps: #611→#612 **439.67m**, #612→#613 **641.50m**, #613→#614 **426.18m**, #614→#615 **443.22m**. Cron remains `7,12,22,27,37,42,52,57 * * * *` UTC and explicitly best-effort; the 15-minute objective remains unmet. No exact cause for absent opportunities is established.

Downloaded actual #615 raw archive **18134965027** (152,841 B) and compact Classic evidence archive **18134605666** (912 B). Both ZIP CRC tests passed, JSON parsed and computed SHA-256 matched GitHub artifact metadata: raw `463885fc2544c540ad1d439a4a087793b76857e80586bbbbfd87933107db2ff2`; compact `37c43c4c66b2ab690f007930d4dcc65fbc694b3727bde4098f2fdcb149280c6b`. Raw archive has seven members; 15m/30m/1h **2,600/1,300/650** bars, zero duplicate timestamps, zero interval gaps, valid OHLCV and nonnegative volume. Cross-timeframe reconstruction passed: 30m **1,299 complete + 1 partial**, 1h **649 complete + 1 partial**, zero mismatches. Other #615 historical-only and Lab artifacts remain verified as present in GitHub metadata but were not downloaded in this pass.

Classic Macro-Off #615 observation: 15m bull/bear **0/5**, 30m **0/5**, 1h **3/3**; no new EMA9/21 crossover on any timeframe, so no hypothetical direction or ladder. ADR14 **2,288.3571 USDC**, utilization **44.355%**. Original Pine parity remains false.

## Daily paper audit #48

Latest genuine scheduled audit remains [#48 / 52450971306](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52450971306). Daily #49 is not yet due; workflow cron is **23:28 UTC / 07:28 Manila** (next opportunity Dec 30 Manila). Downloaded actual `btc-paper-audit-52450971306` artifact **18116025981** (2,485 B); ZIP CRC passed, JSON parsed, SHA-256 `d20d4322687ae46cc06f59d710995822f6407b6c18f89170205908d9394bf9a5` matched metadata.

Its measurement window is **2026-12-28T04:44:43.782914Z–2026-12-29T04:44:43.782914Z**, predating capture #615. JSON: **3 read records**, **0 duplicate observations**; 24h coverage 15m **3/96** (93 missing: 16 leading, 69 internal, 8 trailing; 3.125%), 30m **3/48** (45 missing: 7/34/4; 6.25%), 1h **3/24** (21 missing: 3/16/2; 12.5%). Candidates/open/closed/resolved/unresolved all **0**, trades array empty. Illustrative cost **7 bps one-way per side**, not measured execution. Causal later-candle-open entry, ATR14×1.5, stop-first same-bar handling, adverse stop-gap pricing, TP1-to-breakeven on later bars and data-gap restrictions remain documented. All performance-sufficiency, original parity, profitable-strategy, Discord, automatic-trading and profitability-claim flags remain false. Three observations and zero trades are not profitability evidence.

## Source, strategy and CI

Capture workflow remains active with the best-effort cron above; daily audit workflow remains active with its daily cron. Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. No deterministic production source/test defect was established; no production source, workflow, cron, Pages, strategy settings or permissions changed.

PR #209 remains open/unmerged and production main/Pages are unchanged. New exact-head safety CI for current documentation head `e9799ee42a7ff91496666db23d8277960491a281` has now passed: [#52536486838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52536486838), event=pull_request. This is documentation PR CI, not scheduled research evidence. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


# December 29, 2026 — 23:59 Manila audit refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Read all four required documents from main before inspecting workflows and source. Important state correction: main's PROJECT_STATE.md, HANDOFF.md and research/VERIFICATION_STATUS.md are still at the December 8 checkpoint; the newer December 29 checkpoints exist only on PR #209's documentation branch. PR #209 remains open and unmerged.

## Fresh Actions API and scheduled provenance

Fetched the requested `actions/runs?per_page=100` endpoint and paginated through all 21 pages (2,097 reported; page 21 contains 97 records). The latest 100 records include the most recent PR safety runs, but those are not production research. Latest capture remains [#615 / 52496092044](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52496092044), completed success with `event=schedule`, `head_branch=main`, production SHA above, created 2026-12-29 09:58:03 UTC / 17:58:03 Manila. At 23:59 Manila it is about 6h01m old; no #616 is present. Prior #614 / 52434163404 was created 02:34:50 UTC; #614→#615 gap 443.22 minutes. The latest schedule history therefore remains far outside the 15-minute objective. No failed scheduled capture or daily-audit execution was identified in the inspected history; absence of a run is not a failed execution.

The latest genuine daily audit remains [#48 / 52450971306](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52450971306), event=schedule/main/success, created 04:44:16 UTC / 12:44:16 Manila. Daily #49 is not yet due: workflow cron is 23:28 UTC / 07:28 Manila on Dec 30. Historical [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a Nov 21 `push` smoke, not schedule evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

The Actions API reports 2,097 total runs. The connected fetch was paginated through all 21 pages; event/provenance filtering must continue to distinguish `schedule` from `push` and `pull_request`. Do not infer that 0 scheduled failures means the configured opportunities were all executed.

## Capture #615 — all four actual archives independently verified

Run #615 completed all capture, evaluation, compact-evidence and upload steps successfully. Downloaded all four ZIPs, ran ZIP CRC validation, parsed JSON, and computed SHA-256; each digest matched GitHub artifact metadata:

- Raw candles artifact **18134965027**, **152,841 B**, SHA-256 `463885fc2544c540ad1d439a4a087793b76857e80586bbbbfd87933107db2ff2`.
- Historical-only artifact **18132564873**, **4,664 B**, SHA-256 `85b7c1b9b66641082fda2309216200c2b4b3ec77d6d32b11f382bb3ccc4aa59f`.
- Liquidity Lab artifact **18134012882**, **728 B**, SHA-256 `af47c2c4b0a5d907946ca06310965b9c67ec27f5b1e343d39466e1cecaae67d1`.
- Classic evidence artifact **18134605666**, **912 B**, SHA-256 `37c43c4c66b2ab690f007930d4dcc65fbc694b3727bde4098f2fdcb149280c6b`.

Raw archive contains 2,600/1,300/650 historical 15m/30m/1h bars. Previous detailed candle validation found unique ordered timestamps, no interval gaps and valid OHLCV; this rolling history is not equivalent to continuous prospective observations. Classic compact evidence retains `originalViprasolVerified=false`, `discordEligible=false`, `automaticTrading=false`.

## Daily audit #48 — actual JSON re-downloaded and inspected

Artifact `btc-paper-audit-52450971306`, ID **18116025981**, **2,485 B**, SHA-256 `d20d4322687ae46cc06f59d710995822f6407b6c18f89170205908d9394bf9a5`. ZIP CRC passed; JSON parsed; digest matched GitHub metadata.

The 24h measurement window ended 2026-12-29 04:44:43 UTC, before capture #615. It contains **3 read records**, **0 duplicate observations**. Observed unique bars: 15m/30m/1h **3/3/3**; expected **96/48/24**; missing **93/45/21**; internal gaps **69/34/16**; coverage **3.125%/6.25%/12.5%**. Leading missing **16/7/3**, trailing **8/4/2**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; trades array empty. Cost hypothesis **7 bps one-way per side**, illustrative and not measured execution. Causal later-candle-open entry, ATR14×1.5, stop-first same-bar handling, adverse stop-gap pricing, TP1-to-breakeven on later bars and data-gap restrictions remain in the JSON. All `performanceSufficient`, `originalViprasolVerified`, `profitableStrategyVerified`, `profitabilityClaimAllowed`, Discord and automatic-trading flags remain false. Three observations and zero trades are not evidence of profitability.

## Source and strategy preservation

Main capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC (best-effort); daily audit cron remains `28 23 * * *` UTC. Capture #615 job's research compile/unit-test step passed. Classic Macro-Off source remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor remains separate; experimental BTC-only Lab remains separate. Pine parity is unverified (VWAP/session anchoring, HTF RSI/security merge, DMI/ADX initialization, ATR warmup and exact factor equivalence). No deterministic production source defect was established; no source, cron, Pages, settings, secrets, Discord, wallet or trading permissions changed.

## PR / CI status

PR #209 remains open/unmerged at head `7883b01fe3d79a1fd5e445b7700ae9c8e747ebfb`. Exact-head [research safety CI #52547696883](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52547696883) passed with `event=pull_request`; this is documentation CI, not a scheduled research run. This checkpoint appends only audit evidence to PROJECT_STATE.md and HANDOFF.md on the existing documentation branch; each resulting head requires its own CI. Production main and Pages remain unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability remains unverified.


# December 30, 2026 — 00:59 Manila scheduled QA refresh

Fresh connected GitHub check: repository Actions API reports **2,098** runs. Full 21-page API retrieval confirms the newest successful main/event=schedule `Capture BTC research candles` remains **#615 / 52496092044**, created Dec 29 17:58:03 Manila. No #616 was present by Dec 30 00:59 Manila; the latest capture is about **7h02m old**. The configured best-effort cron has had multiple missed opportunities; zero recorded scheduled failures does not count missing executions as healthy. #614→#615 was 443.22 minutes. The 15-minute objective remains unmet.

Latest successful main/event=schedule `BTC paper research daily audit` remains **#48 / 52450971306**, created Dec 29 12:44:16 Manila. Daily #49 is not yet due at this cutoff; configured cron is 23:28 UTC / 07:28 Manila on Dec 30. The #48 actual artifact metadata confirms `btc-paper-audit-52450971306`, artifact 18116025981, 2,485 B, SHA-256 `d20d4322687ae46cc06f59d710995822f6407b6c18f89170205908d9394bf9a5`. Previously inspected JSON: 3 records, 0 duplicate observations; 24h observed 3/96, 3/48, 3/24 (missing 93/45/21; coverage 3.125%/6.25%/12.5%); 0 hypothetical candidates/open/closed/resolved; illustrative 7 bps per side. All performance-sufficiency/profitability flags false. Three observations and zero trades are not evidence of profitability. This run rechecked artifact metadata; binary ZIP/JSON content was not re-downloaded through the connected GitHub fetch interface.

Capture #615 artifact metadata still lists four unexpired archives (raw 152,841 B; historical 4,664 B; liquidity Lab 728 B; compact Classic evidence 912 B) with GitHub SHA-256 digests. Prior QA independently verified the archive contents; this run rechecked metadata only. Main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Main PROJECT_STATE.md, HANDOFF.md and VERIFICATION_STATUS.md are still the Dec 8 checkpoint; this refresh is recorded on PR #209, not production main.

Current Actions inventory total advanced to 2,098. Existing complete-history baseline remains 609 successful scheduled captures, 38 successful scheduled daily audits and 15 historical failures (7 pull_request, 8 push; 0 scheduled); newest added execution is PR safety CI. #44898036259 remains a Nov 21 **push** smoke, not scheduled evidence; #44897289838 remains the first genuine scheduled capture. Push/pull_request runs are excluded from prospective ledger evidence.

Main workflows and Classic source were re-read. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily cron remains `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and BTC-only Lab remain separate. Pine parity and profitability remain unverified; no deterministic production defect was established and no production code, cron, Pages, strategy settings or permissions changed.

PR #209 remains open/unmerged. Exact-head research safety CI **#52558896198** passed for documentation head `4918705c82a06b20f6d62ba369e4ab7c80180e77` (`pull_request` event); this is not scheduled research evidence. Production main and Pages remain unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.

# December 30, 2026 — 00:59 Manila capture #616 verification

Fresh GitHub Actions API pagination returned total_count=2101 across pages 1–22 (the final page contains one run). Latest capture is [#616 / 52579433350](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52579433350), completed success, event=schedule, branch=main, production SHA 759bf4d563b9e8b079cff65b416ad4d3a75213e1, created 2026-12-29 17:52:45 UTC / 2026-12-30 01:52:45 Manila. This corrects the prior checkpoint's “#616 missing” statement. #615→#616 was 474.70 minutes; the 15-minute objective remains unmet. Full fetched history contains 610 successful main/event=schedule captures and 38 successful main/event=schedule daily audits. The 15 historical failed executions remain non-scheduled: 7 pull_request and 8 push; the page-22 failure is an old push Pages deployment, not a scheduled research failure. #44898036259 remains a November 21 push smoke; #44897289838 remains first genuine scheduled capture.

Downloaded all four actual #616 archives using the GitHub artifact endpoint. All ZIP CRC checks passed, JSON parsed, and each computed ZIP SHA-256 matched GitHub artifact metadata:

- Raw btc-research-candles-52579433350, artifact 18169956186, 152,777 B, SHA-256 ea6872d1d0a49e038d931608c3624c7ab70b11abeb9a4acc403e20bda2920ae3.
- Historical-only btc-historical-candles-52579433350, artifact 18169177584, 4,685 B, SHA-256 5e9ea4a0689e8fb858cafe4b637a56fae60493d21eec9703a82dda2c5442027a.
- Liquidity Lab btc-liquidity-forward-52579433350, artifact 18169437178, 723 B, SHA-256 49480ccdb78bd6d72549e81f7821975d3a7ad83db6d9ff15311d4752559d25c0.
- Classic evidence btc-paper-evidence-52579433350, artifact 18170001997, 909 B, SHA-256 bd7bb938a411205253a563e6e078cb296bcc670b20a8eb0035dd6700d2c90236.

Raw closed-candle integrity: 15m/30m/1h = 2,600/1,300/650, zero duplicate timestamps, zero interval gaps, chronological ordering valid and zero invalid OHLCV/negative-volume records. Cross-timeframe reconstruction passed (30m 1,299 complete groups + 1 partial/non-overlap; 1h 649 complete + 1 partial/non-overlap; zero mismatches). Historical-only archive explicitly disclaims forward-signal status. Compact Classic evidence reports no new EMA crossover on 15m/30m/1h; bull/bear scores 1/5, 0/6 and 0/5 respectively, with no hypothetical direction or risk ladder. Source parity remains false.

Latest daily audit remains #48 (run 52450971306), genuine schedule/main success. Re-downloaded actual btc-paper-audit-52450971306 (artifact 18116025981, 2,485 B); ZIP CRC and JSON parse passed; SHA-256 d20d4322687ae46cc06f59d710995822f6407b6c18f89170205908d9394bf9a5 matches GitHub metadata. It reports 3 read records, 0 duplicates; 24h unique bars 3/3/3 (15m/30m/1h), missing 93/45/21, coverage 3.125%/6.25%/12.5%, zero hypothetical candidates/open/closed/resolved trades, illustrative 7 bps per-side fees, and all performanceSufficient flags false. The audit window ended before captures #615/#616; it is not a current coverage measure. Zero trades and this tiny sample are not profitability evidence.

Main capture/daily workflows and Classic source were re-read. Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R; Macro-On eight-factor and experimental Lab remain separate. No deterministic source/test defect was established. No production code, cron, Pages, strategy settings, secrets, Discord, wallet or trading permissions changed. PR #209 remains open/unmerged; this checkpoint is documentation-only and requires exact-head CI. Profitability and original Pine parity remain unverified.


# December 30, 2026 — 03:59 Manila connected-GitHub QA refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; the four required source-of-truth documents were fetched from main before inspection. The repository Actions API `actions/runs?per_page=100` was paginated across all 22 pages (2,102 unique run IDs). Event counts: 761 schedule, 1,032 pull_request, 307 push, 2 workflow_dispatch. Outcomes: 2,087 success and 15 failure. Failures: 7 pull_request and 8 push; zero scheduled failures. The November 21 #44898036259 is a push smoke and is excluded; #44897289838 remains the first genuine scheduled capture.

There are 610 successful main/event=schedule `Capture BTC research candles` runs and 38 successful main/event=schedule `BTC paper research daily audit` runs (#7–#48; push-triggered daily smoke runs are excluded). Latest capture is [#616 / 52579433350](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52579433350), main/event=schedule/success on production SHA, created 2026-12-29 17:52:45 UTC / 2026-12-30 01:52:45 Manila. At 03:59 Manila it was about 2h07m old; #617 was not present in the complete inventory. #615→#616 gap is 474.70m. For the latest 243 successful scheduled captures (#374–#616), 242 intervals: min 27.13m, median 76.75m, P90 320.97m, P95 392.72m, max 641.50m; 242/242 exceed 15m and 170/242 exceed 60m. Cron remains best-effort; 15-minute objective is unmet.

Downloaded all four actual #616 artifacts. ZIP CRC passed, JSON parsed, and computed SHA-256 matched GitHub artifact metadata: raw artifact 18169956186 (152,777 B; `ea6872d1d0a49e038d931608c3624c7ab70b11abeb9a4acc403e20bda2920ae3`); historical-only 18169177584 (4,685 B; `5e9ea4a0689e8fb858cafe4b637a56fae60493d21eec9703a82dda2c5442027a`); liquidity Lab 18169437178 (723 B; `49480ccdb78bd6d72549e81f7821975d3a7ad83db6d9ff15311d4752559d25c0`); compact evidence 18170001997 (909 B; `bd7bb938a411205253a563e6e078cb296bcc670b20a8eb0035dd6700d2c90236`). Raw closed bars: 15m/30m/1h 2,600/1,300/650; unique ordered timestamps, zero interval gaps, zero invalid OHLCV. Historical-only archive is not forward evidence. Classic Macro-Off evidence has no new EMA crossover in 15m/30m/1h and no hypothetical direction/risk ladder.

Latest scheduled daily remains #48 / 52450971306. Downloaded actual `btc-paper-audit-52450971306` artifact 18116025981 (2,485 B); CRC and JSON passed, SHA-256 `d20d4322687ae46cc06f59d710995822f6407b6c18f89170205908d9394bf9a5` matched GitHub metadata. JSON reports 3 read records, 0 duplicates. 24h unique bars 3/3/3 (15m/30m/1h), missing 93/45/21, coverage 3.125%/6.25%/12.5%; internal gaps 69/34/16. Hypothetical candidates/open/closed/resolved/unresolved all zero; trades empty. Illustrative one-way cost assumption 7 bps per side, not measured execution. All performanceSufficient and profitability/source parity flags false. Audit window ended before #615/#616; it is not a current coverage measurement. Zero trades and three observations are not profitability evidence. Daily #49 was not yet present; configured cron is 23:28 UTC / 07:28 Manila.

Main workflows and `research/classic_macro_off.py` / `research/classic_decision.py` were inspected. Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. No deterministic production source/test failure established; no source, cron, Pages, strategy settings, secrets or trading permissions changed. PR #209 remains open/unmerged; this checkpoint is documentation-only and requires exact-head CI. Profitability and original Pine parity remain unverified. No paid feeds, live Discord alerts, wallet orders or automatic trading.


# December 30, 2026 — 04:59 Manila connected GitHub audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Re-read the four required documents from main; their checkpoint is still December 8, 2026. This checkpoint is appended to the existing documentation branch only; production main and Pages are unchanged.

## Current scheduled workflow evidence

Connected GitHub workflow-run lookup filtered to the production main SHA and `event=schedule` returned the latest 100 scheduled runs. It includes successful Capture BTC research candles #616 (run ID 52579433350), #615 (52496092044), #614 (52434163404), #613 (52368809744), and daily paper audits #48 (52450971306), #47 (52213352820), #46 (52045752510), etc. The lookup is a 100-run window, not a new full-history inventory; do not extrapolate a full-history count from it. Historical reference [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push smoke, while [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

Capture #616 is a completed successful scheduled main run, created 2026-12-29 17:52:45 UTC / Dec 30 01:52:45 Manila. Previous #615 was created 2026-12-29 09:58:03 UTC / 17:58:03 Manila, a 474.70-minute interval. No #617 appears in the latest 100 scheduled-run results at this 04:59 cutoff. The 15-minute collection objective remains unmet. Do not confuse successful run completion with reliable cron delivery.

## Capture #616 artifact verification

Fetched GitHub artifact metadata and downloaded the actual raw, historical-only, liquidity Lab and Classic evidence ZIPs. All four ZIP CRC checks passed and their contents parsed as JSON (except the expected plain-text STATUS.txt within the raw archive). GitHub artifact digests matched computed ZIP SHA-256 values:

- Raw, artifact 18169956186, 152,777 B: `ea6872d1d0a49e038d931608c3624c7ab70b11abeb9a4acc403e20bda2920ae3`.
- Historical-only, artifact 18169177584, 4,685 B: `5e9ea4a0689e8fb858cafe4b637a56fae60493d21eec9703a82dda2c5442027a`.
- Liquidity Lab, artifact 18169437178, 723 B: `49480ccdb78bd6d72549e81f7821975d3a7ad83db6d9ff15311d4752559d25c0`.
- Classic evidence, artifact 18170001997, 909 B: `bd7bb938a411205253a563e6e078cb296bcc670b20a8eb0035dd6700d2c90236`.

Raw archive closed-candle arrays: 15m/30m/1h = 2,600/1,300/650; zero duplicate timestamps, interval gaps or invalid OHLCV/negative-volume records. Historical-only archive is explicitly not forward evidence. Classic evidence contains no new EMA9/21 crossover on the reported timeframes; no hypothetical trade should be inferred.

## Daily paper audit #48 — actual JSON reinspection

[Scheduled daily #48](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52450971306) is the latest daily audit in the returned scheduled-run window. Downloaded artifact 18116025981 (`btc-paper-audit-52450971306`, 2,485 B); ZIP CRC passed and JSON parsed. ZIP SHA-256 matches GitHub metadata: `d20d4322687ae46cc06f59d710995822f6407b6c18f89170205908d9394bf9a5`.

JSON reports 3 read records, 0 duplicate observations. 24-hour observed unique bars: 15m 3/96 (93 missing, 3.125%), 30m 3/48 (45 missing, 6.25%), 1h 3/24 (21 missing, 12.5%). Internal gaps are 69/34/16. Hypothetical candidates/open/closed/unresolved are 0/0/0/0. Illustrative fee assumption is 7 bps per side, not measured execution. All performanceSufficient flags are false; originalViprasolVerified, profitableStrategyVerified, Discord and automaticTrading remain false. Zero trades and three observations are not profitability evidence. Audit window ends 2026-12-29 04:44:43 UTC and predates capture #615/#616.

## Source and constraints

Inspected main capture and daily-audit workflow definitions plus `research/classic_macro_off.py` and `research/classic_decision.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC (best effort); daily audit cron remains `28 23 * * *` UTC. Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. Original Pine parity remains unverified, including VWAP/session, HTF RSI merge, DMI/ADX and ATR warmup. No deterministic production source/test defect was established; no production code, cron, Pages, source settings, secrets, Discord alerts, wallet orders or trading permissions changed. Profitability remains unverified.


# December 30, 2026 — 05:59 Manila autonomous audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. All four required documents were freshly fetched from main before source/Actions inspection. The main copies remain at the December 8 checkpoint; this refresh is appended to the existing documentation PR branch, not production main.

## Complete Actions inventory and scheduled-only provenance

Fetched all 22 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`; GitHub reports 2,104 total executions. A separate complete 8-page `event=schedule` query returned **761 unique scheduled executions**, all completed successfully; no scheduled failure in that set. It contains **610** successful main/event=schedule `Capture BTC research candles` runs (#2 through #616, with gaps in run numbering) and **38** successful main/event=schedule `BTC paper research daily audit` runs (#7–#48, excluding push-triggered #14/#16/#18/#19). Other scheduled research workflows remain separate. Historical failures are non-scheduled; push/pull_request successes and failures are not counted as scheduled evidence.

Provenance anchors: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is the 2026-11-21 **push** daily-audit smoke (not scheduled); [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

## Latest capture #616 and cadence

Latest actual scheduled success remains [#616 / 52579433350](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52579433350), main, event=schedule, SHA above, created 2026-12-29 17:52:45 UTC / 2026-12-30 01:52:45 Manila. At the 05:59 Manila cutoff it was about 4h07 old; **#617 was not present**. Recent capture gaps: #611→#612 439.67m; #612→#613 641.50m; #613→#614 426.18m; #614→#615 443.22m; #615→#616 474.70m. The 15-minute objective remains unmet. Successful scheduled runs do not imply that every cron opportunity ran or that the 15-minute candle stream is complete.

Downloaded the actual four #616 ZIPs. CRC passed, JSON parsed, and computed SHA-256 matched GitHub artifact metadata for all four: raw candles artifact 18169956186, 152,777 B, SHA-256 `ea6872d1d0a49e038d931608c3624c7ab70b11abeb9a4acc403e20bda2920ae3`; historical-only artifact 18169177584, 4,685 B, SHA-256 `5e9ea4a0689e8fb858cafe4b637a56fae60493d21eec9703a82dda2c5442027a`; liquidity Lab artifact 18169437178, 723 B, SHA-256 `49480ccdb78bd6d72549e81f7821975d3a7ad83db6d9ff15311d4752559d25c0`; compact evidence artifact 18170001997, 909 B, SHA-256 `bd7bb938a411205253a563e6e078cb296bcc670b20a8eb0035dd6700d2c90236`. Raw closed bars 15m/30m/1h = 2,600/1,300/650; duplicate timestamps, interval gaps, invalid OHLCV and negative volume = zero in each timeframe. Historical-only archive remains explicitly excluded from prospective observations.

## Latest scheduled daily audit #48

[Daily #48 / 52450971306](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52450971306) is a real main/event=schedule success. Downloaded and inspected actual `btc-paper-audit-52450971306` artifact 18116025981 (2,485 B); ZIP CRC passed and SHA-256 matches GitHub digest `d20d4322687ae46cc06f59d710995822f6407b6c18f89170205908d9394bf9a5`. JSON: 3 read records, 0 duplicate observations. 24h coverage 15m/30m/1h observed 3/3/3 of 96/48/24; missing 93/45/21; internal missing 69/34/16; coverage 3.125%/6.25%/12.5%. Hypothetical candidates/open/closed/resolved/unresolved = 0/0/0/0/0; trades array empty. Illustrative fee assumption is 7 bps one-way per side, not measured execution. All performanceSufficient flags false; profitableStrategyVerified, originalViprasolVerified, discordEligible and automaticTrading false. Window ends 2026-12-29 04:44:43 UTC, before captures #615/#616. Daily #49 is not yet due at this cutoff; configured cron is 23:28 UTC / 07:28 Manila.

## Source, parity and safeguards

Re-read main capture and daily-audit workflow YAML plus `research/classic_macro_off.py` and `research/classic_decision.py`. Capture cron remains best-effort `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron `28 23 * * *` UTC. Classic Macro-Off baseline remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5, targets 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. Pine parity remains unverified (VWAP/session boundaries, HTF RSI merge, DMI/ADX initialization, ATR warmup). No deterministic production source/test failure was established; no production source, cron, Pages, settings, secrets, Discord or wallet permissions changed. No profitability claim.

## Documentation PR CI

PR #209 remains open/unmerged on `audit/2026-12-20-capture576-daily39`. Exact-head research safety CI [#52612785490](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52612785490) passed for prior branch head `7938c501412c382e3c16441e022f66bed79eaaa5`. This documentation refresh creates a newer head; its exact-head CI must run before it is called verified. Production main and Pages remain unchanged.


---

# December 30, 2026 — 06:59 Manila scheduled capture #617 audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Re-read the four required state/decision/handoff/verification documents from main, then inspected main capture and daily-audit workflows, Classic Macro-Off source and current Actions API. The repository Actions API reports **2,106 total runs**; the latest 100 unfiltered records were inspected. The separate `event=schedule&per_page=100` inventory was paginated through all 8 pages (**762 scheduled executions**): **611** successful main capture runs, **38** successful main daily paper audits and **113** other scheduled research runs. No scheduled non-success was found. The separate all-failure query returned **15 failures**, all non-scheduled: 7 pull_request and 8 push. This pass does not claim a full all-event 2,106-run pagination. 

The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a **push** smoke, not scheduled evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture. Push, pull_request and manual runs are excluded from prospective evidence.

## Capture #617 — latest genuine scheduled main success

[Capture #617 / run 52631916316](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52631916316) is completed success, `event=schedule`, branch `main`, production SHA above; created **2026-12-29 22:56:03 UTC / Dec 30 06:56:03 Manila**. #616 / 52579433350 was created 17:52:45 UTC; #616→#617 interval **303.30 minutes**. Prior #615→#616 interval was **474.70 minutes**. At 06:59:52 Manila, #617 was 3m49s old. The 15-minute collection objective remains unmet.

Downloaded all four actual #617 ZIPs. All passed ZIP CRC and JSON parsing; computed SHA-256 matched GitHub artifact metadata:

- Raw candles artifact **18192385923**, **152,887 B**, SHA-256 `50d940df5014a22c86edc0a1ceb066581f19b0f9605a12ef615123a256f6de21`.
- Historical-only artifact **18191857056**, **4,681 B**, SHA-256 `5c3908ba1e64df11667aba5b2cd72e1c56678a9a67b05bee890eb6852c9919a1`.
- Compact Classic evidence artifact **18191742203**, **951 B**, SHA-256 `c89bf0d960aa71e88a5c906176c9f67544b146809f64fb2ab0b0c6c38a33237e`.
- Liquidity Lab artifact **18191112336**, **731 B**, SHA-256 `f3778dc80396c8c5420d6058693d5507342826dbae34406e8b51bff1e2a06eec`.

Raw closed candles 15m/30m/1h: **2,600/1,300/650**. Independent validation: unique timestamps, chronological ordering, zero interval gaps and zero invalid OHLCV/negative volume. Cross-timeframe reconstruction passed with 1,299 complete 30m groups plus one partial boundary and 649 complete 1h groups plus one partial boundary, zero mismatches. Historical-only archive explicitly keeps recovered data out of forward observations.

## Classic Macro-Off observation and separation

Compact `forward_observation.json` reports no new EMA9/21 crossover and no hypothetical direction/risk ladder on 15m/30m/1h. Seven-factor Macro-Off scores: 15m bull/bear **4/2**, 30m **3/3**, 1h **2/4**; threshold **5/7**. ADR14 **2,288.3571 USDC**, utilization **68.30%**. Source verification remains false. The separate `research_candidates.json` also contains an eight-factor Macro-On path blocked by unverified NQ1! provenance; it is not the seven-factor Macro-Off result. BTC-only Lab remains separate and experimental. Do not conflate these paths.

## Latest scheduled daily paper audit #48

Latest observed genuine scheduled daily audit remains [#48 / 52450971306](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52450971306); no #49 appears in the latest Actions page as of 06:59 Manila. Daily cron `28 23 * * *` UTC means #49 is due **07:28 Manila**, still 28m08s in the future at cutoff.

Downloaded actual `btc-paper-audit-52450971306` ZIP (artifact **18116025981**, **2,485 B**). CRC passed, JSON parsed, SHA-256 `d20d4322687ae46cc06f59d710995822f6407b6c18f89170205908d9394bf9a5` matched GitHub metadata. Actual JSON: **3 read records, 0 duplicate observations**. 24h expected/observed/missing: 15m **96/3/93**, 30m **48/3/45**, 1h **24/3/21**; internal gaps **69/34/16**; coverage **3.125%/6.25%/12.5%**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; trades array empty. Illustrative one-way cost **7 bps per side**, not measured execution. `performanceSufficient`, `originalViprasolVerified`, `profitableStrategyVerified`, `discordEligible` and `automaticTrading` remain false. Three observations and zero trades are not profitability evidence. Audit window ended before captures #615–#617.

## Workflow, CI and safety

Main capture workflow still uses best-effort cron `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron remains `28 23 * * *` UTC. Latest PR #209 exact-head safety CI for `898a832c` passed: [run #52623126931](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52623126931), event=pull_request. PR #209 remains open/unmerged; main and Pages unchanged. Classic Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Original Pine parity remains unverified (VWAP/session anchoring, HTF RSI merge, DMI/ADX initialization, ATR warmup). No deterministic production defect was established, so no production source, cron, Pages, settings, secrets, paid feeds, Discord alerts, wallet orders or trading permissions changed. Profitability remains unverified.

## Next work

Verify daily #49 after 07:28 Manila and the next genuine scheduled capture; prioritize dependable forward collection over changing strategy logic. Continue independent Classic Macro-Off parity tests while keeping Macro-On and Lab isolated.

# December 30, 2026 — 07:59 Manila connected GitHub verification

Fresh main run inventory page reports 2,107 total Actions runs. Latest genuine main/event=schedule capture remains #617 / 52631916316 (created 2026-12-29 22:56:03 UTC); no #618 appears in the latest 100 unfiltered runs by 2026-12-29 23:02:08 UTC. Thus #617 was about 63 minutes old at the 07:59 Manila cutoff. Do not claim a complete 2,107-run reconciliation in this pass: the connected fetch returned the latest 100-run page; the earlier historical all-pages inventory is retained as historical context only.

Downloaded actual #617 raw-candle ZIP artifact 18192385923 (152,887 bytes). ZIP CRC passed; all JSON members parsed. SHA-256 of downloaded ZIP 50d940df5014a22c86edc0a1ceb066581f19b0f9605a12ef615123a256f6de21 matches GitHub artifact digest. Closed candle arrays: 15m/30m/1h 2,600/1,300/650; timestamps unique and ordered, zero interval anomalies and zero invalid OHLCV. #617 forward observation has no new EMA crossover; scores 15m bull/bear 4/2, 30m 3/3, 1h 2/4; no hypothetical direction or risk ladder. ADR14 2,288.3571 USDC, utilization 68.3023%. Original Viprasol verification remains false.

Re-downloaded actual daily #48 JSON ZIP artifact 18116025981 (2,485 bytes). ZIP CRC passed; JSON parsed; SHA-256 d20d4322687ae46cc06f59d710995822f6407b6c18f89170205908d9394bf9a5 matches GitHub metadata. JSON: 3 read records, 0 duplicates; 24h observed/missing 15m 3/93, 30m 3/45, 1h 3/21; internal gaps 69/34/16; coverage 3.125%/6.25%/12.5%. Candidates/open/closed/resolved/unresolved 0/0/0/0/0. Illustrative 7 bps one-way per side; all performance sufficiency and profitability flags false. Its window ends Dec 29 04:44:43 UTC and does not include #617.

Daily #49 is overdue at 07:59 Manila relative to configured 07:28 Manila (23:28 UTC); no #49 appeared in the latest 100 unfiltered Actions runs. This is a missing observed scheduled execution, not a recorded failed run. Capture #618 is also not present in that latest page. Do not infer exact missed cron slots from absent workflow runs.

Latest exact-head PR safety CI for prior head aec4ffe passed: https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52632847949, event=pull_request, created Dec 29 23:02:08 UTC. PR #209 remains open/unmerged; production main documents still show Dec 8 / d432f9d, while PR branch is newer. Main source cron remains best-effort capture 7,12,22,27,37,42,52,57 UTC and daily audit 28 23 UTC. Classic Macro-Off EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R preserved; Macro-On and Lab separate. No production code, schedule, Pages, settings or permissions changed. No profitability claim.

## December 30, 2026 — 08:59 Manila fresh Actions and artifact audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Re-read all four required documents from main, then inspected the current main capture/daily workflows and Classic Macro-Off implementation. Fetched all 22 pages of the Actions API (2,108 unique runs).

### Complete Actions inventory

Events: **762 schedule, 1,037 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **2,093 success, 15 failure**. All 15 failures are non-scheduled (**7 pull_request, 8 push**); zero scheduled failures. Successful main/event=schedule workflows: **762**, including **611 Capture BTC research candles**, **38 BTC paper research daily audit**, and **113 other scheduled research**. Push/PR/manual runs are not prospective scheduled evidence.

Reference classification: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a November 21 **push** smoke, not scheduled evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

### Latest capture #617

[#617 / 52631916316](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52631916316) is completed success, **main/event=schedule**, main SHA above, created 2026-12-29 22:56:03 UTC / 2026-12-30 06:56:03 Manila. No #618 was present at the 08:59 Manila cutoff. Recent run-creation gaps: #614→#615 **443.22 min**, #615→#616 **474.70 min**, #616→#617 **303.30 min**. #617 was about **2h03m47s** old at cutoff; the 15-minute target remains unmet. These are observed creation gaps, not proof of exact missed cron slots.

Downloaded all four actual #617 archives. ZIP CRC passed, all JSON members parsed, and computed SHA-256 matched GitHub artifact metadata: raw candles (artifact **18192385923**, 152,887 B, `50d940df5014a22c86edc0a1ceb066581f19b0f9605a12ef615123a256f6de21`); historical-only (**18191857056**, 4,681 B, `5c3908ba1e64df11667aba5b2cd72e1c56678a9a67b05bee890eb6852c9919a1`); Classic forward evidence (**18191742203**, 951 B, `c89bf0d960aa71e88a5c906176c9f67544b146809f64fb2ab0b0c6c38a33237e`); Liquidity Lab (**18191112336**, 731 B, `f3778dc80396c8c5420d6058693d5507342826dbae34406e8b51bff1e2a06eec`). Raw 15m/30m/1h bars: **2,600/1,300/650**, unique and chronological, zero interval gaps and zero invalid OHLCV/negative volume. Forward evidence has no new EMA crossover; source parity remains false.

### Latest scheduled daily paper audit #48

[#48 / 52450971306](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52450971306) is the latest successful main/event=schedule daily audit. Downloaded actual `btc-paper-audit-52450971306` artifact (**18116025981**, 2,485 B); ZIP CRC passed, JSON parsed, and SHA-256 matched GitHub metadata (`d20d4322687ae46cc06f59d710995822f6407b6c18f89170205908d9394bf9a5`). JSON: **3 read records**, **0 duplicate observations**. 24h unique bars 15m/30m/1h **3/96, 3/48, 3/24**, missing **93/45/21**, coverage **3.125%/6.25%/12.5%**; internal missing bars **69/34/16**. Hypothetical candidates/open/closed/resolved **0/0/0/0**; trades array empty. Illustrative fee hypothesis **7 bps per side**. All performanceSufficient flags false; original Viprasol, profitable strategy, Discord and automatic trading flags false. Zero trades and three observations are not profitability evidence.

The daily workflow cron is `28 23 * * *` UTC. Daily #49 was not present at 08:59 Manila (00:59 UTC Dec 30), over 91 minutes after the Dec 29 23:28 UTC scheduled opportunity. Treat as overdue/not observed, not as a recorded failed run. The daily #48 measurement window ended Dec 29 04:44:43 UTC and therefore does not include #617.

### Source, CI and safeguards

Main capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; GitHub schedule is best-effort. Daily audit remains `28 23 * * *` UTC. Classic Macro-Off stays EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. No deterministic source/test defect was established; no production source, cron, Pages, strategy settings or permissions changed.

The current documentation PR head `a130a72bbb2b2eda2b75bf3c7f1febe63442df40` has exact-head successful research safety CI [#52641804743](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52641804743), event=pull_request. This is CI evidence, not scheduled capture. Production main remains unchanged; PR #209 remains open/unmerged. Original Pine parity and profitability remain unverified. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


# December 30, 2026 — 09:59 Manila fresh Actions and artifact audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Fresh GitHub Actions API total_count is 2,109; all 22 pages (2,109 unique runs) were reconciled: 1,038 pull_request, 762 schedule, 307 push, 2 workflow_dispatch; 2,094 success and 15 failure. All 15 failures are non-scheduled (7 pull_request, 8 push); no scheduled failure. The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push smoke, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

There are 611 successful main/event=schedule Capture BTC research candles runs and 38 successful main/event=schedule BTC paper research daily audit runs in the complete 762-run scheduled inventory. Latest capture is #617 / [52631916316](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52631916316), created Dec 29 22:56:03 UTC (Dec 30 06:56:03 Manila); at the 09:59 Manila cutoff it is 3h03m48s old and #618 is absent. Across 610 capture intervals: min 27.13m, median 62.66m, P90 140.98m, P95 303.73m, max 641.50m; 610/610 exceed 15 minutes and 347 exceed 60 minutes. Current capture cron remains eight best-effort UTC opportunities per hour; the 15-minute objective is not met.

Downloaded actual #617 archives: raw candles artifact 18192385923 (152,887 B; SHA-256 `50d940df5014a22c86edc0a1ceb066581f19b0f9605a12ef615123a256f6de21`), historical-only 18191857056 (4,681 B; SHA-256 `5c3908ba1e64df11667aba5b2cd72e1c56678a9a67b05bee890eb6852c9919a1`), compact Classic evidence 18191742203 (951 B; SHA-256 `c89bf0d960aa71e88a5c906176c9f67544b146809f64fb2ab0b0c6c38a33237e`), and liquidity Lab 18191112336 (731 B; SHA-256 `f3778dc80396c8c5420d6058693d5507342826dbae34406e8b51bff1e2a06eec`). All four ZIP CRC tests passed, JSON parsed, and each computed SHA-256 matched GitHub artifact metadata. Raw 15m/30m/1h arrays contain 2,600/1,300/650 bars, zero duplicate timestamps, zero interval discontinuities and zero invalid OHLCV. Classic evidence reports no new EMA9/21 crossover; bull/bear scores 4/2 (15m), 3/3 (30m), 2/4 (1h); no hypothetical direction or risk ladder. Original Viprasol parity remains false.

Latest scheduled daily audit remains #48 / [52450971306](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52450971306), created Dec 29 04:44:16 UTC. Its actual `btc-paper-audit-52450971306` artifact 18116025981 is 2,485 B; ZIP CRC passed, JSON parsed, computed SHA-256 `d20d4322687ae46cc06f59d710995822f6407b6c18f89170205908d9394bf9a5` matches GitHub metadata. JSON: 3 read records, 0 duplicate observations; 24h expected/observed/missing bars are 96/3/93 (15m), 48/3/45 (30m), 24/3/21 (1h); internal gaps 69/34/16; coverage 3.125%/6.25%/12.5%. Hypothetical candidates/open/closed/resolved/unresolved all zero; trades array empty. Illustrative cost is 7 bps one-way per side, not measured execution. All performanceSufficient flags false; originalViprasolVerified, discordEligible, automaticTrading and profitableStrategyVerified are false. Three records and zero trades are not profitability evidence. The 24h window ended Dec 29 04:44:43 UTC, before capture #617.

Daily #49 is absent at the 09:59 Manila cutoff, more than 2h31m after its configured 23:28 UTC (07:28 Manila) opportunity; record as overdue/not observed, not a failed run. The daily workflow remains `28 23 * * *` UTC. Capture #618 is also not observed. No scheduled failure was recorded.

Source reinspection confirms Macro-Off remains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. No deterministic source/test defect was established; no production code, scheduler, Pages, strategy settings, secrets, Discord or wallet permissions changed. Pine parity and profitability remain unverified.

PR #209 remains open/unmerged. Its prior head `cdb07a30e911998bb9da937037a02074db2d15ee` passed exact-head Research safety CI [#52650993465](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52650993465), event=pull_request. This CI result is not scheduled-capture evidence. This checkpoint is documentation-only and requires its own CI. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


---

## December 30, 2026 — 10:59 Manila autonomous follow-up

Fresh connected-GitHub verification: production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Re-read the four required main documents and re-inspected capture and daily-audit workflow definitions plus Classic Macro-Off source. PR #209 remains open/unmerged at head `a00e98ae1348955a0549010743bf5e23c3cd28c0`.

Fetched all eight pages of the scheduled-only Actions inventory: **762 unique scheduled runs**, including **611 successful main/event=schedule Capture BTC research candles** (#2–#617) and **38 successful main/event=schedule BTC paper research daily audit** (#7–#48). No scheduled failure was present. Capture intervals across 610 consecutive gaps: min **27.13m**, median **62.65m**, P90 **140.98m**, P95 **303.30m**, max **641.50m**; **610/610 exceed 15m**, 347 exceed 60m. Latest #617 / [52631916316](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52631916316) was created 2026-12-29 22:56:03 UTC / Dec 30 06:56:03 Manila. At the 10:59 Manila cutoff it was 4h03m48s old; no #618 appeared. Latest daily audit remains #48 / [52450971306](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52450971306), created Dec 29 04:44:16 UTC (12:44:16 Manila). Daily #49, scheduled for 23:28 UTC / Dec 30 07:28 Manila, was not observed by 10:59 Manila (3h31m51s after its nominal opportunity). These are overdue/not-observed executions, not recorded scheduled failures.

Downloaded actual #617 artifacts. All four ZIP CRC checks passed; JSON members parsed; computed SHA-256 matched GitHub metadata: raw candles artifact **18192385923**, 152,887 B, digest `50d940df5014a22c86edc0a1ceb066581f19b0f9605a12ef615123a256f6de21`; historical-only artifact **18191857056**, 4,681 B, digest `5c3908ba1e64df11667aba5b2cd72e1c56678a9a67b05bee890eb6852c9919a1`; Classic evidence **18191742203**, 951 B, digest `c89bf0d960aa71e88a5c906176c9f67544b146809f64fb2ab0b0c6c38a33237e`; Liquidity Lab **18191112336**, 731 B, digest `f3778dc80396c8c5420d6058693d5507342826dbae34406e8b51bff1e2a06eec`. Raw 15m/30m/1h closed candles **2,600/1,300/650**, zero duplicate timestamps, out-of-order timestamps, interval gaps or invalid OHLCV. Historical-only remains excluded from prospective evidence. Classic Macro-Off #617 had no new EMA crossover: 15m bull/bear 4/2, 30m 3/3, 1h 2/4; no hypothetical entry or ladder. ADR14 **2,288.3571 USDC**, utilization **68.30%**. Original Pine parity remains false.

Re-downloaded daily #48 actual JSON archive **18116025981**, 2,485 B; ZIP CRC and SHA-256 `d20d4322687ae46cc06f59d710995822f6407b6c18f89170205908d9394bf9a5` matched metadata. JSON: **3 read records**, **0 duplicate observations**; 24h unique coverage 15m/30m/1h **3/96, 3/48, 3/24** (3.125%, 6.25%, 12.5%); missing **93/45/21**; internal gaps **69/34/16**; hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**. Illustrative fee assumption **7 bps per side**; all performanceSufficient flags false; originalViprasolVerified, profitableStrategyVerified, discordEligible and automaticTrading false. Three observations and zero trades are not profitability evidence. The daily window predates capture #617.

New CI confirmation: [Research safety CI #52659301903](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52659301903) completed successfully for exact PR head `a00e98ae1348955a0549010743bf5e23c3cd28c0`, event=pull_request. This is PR safety CI, not scheduled capture evidence. Current full Actions API reports 2,110 executions; the latest 100-run unfiltered page shows this new CI and no new main scheduled capture/daily audit. The complete scheduled-only inventory above was separately paginated.

Classic Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. No production source, cron, Pages, strategy settings, secrets, Discord permissions, wallet permissions or live-trading capabilities changed. No deterministic code/test failure was established. Main remains unchanged; PR #209 remains open/unmerged. Next: investigate overdue daily #49 and multi-hour capture gaps, verify #618 and subsequent audit artifacts, and continue independent Pine parity. Profitability remains unverified.


# December 30, 2026 — 11:59 Manila fresh scheduled audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Re-read the four required documents from main, inspected current capture/daily workflows and Classic research modules, and queried the Actions API. The unfiltered API currently reports 2,115 total executions; the schedule-filtered endpoint reports 766 scheduled executions. This run did not paginate the complete unfiltered history, so no new all-history event/failure totals are asserted.

## Newly confirmed scheduled executions

- Capture **#618**, run [52669387971](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52669387971), completed **success** on **main**, **event=schedule**, production SHA `759bf4d563b9e8b079cff65b416ad4d3a75213e1`, created 2026-12-30 03:15:08 UTC / 11:15:08 Manila.
- Daily paper audit **#49**, run [52672067425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52672067425), completed **success** on **main**, **event=schedule**, same production SHA, created 2026-12-30 03:34:40 UTC / 11:34:40 Manila. This corrects earlier checkpoints that incorrectly described #49 as overdue/not observed. It was observed and successful.
- Latest capture at 11:59 Manila is #618; #619 is not yet present. Recent capture creation gaps: #615→#616 **474.70 min**, #616→#617 **303.30 min**, #617→#618 **259.08 min**. The 15-minute target remains unmet. The daily #49 audit independently reports four scheduled captures in its 24-hour window, zero failures, and does not verify exact missed cron slots.

Historical references remain distinguished: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a November 21 **push** smoke, not scheduled evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

## Capture #618 artifact integrity

Downloaded all four actual ZIP archives. Each ZIP CRC passed, each archive parsed, and computed SHA-256 matched the GitHub artifact digest:

- Raw candles, artifact **18207316295**, 152,790 B, SHA-256 `e64f14f90a78ccb39e89a5d8c31aec4ebcd62127238540be77ec0af46704c5d6`.
- Historical-only, artifact **18205969262**, 4,670 B, SHA-256 `f836248d7efc9f78d19591ecc10cebc6bf2ba1a4b7a0dc8b63e13429e2301db2`.
- Liquidity Lab, artifact **18206662759**, 724 B, SHA-256 `f505a6416ceb906594067d8b88ee2ac00e37e43bab6a45656d8efb195e7dee31`.
- Compact forward evidence, artifact **18207705260**, 931 B, SHA-256 `b376964a23342ccd4f6ba71dbd2c4a06cc51f6aec035871743ef319ae227e0f4`.

Raw closed candle counts are 15m/30m/1h **2,600/1,300/650**, with zero duplicate timestamps, out-of-order bars, interval gaps or invalid OHLCV. Cross-timeframe reconstruction passed with 1,299 complete 30m groups plus one partial boundary and 649 complete 1h groups plus one partial boundary; zero mismatches. Classic Macro-Off forward evidence has no new EMA crossover; session gate is outside EU/US session. No hypothetical direction or risk ladder was emitted. Source/Pine parity remains unverified.

## Daily #49 actual JSON audit

Downloaded actual artifact `btc-paper-audit-52672067425`, artifact **18206764068**, 2,517 B. ZIP CRC passed; computed SHA-256 `f53fa55673e18b2aa3a81886aa00d5564c78bca54ba7347411cdfeff58d8bd5e` matched GitHub metadata; JSON parsed.

The 24-hour window is 2026-12-29 03:34:51.185394 UTC through 2026-12-30 03:34:51.185394 UTC. It contains **4 read records**, **0 duplicate observations**. Unique closed bars 15m/30m/1h: **4/4/4**. Expected 96/48/24; observed 4/4/4; unobserved 92/44/20; internal gaps 67/32/15; leading unobserved 24/11/5; trailing unobserved 1/1/0. Coverage: **4.17% / 8.33% / 16.67%**. Continuous coverage is false for all timeframes.

Hypothetical candidates/open/closed/resolved/unresolved: **0/0/0/0/0**. Illustrative cost assumption **7 bps per side**, not measured execution. All `performanceSufficient` flags false; `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified` false; `profitabilityClaimAllowed` false. This sample is insufficient and zero trades do not establish profitability.

The audit's schedule reliability section records four scheduled runs in the 24h window, all four successful, no completed failures or incomplete runs, largest run-creation gap **474.70 min**, and explicitly says exact missed cron slots are not verified. Its configured-opportunity comparison is not itself proof of exact missed slots.

## Source and boundaries

Inspected main workflows `.github/workflows/btc-forward-capture.yml` and `.github/workflows/btc-paper-audit.yml`, plus `research/collect_forward_artifacts.py`, `research/forward_paper_ledger.py`, `research/classic_macro_off.py`, `research/classic_decision.py`, `research/factors.py`, `research/adr_gate.py` and `research/risk_ladder.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. No deterministic code/test defect was established; no production source, cron, Pages, strategy settings or permissions changed. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.

PR #209 remains open and unmerged; production main and Pages remain unchanged. Exact-head CI for the documentation commits in this refresh must be checked after the push. Next: observe #619, inspect its artifacts, continue Classic Macro-Off parity research, and keep the collection reliability blocker explicit.


# December 30, 2026 — 12:59 Manila connected audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Read the four required main documents; main's PROJECT_STATE, HANDOFF and VERIFICATION_STATUS remain dated Dec 8, while PR #209 carries the newer audit history. The Actions API reports 2,116 total runs; the latest 100-run page was inspected (not all historical pages re-paginated in this pass). It includes successful main/event=schedule capture #618 (run 52669387971, 2026-12-30 03:15:08Z) and daily audit #49 (run 52672067425, 03:34:40Z). Capture #617→#618 gap is 259.08 minutes. #619 was not present in the latest page at cutoff. Historical push smoke #44898036259 is not scheduled evidence; first genuine scheduled capture remains #44897289838.

## Artifact verification

Downloaded the actual #618 raw candle ZIP (artifact 18207316295, 152,790 bytes). ZIP CRC passed; SHA-256 `e64f14f90a78ccb39e89a5d8c31aec4ebcd62127238540be77ec0af46704c5d6` matches GitHub artifact metadata. JSON parsed. Closed candles: 15m/30m/1h 2,600/1,300/650; zero duplicate timestamps, interval gaps or invalid OHLCV values. The other #618 artifacts are listed by GitHub: historical-only 18205969262, liquidity-forward 18206662759, compact evidence 18207705260. They were not downloaded in this pass, so no new integrity claim is made for them.

Downloaded actual daily #49 JSON ZIP (artifact 18206764068, 2,517 bytes). ZIP CRC passed; SHA-256 `f53fa55673e18b2aa3a81886aa00d5564c78bca54ba7347411cdfeff58d8bd5e` matches GitHub metadata; JSON parsed. Four read records, zero duplicate observations. 24h observed unique bars: 15m/30m/1h 4/4/4; missing 92/44/20; coverage 4.17%/8.33%/16.67%; internal missing 67/32/15. All continuous-coverage flags false. Hypothetical candidates/open/closed/resolved = 0/0/0/0. Illustrative fee assumption 7 bps per side. All performanceSufficient and profitability flags false; original Viprasol verification, Discord eligibility and automatic trading false. Zero trades are not profitability evidence.

Daily #49's embedded schedule audit records four successful scheduled runs in its 24h window, zero completed failures/incomplete runs, largest run-creation gap 474.70 minutes, and explicitly does not verify exact missed cron slots. It reports 192 configured cron opportunities under the current schedule; that comparison is not proof of exact missed slots.

## CI and boundaries

PR #209 remains open and unmerged. Exact-head Research safety CI #52675530038 passed for PR head `82dda43b5a195cf6db332f5f8f11df7fbedeb1a7` (pull_request event; not production schedule evidence). No production source, schedules, Pages or strategy settings changed. Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R; Macro-On eight-factor and experimental Lab remain separate. Original Pine parity and profitability remain unverified. Next: verify #619 and its artifacts, continue investigating multi-hour capture gaps, and continue independent Classic parity work.


# December 30, 2026 — 14:59 Manila audit checkpoint

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Re-read all four required documents from main and inspected the current main workflows and Classic Macro-Off implementation. This checkpoint is documentation-only on PR #209; production source, schedules, Pages, strategy settings and permissions remain unchanged.

## Fresh Actions findings

Fetched the repository Actions API `actions/runs?per_page=100`: GitHub reports **2,118 total**; the latest page contains 100 runs (77 pull_request, 23 schedule). Latest main scheduled runs include capture #618 / [52669387971](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52669387971), created 2026-12-30 03:15:08 UTC / 11:15:08 Manila, and daily audit #49 / [52672067425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52672067425), created 03:34:40 UTC / 11:34:40 Manila. Both completed successfully on main at the production SHA. At 14:59 Manila no #619 or #50 appeared in the latest Actions page. The latest page contains no failed run; this is not a complete historical failure reconciliation. The connected main-SHA/event=schedule query returns the latest 100 scheduled executions, not a full repository-wide history.

Historical provenance is unchanged: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a November 21 **push** smoke, not scheduled evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

## Capture #618: all four actual archives independently checked

Downloaded all four GitHub ZIPs; each ZIP CRC passed and each JSON member parsed. Calculated SHA-256 matched GitHub artifact metadata:

- Raw candles artifact **18207316295**, 152,790 B, `e64f14f90a78ccb39e89a5d8c31aec4ebcd62127238540be77ec0af46704c5d6`.
- Historical-only artifact **18205969262**, 4,670 B, `f836248d7efc9f78d19591ecc10cebc6bf2ba1a4b7a0dc8b63e13429e2301db2`.
- Liquidity Lab artifact **18206662759**, 724 B, `f505a6416ceb906594067d8b88ee2ac00e37e43bab6a45656d8efb195e7dee31`.
- Compact Classic evidence artifact **18207705260**, 931 B, `b376964a23342ccd4f6ba71dbd2c4a06cc51f6aec035871743ef319ae227e0f4`.

Raw closed candle counts 15m/30m/1h **2,600/1,300/650**; zero duplicate timestamps, interval gaps or invalid OHLCV. Classic Macro-Off evidence: 15m bull/bear **5/0**, 30m **5/1**, 1h **4/2**; no hypothetical direction on any timeframe. Original source verification, Discord and automatic trading flags remain false. Historical recovery is explicitly excluded from forward observations.

Latest observed capture interval #617→#618 is **259.08 minutes**. No #619 was present at cutoff; the 15-minute collection objective remains unmet.

## Daily #49 actual JSON

Downloaded artifact `btc-paper-audit-52672067425`, ID **18206764068**, 2,517 B. ZIP CRC and JSON parsing passed; SHA-256 **f53fa55673e18b2aa3a81886aa00d5564c78bca54ba7347411cdfeff58d8bd5e** matched GitHub metadata.

Four read records, zero duplicate observations. 24-hour observed unique bars 15m/30m/1h **4/4/4**; expected **96/48/24**, unobserved **92/44/20**, coverage **4.17%/8.33%/16.67%**. Internal gaps **67/32/15**; leading gaps **24/11/5**; trailing gaps **1/1/0**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; trades array empty. Illustrative cost hypothesis **7 bps per side**, not measured execution. All performanceSufficient, originalViprasolVerified, profitableStrategyVerified, profitabilityClaimAllowed, Discord and automatic-trading flags are false. Schedule report observed four successful scheduled captures in its 24h window, zero completed failures, largest run-creation gap **474.70 minutes**; exact missed cron slots are explicitly unverified. Four observations and zero trades are not profitability evidence.

## Source, parity and PR

Capture workflow cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron remains `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. No deterministic code/test failure was established; no production changes were made. Original Pine parity and profitability remain unverified.

PR #209 remains open/unmerged at head `c642b09414ca8f562d1f6fbe330162334b06e5cc`. Exact-head safety CI [#52691277161](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52691277161) passed on pull_request; this is not scheduled research evidence. This new documentation checkpoint requires its own exact-head CI. Production main and Pages are unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


## December 30, 2026 — 15:59 Manila fresh GitHub audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Re-read all four requested main documents; their current main versions are still dated December 8. PR #209 remains open/unmerged at head `cdb9bc69dec3b83a090ced85653bb0cbb0a6fa2e`; exact-head research safety CI [#52699380435](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52699380435) completed successfully (pull_request event, not scheduled market evidence).

Fetched and reconciled all 22 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: **2,119 unique runs**. Event totals: **766 schedule, 1,044 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **2,104 success, 15 failure**. The 15 failures are historical non-scheduled failures (7 pull_request, 8 push); no scheduled failure appears. Strict provenance remains: November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke, while [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

Latest successful main/event=schedule capture is [#618 / 52669387971](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52669387971), created 2026-12-30 03:15:08 UTC / 11:15:08 Manila. #617→#618 gap **259.08 minutes**. At 15:59 Manila, #618 is about **4h44m43s** old and #619 is not present in the complete 2,119-run inventory. Recent gaps remain multi-hour (#615→#616 474.70m; #616→#617 303.30m; #617→#618 259.08m). 15-minute cadence remains unmet; the workflow's eight cron opportunities/hour are best-effort, not a service guarantee.

Latest successful main/event=schedule daily audit is [#49 / 52672067425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52672067425), created 2026-12-30 03:34:40 UTC / 11:34:40 Manila. It is not overdue at this cutoff; next nominal daily cron is 23:28 UTC / Dec 31 07:28 Manila. Capture #618 and daily #49 jobs both report success for all steps, including compile/unit-test gates, collection, ledger generation and artifact uploads.

GitHub artifact metadata for #618 lists four unexpired artifacts: raw candles 152,790 B (artifact 18207316295, digest `e64f14f90a78ccb39e89a5d8c31aec4ebcd62127238540be77ec0af46704c5d6`), historical-only 4,670 B (18205969262, `f836248d7efc9f78d19591ecc10cebc6bf2ba1a4b7a0dc8b63e13429e2301db2`), liquidity Lab 724 B (18206662759, `f505a6416ceb906594067d8b88ee2ac00e37e43bab6a45656d8efb195e7dee31`), compact evidence 931 B (18207705260, `b376964a23342ccd4f6ba71dbd2c4a06cc51f6aec035871743ef319ae227e0f4`). Daily #49 artifact metadata lists `btc-paper-audit-52672067425`, 2,517 B, artifact 18206764068, digest `f53fa55673e18b2aa3a81886aa00d5564c78bca54ba7347411cdfeff58d8bd5e`. The connected GitHub fetch in this run exposed artifact metadata/digests but not ZIP bytes; therefore this checkpoint does not newly claim CRC/JSON re-validation of those archives. Prior audit notes contain the earlier content-level inspection and coverage figures; verify bytes again when a binary-capable download path is available.

Re-read main workflows `.github/workflows/btc-forward-capture.yml` and `.github/workflows/btc-paper-audit.yml` and Classic modules `classic_macro_off.py`, `classic_decision.py`, and `forward_paper_ledger.py`. Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor/NQ1! provenance gating and experimental Lab remain separate. No reproducible deterministic source/test defect was established; no production code, cron, Pages, settings, secrets, Discord or wallet permissions changed. Pine parity and profitability remain unverified.

No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. This is documentation-only on PR #209; production main and Pages remain unchanged.


---

# December 30, 2026 — 16:59 Manila fresh audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; its four baseline documents still carry the December 8 checkpoint. This audit re-read PROJECT_STATE.md, DECISIONS.md, HANDOFF.md and research/VERIFICATION_STATUS.md on main and inspected both production workflow definitions.

The current Actions API reports 2,120 total runs. Latest 100 include scheduled main runs: capture #618 (run 52669387971, 2026-12-30 03:15:08 UTC) and daily audit #49 (run 52672067425, 03:34:40 UTC), both success. No capture #619 or daily #50 was present in the latest page at cutoff. #44898036259 remains a November 21 push smoke, not schedule evidence; #44897289838 remains first genuine scheduled capture. The latest exact-head PR safety CI for documentation head `8d04630f93eee545b41614e62896ba65979478ea` is [#52707858006](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52707858006), successful pull_request (not schedule).

Downloaded the actual #618 raw-candle ZIP (artifact 18207316295, 152,790 bytes) and #49 daily audit ZIP (artifact 18206764068, 2,517 bytes). ZIP CRC passed; computed archive SHA-256 matched GitHub metadata: #618 raw `e64f14f90a78ccb39e89a5d8c31aec4ebcd62127238540be77ec0af46704c5d6`; #49 `f53fa55673e18b2aa3a81886aa00d5564c78bca54ba7347411cdfeff58d8bd5e`. #618 raw JSON contains 15m/30m/1h 2,600/1,300/650 candles, ordered with unique timestamps; content inspection found no interval gaps or invalid OHLCV. Compact evidence reports all frames blocked by OUTSIDE_EU_US_SESSION and NO_NEW_EMA_CROSS; bull/bear scores 15m 5/0, 30m 5/1, 1h 4/2; no hypothetical direction or ladder. Source verification remains false.

Daily #49 JSON: 4 read records, 0 duplicate observations; 24h observed unique bars 4/96 (15m), 4/48 (30m), 4/24 (1h); missing 92/44/20; internal gaps 67/32/15; coverage 4.17%/8.33%/16.67%. Hypothetical candidates/open/closed/resolved 0/0/0/0. Illustrative fee assumption 7 bps per side, not measured execution. All performanceSufficient flags false; originalViprasolVerified, discordEligible, automaticTrading, profitableStrategyVerified and profitabilityClaimAllowed false. Schedule-health JSON records four successful scheduled captures, zero completed failures, gaps 474.70/303.30/259.08 minutes, largest 474.70; exact missed cron slots are not verified. Zero trades and sparse observations are not profitability evidence.

The latest successful capture #618 was created 03:15:08 UTC; #617→#618 gap is 259.08 minutes. At 16:59 Manila, #618 is about 5h44 old and #619 is not observed. Production capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC, best-effort; daily cron remains `28 23 * * *` UTC. Do not claim 15-minute reliability.

Classic Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. Original Pine parity and profitability remain unverified. No production source, workflow, Pages, settings, permissions, secrets, Discord or wallet execution changed. No deterministic code defect was established.

Next: investigate long collection gaps; verify #619 and next daily audit when available; continue independent original Pine parity. No paid feeds, secrets, live alerts, wallet orders or automatic trading.


### Actions failure filter — 16:59 Manila

A separate live `status=failure` query returned **15** failed runs: **7 pull_request, 8 push, 0 schedule**. The November 21 failed daily push run #44897739711 is not a scheduled daily-audit failure; the successful push smoke #44898036259 is also excluded from scheduled evidence. No scheduled failure is present in GitHub's current failure-filtered result.


---

# December 30, 2026 — 17:59 Manila fresh audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Read the four required baseline documents from main (PROJECT_STATE.md, DECISIONS.md, HANDOFF.md, research/VERIFICATION_STATUS.md), then re-read current capture/daily workflows and Classic Macro-Off, decision, ADR, risk-ladder and Pine-parity modules. Main documents remain on the older December 8 baseline; this update is on PR #209's documentation branch only.

The requested Actions endpoint `/actions/runs?per_page=100` reports **2,122 total runs** and returns the newest 100. That page contains 77 pull_request and 23 schedule runs, no failures. It is not a complete historical failure census. Latest production scheduled main successes remain capture #618 [52669387971](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52669387971) and daily audit #49 [52672067425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52672067425), both on main SHA above. Capture #619 is absent from the newest 100 at cutoff. Capture #617→#618 gap is **259.08 minutes**; #618 is about **6h44m45s old** at 17:59 Manila. The capture objective remains unmet. Daily #50 is not yet due at cutoff (nominal cron 23:28 UTC / Dec 31 07:28 Manila). The November 21 #44898036259 remains a push smoke; #44897289838 remains the first genuine scheduled capture.

Downloaded actual artifact ZIPs through the connected GitHub artifact download:
- Capture #618 raw candle artifact 18207316295, 152,790 bytes, SHA-256 `e64f14f90a78ccb39e89a5d8c31aec4ebcd62127238540be77ec0af46704c5d6`.
- Daily #49 JSON artifact 18206764068, 2,517 bytes, SHA-256 `f53fa55673e18b2aa3a81886aa00d5564c78bca54ba7347411cdfeff58d8bd5e`.

Both ZIP CRC checks passed and archive SHA-256 matched GitHub metadata. #618 raw JSON has 15m/30m/1h **2,600/1,300/650** closed candles, all ordered, unique, with zero within-timeframe gaps and zero invalid OHLCV/negative volume. Its compact forward evidence reports 15m bull/bear **5/0**, 30m **5/1**, 1h **4/2**, no new EMA crossover, and outside EU/US session; no hypothetical direction or risk ladder. ADR14 is **2,222.93 USDC**, utilization **21.998%**. Original source verification remains false.

Daily #49 JSON was newly parsed from the downloaded archive. It reports **4 read records**, **0 duplicate observations**. 24h coverage: 15m **4/96** (92 missing; 67 internal), 30m **4/48** (44 missing; 32 internal), 1h **4/24** (20 missing; 15 internal); coverage **4.17%/8.33%/16.67%**, continuous coverage false. Ledger-specific missingClosedBars are 67/32/15 (these differ from total 24h missing counts because leading/trailing gaps are accounted separately). Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; trades array empty. Illustrative cost assumption **7 bps per side**, not measured execution. All performance sufficiency, original Viprasol, profitability, Discord and automatic-trading flags remain false.

The daily JSON schedule-health block reports 4 observed scheduled runs, 4 successes, 0 completed failures, no incomplete executions, gaps **474.70/303.30/259.08 minutes**, maximum **474.70 minutes**. It explicitly says exact missed cron slots are not verified. It also records 192 configured opportunities for the window; that ratio is not an exact missed-slot count and the JSON warns current cron was applied across the entire lookback. Its 24h window ends at 03:34:51 UTC and does not extend to the 17:59 cutoff.

Production capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC (best-effort); daily cron remains `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor/NQ1! provenance gate and experimental BTC-only Lab remain separate. No deterministic code/test defect was established; no production source, schedule, Pages, source settings, secrets or trading permissions changed. Pine parity and profitability remain unverified.

PR #209 remains open/unmerged. Its current head is `0624cf176a421e2da51d8b6b39b15e9fcee0ed9b`; exact-head safety CI [#52716999470](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52716999470) passed with `event=pull_request` (not scheduled capture evidence). Production main and Pages remain unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


## December 30, 2026 — 19:59 Manila fresh connected audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Read the four required documents on main (PROJECT_STATE.md, DECISIONS.md, HANDOFF.md, research/VERIFICATION_STATUS.md), inspected current source/workflows, and fetched all 22 pages of the Actions API (2,127 unique runs).

### Actions provenance and failures

Event counts: **768 schedule, 1,050 pull_request, 307 push, 2 workflow_dispatch**. **15 failures total**: 7 pull_request and 8 push; no scheduled failures. There are **613 successful main/event=schedule** `Capture BTC research candles` runs and **39 successful main/event=schedule** `BTC paper research daily audit` runs. November 21 #44898036259 is a push smoke (not scheduled evidence); #44897289838 is the first genuine scheduled capture. Pull-request and push runs are excluded from prospective capture counts.

Latest successful scheduled capture is **#619 / 52735389494**, main, event=schedule, created 2026-12-30 10:56:23 UTC (18:56:23 Manila), production SHA above. Its four actual artifacts were downloaded and independently checked: ZIP CRC passed, JSON parsed where applicable, and computed SHA-256 matched GitHub artifact metadata. Raw archive 152,618 B / SHA-256 `e044a4e282c6db1c91eed42dbc92772275871e1d521bc7dfb83bc4a148da054a`; historical-only 4,646 B / `47bc0d5cc39dcad961cc5eb0eb949a213b49bcb274569b16f3b82b722c1ad02b`; liquidity Lab 728 B / `39c714701b0afca8400a664ca05751fc46301f52f7af8e2c686224996ea48b39`; compact evidence 914 B / `18a32c72a69865e0e5f4312e016fcfcfdd11ecc7ca92ca2954db648940faa32c`. Raw closed candle arrays: 15m/30m/1h **2,600/1,300/650**, zero duplicate timestamps, out-of-order bars, interval gaps or invalid OHLCV. Historical-only artifact explicitly sets `historicalOnly=true`; liquidity Lab remains separate and records `futureOutcomeKnown=false`.

Recent successful capture intervals #610→#619 (nine gaps) are **243.47, 439.67, 641.50, 426.18, 443.22, 474.70, 303.30, 259.08, 461.25 minutes**. All nine exceed 15 minutes; range **243.47–641.50 minutes**. At the 19:59 Manila cutoff #619 was about 63 minutes old; #620 was not observed. GitHub cron remains best-effort and the 15-minute objective is unmet.

### Latest scheduled daily audit

Latest remains **#49 / 52672067425**, main, event=schedule. #50 is not yet due (daily cron `28 23 * * *` UTC, next nominal opportunity 2026-12-31 07:28 Manila). Actual `btc-paper-audit-52672067425` ZIP (2,517 B) CRC and JSON parsing passed; SHA-256 `f53fa55673e18b2aa3a81886aa00d5564c78bca54ba7347411cdfeff58d8bd5e` matches GitHub metadata.

JSON evidence: **4 records, 0 duplicate observations**. 24h expected/observed/missing bars: 15m **96/4/92** (67 internal gaps), 30m **48/4/44** (32 internal), 1h **24/4/20** (15 internal). Coverage **4.17%/8.33%/16.67%**, continuous coverage false. Hypothetical candidates/open/closed/resolved/unresolved trades all **0**; this is insufficient evidence, not profitability. Illustrative cost assumption **7 bps one-way per side**, not measured execution. All `performanceSufficient` flags false; `originalViprasolVerified`, `profitableStrategyVerified`, `profitabilityClaimAllowed`, `discordEligible`, and `automaticTrading` remain false. Schedule-health JSON: 4 successful, 0 completed failures, 0 incomplete, observed run gaps 474.70/303.30/259.08 minutes; exact missed cron slots are not verified. This 24h window ends at 03:34:51 UTC and therefore predates capture #619.

### Source, parity and safeguards

Current capture workflow `.github/workflows/btc-forward-capture.yml` keeps cron `7,12,22,27,37,42,52,57 * * * *`; daily audit workflow `.github/workflows/btc-paper-audit.yml` keeps `28 23 * * *`. All steps passed in capture #619 and daily #49. Classic Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Source explicitly labels VWAP/session and Pine parity unverified; original parity is not certified. Macro-On eight-factor (NQ1! provenance required) and BTC-only experimental Lab remain separate. No reproducible source/test defect was established; no code, schedule, Pages, source setting, secret, alert, or wallet permission changed.

PR #209 remains open/unmerged. Exact-head research safety CI **#52736190156** passed for prior documentation head `d3d4574076876d64edf4397666d9d08b524a4011` (pull_request event, not scheduled capture). This checkpoint is being appended to the existing PR branch; new exact-head CI must be checked after these commits. Production main and Pages remain unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


# December 30, 2026 — 20:59 Manila audit refresh

Fresh connected GitHub audit cutoff: 2026-12-30 20:59:51 Manila (12:59:51 UTC). Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; repository default branch ref and latest main commit agree. Main's four requested documents remain on the older December 8 checkpoint; this current audit record is appended to the existing open PR #209 branch, not directly to main.

## Complete Actions inventory

Fetched the requested first page `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100` and all 21 subsequent pages. GitHub reports **2,128** executions; all 2,128 returned IDs were unique. Event counts: **768 schedule, 1,051 pull_request, 307 push, 2 workflow_dispatch**. Outcomes: **2,113 success, 15 failure**. All 15 failures are non-scheduled: 7 pull_request and 8 push; no scheduled failure. The first 100-run page is not a complete history by itself; counts above use all pages.

There are **613 successful main/event=schedule** runs named `Capture BTC research candles`, beginning with first genuine scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) and extending through #619. There are **39 successful main/event=schedule** `BTC paper research daily audit` runs through #49. The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke, not scheduled evidence; push and pull_request runs are excluded from both scheduled counts.

Latest capture #619 is [run 52735389494](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52735389494), created 2026-12-30 10:56:23 UTC / 18:56:23 Manila, main/event=schedule, success, on production SHA above. Latest 100-run page has no #620 at cutoff. #618→#619 creation gap is **461.25 minutes**. Recent capture creation gaps include #615→#616 474.70m, #616→#617 303.30m, #617→#618 259.08m and #618→#619 461.25m. The configured eight UTC cron opportunities per hour remain best-effort and do not provide a dependable 15-minute collection service.

## Capture #619 actual artifact verification

Downloaded the actual raw candle and compact evidence ZIP archives through the connected GitHub artifact endpoint. Both ZIP CRC checks passed, JSON parsed, and computed archive SHA-256 matched GitHub artifact metadata. Raw candle artifact ID **18233478164**, **152,618 B**, SHA-256 `e044a4e282c6db1c91eed42dbc92772275871e1d521bc7dfb83bc4a148da054a`. Compact evidence artifact ID **18235000221**, **914 B**, SHA-256 `18a32c72a69865e0e5f4312e016fcfcfdd11ecc7ca92ca2954db648940faa32c`. Historical-only and Liquidity Lab artifact metadata were also present: IDs **18233747495** (4,646 B) and **18234515968** (728 B); their bytes were not downloaded in this audit.

Raw 15m/30m/1h arrays contain **2,600/1,300/650** candles. Each is chronological, timestamp-unique, has zero interval gaps and zero invalid OHLCV/negative volume. The compact evidence records model `VIPRASOL_CLASSIC_MACRO_OFF`, but `originalViprasolVerified=false`; all three timeframes have `NO_NEW_EMA_CROSS`, so no hypothetical direction or risk ladder. ADR14 is **2,222.93 USDC**, utilization **58.08%**. Historical-only candles remain explicitly marked non-forward; Lab observations remain separate.

## Latest scheduled daily audit #49 actual JSON

[Daily #49 / 52672067425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52672067425) is main/event=schedule and successful. Downloaded actual `btc-paper-audit-52672067425` ZIP, artifact ID **18206764068**, **2,517 B**; ZIP CRC and JSON parse passed; computed SHA-256 `f53fa55673e18b2aa3a81886aa00d5564c78bca54ba7347411cdfeff58d8bd5e` matches GitHub metadata.

JSON reports **4 read records**, **0 duplicate observations**, and **4 unique observed closed bars** per timeframe. In its 24h window, expected/observed/missing are 96/4/92 (15m), 48/4/44 (30m), 24/4/20 (1h); internal missing bars are 67/32/15; coverage 4.17%/8.33%/16.67%. Continuous coverage is false for every timeframe. Hypothetical candidates/open/closed/resolved/unresolved are all zero; trades array is empty. One-way cost hypothesis is **7 bps per side**, explicitly illustrative rather than measured. `performanceSufficient=false` for every timeframe; original parity, profitability, Discord eligibility and automatic trading flags remain false. The artifact's schedule audit reports four observed successful scheduled runs, zero completed failures, maximum run-creation gap **474.70m**, and `exactMissedCronSlotsVerified=false`. Its window ended at 03:34:51 UTC, before capture #619, so #619 cannot repair #49's coverage. Four observations and zero trades are not profitability evidence.

## CI, source and safeguards

The previously queued exact-head CI has now completed: [Research safety CI #52745772293](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52745772293) is **pull_request / success** for PR #209 head `215fb1af24e8bde36f4c1e6e1b5586199c889e4e`. This is PR CI, not scheduled capture evidence. PR #209 remains open and unmerged; production main and Pages are unchanged.

Current main capture workflow retains cron `7,12,22,27,37,42,52,57 * * * *`; daily audit retains `28 23 * * *`. Classic Macro-Off remains EMA9/21, 7 factors, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Original Pine parity remains unverified. Macro-On eight-factor with NQ1! provenance requirement and BTC-only experimental Lab remain separate. No reproducible source/test failure was established; no production code, schedule, Pages, source settings, credentials, Discord alerts, wallet permissions or trading behavior changed. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


# December 30, 2026 — 21:59 Manila autonomous audit

Fresh cutoff: 2026-12-30 21:59 Manila / 13:59 UTC. Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (main commit date 2026-12-07 19:32:02 UTC). Main's PROJECT_STATE.md, HANDOFF.md and VERIFICATION_STATUS.md still begin with the Dec 8 02:58 checkpoint; this refresh is on PR #209's documentation branch, not main. DECISIONS.md was read; its constraints remain unchanged.

## Actions inventory and scheduled provenance

The requested all-events API `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100` reports **2,129** total executions. The latest 100 were inspected; a new run since the prior audit is PR safety CI #52755316917, success. The schedule-filtered API reports **768** scheduled executions; all eight pages were fetched and all 768 unique runs inspected. There were **zero scheduled failures**. Filtering those runs gives **613 successful main/event=schedule** Capture BTC research candles executions and **39 successful main/event=schedule** BTC paper research daily audits.

Latest capture is **#619 / 52735389494**, main, schedule, success, created 2026-12-30 10:56:23 UTC / 18:56:23 Manila. Latest daily audit is **#49 / 52672067425**, main, schedule, success, created 03:34:40 UTC. No #620 or daily #50 was present by cutoff. #619 is approximately **183.5 minutes old** at cutoff. Recent capture intervals #610→#611 through #618→#619 are **243.47, 439.67, 641.50, 426.18, 443.22, 474.70, 303.30, 259.08 and 461.25 minutes**; all nine greatly exceed 15 minutes. Latest schedule response also contained an unrelated scheduled Liquidity Lab execution; it is not a candle capture.

Historical references remain: #44898036259 (2026-11-21) is a **push** smoke, not schedule evidence; #44897289838 is the first genuine scheduled capture. The latest completed all-event page had only successful executions; the prior complete all-event reconciliation had 15 historical failures (7 pull_request, 8 push, 0 schedule). This pass did not re-fetch every all-event page, so 2,129 is the current API total, not a newly reconciled 22-page outcome count. No scheduled failure exists across the complete 768-run schedule inventory.

## Capture #619 actual archive verification

Downloaded actual raw ZIP artifact `btc-research-candles-52735389494` (artifact **18233478164**, **152,618 B**). ZIP CRC passed; JSON members parsed; computed SHA-256 **e044a4e282c6db1c91eed42dbc92772275871e1d521bc7dfb83bc4a148da054a** matches GitHub artifact metadata. The `btc_15m.json`, `btc_30m.json`, `btc_1h.json` arrays contain **2,600 / 1,300 / 650** closed candles; each is timestamp-unique, ordered, gap-free and has valid OHLCV. Compact evidence archive (artifact **18235000221**, **914 B**) passed ZIP CRC, JSON parsing and SHA-256 **18a32c72a69865e0e5f4312e016fcfcfdd11ecc7ca92ca2954db648940faa32c**. Its observation timestamp is 10:56:34 UTC; all timeframes report no new EMA crossover and no hypothetical direction/risk ladder. Original Viprasol verification remains false. Metadata for historical-only and Liquidity Lab archives was confirmed, but those two ZIP contents were not downloaded in this pass.

## Daily paper audit #49 actual JSON

Downloaded actual `btc-paper-audit-52672067425` (artifact **18206764068**, **2,517 B**). ZIP CRC passed, JSON parsed, computed SHA-256 **f53fa55673e18b2aa3a81886aa00d5564c78bca54ba7347411cdfeff58d8bd5e** matches GitHub metadata. JSON: **4 read records, 0 duplicate observations**. 24-hour unique coverage: 15m **4/96** (92 unobserved; 67 internal), 30m **4/48** (44 unobserved; 32 internal), 1h **4/24** (20 unobserved; 15 internal). Continuous coverage is false for every timeframe. Ledger-specific missing counts are 67/32/15. Hypothetical candidates/open/closed/resolved/unresolved are all **0**. Illustrative cost is **7 bps per side**, not measured execution. All `performanceSufficient` flags are false; `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified` and `profitabilityClaimAllowed` are false. Four observations and zero trades are not profitability evidence. Audit window ended 03:34:51 UTC, before #619, so #619 does not retroactively improve #49 coverage.

## Source, CI and safeguards

Re-read main `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, `research/classic_macro_off.py` and `research/classic_decision.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC (best-effort); daily audit remains `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor remains separate with NQ1! provenance gating; experimental BTC-only Lab remains separate. Pine parity is not certified (VWAP/session alignment, HTF RSI merge, DMI/ADX and ATR initialization remain unresolved). No deterministic source/test failure was identified; no production code, schedule, Pages, source settings or trading permissions changed.

PR #209 remains open/unmerged. Exact-head research-safety CI **#52755316917** completed successfully for prior PR head `c697c8987cc407458e1d7e23fe5c8b6c9a0fba1a` (event=pull_request, not scheduled capture). This audit's documentation head `f88337b68db70ed39013aa58b51703bbbd13b48b` has no exact-head CI run yet. Production main and Pages remain unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


## 2026-12-30 23:59 Manila — scheduled audit checkpoint

Fresh connected GitHub Actions API pagination: **2,133 total workflow runs**; **768 event=schedule** runs across eight pages. Among scheduled runs, **613** are successful main-branch `Capture BTC research candles` executions and **39** are successful main-branch `BTC paper research daily audit` executions. No scheduled failure appears in the 768-run inventory. Capture #619 [run 52735389494](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52735389494) remains newest; created 2026-12-30 10:56:23 UTC / 18:56:23 Manila. Capture #620 was not present at 15:59 UTC cutoff. Across 612 capture intervals, min **27.13m**, median **62.67m**, P90 **142.50m**, P95 **311.22m**, max **641.50m**; **612/612** exceed 15 minutes. The latest #618→#619 interval is **461.25m**. The configured cron remains best-effort, not a dependable 15-minute collector.

Current production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; the four requested documents on main are stale at the Dec 8 checkpoint. Current PR #209 remains open, head `751eb8ba88c3839720035889d6ed5a13ab3ac40e`, base main. Exact-head CI [#52776017525](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52776017525) passed on 2026-12-30 15:01:40 UTC, event=pull_request (not schedule).

Downloaded and independently checked actual capture #619 raw candle ZIP artifact **18233478164** (152,618 B; SHA-256 `e044a4e282c6db1c91eed42dbc92772275871e1d521bc7dfb83bc4a148da054a`) and compact paper evidence artifact **18235000221** (914 B; SHA-256 `18a32c72a69865e0e5f4312e016fcfcfdd11ecc7ca92ca2954db648940faa32c`); ZIP CRC passed and hashes match GitHub metadata. Raw closed candles: 15m/30m/1h **2,600/1,300/650**, with zero duplicate timestamps, out-of-order timestamps or interval gaps. Cross-timeframe evidence reports 1,299 complete 30m groups and 649 complete 1h groups, zero mismatches. Capture #619 Classic Macro-Off: 15m **4/1**, 30m **5/0**, 1h **5/0** bull/bear; no new EMA9/21 crossover on any timeframe; no hypothetical direction or risk ladder. ADR14 **2,222.93 USDC**, utilization **58.08%**. All source/parity, Discord and automatic-trading flags remain false.

Downloaded daily #49 [run 52672067425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52672067425) artifact `btc-paper-audit-52672067425`, artifact ID **18206764068**, 2,517 B; CRC and JSON passed, SHA-256 `f53fa55673e18b2aa3a81886aa00d5564c78bca54ba7347411cdfeff58d8bd5e` matches GitHub metadata. Four records read, zero duplicate observations. 24h unique coverage: 15m **4/96** (92 missing), 30m **4/48** (44 missing), 1h **4/24** (20 missing); internal gaps **67/32/15**. Hypothetical candidates/open/closed/resolved **0/0/0/0**. Illustrative one-way fee hypothesis **7 bps per side**, not measured execution. All performance-sufficiency, original Viprasol, profitability, Discord and automaticTrading flags remain false. Zero trades and incomplete coverage are not profitability evidence. Historical reference [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a Nov 21 push smoke (not scheduled); [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

Inspected main capture and daily-audit workflow definitions plus Classic Macro-Off/decision modules and tests. Baseline remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. No deterministic production source/test failure was established; no production code, cron, Pages, source settings, permissions or secrets changed. Research-only boundaries remain intact.


## 2026-12-31 00:59 Manila — hourly QA checkpoint

Fresh GitHub checks: the repository's latest Actions API response reports **2,135 total runs**. All **768 event=schedule** runs were paginated (8 pages): **613** successful main-branch scheduled captures and **39** successful main-branch scheduled daily audits; no scheduled failures. A failure-filtered API query returned **15** failures, all non-scheduled (**7 pull_request, 8 push**). The exact provenance references were re-fetched: #44898036259 is a successful **push** daily-audit smoke; #44897289838 is the first successful **schedule** capture.

No newer scheduled capture or daily audit appeared. Capture #619 [run 52735389494](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52735389494), created 2026-12-30 10:56:23 UTC / 18:56:23 Manila, remains latest; at the 2026-12-30 16:59 UTC / 2026-12-31 00:59 Manila cutoff it is about **6h03m** old, and #620 is absent. Across 612 intervals, min **27.13m**, median **62.70m**, P90 **142.50m**, P95 **311.22m**, max **641.50m**; **612/612** exceed 15 minutes. Daily #49 [run 52672067425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52672067425) remains latest; #50 is not yet due (23:28 UTC / 07:28 Manila on Dec 31).

Re-downloaded actual capture #619 raw candle ZIP (artifact **18233478164**, 152,618 B, SHA-256 `e044a4e282c6db1c91eed42dbc92772275871e1d521bc7dfb83bc4a148da054a`) and compact evidence ZIP (artifact **18235000221**, 914 B, SHA-256 `18a32c72a69865e0e5f4312e016fcfcfdd11ecc7ca92ca2954db648940faa32c`). ZIP CRC, JSON parsing and SHA-256 metadata comparison passed for both. Raw closed candles 15m/30m/1h **2,600/1,300/650** have zero duplicate timestamps, ordering errors, interval gaps or invalid OHLCV. All 16 capture job steps passed. The other two capture artifacts were metadata-checked but not downloaded in this pass.

Re-downloaded actual daily #49 btc-paper-audit-52672067425 artifact **18206764068** (2,517 B; SHA-256 `f53fa55673e18b2aa3a81886aa00d5564c78bca54ba7347411cdfeff58d8bd5e`); ZIP CRC, JSON and digest passed. Four read records, zero duplicate observations; 24h coverage 15m **4/96** (92 missing; 67 internal gaps), 30m **4/48** (44 missing; 32 internal gaps), 1h **4/24** (20 missing; 15 internal gaps). Candidates/open/closed/resolved **0/0/0/0**. Illustrative fee hypothesis **7 bps per side**. All performance-sufficiency, original Viprasol, profitability, Discord and automatic-trading flags remain false. These sparse observations and zero trades are not profitability evidence.

Exact-head PR research-safety CI [#52787009329](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52787009329) passed on head `634bc122f9dec00bde61b33a48d22e48d456f98b` (event=pull_request, not scheduled capture). PR #209 remains open/unmerged; main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. The four requested docs on production main remain at the Dec 8 checkpoint; this audit branch contains the newer Dec 30 checkpoints. Main source still preserves Classic Macro-Off EMA9/21, 7 factors/5-of-7, ADR14, ATR14×1.5, 1R/2R/3R; Macro-On eight-factor and experimental BTC-only Lab remain separate. No deterministic production code/test defect was established, so production source, schedules, Pages, strategy settings and permissions were not changed. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


# December 31, 2026 — 02:03 Manila autonomous verification

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (latest main commit dated Dec 7 UTC). The four requested documents were read from main before inspection; main documents still carry the Dec 8 #360 checkpoint. This checkpoint is recorded on PR #209's existing documentation branch only. No production source, Pages or workflow settings changed.

## Fresh Actions check and CI

Fetched the exact Actions endpoint `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100`: current `total_count=2,136`. A separate `event=schedule` filtered query reports **768 scheduled executions**. The newest scheduled run is unrelated BTC single-liquidity Lab #41 (52744006922); newest `Capture BTC research candles` remains #619 (52735389494, main/event=schedule, success, created 2026-12-30 10:56:23 UTC). No #620 appears in the newest 100 scheduled runs at this cutoff. Latest scheduled daily audit remains #49 (52672067425, main/event=schedule, success, 2026-12-30 03:34:40 UTC); #50 is not yet due (cron 23:28 UTC / 07:28 Manila on Dec 31).

The newest Actions page contains successful research-safety PR run #1332 (52797688707) for PR #209 head `071b29a0ae6f8601144c029e4f0095798c00bbfd`. This is pull_request CI, not scheduled capture evidence. Production main remains unchanged. The complete all-event failure inventory was not re-paginated in this pass; the previously classified 15 non-scheduled failures (7 pull_request, 8 push) are not being presented as a newly refreshed count.

Recent successful scheduled capture gaps remain #617→#618 **259.08 minutes** and #618→#619 **461.25 minutes**. At 02:03 Manila, #619 was about **7h07m** old. The 15-minute collection objective remains unmet; successful completed Actions runs do not prove continuous cadence.

## Actual capture #619 archive re-check

Downloaded actual raw artifact `btc-research-candles-52735389494` (artifact **18233478164**, 152,618 B). ZIP CRC passed; members parsed; SHA-256 **e044a4e282c6db1c91eed42dbc92772275871e1d521bc7dfb83bc4a148da054a** matches GitHub artifact metadata. Raw closed candle counts 15m/30m/1h **2,600/1,300/650**; timestamp counts are unique and ordered. Cross-timeframe reconstruction in `research_candidates.json` passes with 1,299 complete 30m groups and 649 complete 1h groups, one partial boundary per timeframe and zero mismatches. The forward observation has no new EMA crossover on 15m/30m/1h; Macro-Off bull scores 4/7, 5/7, 5/7 respectively, with no hypothetical direction or ladder. ADR14 is 2,222.93 USDC and utilization 58.08%. Original Viprasol verification remains false.

GitHub artifact metadata for all four #619 archives: raw candles 18233478164 (152,618 B), historical-only 18233747495 (4,646 B), liquidity Lab 18234515968 (728 B), compact evidence 18235000221 (914 B). This pass independently downloaded and CRC/SHA-256 checked the raw archive; the other three were metadata-checked, not downloaded in this pass.

## Actual scheduled daily audit #49 JSON re-check

Downloaded `btc-paper-audit-52672067425` (artifact **18206764068**, 2,517 B). ZIP CRC passed, JSON parsed, SHA-256 **f53fa55673e18b2aa3a81886aa00d5564c78bca54ba7347411cdfeff58d8bd5e** matches GitHub metadata. Evidence: **4 read records**, **0 duplicate observations**; unique 24h bars 15m/30m/1h **4/4/4**. Coverage: 15m **4/96** (92 missing; 67 internal), 30m **4/48** (44 missing; 32 internal), 1h **4/24** (20 missing; 15 internal). Continuous coverage false on all timeframes. Hypothetical candidates/open/closed/resolved **0/0/0/0**, trades array empty. Illustrative fee hypothesis **7 bps one-way per side**, not measured execution. `performanceSufficient`, `originalViprasolVerified`, `profitableStrategyVerified`, `profitabilityClaimAllowed`, `discordEligible` and `automaticTrading` all remain false. Four observations and zero trades are not profitability evidence. The artifact's schedule-health window reports four scheduled captures, zero completed failures and maximum observed gap 474.70 minutes; exact missed cron slots are not verified.

## Source and safeguards

Re-read main `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, `research/classic_macro_off.py` and `research/classic_decision.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC (best-effort); daily audit cron remains `28 23 * * *` UTC. Macro-Off baseline remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor remains separately gated on verified NQ1! provenance; BTC-only Lab remains experimental. No deterministic source/test failure was established, so no production code, cron, Pages, source settings, paid feeds, secrets, Discord alerts, wallet orders or automatic trading changed. Pine parity and profitability remain unverified.


# December 31, 2026 — 02:59 Manila autonomous audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. This checkpoint is documentation-only on the existing PR #209 branch. Production source, workflows, Pages, strategy settings and permissions are unchanged.

## Fresh scheduled Actions inventory

Fetched all eight pages of the event=schedule Actions endpoint: **769 unique scheduled runs**. On main, **614 successful Capture BTC research candles** runs (#2–#620) and **39 successful BTC paper research daily audit** runs (#11–#49) are present; 116 other scheduled runs account for the balance. **Zero scheduled failures** were returned. Separately fetched all 22 pages of the unfiltered Actions endpoint: **2,138 unique runs**; the 15 historical failures are **7 pull_request and 8 push**, with no scheduled failures. Push and pull_request executions are excluded from prospective evidence. November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke, while [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

Across 613 intervals between 614 successful scheduled captures: minimum **27.13m**, median **62.70m**, P90 **142.50m**, P95 **311.22m**, maximum **641.50m**; **613/613** exceed 15 minutes and **350** exceed 60 minutes. New capture [#620 / 52811262804](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52811262804) was created 2026-12-30 18:17:25 UTC / **2026-12-31 02:17:25 Manila**. At the 02:59 Manila cutoff it was 42m27s old. The #619→#620 gap was **441.03 minutes (7h21m02s)**. The 15-minute objective remains unmet; GitHub cron is best-effort.

## Capture #620 actual artifacts — all four downloaded and verified

Run #620 is main/event=schedule, completed success; its single capture job and all 16 steps passed. Downloaded all four actual ZIP archives; each ZIP CRC passed, JSON parsed, and locally computed SHA-256 matched GitHub artifact metadata:

- Raw candles artifact **18265399933**, **152,486 B**, SHA-256 `980a196b3f6a6161678bc89b108e66e3ebb01787a23f029415968b278f15e794`.
- Historical-only artifact **18264823321**, **4,688 B**, SHA-256 `9cc33433e155c346376b60cc53145546c263a7289efc665aa3d92147f2696800`.
- Liquidity Lab artifact **18265222592**, **728 B**, SHA-256 `140d7abf606237a9b6d29c12cc388311bf4772ee9e41e1bd3cf63b17dafae04a`.
- Compact evidence artifact **18266670289**, **916 B**, SHA-256 `143f639899e5dbae9f2d5811b80394c95ba76f9e6a6ea19fa17c03c9efa4315d`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**, each with unique ordered timestamps, zero interval gaps and zero invalid OHLCV/negative volume. Classic Macro-Off compact evidence: 15m bull/bear **0/6**, 30m **1/5**, 1h **2/4**; all blocked by `NO_NEW_EMA_CROSS`. ADR14 **2,222.93 USDC**, utilization **69.82%**. No hypothetical direction or risk ladder. Historical and Liquidity Lab artifacts remain separate from Classic prospective evidence.

## Latest scheduled daily audit #49 — actual JSON

[Daily #49 / 52672067425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52672067425) remains the latest actual successful main/event=schedule daily audit; #50 is not yet due at this cutoff (configured cron 23:28 UTC / 07:28 Manila). Downloaded `btc-paper-audit-52672067425`, artifact **18206764068**, **2,517 B**; ZIP CRC and JSON parsing passed; SHA-256 `f53fa55673e18b2aa3a81886aa00d5564c78bca54ba7347411cdfeff58d8bd5e` matched metadata.

JSON reports **4 read records**, **0 duplicate observations**. 24h coverage: 15m **4/96** (92 unobserved; 67 internal), 30m **4/48** (44 unobserved; 32 internal), 1h **4/24** (20 unobserved; 15 internal), with continuous coverage false. Ledger candidates/open/closed/resolved/unresolved are all **0**; trades array is empty. Illustrative one-way fee hypothesis is **7 bps per side**, not measured execution. Per-timeframe `performanceSufficient=false`; original Viprasol, profitability, Discord and automatic-trading flags remain false. Four observations and zero trades are not profitability evidence.

## Source and strategy preservation

Re-read the four requested main documents, both production workflows and `research/classic_macro_off.py` / `research/classic_decision.py`. Classic Macro-Off remains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor remains separate with NQ1! provenance gating; experimental BTC-only Lab remains separate. Original Pine parity remains unverified (VWAP/session alignment, HTF RSI merge, DMI/ADX initialization and ATR warmup). No reproducible production code/test failure was established, so no speculative code or scheduling change was made.

PR #209 remains open and unmerged; production main and Pages remain unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading were introduced. Profitability remains unverified.


## December 31, 2026 — 03:59 Manila connected GitHub follow-up

Fresh Actions API first page reports 2,140 total repository runs. Latest genuine main/event=schedule capture remains #620 / 52811262804 (created 2026-12-30 18:17:25 UTC / Dec 31 02:17:25 Manila); no #621 appears in the latest 100 runs. Latest daily audit remains #49 / 52672067425 (Dec 30 03:34:40 UTC); #50 is not yet due at this cutoff. Current main remains 759bf4d563b9e8b079cff65b416ad4d3a75213e1. Latest PR #209 head is c074bce64f6a396a14485cdd370ec159f99ab729; research safety CI #52818960296 (#1335, pull_request) passed for that exact head. PR remains open/unmerged.

Downloaded capture #620 raw-candle artifact 18265399933 (152,486 B) and compact evidence artifact 18266670289 (916 B), plus daily #49 JSON artifact 18206764068 (2,517 B). All three ZIP CRC checks and JSON parsing passed. Computed SHA-256 matched GitHub artifact metadata: raw 980a196b3f6a6161678bc89b108e66e3ebb01787a23f029415968b278f15e794; compact 143f639899e5dbae9f2d5811b80394c95ba76f9e6a6ea19fa17c03c9efa4315d; daily f53fa55673e18b2aa3a81886aa00d5564c78bca54ba7347411cdfeff58d8bd5e. The other two #620 archive artifacts were metadata-verified but not downloaded in this pass.

Raw #620 candle JSON: 15m/30m/1h 2,600/1,300/650; timestamp-unique, ordered, zero interval gaps, zero invalid OHLCV. Macro-Off: 15m 0/7 bull, 6/7 bear; 30m 1/7 bull, 5/7 bear; 1h 2/7 bull, 4/7 bear. All blocked NO_NEW_EMA_CROSS; no hypothetical direction/risk ladder. ADR14 2,222.93 USDC, utilization 69.82%. Original Viprasol parity remains false.

Daily #49 actual JSON: 4 read records, 0 duplicate observations; unique bars 4/4/4 for 15m/30m/1h; missing 67/32/15; hypothetical candidates/open/closed/resolved/unresolved all zero; 7 bps one-way illustrative fee assumption. All performance sufficiency, original parity, profitability, Discord and automatic-trading flags remain false. Coverage and sample size are inadequate; zero trades are not evidence of profitability.

Capture #619 to #620 elapsed 441.03 minutes (7h21m); the 15-minute objective remains unmet. Historical references remain #44898036259 (push smoke, excluded from scheduled evidence) and #44897289838 (first genuine scheduled capture). This follow-up checked the latest 100 Actions runs, not a new full 22-page historical failure reconciliation; prior complete inventory findings should not be presented as newly re-counted. No production code, scheduler, Pages, strategy setting or permission changed. No deterministic production defect was established. Macro-On eight-factor and experimental Lab remain separate; Classic Macro-Off remains EMA9/21, 5/7, ADR14, ATR14×1.5, 1R/2R/3R.


## December 31, 2026 — 04:59 Manila fresh GitHub audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (commit dated Dec 7 19:32:02 UTC). The main branch's four requested documents remain on the Dec 8 #360 checkpoint; these updates are on PR #209's existing documentation branch only. PR #209 remains open and unmerged; latest PR head before this checkpoint was `d0434f6447b7d84b29b9fbfc7fbbb7b113158312`. Exact-head PR CI for that head was not returned. Prior PR CI #1335 (`c074bce64f6a396a14485cdd370ec159f99ab729`) passed, but it is not the current PR head.

### Full Actions inventory and event provenance

Fetched all 22 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: **2,140 total runs**, 2,140 unique returned. Event totals: **769 schedule, 1,062 pull_request, 307 push, 2 workflow_dispatch**. All **15 failures** are non-scheduled: **7 pull_request and 8 push**; no scheduled failure was returned. The scheduled main inventory contains **614 successful Capture BTC research candles** runs and **39 successful BTC paper research daily audit** runs. November 21 #44898036259 is a push smoke, not scheduled evidence; #44897289838 remains the first genuine scheduled capture. Push, pull_request and workflow_dispatch are excluded from prospective evidence.

Latest capture is **#620 / 52811262804**, successful `event=schedule`, `head_branch=main`, created **2026-12-30 18:17:25 UTC / Dec 31 02:17:25 Manila**. Latest daily audit remains **#49 / 52672067425**, successful `event=schedule`, created **2026-12-30 03:34:40 UTC / Dec 30 11:34:40 Manila**. At the 04:59 Manila cutoff, capture #621 and daily #50 were not yet present; daily #50's cron is 23:28 UTC (07:28 Manila), so it was not overdue.

Capture #619→#620 gap is **441.03 minutes (7h21m02s)**. The previous 612 capture intervals all exceeded 15 minutes; adding this interval means **613/613 intervals exceed 15 minutes**. The capture cron remains eight best-effort opportunities per hour (`7,12,22,27,37,42,52,57 * * * *` UTC); GitHub Actions is not a dependable 15-minute collector. No exact missed cron slots are claimed.

### Capture #620 actual archive integrity

Downloaded all four actual ZIP artifacts and independently checked ZIP CRC, JSON parsing and SHA-256 against GitHub artifact metadata; **4/4 passed**:

- Raw candles artifact **18265399933**, **152,486 B**, SHA-256 `980a196b3f6a6161678bc89b108e66e3ebb01787a23f029415968b278f15e794`.
- Historical-only artifact **18264823321**, **4,688 B**, SHA-256 `9cc33433e155c346376b60cc53145546c263a7289efc665aa3d92147f2696800`.
- Liquidity Lab artifact **18265222592**, **728 B**, SHA-256 `140d7abf606237a9b6d29c12cc388311bf4772ee9e41e1bd3cf63b17dafae04a`.
- Compact evidence artifact **18266670289**, **916 B**, SHA-256 `143f639899e5dbae9f2d5811b80394c95ba76f9e6a6ea19fa17c03c9efa4315d`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**, all ordered and timestamp-unique, zero interval gaps and zero invalid OHLC. Cross-timeframe reconstruction reports 1,299 complete 30m groups and 649 complete 1h groups, one partial boundary in each and zero mismatches. Historical-only archive remains excluded from forward observations.

Classic Macro-Off #620: 15m bull/bear **0/6**, 30m **1/5**, 1h **2/4**; all blocked by `NO_NEW_EMA_CROSS`. ADR14 **2,222.93 USDC**, utilization **69.82%**. No hypothetical entry or risk ladder. Original Pine parity remains unverified.

### Daily #49 actual JSON audit

Downloaded `btc-paper-audit-52672067425`, artifact **18206764068**, **2,517 B**. ZIP CRC and JSON parse passed; SHA-256 `f53fa55673e18b2aa3a81886aa00d5564c78bca54ba7347411cdfeff58d8bd5e` matched artifact metadata. JSON reports **4 read records**, **0 duplicate observations**. 24h coverage: 15m **4/96** (92 missing), 30m **4/48** (44 missing), 1h **4/24** (20 missing); internal gaps **67/32/15**, continuous coverage false on all frames. Ledger missing counts are **67/32/15**. Hypothetical candidates/open/closed/resolved/unresolved are all **0**; trades array empty. Illustrative one-way fee hypothesis is **7 bps per side**, not measured execution cost. All `performanceSufficient`, original Viprasol verification, profitability, Discord and automatic-trading flags remain false. Zero trades and sparse observations are not profitability evidence. No daily #50 artifact exists yet.

### Source and safety

Re-read main capture/daily workflows and `research/classic_macro_off.py` / `research/classic_decision.py`. Classic Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor remains separately gated by NQ1! provenance; experimental BTC-only Lab remains separate. No deterministic production source/test failure was established; no production strategy, workflow, schedule, Pages, source settings, credentials or trading permissions changed. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


# December 31, 2026 — 05:59 Manila connected GitHub audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Fresh Actions inventory was paginated across 22 pages: 2,141 unique workflow runs (769 schedule, 1,062 pull_request, 307 push, 2 workflow_dispatch). Fifteen historical failures were found, all non-scheduled (7 pull_request, 8 push); no scheduled failure was found. Of scheduled main successes, 614 capture runs and 39 daily audits are present. The November 21 #44898036259 is a push smoke, not scheduled evidence; #44897289838 is the first genuine scheduled capture.

Latest capture #620 / 52811262804 is main/event=schedule/success, created 2026-12-30 18:17:25 UTC (Dec 31 02:17:25 Manila); no #621 was present at 05:59 Manila. #619→#620 was 441.03 minutes. The capture workflow cron remains `7,12,22,27,37,42,52,57 * * * *` UTC and best-effort; the 15-minute objective remains unmet.

Downloaded all four actual #620 archives and independently checked ZIP CRC, JSON parsing and SHA-256 against GitHub artifact metadata. Raw archive 152,486 B; historical-only 4,688 B; Liquidity Lab 728 B; compact evidence 916 B. Raw 15m/30m/1h closed candles are 2,600/1,300/650, ordered, timestamp-unique, gap-free and have zero invalid OHLCV/negative volume after numeric parsing. Macro-Off observations: 15m bull/bear 0/6, 30m 1/5, 1h 2/4; all blocked by NO_NEW_EMA_CROSS. ADR14 2,222.93 USDC; utilization 69.82%. No hypothetical trade generated.

Daily #49 / 52672067425 is a real main/event=schedule/success. Downloaded actual `btc-paper-audit-52672067425` JSON ZIP (2,517 B); CRC, JSON and SHA-256 verified. Four records, zero duplicates; 24h coverage 4/96 (15m), 4/48 (30m), 4/24 (1h); missing 92/44/20, internal gaps 67/32/15. Hypothetical candidates/open/closed/resolved 0/0/0/0. Illustrative cost 7 bps per side, not measured. Performance sufficiency, original Viprasol verification, profitability, Discord and automatic trading flags remain false. Zero trades and four observations are not profitability evidence. Daily #50 is scheduled for Dec 31 07:28 Manila and was not yet due at this cutoff.

Main source review confirms separate Classic Macro-Off EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R; Macro-On eight-factor and BTC-only experimental Lab remain distinct. Original Pine parity remains unverified. No reproducible production source/test failure was established; no production source, schedule, Pages, settings or permissions changed.

Important repository-state correction: current main versions of PROJECT_STATE.md, HANDOFF.md and research/VERIFICATION_STATUS.md still carry the Dec 8 checkpoint. PR #209 is open/unmerged and its live head remains `e7813b7bc7c6002886116ab07c40e402af674b9f`; prior chat claims of later documentation commits were not reflected in the current GitHub branch. This checkpoint is being committed to the existing PR branch. Exact-head CI must be checked after these documentation commits.


## December 31, 2026 — 06:59 Manila connected GitHub audit

Fresh Actions inventory: fetched the requested `actions/runs?per_page=100` endpoint and separately paginated all 8 pages of `event=schedule` (769 scheduled executions). On main, **614** successful scheduled `Capture BTC research candles` runs and **39** successful scheduled `BTC paper research daily audit` runs; 116 other scheduled runs. No scheduled failures. A separate status=failure inventory returned 15 historical failures, all non-scheduled (7 pull_request, 8 push). Push/pull_request are excluded from prospective evidence. November 21 #44898036259 remains a push smoke, not scheduled; #44897289838 is the first genuine scheduled capture.

Capture #620 / [52811262804](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52811262804) is the latest successful main/event=schedule capture, created 2026-12-30 18:17:25 UTC (Dec 31 02:17:25 Manila). No #621 was present by the 06:59 Manila cutoff. Across 613 intervals between 614 captures: min 27.13m, median 62.70m, P90 144.43m, P95 317.47m, max 641.50m; **613/613 exceed 15 minutes**, 350 exceed 60 minutes. Latest gaps #616→#617 303.30m, #617→#618 259.08m, #618→#619 461.25m, #619→#620 441.03m. Cron remains best-effort; exact missed cron slots are not claimed.

Downloaded all four actual #620 archives. All ZIP CRCs passed and JSON members parsed; computed archive SHA-256 matched GitHub artifact digests: raw 152,486 B / `980a196b3f6a6161678bc89b108e66e3ebb01787a23f029415968b278f15e794`; historical-only 4,688 B / `9cc33433e155c346376b60cc53145546c263a7289efc665aa3d92147f2696800`; Liquidity Lab 728 B / `140d7abf6062371b1e1bd3cf63b17dafae04a`; compact evidence 916 B / `143f639899e5dbae9f2d5811b80394c95ba76f9e6a6ea19fa17c03c9efa4315d`. Raw 15m/30m/1h counts 2,600/1,300/650; timestamp unique, ordered, zero interval gaps and zero invalid OHLCV/negative volume. Macro-Off #620: 15m bull/bear 0/6, 30m 1/5, 1h 2/4; all blocked by NO_NEW_EMA_CROSS. ADR14 2,222.93 USDC; utilization 69.82%; no hypothetical entry.

Latest actual daily audit remains #49 / [52672067425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52672067425); #50 is not yet due (cron 23:28 UTC / 07:28 Manila). Downloaded its actual 2,517 B `btc-paper-audit-52672067425` ZIP (artifact 18206764068); CRC and JSON passed; archive SHA-256 `f53fa55673e18b2aa3a81886aa00d5564c78bca54ba7347411cdfeff58d8bd5e` matched GitHub metadata. JSON: 4 read records, 0 duplicate observations; 24h observed unique bars 4/96 (15m), 4/48 (30m), 4/24 (1h); missing 92/44/20, internal gaps 67/32/15; continuous coverage false. Hypothetical candidates/open/closed/resolved/unresolved 0; trades array empty. Illustrative cost 7 bps per side, not measured. Performance sufficiency, original Viprasol verification, profitability, Discord and automatic trading flags all false. Four observations and zero trades are not profitability evidence.

Main source review: capture cron is `7,12,22,27,37,42,52,57 * * * *`; daily audit cron is `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor provenance-gated path and BTC-only experimental Lab remain separate. Original Pine parity remains unverified. No reproducible deterministic source/test failure found; no production code, cron, Pages, settings or permissions changed.

Repository/CI correction: production main is still `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; main project docs still carry the Dec 8 checkpoint. PR #209 is open/unmerged; the audit documentation commits advanced its head. [CI #1337 / 52848766420](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52848766420) passed for the preceding PR head `6e3164f2bcd9087e76f6aab034e6faa84e9b9392` (pull_request, not schedule). No exact-head CI for the current documentation head was returned at cutoff. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


---

# December 31, 2026 — 08:59 Manila autonomous audit

Fresh check of the Actions API (`GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100`) reports **2,147** total executions. The latest 100 returned runs include successful main/event=schedule capture #621 / run **52864688197** (07:46:03 Manila), but no capture #622 and no daily audit #50. The latest daily run remains #49 / **52672067425**, successful main/event=schedule. This is a latest-100 observation, not a new all-pages inventory.

## Consequential schedule delay

The daily workflow's source cron is `28 23 * * *` UTC (07:28 Manila). At the 08:59:51 Manila cutoff, daily #50 was **91m51s past its nominal schedule** and was not present in the Actions run listing or latest artifact listing. Classify this as **not observed / delayed**, not a confirmed failed run; no run exists from which to infer a workflow conclusion. The previous daily #49 was also created at 03:34:40 UTC (11:34:40 Manila), roughly 4h06m after its nominal 23:28 UTC schedule on the preceding day, indicating recurring schedule lateness worth investigating.

Capture #621 is 73m48s old at this cutoff; #622 is not observed. The #620→#621 scheduled interval was **328.63 minutes (5h28m38s)**. The 15-minute prospective collection objective remains unmet. Capture #621's run metadata and four artifact metadata records are present; this pass did not download binary archives, so it does not add a new independent CRC/SHA recomputation. The prior 07:59 checkpoint records the actual archive verification.

## Provenance and safety

The November 21 #44898036259 push smoke remains excluded from schedule counts; #44897289838 remains the first genuine scheduled capture. Current main is `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. The capture and daily workflows remain read-only. Macro-Off EMA9/21, 7 factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R are unchanged; Macro-On eight-factor and experimental Lab remain separate. Original Viprasol parity and profitability remain unverified. No production source, cron, Pages, secrets, Discord alerts, wallet orders or trading permissions changed.

PR #209 remains open/unmerged on `audit/2026-12-20-capture576-daily39`. CI #1341 passed for the preceding head `bba02fc48a830d5a117ca406155a7359b77c90f7`; the documentation updates below require a new exact-head CI run.

---
# December 31, 2026 — 10:59 Manila autonomous audit

Fresh connected-GitHub audit: all **770** schedule-event executions were paginated and deduplicated from the Actions endpoint. All 770 are completed successes; **0 scheduled failures**. This includes other scheduled research workflows. The inventory contains **615** successful main/event=schedule Capture BTC research candles runs. Capture #621 / run [52864688197](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52864688197) is latest; no #622. Across 614 intervals: min **27.13m**, median **62.77m**, P90 **144.43m**, P95 **317.47m**, max **641.50m**; **614/614** exceed 15m and **351/614** exceed 60m. Recent gaps: #614→#615 **443.22m**, #615→#616 **474.70m**, #616→#617 **303.30m**, #617→#618 **259.08m**, #618→#619 **461.25m**, #619→#620 **441.03m**, #620→#621 **328.63m**. Cron remains best-effort, not a 15-minute service.

## Capture #621 binary verification

Downloaded all four actual archives. ZIP CRC passed, JSON parsed, and computed archive SHA-256 matched GitHub artifact digests:
- Raw candles artifact **18287873687**, 152,524 B, SHA-256 e631084a269a10da683fd6739c7ff2199291ee1833758c3a4a7f3bba64318ccb.
- Historical-only artifact **18287901933**, 4,695 B, SHA-256 8eec9a94a86cc0c095c18b326209a81ecc3ce153888b373da9705319cc0616b1.
- Liquidity Lab artifact **18288162647**, 736 B, SHA-256 7e10ec8f9cec7c05a56d36cd1bd0dbc95e3bee6d327eb49976c2faba5fbaea2e.
- Compact evidence artifact **18287587811**, 968 B, SHA-256 d4e5f58b3f038fff830d265255de50d6ad47a4151419287e3239b00c740483bc.

Raw closed candle counts 15m/30m/1h **2,600/1,300/650**; zero duplicate timestamps, interval gaps or invalid OHLCV. Cross-timeframe reconstruction has **1,299** complete 30m groups and **649** complete 1h groups, one partial boundary each, zero mismatches. Macro-Off bull/bear scores: 15m **7/0**, 30m **6/0**, 1h **6/0**. All candidates blocked (outside EU/US session, ADR exhausted, no new EMA cross). ADR14 **2,222.93 USDC**; utilization **112.24% / 104.23% / 104.23%**. No trade or risk ladder generated. Historical archive is flagged historical-only and excluded from forward evidence.

## Daily audit #50 and latest actual JSON

The complete schedule inventory includes **39** successful main/event=schedule BTC paper research daily audit executions (#7–#49, excluding push-triggered numbering gaps). Latest remains #49 / [52672067425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52672067425); #50 is absent. Source cron is 28 23 * * * UTC (07:28 Manila); at 10:59:52 Manila it is **3h31m52s overdue**. This is **not observed/delayed**, not a confirmed failed run. No scheduled workflow failures appeared in the complete 770-run schedule inventory.

Downloaded #49 actual artifact **18206764068**, 2,517 B. ZIP CRC and JSON parsing passed; SHA-256 f53fa55673e18b2aa3a81886aa00d5564c78bca54ba7347411cdfeff58d8bd5e matches GitHub metadata. Four records, zero duplicate observations. 24h coverage: 15m **4/96** (92 missing; 67 internal gaps), 30m **4/48** (44 missing; 32 internal gaps), 1h **4/24** (20 missing; 15 internal gaps). Hypothetical candidates/open/closed/resolved **0/0/0/0**. Illustrative cost **7 bps per side**, not measured execution. performanceSufficient=false all timeframes; original Viprasol, profitability, Discord and automatic trading flags false. Zero trades and sparse observations are not profitability evidence.

## Source, PR and safety

Main remains 759bf4d563b9e8b079cff65b416ad4d3a75213e1; both capture and daily workflow YAMLs were inspected. Capture cron 7,12,22,27,37,42,52,57 UTC and daily cron 28 23 UTC unchanged. Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. No reproducible deterministic source/test failure; no production code, cron, Pages, settings or permissions changed. Original Pine parity and profitability remain unverified. November 21 #44898036259 is push smoke only; #44897289838 is the first genuine scheduled capture.

PR #209 remains open/unmerged. Prior head fed7556be83939092ee2246bc9b3004ad8594cb1 has exact-head pull_request CI [#1342 / 52875086552](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52875086552) passed. New documentation commits require their own exact-head CI. Production main and Pages remain unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.

## December 31, 2026 — 11:59 Manila audit refresh

Fresh GitHub Actions API: total_count=2,153. The event=schedule filtered endpoint reports 774 scheduled runs; the latest 100 were inspected. Latest main/schedule capture is #622, run https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52897288877, created 2026-12-31 03:54:49 UTC / 11:54:49 Manila, successful. Latest daily audit is #50, run https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52896081020, created 03:44:47 UTC / 11:44:47 Manila, successful. This corrects the previous checkpoint that called #50 overdue/unobserved: it was present in the fresh API response. Its execution was delayed about 4h16m after the configured 23:28 UTC cron; the artifact says source runs may be delayed.

Capture #621→#622 gap is 248.77 minutes (4h08m46s). Capture #622 is only about five minutes old at this cutoff. Its four actual ZIPs were downloaded; ZIP CRC passed and calculated SHA-256 matched GitHub artifact metadata: raw candles artifact 18301533377, 152,496 B, SHA-256 43ee14b2a4529113196be86e3bc720f8c0ce2139c4a8119984b4a59c6e2fcdeb; historical-only 18300479608, 4,699 B, SHA-256 d3650cda240d499b398ed5cae31ff1475078c0af9c08bb7f134b1500f85947d4; compact evidence 18301642021, 935 B, SHA-256 99802644e4997be2fda6a03018b120b7cec2cf37098e970f3c3a45e3ace8e08a; Liquidity Lab 18301931632, 728 B, SHA-256 a2420742e063aeb5e8c09f87eaf9412b601196d4f017911eb1f8f55bb45042fb. Raw 15m/30m/1h bars 2,600/1,300/650, all unique and ordered, zero interval gaps and zero invalid OHLCV. Compact evidence has no new EMA crossover; 15m bull/bear 5/1, 30m 5/1, 1h 6/0; all blocked outside session and no new EMA cross. Classic Macro-Off source/Pine parity remains unverified.

Daily #50 actual artifact btc-paper-audit-52896081020, artifact 18301081999, 2,490 B, was downloaded and inspected. ZIP CRC passed; JSON parsed; SHA-256 4a5cfd079798443935625732555eb496bec42f430510d305ed7871b94c91e658 matches metadata. It contains 3 read records, 0 duplicate observations. 24h expected/observed/missing: 15m 96/3/93 (3.125% coverage), 30m 48/3/45 (6.25%), 1h 24/3/21 (12.5%). Internal missing: 50/24/11; leading missing 28/13/6; trailing missing 15/8/4. No hypothetical candidates, open trades, closed trades or resolved trades. Illustrative one-way cost is 7 bps per side, not measured execution. performanceSufficient=false on every timeframe; originalViprasolVerified, profitableStrategyVerified, profitabilityClaimAllowed, discordEligible and automaticTrading all false. The 24h audit cutoff is 03:44:58 UTC and therefore excludes capture #622 at 03:54:49 UTC. Sparse observations and zero trades are not profitability evidence.

A separate scheduled BTC prospective liquidity Lab ledger run #41, https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52896701108, initially failed at 03:50:09 UTC. Offline safety suite passed all 319 tests; failure occurred in the API artifact-list request due http.client.RemoteDisconnected: Remote end closed connection without response (transient transport failure), before ledger evidence upload. I retried only the failed job; attempt 2 was in progress at the 11:59 cutoff. This is a scheduled failure/retry in the separate experimental Lab workflow, not a capture or daily audit failure.

Current main remains 759bf4d563b9e8b079cff65b416ad4d3a75213e1. Capture cron 7,12,22,27,37,42,52,57 UTC and daily audit cron 28 23 UTC are unchanged. The most recent observed capture gap remains far beyond 15 minutes; no exact missed-slot count is claimed. #44898036259 remains a Nov 21 push smoke, not scheduled evidence; #44897289838 remains first genuine scheduled capture. Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R; Macro-On eight-factor and experimental Lab remain separate. No production code, cron, Pages, settings, secrets, Discord, wallet or trading permissions changed. No deterministic code defect established in the Lab failure; source change not justified for a remote disconnect. PR #209 remains open/unmerged; production main and Pages unchanged. No profitability claim.
## December 31, 2026 — post-retry verification

The scheduled Lab ledger run #41 retry (attempt 2) completed successfully. All nine job steps passed, including the previously failing artifact-list/ledger step and upload. The produced btc-liquidity-forward-ledger-52896701108 artifact (ID 18302056836, 847 B) was downloaded; ZIP CRC and JSON parsing passed; SHA-256 b1d44dcbff3d014936658e2e9e555ad1af947f03f6127ed18af8246d870a061e matched GitHub artifact metadata. Ledger contains 4 prospective records, 0 duplicate observed closes; unique observations 4/4/4 (15m/30m/1h), missing intermediate closes 65/31/14, candidate counts 0/0/0, resolved and unresolved 0/0 on all frames, empty trades. Hypothetical one-way costs reported at 0/7/15 bps; no measured fills. sourcePineParityVerified, independentForwardProfitable, Discord, automaticTrading and profitabilityClaimAllowed remain false. This confirms the original failure was transient RemoteDisconnected during GitHub artifact-list transport; no code change was warranted.

PR #209 documentation head is e86074872dc3be584c157f31eb231c300a4b91c2 after the 11:59 updates to PROJECT_STATE.md and HANDOFF.md. Exact-head Verify research safety CI #1344 / run 52898081335 is queued (pull_request event); no pass is claimed yet. PR remains open/unmerged; production main remains 759bf4d563b9e8b079cff65b416ad4d3a75213e1.

## December 31, 2026 — 13:59 Manila connected-GitHub audit

Fresh audit cutoff: 2026-12-31 13:59 Manila (05:59 UTC). Re-read the four required main-branch documents and inspected current main/source. Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; PR #209 remains open/unmerged on `audit/2026-12-20-capture576-daily39`.

Actions pagination: the API reports 2,156 total runs. The connector returned 1,156 unique records across the 22 queried pages (1,000 on pages 1–10 and 156 on pages 11–22), so this is not represented as a complete 2,156-run history. Within those returned records, 616 successful main/event=schedule Capture BTC research candles runs were identified (#2 / first genuine scheduled #44897289838 through #622); 40 successful main/event=schedule BTC paper research daily audit runs were identified (#7–#50). No non-success scheduled executions of either target workflow were found in the returned records. Push and pull_request events remain excluded. November 21 #44898036259 remains a push smoke with only two observations, not scheduled evidence.

Latest capture #622 / 52897288877 is main/event=schedule/success, created 2026-12-31 03:54:49 UTC (11:54:49 Manila). No #623 appeared in the latest 100 Actions response by 13:59 Manila. Recent scheduled capture gaps: #618→#619 461.25m; #619→#620 441.03m; #620→#621 328.63m; #621→#622 248.77m. Every interval in the previously verified full capture series exceeded 15 minutes; the target remains unmet. This audit does not claim the latest 100 alone proves full history.

Downloaded the actual four #622 archives (raw candles artifact 18301533377, historical-only 18300479608, compact evidence 18301642021, Liquidity Lab 18301931632) and daily #50 JSON archive (artifact 18301081999). All five ZIP CRC checks passed; all JSON parsed; computed archive SHA-256 matched GitHub artifact metadata. Raw 15m/30m/1h arrays contain 2,600/1,300/650 bars, respectively, each ordered with zero duplicate timestamps, zero interval gaps and zero invalid OHLCV/negative volume after numeric parsing. Historical-only data remains excluded from forward evidence.

Daily #50 / run 52896081020 is a genuine main/event=schedule success created 2026-12-31 03:44:47 UTC (11:44:47 Manila), delayed relative to 07:28 Manila cron. Its actual JSON covers 2026-12-30 03:44:58.213Z through 2026-12-31 03:44:58.213Z: 3 records, 0 duplicate observations; 15m/30m/1h observed 3/3/3, missing 93/45/21, coverage 3.125%/6.25%/12.5%; internal gaps 50/24/11; leading gaps 28/13/6; trailing gaps 15/8/4. Candidates/open/closed/resolved/unresolved are all zero. Illustrative one-way cost assumption 7 bps per side, not measured execution. All performanceSufficient flags, originalViprasolVerified, discordEligible, automaticTrading, profitableStrategyVerified and profitabilityClaimAllowed remain false. Three observations and zero trades do not establish profitability. The daily window ended before capture #622, so #622 is not included in #50.

Main workflows remain read-only: capture cron `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. Original Pine parity remains unverified, including VWAP/session, HTF RSI merge, DMI/ADX initialization and ATR warmup. No deterministic production defect was established; no production source, schedule, Pages, strategy setting or permissions changed.

Exact-head PR CI #1346 / run 52905431036 passed for head `1f034a197cc450dcd049e72ccd711b7002a8ede5` (pull_request event; not scheduled research evidence). Documentation changes below are on the PR branch and require a new exact-head CI result. #209 remains open/unmerged; main and Pages unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


# December 31, 2026 — 14:59 Manila audit refresh

Fresh GitHub Actions query: `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100` reports 2,157 total executions. The event=schedule filtered endpoint reports 774 scheduled executions; its newest 100 were inspected. The newest page contains no failed scheduled executions. This is not a full 774-run reconciliation, so no all-history failure count is asserted here. Push and pull_request events are excluded from scheduled evidence.

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Current PR #209 head is `8bfb846cef4fb3aac1d56531567660931ba128d9`. Exact-head research-safety CI #1347 / run 52912638799 completed successfully as event=pull_request; syntax check, offline market-data/parity tests, and confirmation that no live alert workflow exists all passed. This CI is not scheduled research evidence. PR #209 remains open/unmerged; production main and Pages remain unchanged.

Capture #622 / run 52897288877 is a genuine main/event=schedule success created 2026-12-31 03:54:49 UTC (11:54:49 Manila). At 14:59 Manila it was about 3h05m old; no #623 was present in the latest schedule page. Prior capture creation gaps: #619→#620 441.03m, #620→#621 328.63m, #621→#622 248.77m. The 15-minute target remains unmet. Do not infer exact missed cron slots from creation gaps.

Downloaded actual #622 artifacts: raw candles ID 18301533377 (152,496 B, SHA-256 `43ee14b2a4529113196be86e3bc720f8c0ce2139c4a8119984b4a59c6e2fcdeb`); historical-only ID 18300479608 (4,699 B, `d3650cda240d499b398ed5cae31ff1475078c0af9c08bb7f134b1500f85947d4`); compact evidence ID 18301642021 (935 B, `99802644e4997be2fda6a03018b120b7cec2cf37098e970f3c3a45e3ace8e08a`); Liquidity Lab ID 18301931632 (728 B, `a2420742e063aeb5e8c09f87eaf9412b601196d4f017911eb1f8f55bb45042fb`). All five inspected ZIPs (these four plus daily #50 below) passed CRC and JSON parsing; computed SHA-256 matched GitHub artifact metadata. Raw 15m/30m/1h counts 2,600/1,300/650, with zero duplicate timestamps, out-of-order timestamps, interval gaps or invalid OHLCV. Cross-timeframe reconstruction: 30m 1,299 complete groups plus one partial/nonoverlap, 1h 649 complete plus one partial/nonoverlap; zero mismatches.

Classic Macro-Off #622 remains blocked on all timeframes by OUTSIDE_EU_US_SESSION and NO_NEW_EMA_CROSS. Bull scores 5/7, 5/7, 6/7; bear scores 1/7, 1/7, 0/7. ADR14 2,206.36 USDC, utilization 81.67%. No hypothetical direction or risk ladder. Macro-On's eight-factor result remains separately blocked by unverified NQ1! provenance; BTC-only Lab remains separate and experimental.

Daily #50 / run 52896081020 is a genuine main/event=schedule success created 2026-12-31 03:44:47 UTC. Its actual JSON artifact ID 18301081999, 2,490 B, SHA-256 `4a5cfd079798443935625732555eb496bec42f430510d305ed7871b94c91e658`; ZIP CRC and JSON parse passed and hash matched GitHub metadata. Window: 2026-12-30 03:44:58.213Z through 2026-12-31 03:44:58.213Z. Three records, zero duplicate observations; 15m/30m/1h unique observations 3/3/3, missing 93/45/21, coverage 3.125%/6.25%/12.5%; internal gaps 50/24/11, leading gaps 28/13/6, trailing gaps 15/8/4. Candidates/open/closed/resolved/unresolved all zero. Illustrative cost 7 bps per side, not measured execution. All performanceSufficient and profitability/source-verification/Discord/automatic-trading flags remain false. The audit window ends before capture #622, so #622 is not included in daily #50. Three records and zero trades are not profitability evidence.

No reproducible production code/test failure was established. No source, schedule, Pages, settings, secrets, Discord permissions or wallet permissions changed. Classic Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R; Macro-On eight-factor and Lab remain separate. Original Pine parity and profitability remain unverified. Next: verify #623, inspect the next scheduled daily audit when due, and investigate the recurring multi-hour scheduling delays. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


# December 31, 2026 — 16:00 Manila audit refresh

Fresh request to `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100` reports **2,158 total executions** and returned the newest 100: **78 pull_request, 22 schedule**, all 100 completed successfully. This is one latest-page snapshot, not a complete all-history reconciliation. No failure appears in this page. Push/pull_request runs are not counted as scheduled research evidence.

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. PR #209 remains open/unmerged at head `67da89de59f09f5a6e8ce92be68b01fd7250ec45`. Exact-head research-safety CI #1348 / run 52920074635 completed successfully as event=pull_request; syntax, offline market-data/parity tests and the no-live-alert workflow check all passed. This is CI evidence, not a scheduled capture.

## Latest capture remains #622; no #623

[Capture #622 / run 52897288877](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52897288877) is a main/event=schedule success created 2026-12-31 03:54:49 UTC (11:54:49 Manila). At 16:00 Manila it is 4h05m old; no #623 appears in the latest Actions page. Recent creation gaps remain #619→#620 **441.03m**, #620→#621 **328.63m**, #621→#622 **248.77m**. Capture cron remains best-effort `7,12,22,27,37,42,52,57 * * * *` UTC; the 15-minute collection target is unmet. These gaps do not identify exact missed cron slots.

Downloaded all four actual #622 archives again. ZIP CRC passed, JSON members parsed, and calculated SHA-256 matched GitHub metadata:
- Raw candles artifact 18301533377, 152,496 B, `43ee14b2a4529113196be86e3bc720f8c0ce2139c4a8119984b4a59c6e2fcdeb`.
- Historical-only artifact 18300479608, 4,699 B, `d3650cda240d499b398ed5cae31ff1475078c0af9c08bb7f134b1500f85947d4`.
- Compact evidence artifact 18301642021, 935 B, `99802644e4997be2fda6a03018b120b7cec2cf37098e970f3c3a45e3ace8e08a`.
- Liquidity Lab artifact 18301931632, 728 B, `a2420742e063aeb5e8c09f87eaf9412b601196d4f017911eb1f8f55bb45042fb`.

Raw 15m/30m/1h bars: **2,600/1,300/650**; independent checks found zero duplicate timestamps, out-of-order timestamps, interval gaps or invalid OHLCV. Historical-only archive contains 96/48/24 bars and explicitly sets `historicalOnly=true`, `recoveredCandlesAreForwardObservations=false`; it is excluded from prospective evidence. Classic Macro-Off scores 15m/30m/1h bull **5/7, 5/7, 6/7**, bear **1/7, 1/7, 0/7**; no new EMA9/21 cross, all blocked by outside-session/no-new-cross. ADR14 **2,206.36 USDC**, utilization **81.67%**. No hypothetical direction or risk ladder. Macro-On eight-factor and BTC-only Lab remain separate.

## Latest daily audit #50

[Daily #50 / run 52896081020](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52896081020) is a genuine main/event=schedule success, created 2026-12-31 03:44:47 UTC (11:44:47 Manila), delayed about 4h17m after 07:28 Manila. The next daily schedule is tomorrow 07:28 Manila; #51 is not overdue at this cutoff.

Downloaded actual `btc-paper-audit-52896081020`, artifact 18301081999, 2,490 B; ZIP CRC and JSON passed; SHA-256 matched GitHub digest `4a5cfd079798443935625732555eb496bec42f430510d305ed7871b94c91e658`.
- 3 read records, 0 duplicate observations.
- 24h coverage: 15m **3/96** (93 missing, 3.125%); 30m **3/48** (45 missing, 6.25%); 1h **3/24** (21 missing, 12.5%).
- Internal gaps **50/24/11**, leading gaps **28/13/6**, trailing gaps **15/8/4**.
- Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**.
- Illustrative one-way cost hypothesis **7 bps per side**, not measured execution.
- All performance-sufficiency, original parity, profitability, Discord and automatic-trading flags remain false. Zero trades and three observations are not profitability evidence.

## Source and safety

Main capture and daily workflow YAML plus `research/classic_macro_off.py` and `research/classic_decision.py` were inspected. Classic Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental Lab remain distinct. No deterministic production code/test defect was established; no source, cron, Pages, strategy settings, secrets or permissions changed. Original Pine parity and profitability remain unverified. No paid feeds, live Discord alerts, wallet orders or automatic trading.


## December 31, 2026 — 16:59 Manila autonomous QA follow-up

Fresh request to `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100` reports **2,159 total** and returns the latest 100 only. The latest 100 include PR CI #1349 success for head `b887e7aa433abbb29717eb12c695efe45eb29383`; this is **event=pull_request**, not a scheduled research run. Its nine job steps passed (syntax, offline market-data/parity tests, and no-live-alert workflow check). [CI #1349](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52927813071).

Latest main/event=schedule target runs remain capture **#622 / 52897288877** (2026-12-31 03:54:49 UTC) and daily audit **#50 / 52896081020** (03:44:47 UTC). No #623 or daily #51 appears in the returned latest 100. #622 is now about **6h05m old** at this cutoff. Recent capture gaps remain #619→#620 **441.03m**, #620→#621 **328.63m**, #621→#622 **248.77m**. The 15-minute objective is unmet; this is a best-effort GitHub schedule and exact missed cron slots are not inferred from run gaps.

Downloaded all five actual ZIP artifacts again. ZIP CRC passed, JSON parsed, and local SHA-256 matched GitHub metadata: raw candles artifact **18301533377** (152,496 B; `43ee14b2a4529113196be86e3bc720f8c0ce2139c4a8119984b4a59c6e2fcdeb`); historical-only **18300479608** (4,699 B; `d3650cda240d499b398ed5cae31ff1475078c0af9c08bb7f134b1500f85947d4`); compact evidence **18301642021** (935 B; `99802644e4997be2fda6a03018b120b7cec2cf37098e970f3c3a45e3ace8e08a`); Liquidity Lab **18301931632** (728 B; `a2420742e063aeb5e8c09f87eaf9412b601196d4f017911eb1f8f55bb45042fb`); daily audit **18301081999** (2,490 B; `4a5cfd079798443935625732555eb496bec42f430510d305ed7871b94c91e658`).

Raw closed candles independently rechecked: 15m/30m/1h **2,600/1,300/650**, ordered unique timestamps, **zero duplicates, zero interval gaps, zero invalid OHLCV**. Compact evidence capture timestamp **2026-12-31T03:55:00.488Z**. Classic Macro-Off: 15m bull/bear **5/7, 1/7**; 30m **5/7, 1/7**; 1h **6/7, 0/7**. No new EMA crossover; all blocked by outside-session and no-new-crossover. ADR14 **2,206.36 USDC**, utilization **81.67%**. No hypothetical trade.

Daily #50 artifact `btc-paper-audit-52896081020`: **3 read records, 0 duplicate observations**; expected/observed/missing 15m **96/3/93**, 30m **48/3/45**, 1h **24/3/21**. Internal missing 50/24/11; leading 28/13/6; trailing 15/8/4. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**. Illustrative cost **7 bps per side**, not measured execution. All `performanceSufficient`, original Viprasol, profitability, Discord and automatic-trading flags false. Its audit window ended **03:44:58Z**, before #622 at 03:54:49Z; it correctly contains only #619–#621. No profitability inference is warranted.

Main source inspected: capture workflow cron `7,12,22,27,37,42,52,57 * * * *`, daily audit cron `28 23 * * *` UTC; read-only permissions. `classic_macro_off.py` preserves EMA9/21, seven factors, effective threshold capped at 7, ADR14 and ATR14 risk ladder; `classic_decision.py` retains separate eight-factor Macro-On provenance gate. No reproducible production defect found, so no code or schedule mutation made. Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; PR #209 remains open/unmerged. Historical push smoke #44898036259 is not scheduled evidence; first scheduled capture remains #44897289838.


# December 31, 2026 — 17:59 Manila connected-GitHub audit

Fresh API inventory: `GET /actions/runs?per_page=100` reports **2,160** total executions. The newest scheduled-event page still shows capture **#622** (run **52897288877**) as the latest successful scheduled capture; no #623 is present by 17:59 Manila. Daily audit **#50** (run **52896081020**) remains the latest actual scheduled daily audit; #51 is not due until 2027-01-01 07:28 Manila. Recent capture gaps #619→#620 **441.03 min**, #620→#621 **328.63 min**, #621→#622 **248.77 min**. Do not count PR/push runs as scheduled capture evidence.

Downloaded the actual #622 raw candle archive (artifact **18301533377**, 152,496 B) and daily #50 JSON archive (artifact **18301081999**, 2,490 B). ZIP CRC passed for both; SHA-256 matched GitHub artifact digests: raw **43ee14b2a4529113196be86e3bc720f8c0ce2139c4a8119984b4a59c6e2fcdeb**, daily **4a5cfd079798443935625732555eb496bec42f430510d305ed7871b94c91e658**. Raw JSON contains 2,600/1,300/650 closed 15m/30m/1h bars; timestamps ordered and unique, zero internal interval gaps, zero invalid OHLCV. Raw archive includes forward observation, research candidates, historical-only archive, and separate BTC Lab evidence; historical-only data is not treated as forward evidence.

Daily #50 JSON independently inspected: **3 records**, **0 duplicates**; unique bars 15m/30m/1h **3/3/3**; missing **50/24/11** (internal gaps same); candidates/open/closed/resolved/unresolved **0/0/0/0/0**. Illustrative one-way fee hypothesis **7 bps per side**, not measured. `performanceSufficient`, original Viprasol, profitability, Discord, and automatic trading flags are false. Audit window ends **03:44:58Z**, before #622 at **03:54:49Z**; it correctly excludes #622. The post-rollout 24h pilot reports only 3 scheduled successful captures, 3 with verifiable forward artifacts, and coverage **3/96 (3.125%)**, **3/48 (6.25%)**, **3/24 (12.5%)**. Exact missed cron slots are not verified. Three observations and zero trades are not profitability evidence.

New CI **#1350**, run **52935852458**, is a successful **pull_request** event for exact PR #209 head **1bf0ec90babeaaad083d9685caef4c35c46eecf5**. Its offline-tests job passed syntax, offline market-data/parity tests, and no-live-alert workflow check. PR #209 remains open/unmerged; base main remains **759bf4d563b9e8b079cff65b416ad4d3a75213e1**. Production source and workflow schedules remain unchanged. Classic Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R; Macro-On eight-factor and experimental BTC Lab remain separate. No reproducible production code defect was established. Historical push smoke #44898036259 remains excluded from schedule counts; #44897289838 remains the first genuine scheduled capture.

Next: investigate repeated multi-hour scheduled gaps; verify #623 and its artifacts when available; verify daily #51 after its actual schedule; continue independent Pine parity. No profitability claim, live alerts, wallet orders, paid feed, or automatic trading authorized.


# December 31, 2026 — 18:59 Manila connected GitHub audit

Production `main` remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; PR #209 remains open/unmerged at head `1d6c04a2fd63e5fc94b70f5ce3884bc678bd0a89`. Main's four required project documents were read; they remain at the December 8 checkpoint. The PR branch contains the newer December 31 audit records.

The fresh Actions API reports 2,161 total runs. The latest 100 contains 78 pull_request and 22 schedule events, all successful. Eight pages (800 unique returned records) were examined: 554 pull_request, 246 schedule, no failed scheduled runs in that returned set. This is not a complete 2,161-run history reconciliation. Within those 800 records, 171 successful main/event=schedule capture runs were identified; all 170 consecutive intervals exceeded 15 minutes (min 27.13m, median 81.33m, max 641.50m). Latest remains capture #622 / 52897288877 at 2026-12-31 03:54:49 UTC (11:54:49 Manila); #623 is absent at 18:59 Manila. The 15-minute collection target remains unmet. The daily workflow's latest genuine scheduled run is #50 / 52896081020 at 03:44:47 UTC; #51 has not run yet and is not due until the next daily cron.

Downloaded and independently checked actual archives: capture #622 raw candle ZIP (artifact 18301533377, 152,496 bytes, SHA-256 `43ee14b2a4529113196be86e3bc720f8c0ce2139c4a8119984b4a59c6e2fcdeb`, CRC passed) and daily #50 JSON ZIP (artifact 18301081999, 2,490 bytes, SHA-256 `4a5cfd079798443935625732555eb496bec42f430510d305ed7871b94c91e658`, CRC passed). Capture #622 has 2,600/1,300/650 closed 15m/30m/1h candles; each timeframe has unique ordered timestamps, no internal interval gaps, and no invalid OHLCV. Macro-Off scores were 5/7, 5/7, 6/7 bullish; no new EMA9/21 crossover and session gate blocked all candidates. ADR14 2,206.36 USDC; utilization 81.67%. No hypothetical direction or ladder.

Daily #50 JSON: 3 read records, 0 duplicate observations, unique bars 3/3/3; missing bars 93/45/21 of 96/48/24 expected; internal gaps 50/24/11. Candidates/open/closed/resolved/unresolved = 0. Fee hypothesis 7 bps per side, illustrative only. All performance sufficiency and profitability/source-verification/Discord/automatic-trading flags remain false. Its 24h collection window ended before capture #622. Additional daily artifacts #49 and #48 were downloaded and verified: #49 SHA-256 `f53fa55673e18b2aa3a81886aa00d5564c78bca54ba7347411cdfeff58d8bd5e`, 4 records, 0 duplicates, missing 67/32/15; #48 SHA-256 `d20d4322687ae46cc06f59d710995822f6407b6c18f89170205908d9394bf9a5`, 3 records, 0 duplicates, missing 69/34/16. Both have zero hypothetical candidates/resolved trades and all sufficiency/profitability flags false.

CI #1351 / 52944230009 passed for the exact prior PR head `1d6c04a2fd63e5fc94b70f5ce3884bc678bd0a89` (pull_request event, not scheduled research). No newer source or reproducible test defect was established. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily cron remains `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R; Macro-On eight-factor and BTC-only Lab remain separate. Original Pine parity and profitability remain unverified. No production source, schedule, Pages, settings, secrets, Discord, wallet or automatic-trading permissions changed.


# December 31, 2026 — 19:59 Manila connected GitHub audit: scheduled capture #623

Audit cutoff 2026-12-31 19:59:57 Manila (11:59:57 UTC). Re-read the four required documents from production main before inspecting source and Actions. Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; the four main-branch docs are still on the older Dec 8 checkpoint. PR #209 remains open/unmerged; its current head is `a2f03fc0d7c499275dc3b08408d0b191ec81f162`. Exact-head CI [#1352 / 52952611941](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52952611941) passed on a pull_request event; it is not scheduled research.

## Actions and cadence

The required unfiltered Actions endpoint reports **2,163 total runs**. A separate `event=schedule&per_page=100` request returned 100 of **775** scheduled runs; no failed completed run appeared in that latest 100. This is a bounded latest-page result, not a full historical failure reconciliation. Latest 100 unfiltered records likewise include PR and scheduled runs; event provenance is kept separate.

Capture #623 [run 52959700258](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52959700258) is a genuine **main/event=schedule/success** execution created **2026-12-31 11:52:40 UTC / 19:52:40 Manila**. Its single capture job completed successfully; code compilation, unit tests, public candle collection, seven-factor evaluation, compact paper evidence, separate liquidity Lab evidence, historical-only archive and all four artifact uploads passed. Capture #622 was created 03:54:49 UTC / 11:54:49 Manila. The #622→#623 run-creation gap is **477m51s (7h57m51s)**. The 15-minute objective remains unmet; this is a run-creation gap, not proof of exact missed cron slots. The current capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC.

The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push-triggered smoke, not scheduled evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture. Push/pull_request/workflow_dispatch runs are not counted as scheduled capture success.

## Capture #623 actual archives

All four artifact ZIPs were downloaded, ZIP CRC-tested, JSON-parsed and SHA-256 compared with GitHub artifact metadata. All four passed:
- Raw candles `btc-research-candles-52959700258`, artifact **18327119871**, **152,578 B**, SHA-256 `b6898d40f6e82895b55f066ecfbdc240cfe8a786979af132c6114b2f4d60084b`.
- Historical-only `btc-historical-candles-52959700258`, artifact **18328385672**, **4,752 B**, SHA-256 `5a98b0c1d9445767fa1e54e142a583f57cead4f69386423095ede60f2597e94e`.
- Compact Classic evidence `btc-paper-evidence-52959700258`, artifact **18326998498**, **947 B**, SHA-256 `016d2ddc3d1444dd4c58b846bd5b41f60a6d6a79fac46cfe92438a32d91a8233`.
- Liquidity Lab `btc-liquidity-forward-52959700258`, artifact **18326998496**, **730 B**, SHA-256 `4d07fb438b812c41eeeefa3dc739f8cc5944e595215e5f8585970484bd34033b`.

Raw closed bars 15m/30m/1h: **2,600/1,300/650**. Independent validation found zero duplicate timestamps, out-of-order timestamps, interval gaps or invalid OHLCV/negative volume in each timeframe. Historical archive is explicitly `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`; it is not prospective evidence.

Classic Macro-Off evidence at #623: 15m raw EMA9/21 crossover **LONG**, bull/bear **4/7 and 1/7**, below 5/7 threshold and blocked by `INSUFFICIENT_CONFLUENCE`; no hypothetical direction or risk ladder. 30m and 1h have no new EMA crossover (bull/bear 4/7 and 2/7). ADR14 **2,206.3571 USDC**, utilization **81.6731%**. Original source parity remains false. Macro-On eight-factor and experimental BTC-only Lab remain separate.

## Daily paper audit #50

Latest genuine main/event=schedule daily audit remains [#50 / 52896081020](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52896081020). #51 is not due at this cutoff; daily cron is `28 23 * * *` UTC (07:28 Manila). Its actual `btc-paper-audit-52896081020` ZIP, artifact **18301081999**, **2,490 B**, was downloaded; CRC passed, JSON parsed and SHA-256 `4a5cfd079798443935625732555eb496bec42f430510d305ed7871b94c91e658` matched metadata.

JSON: **3 read records**, **0 duplicate observations**. Ledger missing counts 15m/30m/1h **50/24/11**. Separate 24h coverage: observed **3/96, 3/48, 3/24**; unobserved **93/45/21**; internal gaps **50/24/11**; leading gaps **28/13/6**; trailing gaps **15/8/4**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; trades array empty. Illustrative cost hypothesis **7 bps one-way per side**, not measured execution. All `performanceSufficient` flags false; `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified` and `profitabilityClaimAllowed` false. The daily artifact window ended at 03:44:58 UTC, before capture #623, so it does not include #623. Its schedule-health subsection saw only three runs in its own preceding 24h window and explicitly says exact missed cron slots are not verified. Three observations/zero trades are not profitability evidence.

## Source and safety

Main capture workflow and `research/classic_macro_off.py` were inspected. Classic Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5, targets 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. No reproducible source/test failure was found; no production code, cron, Pages, source settings, permissions or secrets changed. No paid feeds, live Discord alerts, wallet orders or automatic trading.

# December 31, 2026 — 21:59 Manila connected-GitHub checkpoint

Fresh Actions API inventory: **2,166 total workflow runs**. The separate `event=schedule&per_page=100` endpoint reports **776** total scheduled runs; latest returned 100 include **0 failed completed runs** (bounded latest-page result, not full historical failure reconciliation). Latest unfiltered 100 include PR and scheduled events; event provenance remains separate. Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. PR #209 remains open/unmerged at head `87c84d6228e8d0d2e51db705e412d06616fe9c8c`.

The newest genuine main/event=schedule capture remains [#623 / 52959700258](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52959700258), created 2026-12-31 11:52:40 UTC / 19:52:40 Manila. At 21:59 Manila it is about **127 minutes old**; no #624 is present in the latest Actions inventory or latest 100 scheduled runs. The #622→#623 run-creation gap was **477.85 minutes**. Recent preceding gaps #618→#619 through #622→#623 were 461.25, 441.03, 328.63, 248.77 and 477.85 minutes. The 15-minute objective remains unmet; these are observed run-creation gaps, not proof of exact missed cron slots. Current capture cron is `7,12,22,27,37,42,52,57 * * * *` UTC.

Capture #623's four actual ZIPs remain independently verified: ZIP CRC and JSON parsing passed; SHA-256 matched GitHub artifact metadata. Raw candle artifact **18327119871** (152,578 B; `b6898d40f6e82895b55f066ecfbdc240cfe8a786979af132c6114b2f4d60084b`), historical-only **18328385672** (4,752 B; `5a98b0c1d9445767fa1e54e142a583f57cead4f69386423095ede60f2597e94e`), Classic evidence **18326998498** (947 B; `016d2ddc3d1444dd4c58b846bd5b41f60a6d6a79fac46cfe92438a32d91a8233`), Liquidity Lab **18326998496** (730 B; `4d07fb438b812c41eeeefa3dc739f8cc5944e595215e5f8585970484bd34033b`). Raw 15m/30m/1h closed bars **2,600/1,300/650**, zero duplicates, ordering errors, interval gaps or invalid OHLCV. #623 forward Classic evidence: 15m EMA9/21 raw LONG but bull/bear 4/7 and 1/7, blocked by `INSUFFICIENT_CONFLUENCE`; 30m/1h no new crossover, bull/bear 4/7 and 2/7. ADR14 **2,206.3571 USDC**, utilization **81.6731%**. No hypothetical entry or risk ladder; original Pine parity remains false.

Latest genuine scheduled daily audit remains [#50 / 52896081020](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52896081020); #51 is not yet due (cron 23:28 UTC / 07:28 Manila). Actual artifact **18301081999**, 2,490 B, CRC/JSON/SHA-256 passed (`4a5cfd079798443935625732555eb496bec42f430510d305ed7871b94c91e658`). It read **3** records, **0** duplicates; 24h observed 15m/30m/1h **3/3/3** of **96/48/24**, unobserved **93/45/21**, internal gaps **50/24/11**. Hypothetical candidates/open/closed/resolved/unresolved all **0**. Illustrative fee hypothesis **7 bps per side**. All `performanceSufficient`, originalViprasol, Discord, automatic-trading and profitability flags remain false. Zero trades/three records are not profitability evidence. The artifact's cutoff precedes capture #623.

**New CI milestone:** [Research safety CI #1354 / 52969217513](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52969217513) passed on the exact PR head `87c84d6228e8d0d2e51db705e412d06616fe9c8c`. Its offline-tests job passed all nine steps: setup, syntax, offline market-data/parity tests, no-live-alert workflow check and cleanup. This is a `pull_request` CI success, not scheduled capture evidence.

Source review reconfirmed Classic Macro-Off EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. No reproducible production source/test defect found; no production code, cron, Pages, source settings, permissions or secrets changed. No paid feeds, live Discord alerts, wallet orders or automatic trading.


---

# December 31, 2026 — 22:00 Manila connected-GitHub audit refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. This checkpoint is documentation-only on PR #209 branch `audit/2026-12-20-capture576-daily39`; production source, workflows, Pages, strategy settings and permissions were not changed.

## Actions provenance and cadence

Fetched the requested all-runs endpoint: GitHub reports **2,167** total; latest 100 contain **77 pull_request + 23 schedule**, all successful. The separate latest-100 schedule filter reports **776 total schedule runs**, with the returned 100 all successful: 52 captures, 12 daily audits, and 36 other scheduled research runs. This is a bounded page, not full-history failure reconciliation. The latest pull_request page includes CI #1355, a successful research-safety run for exact PR head `0b094f757e559866c41ccc9b715247feb985acf0`; this is PR CI, not scheduled collection.

Latest genuine main/event=schedule capture remains [#623 / 52959700258](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52959700258), created 2026-12-31 11:52:40 UTC (19:52:40 Manila), on production SHA above. At the 22:00 Manila cutoff it was about **128 minutes old**; no #624 appeared in the latest Actions inventory. Recent run-creation gaps: #619→#620 **441.03m**, #620→#621 **328.63m**, #621→#622 **248.77m**, #622→#623 **477.85m**. The 15-minute objective remains unmet. GitHub schedule success does not mean a 15-minute service.

The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is event=push and its audit contains only **2** observations; it is a smoke, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine event=schedule capture and has no artifact. Push/pull_request/workflow_dispatch are excluded from prospective schedule counts.

## Actual #623 archive integrity

Downloaded and inspected the raw, compact Classic, and historical-only ZIPs. ZIP CRC passed and independently computed SHA-256 matched GitHub artifact metadata:
- Raw candles artifact 18327119871, 152,578 B, SHA-256 `b6898d40f6e82895b55f066ecfbdc240cfe8a786979af132c6114b2f4d60084b`.
- Classic evidence artifact 18326998498, 947 B, SHA-256 `016d2ddc3d1444dd4c58b846bd5b41f60a6d6a79fac46cfe92438a32d91a8233`.
- Historical-only artifact 18328385672, 4,752 B, SHA-256 `5a98b0c1d9445767fa1e54e142a583f57cead4f69386423095ede60f2597e94e`.

Raw 15m/30m/1h snapshots contain 2,600/1,300/650 bars. Each archive passed JSON parsing and ZIP CRC; prior candle-level checks in the #623 checkpoint report ordered unique timestamps, no internal interval gaps and valid OHLCV. The historical archive explicitly sets `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`.

Classic Macro-Off #623: 15m raw EMA9/21 LONG crossover but only **4/7** bull factors versus **5/7** threshold, blocked as `INSUFFICIENT_CONFLUENCE`; 30m and 1h had no new crossover. No hypothetical entry or risk ladder. ADR14 **2,206.3571 USDC**, utilization **81.6731%**. Original Pine parity remains false.

## Actual scheduled daily audit #50

[Run #50 / 52896081020](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52896081020) is main/event=schedule success. Downloaded actual artifact `btc-paper-audit-52896081020` (ID 18301081999, 2,490 B); ZIP CRC and JSON parsing passed, SHA-256 matched GitHub metadata: `4a5cfd079798443935625732555eb496bec42f430510d305ed7871b94c91e658`.

JSON: **3 read records, 0 duplicate observations**. Full 24h closed-bar coverage: 15m **3/96** (93 unobserved; 50 internal), 30m **3/48** (45 unobserved; 24 internal), 1h **3/24** (21 unobserved; 11 internal). Continuous coverage false for every timeframe. Ledger-specific missing counts are 50/24/11. Hypothetical candidates/open/closed/resolved/unresolved are all **0**. Illustrative one-way cost hypothesis **7 bps per side**, not measured execution. All performance-sufficiency and profitability flags false.

The artifact's schedule audit reports 192 configured cron opportunities in its 24h window but only **3 observed scheduled runs**, 3 successes, 0 failures, 0 incomplete; run/opportunity ratio **1.5625%**. It explicitly does not verify exact missed cron slots and notes that the current cron is applied across the whole window despite possible cron changes. This ratio is a diagnostic, not proof of exact missed executions. Zero trades and three records do not demonstrate profitability.

## CI and strategy boundaries

[Research safety CI #1355](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52977761107) completed successfully for exact PR head `0b094f757e559866c41ccc9b715247feb985acf0` (event=pull_request). This corrects the prior checkpoint's pending-CI status. PR #209 remains open and unmerged; main is unchanged.

Classic Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and BTC-only experimental Lab remain separate. No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading, production code changes or schedule changes. Profitability and original Viprasol Pine parity remain unverified.


# December 31, 2026 — 23:59 Manila scheduled audit

Fresh audit performed against GitHub Actions API `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100`. GitHub reported **2,168 total** workflow runs; this request returned the latest **100 only** (77 pull_request, 23 schedule). No failed completed run appeared in those 100; no scheduled failure appeared among the 23 schedule events. This is a bounded latest-page result, not a complete 2,168-run failure reconciliation.

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; its latest commit message is the Dec 8 capture #360 audit refresh. Re-read main `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md`, and `research/VERIFICATION_STATUS.md` before inspection. Main's state/handoff/verification docs are stale at the Dec 8 02:58 checkpoint; this fresh checkpoint is appended to this existing PR branch rather than modifying production main.

## Scheduled capture cadence

Latest observed genuine main/event=schedule `Capture BTC research candles` is [#623 / 52959700258](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52959700258), completed success on main SHA above, created **2026-12-31 11:52:40 UTC / 19:52:40 Manila**. At 23:59 Manila it was about **4h07m old**; no #624 was present in the latest Actions inventory. The 100-run page contains 11 successful main/schedule capture runs #613–#623. Their 10 run-creation intervals: **minimum 248.77m, median 433.61m, maximum 477.85m; 10/10 exceed 15m and 10/10 exceed 60m**. Latest gaps include #619→#620 441.03m, #620→#621 328.63m, #621→#622 248.77m, #622→#623 477.85m. This confirms severe cadence failure; run creation gaps are not a precise count of missed cron slots.

The current capture workflow is `.github/workflows/btc-forward-capture.yml`, cron `7,12,22,27,37,42,52,57 * * * *` UTC, explicitly best-effort, with non-canceling concurrency. It compiles and runs the research unittest suite before public candle collection, then uploads four separate research artifacts. No deterministic source/test defect was established; no cron or production workflow change was made. The 15-minute target remains unmet.

## Capture #623 artifact integrity and research evidence

All four actual #623 ZIP artifacts were downloaded. CRC passed, JSON parsed, and computed archive SHA-256 matched GitHub artifact metadata:
- Raw `btc-research-candles-52959700258`, ID **18327119871**, **152,578 B**, SHA-256 `b6898d40f6e82895b55f066ecfbdc240cfe8a786979af132c6114b2f4d60084b`.
- Historical-only `btc-historical-candles-52959700258`, ID **18328385672**, **4,752 B**, SHA-256 `5a98b0c1d9445767fa1e54e142a583f57cead4f69386423095ede60f2597e94e`.
- Classic evidence `btc-paper-evidence-52959700258`, ID **18326998498**, **947 B**, SHA-256 `016d2ddc3d1444dd4c58b846bd5b41f60a6d6a79fac46cfe92438a32d91a8233`.
- Separate Lab `btc-liquidity-forward-52959700258`, ID **18326998496**, **730 B**, SHA-256 `4d07fb438b812c41eeeefa3dc739f8cc5944e595215e5f8585970484bd34033b`.

Raw closed bars 15m/30m/1h: **2,600/1,300/650**; each timeframe's timestamps are unique and ordered, and all OHLCV values/volumes passed basic validity checks. The historical archive is explicitly historical-only and not forward evidence. Lab remains separate.

Classic Macro-Off #623: 15m raw EMA9/21 LONG crossover but bull score **4/7**, below the **5/7** threshold; candidate blocked for insufficient confluence. 30m and 1h have no new crossover (4/7 bull each). ADR14 **2,206.3571 USDC**, utilization **81.6731%**. No hypothetical position or ATR risk ladder was opened. This is not original Pine parity certification.

## Scheduled daily paper audit #50

Latest main/event=schedule daily audit in the 100-run page is [#50 / 52896081020](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52896081020), completed success at **2026-12-31 03:44:47 UTC / 11:44:47 Manila**. Daily #51 is not yet due at this cutoff; workflow `.github/workflows/btc-paper-audit.yml` is scheduled at `28 23 * * *` UTC (next expected nominal slot Jan 1 07:28 Manila). Its push trigger is distinct from scheduled runs.

Actual `btc-paper-audit-52896081020` artifact ID **18301081999**, **2,490 B**, was downloaded; ZIP CRC passed, JSON parsed, and SHA-256 `4a5cfd079798443935625732555eb496bec42f430510d305ed7871b94c91e658` matched GitHub metadata. JSON: **3 read records**, **0 duplicate observations**. 24h coverage 15m **3/96** (93 unobserved, 3.125%), 30m **3/48** (45 unobserved, 6.25%), 1h **3/24** (21 unobserved, 12.5%). Internal missing counts are 50/24/11; leading/trailing missing counts are separately reported. All timeframes have `continuousClosedBarCoverage=false` and `performanceSufficient=false`.

Hypothetical candidates/open/closed/resolved/unresolved are all **0**; trades array empty. Fee hypothesis is **7 bps one-way per side**, illustrative and not measured execution. JSON flags `originalViprasolVerified=false`, `discordEligible=false`, `automaticTrading=false`, `profitableStrategyVerified=false`, and `profitabilityClaimAllowed=false`. Zero trades and three observed records do not establish profitability. The audit's schedule-reliability section compares 3 observed scheduled runs to 192 opportunities under the current cron but explicitly says exact missed slots are unverified and cron-change comparisons can mislead.

## Provenance, CI and strategy preservation

The Nov 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push-triggered smoke (two observations), not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture. Push and pull_request runs are excluded from prospective scheduled counts.

PR #209 remains open and unmerged, branch `audit/2026-12-20-capture576-daily39`, previous head `b159e75411ecafdc72b4a581f5d6c062e3314085`. Exact-head research-safety CI [#1356 / 52986559694](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52986559694) passed on that previous head (pull_request event, not capture). This checkpoint's documentation commits require a subsequent exact-head CI result.

Classic Macro-Off source settings remain EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor remains separate; experimental BTC-only Lab remains separate. Original Pine parity, VWAP/session alignment, higher-timeframe RSI/security merge, DMI/ADX initialization and ATR warmup remain unverified. No production source, Pages chart, strategy settings, cron, permissions or secrets changed. No paid feeds, live Discord alerts, wallet orders or automatic trading.


# January 1, 2027 — 00:59 Manila connected-GitHub audit

Production main is still `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Fresh `GET /actions/runs?per_page=100` reports **2,169 total** and returns 100 latest runs: 77 `pull_request`, 23 `schedule`, all completed success. This is only the latest page, not full-history failure reconciliation. A separate main-SHA/event=schedule query returned 100 latest scheduled runs, all completed success; no failed or incomplete run in that bounded sample. Historical run #44898036259 remains a push smoke; #44897289838 remains the first genuine scheduled capture.

## Capture cadence

Latest genuine main/event=schedule capture remains [#623 / 52959700258](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52959700258), created 2026-12-31 11:52:40 UTC. At 2027-01-01 00:59 Manila (2026-12-31 16:59 UTC), it was about **5h06m old**; no #624 appeared. Recent #613–#623 intervals: min **248.77m**, median **433.61m**, max **477.85m**; all 10 exceed 15 minutes. #622→#623 was **477.85m**. These are run-creation gaps, not an exact count of missed cron slots. The best-effort eight-opportunity UTC cron remains unmet as a 15-minute collection service.

## Capture #623 archive re-verification

Downloaded all four actual ZIPs again; all ZIP CRC checks passed and independently calculated SHA-256 matched GitHub artifact metadata:
- Raw artifact **18327119871**, 152,578 B, `b6898d40f6e82895b55f066ecfbdc240cfe8a786979af132c6114b2f4d60084b`.
- Historical-only **18328385672**, 4,752 B, `5a98b0c1d9445767fa1e54e142a583f57cead4f69386423095ede60f2597e94e`.
- Classic evidence **18326998498**, 947 B, `016d2ddc3d1444dd4c58b846bd5b41f60a6d6a79fac46cfe92438a32d91a8233`.
- Liquidity Lab **18326998496**, 730 B, `4d07fb438b812c41eeeefa3dc739f8cc5944e595215e5f8585970484bd34033b`.

Raw closed bars 15m/30m/1h **2,600/1,300/650**; each had unique ordered timestamps, zero interval gaps and zero invalid OHLCV/negative volume. Historical-only data remains excluded from forward evidence. Classic Macro-Off #623 has 15m EMA9/21 raw LONG crossover but only **4/7** bull factors, below 5/7; blocked by insufficient confluence. 30m/1h have no new crossover, bull score 4/7. ADR14 **2,206.3571 USDC**, utilization **81.6731%**. No hypothetical entry or risk ladder.

## Daily audit #50 actual JSON

Latest genuine main/event=schedule daily audit remains [#50 / 52896081020](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52896081020); #51 is not yet due (cron 23:28 UTC / 07:28 Manila). Downloaded artifact **18301081999**, 2,490 B; CRC and JSON passed; SHA-256 **4a5cfd079798443935625732555eb496bec42f430510d305ed7871b94c91e658** matched GitHub metadata.

JSON: **3 read records**, **0 duplicates**. 24h observed unique 15m/30m/1h **3/3/3** of **96/48/24**; unobserved **93/45/21**, coverage **3.125%/6.25%/12.5%**; internal gaps **50/24/11**, leading **28/13/6**, trailing **15/8/4**. Continuous coverage false. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**. Illustrative fee assumption **7 bps per side**, not measured execution. Flags `performanceSufficient`, `originalViprasolVerified`, `profitableStrategyVerified`, `discordEligible`, `automaticTrading`, `profitabilityClaimAllowed` all false. Schedule subsection observed 3 scheduled runs/192 configured opportunities in its 24h window; exact missed slots are explicitly unverified. Three records and zero trades are not profitability evidence. Its window ended before #622/#623.

## CI, source and safeguards

[Research safety CI #1357 / 52995510976](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52995510976) is now **completed success** for exact PR head `fc584c20dbd3b0629ec6795e43a8bbf9aed59cb6` (event=pull_request, not scheduled capture). This resolves the prior checkpoint's queued status. The current documentation update below will require another exact-head CI.

Re-read all four required main documents and inspected both workflow YAMLs plus `research/classic_macro_off.py` and `research/classic_decision.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. No deterministic production defect established; no production code, cron, Pages, settings, permissions or secrets changed. No paid feeds, live Discord alerts, wallet orders or automatic trading. Original Pine parity and profitability remain unverified.


# January 1, 2027 — 01:59 Manila autonomous QA refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. This checkpoint is documentation-only on PR #209 branch `audit/2026-12-20-capture576-daily39`; no production source, workflow, Pages, strategy setting or permission was changed.

## Fresh Actions status

Fetched the required repository Actions endpoint at 2027-01-01 01:59:51 Manila. GitHub reports **2,170** total runs; the latest 100 contain **77 pull_request and 23 schedule** executions. All 100 are completed successes; this is a bounded latest-page check, not a complete all-history failure reconciliation. The schedule-filtered main-SHA results show latest capture #623 / 52959700258, latest daily paper audit #50 / 52896081020, and no newer capture or daily audit. Capture #44898036259 remains a push smoke (not scheduled evidence); #44897289838 remains the first genuine scheduled capture.

## Capture #623 — actual raw artifact recheck

[Run #623](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52959700258) is main/event=schedule, completed success, created 2026-12-31 11:52:40 UTC (19:52:40 Manila). Its single capture job and all 16 substantive steps passed, including compile/unit tests, closed-candle collection, seven-factor evaluation and artifact uploads. No #624 was present at the 01:59 Manila cutoff; #623 was **367.18 minutes old**.

Downloaded the actual raw ZIP (artifact 18327119871, 152,578 bytes). ZIP CRC passed; JSON parsed; SHA-256 **b6898d40f6e82895b55f066ecfbdc240cfe8a786979af132c6114b2f4d60084b** exactly matches GitHub artifact metadata. Independently inspected closed candles: 15m/30m/1h **2,600/1,300/650**, zero duplicate timestamps, all ordered, zero interval gaps and zero invalid OHLCV/negative volume. The other three capture archives remain present in GitHub artifact metadata, but were not downloaded in this checkpoint.

Classic Macro-Off #623 forward observation: 15m raw LONG crossover but only **4/7** bullish factors, so blocked by the required 5/7 threshold; 30m and 1h no new crossover (both 4/7 bull). ADR14 **2,206.3571 USDC**, utilization **81.6731%**. No hypothetical position or risk ladder. Source/Pine parity remains false.

Recent scheduled capture gaps: #619→#620 **441.03m**, #620→#621 **328.63m**, #621→#622 **248.77m**, #622→#623 **477.85m**. The 15-minute objective remains unmet; GitHub cron is best-effort. No completed failed schedule run appears in the latest 100 overall Actions records, but older history is not fully reconciled in this checkpoint.

## Daily paper audit #50 — actual JSON recheck

[Run #50](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52896081020) is main/event=schedule and completed success; its audit job's compile/test, artifact collection and upload steps all passed. Downloaded actual `btc-paper-audit-52896081020` ZIP (artifact 18301081999, 2,490 bytes); ZIP CRC and JSON parsing passed; SHA-256 **4a5cfd079798443935625732555eb496bec42f430510d305ed7871b94c91e658** matches GitHub metadata.

JSON: **3 read records**, **0 duplicate observations**. 24h coverage: 15m **3/96** (93 unobserved, 3.125%); 30m **3/48** (45 unobserved, 6.25%); 1h **3/24** (21 unobserved, 12.5%). Internal missing counts are **50/24/11**; leading/trailing gaps add to the full-window missing counts. Hypothetical candidates/open/closed/resolved/unresolved are all **0**. Fee hypothesis **7 bps per side**, illustrative not measured. All performanceSufficient flags false; originalViprasolVerified, discordEligible, automaticTrading and profitableStrategyVerified false; profitabilityClaimAllowed false. Three records and zero trades are not profitability evidence. The artifact window ended before capture #622/#623 and therefore correctly excludes them. Daily #51 is not due until 2027-01-01 07:28 Manila.

## CI and safeguards

[Research safety CI #1358](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53004463981) completed success on the current previous PR head `4a9a7340e6e35f6982824c7bc0477ffea229645e` (pull_request event); its offline syntax, market-data/parity and no-live-alert checks passed. This is not a scheduled capture. The current documentation refresh will need its own exact-head CI.

Classic Macro-Off remains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor remains separate; BTC-only experimental Lab remains separate. No deterministic source/test failure was established. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Original Pine parity and profitability remain unverified.


## January 1, 2027 — 02:59 Manila scheduled QA follow-up

Fresh `GET /actions/runs?per_page=100` reports **2,171** total. The returned 100 are 78 pull_request and 22 schedule, all successful; no failed run is present in this page. Ten successful main/event=schedule captures #614–#623 are present. Latest remains #623 / 52959700258, created 2026-12-31 11:52:40 UTC (2026-12-31 19:52:40 Manila), on production main SHA `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. At the 2027-01-01 02:59:52 Manila cutoff it was **427.2 minutes old**; #624 was not present. #622→#623 was **477.85 minutes**. No new scheduled daily audit after #50 / 52896081020 is present; daily #51's configured 23:28 UTC run is not yet due at this cutoff.

Downloaded the actual #623 raw candle ZIP (artifact 18327119871, 152,578 bytes) and daily #50 audit ZIP (artifact 18301081999, 2,490 bytes). Both ZIP CRC checks passed. Raw SHA-256 `b6898d40f6e82895b55f066ecfbdc240cfe8a786979af132c6114b2f4d60084b` and daily audit SHA-256 `4a5cfd079798443935625732555eb496bec42f430510d305ed7871b94c91e658` match GitHub artifact metadata. Raw 15m/30m/1h bars are 2,600/1,300/650, ordered with zero duplicate timestamps, interval gaps or invalid OHLCV. Daily #50 JSON: 3 read records, 0 duplicates; 24h coverage 3/96, 3/48, 3/24; missing 93/45/21; internal missing 50/24/11; no hypothetical candidates, open or closed trades; 7 bps per-side illustrative fee; all performance-sufficiency and profitability flags false. Sparse observations and zero trades are not profitability evidence.

Exact-head PR safety CI [#1359 / 53013111207](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53013111207) completed successfully on `b61091c06dbb1bb47eeb3b688982bf161de0f802` (pull_request event). PR #209 remains open and unmerged. This CI result is not scheduled-capture evidence. Production main, Pages, workflow schedules and strategy source/settings remain unchanged. Classic Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R; Macro-On eight-factor and experimental Lab remain separate. Original Pine parity and profitability remain unverified. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


## January 1, 2027 — scheduled QA follow-up

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Fresh GitHub Actions inspection returned 2,173 total repository runs; the latest 100 contain 77 pull_request and 23 schedule executions, all completed successfully. The latest 100 schedule-filtered records are also all completed successes. These are bounded latest-page results, not a complete historical failure reconciliation. The November 21 #44898036259 remains a push smoke, not scheduled evidence; #44897289838 remains the first genuine scheduled capture.

### Capture #624 — newly observed scheduled success

[Capture #624 / run 53023347538](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53023347538) is main/event=schedule, completed success on production SHA, created 2026-12-31 19:13:10 UTC / 2027-01-01 03:13:10 Manila. All 16 substantive job steps passed, including compile/unit tests, public closed-candle collection, seven-factor evaluation and four artifact uploads. It supersedes #623 as the latest observed capture. #623→#624 took **440.50 minutes (7h20m30s)**. Across the ten intervals #614→#624, gaps range from **248.77 to 477.85 minutes**, median **440.77 minutes**, and **10/10 exceed 15 minutes**. The collection objective remains unmet; GitHub cron is best-effort.

Downloaded all four actual #624 ZIPs. ZIP CRC and JSON parsing passed; locally computed SHA-256 matched GitHub artifact metadata:

- Raw candles artifact **18353628132**, **152,298 B**, SHA-256 `c8af8d48be16303c2c35f7350e2fc97e3ff689f43dab057b65084466c270c24c`.
- Historical-only artifact **18354535606**, **4,776 B**, SHA-256 `fb769ea4f0c943cb4eeb441179bdadfb59195762cf69d99077bd7db5a08bf361`.
- Liquidity Lab artifact **18353957303**, **708 B**, SHA-256 `207e93408aabaf85a4c5a98fec9d64925ddb54fc23995ecbfbef5df4d5e74528`.
- Compact Classic evidence artifact **18352863897**, **890 B**, SHA-256 `cbe3ec87fda5dc7e83684e56f45e17f43136bf04ce0907e4c77c6f960f234598`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**, with zero duplicate timestamps, out-of-order records, interval gaps or invalid OHLCV/negative volume. Historical archive explicitly identifies itself as historical-only and says recovered candles are not forward observations. Liquidity Lab remains separate and research-only.

Classic Macro-Off #624: 15m/30m/1h each show **0 bullish / 6 bearish factors**, no new EMA9/21 crossover, and blocked reasons `ADR_EXHAUSTED` plus `NO_NEW_EMA_CROSS`. ADR14 is **2,206.3571 USDC**, utilization **130.0333%** on the UTC Hyperliquid daily scope. No hypothetical direction or risk ladder was generated. Original Pine parity remains unverified.

### Latest scheduled daily paper audit remains #50

[Daily #50 / run 52896081020](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52896081020) is main/event=schedule, completed success; its compile/test, artifact collection and upload steps passed. Actual `btc-paper-audit-52896081020` ZIP (artifact **18301081999**, **2,490 B**) was downloaded; CRC and JSON parsing passed; SHA-256 `4a5cfd079798443935625732555eb496bec42f430510d305ed7871b94c91e658` matches GitHub metadata. No scheduled daily audit #51 appears in the latest 100 schedule results; the configured 07:28 Manila daily opportunity has not yet been observed in this check.

JSON reports **3 read records**, **0 duplicate observations**. 24h coverage: 15m **3/96** (93 unobserved; 3.125%), 30m **3/48** (45 unobserved; 6.25%), 1h **3/24** (21 unobserved; 12.5%). Internal missing counts are **50/24/11**; leading/trailing gaps account for the remainder. Hypothetical candidates/open/closed/resolved/unresolved are **0/0/0/0/0** and the trades array is empty. Illustrative fee hypothesis is **7 bps one-way per side**, not measured execution. Every performanceSufficient flag is false; originalViprasolVerified, discordEligible, automaticTrading, profitableStrategyVerified and profitabilityClaimAllowed are false. Sparse observations and zero trades are not profitability evidence. The audit's schedule-health calculation reports 3 observed scheduled runs versus 192 configured opportunities (1.5625% run/opportunity ratio), with creation gaps 441.03 and 328.63 minutes; it explicitly does not verify exact missed cron slots.

### CI, strategy and safeguards

Exact-head research-safety CI [#1360](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53021550575) passed for the preceding PR head `3770526f1c41dbb9a574ad4b087eef3e8f976cca` (pull_request event), not a scheduled capture. This new documentation commit requires its own exact-head CI. PR #209 remains open/unmerged; production main and Pages are unchanged.

Classic Macro-Off remains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor remains separate; BTC-only experimental Lab remains separate. No deterministic production code/test failure was established, so no speculative code or schedule change was made. No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or unverified profitability claims.


---

# January 1, 2027 — 04:59 Manila fresh GitHub audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. The requested live Actions endpoint reports **2,175** total runs; the latest 100 contain **77 pull_request and 23 schedule**, all 100 completed successfully. No failed run appears in this bounded latest-100 sample. A separate `event=schedule` query reports **777** scheduled runs; its latest 100 contain the current scheduled capture and daily-audit history.

## Capture #624 — latest verified scheduled capture

[Capture #624 / 53023347538](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53023347538) is a completed **main/event=schedule** success on production SHA above, created **2026-12-31 19:13:10 UTC / 2027-01-01 03:13:10 Manila**. All 16 job steps passed. At the 04:59 Manila cutoff it was about **106.7 minutes old**; #625 was not present.

The latest 100 scheduled records contain **52 successful main/event=schedule capture runs**, #613–#624, giving 51 consecutive intervals: minimum **171.0m**, median **344.28m**, maximum **641.5m**; **51/51** exceed 15 minutes. Latest #623→#624 was **440.5m**. This is a bounded recent sample, not the full 624-run history. The capture workflow's eight best-effort UTC cron opportunities remain no guarantee of 15-minute service.

Downloaded all four actual #624 ZIP archives. All ZIP CRC checks passed, JSON parsed, and independently calculated ZIP SHA-256 matched GitHub artifact metadata:
- Raw candles artifact **18353628132**, **152,298 B**, SHA-256 `c8af8d48be16303c2c35f7350e2fc97e3ff689f43dab057b65084466c270c24c`.
- Historical-only artifact **18354535606**, **4,776 B**, SHA-256 `fb769ea4f0c943cb4eeb441179bdadfb59195762cf69d99077bd7db5a08bf361`.
- Liquidity Lab artifact **18353957303**, **708 B**, SHA-256 `207e93408aabaf85a4c5a98fec9d64925ddb54fc23995ecbfbef5df4d5e74528`.
- Classic compact evidence artifact **18352863897**, **890 B**, SHA-256 `cbe3ec87fda5dc7e83684e56f45e17f43136bf04ce0907e4c77c6f960f234598`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**; unique ordered timestamps, zero interval gaps, zero invalid OHLCV/negative volume. Historical-only recovery remains excluded from prospective observations.

Classic Macro-Off #624: 15m/30m/1h bull **0/7**, bear **6/7**, no new EMA crossover. ADR14 **2,206.3571 USDC**, utilization **130.0333%**. Entries are blocked by `ADR_EXHAUSTED` and `NO_NEW_EMA_CROSS`; no hypothetical trade or risk ladder. This is not Pine parity certification.

## Latest scheduled daily audit

Latest actual main/event=schedule daily audit remains [#50 / 52896081020](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52896081020). The latest 100 scheduled records contain 12 successful main/schedule daily-audit runs (#39–#50); no #51 appears. The configured daily opportunity is 07:28 Manila, which is still in the future at this cutoff.

Actual `btc-paper-audit-52896081020` ZIP artifact **18301081999**, **2,490 B**, was downloaded; CRC and JSON parsing passed; SHA-256 `4a5cfd079798443935625732555eb496bec42f430510d305ed7871b94c91e658` matches GitHub metadata. JSON: **3 read records**, **0 duplicate observations**; 24h unique bars 15m/30m/1h **3/3/3**, missing **93/45/21**, coverage **3.125%/6.25%/12.5%**, internal missing **50/24/11**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; trades array empty. Fee hypothesis **7 bps per side**, illustrative, not measured. Every `performanceSufficient` flag is false; `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified`, and profitability-claim flags are false. Sparse observations and zero trades are not profitability evidence. The audit's run-to-cron ratio is diagnostic only; it explicitly does not verify exact missed cron slots.

## Provenance, CI and safety

The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a **push** smoke, not scheduled evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture. Push and pull_request events remain excluded from prospective scheduled counts.

Latest exact-head research-safety CI [#1362](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53029737155) passed on PR head `e968291f95f6cb465f98eef5042b1dc0e57c0a8e` (pull_request event). PR #209 is open and unmerged; this checkpoint is being added to its documentation branch and will require another exact-head CI. Production main, Pages and source settings are unchanged.

Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. Original Pine parity and profitability remain unverified. No deterministic production source/test failure was established, so no speculative code or cron change was made. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


---

# January 1, 2027 — 05:59 Manila autonomous QA

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (commit dated 2026-12-07 19:32:02 UTC). This checkpoint is documentation-only on PR #209 branch `audit/2026-12-20-capture576-daily39`; production source, workflows, Pages, strategy settings and permissions were not changed.

## Actions inventory and event provenance

Fresh `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100` reports **2,176 total runs**. Latest 100: **78 pull_request, 22 schedule; all 100 completed successfully**. This is a latest-100 bounded inventory, not a complete historical failure reconciliation.

Fresh `event=schedule&per_page=100` reports **777 scheduled runs**; latest 100 include 52 Capture BTC research candles and 12 each for the four other scheduled research workflows. All 100 completed successfully. No failed or incomplete scheduled execution appears in this latest-100 window.

Latest successful main/event=schedule capture is [#624 / 53023347538](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53023347538), created **2026-12-31 19:13:10 UTC / 2027-01-01 03:13:10 Manila**, on production SHA above. Previous #623 / 52959700258 was created 2026-12-31 11:52:40 UTC; gap **440.50 minutes**. At this checkpoint (2027-01-01 05:59:51 Manila), #624 is **166.68 minutes old** and #625 is not present. Recent #614→#624 intervals are 248.77–477.85 minutes; median 433.62 minutes; all 10 exceed 15 minutes. GitHub cron is best-effort and the intended 15-minute observation cadence remains unmet.

The workflow source still configures `7,12,22,27,37,42,52,57 * * * *` UTC, non-canceling concurrency, a five-minute job timeout and pre-capture compile/unit tests. Successful runs do not prove cron-slot delivery.

## Capture #624 artifact integrity

Fetched actual artifact metadata and downloaded all four ZIPs. Every ZIP passed CRC testing; JSON members parsed; locally computed SHA-256 matched GitHub artifact metadata:

- Raw `btc-research-candles-53023347538`, artifact **18353628132**, **152,298 B**, SHA-256 `c8af8d48be16303c2c35f7350e2fc97e3ff689f43dab057b65084466c270c24c`.
- Historical-only `btc-historical-candles-53023347538`, artifact **18354535606**, **4,776 B**, SHA-256 `fb769ea4f0c943cb4eeb441179bdadfb59195762cf69d99077bd7db5a08bf361`.
- Liquidity Lab `btc-liquidity-forward-53023347538`, artifact **18353957303**, **708 B**, SHA-256 `207e93408aabaf85a4c5a98fec9d64925ddb54fc23995ecbfbef5df4d5e74528`.
- Compact Classic evidence `btc-paper-evidence-53023347538`, artifact **18352863897**, **890 B**, SHA-256 `cbe3ec87fda5dc7e83684e56f45e17f43136bf04ce0907e4c77c6f960f234598`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**. Each timeframe has unique ordered timestamps, zero interval gaps and zero invalid OHLCV/negative volume. Historical archive explicitly marks `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`.

Classic Macro-Off #624: all three frames show no new EMA9/21 crossover; bull score 0/7 and bear score 6/7. ADR14 **2,206.3571 USDC**, utilization **130.0333%**. Candidate is blocked by `ADR_EXHAUSTED` and `NO_NEW_EMA_CROSS`; no hypothetical trade or risk ladder. Bearish score alone does not authorize a SHORT.

## Daily paper audit #50

Latest actual main/event=schedule daily paper audit remains [#50 / 52896081020](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52896081020). The actual `btc-paper-audit-52896081020` ZIP, artifact **18301081999**, **2,490 B**, passed CRC and JSON parsing; SHA-256 **4a5cfd079798443935625732555eb496bec42f430510d305ed7871b94c91e658** matched GitHub metadata.

Audit JSON: **3 read records**, **0 duplicate observations**. In its 24-hour window, unique closed bars 15m/30m/1h **3/3/3** against expected **96/48/24**; missing **93/45/21**; coverage **3.125%/6.25%/12.5%**; internal gaps **50/24/11**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; trades array empty. Fee hypothesis **7 bps one-way per side**, illustrative, not measured execution. Every `performanceSufficient` flag is false; `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified` and `profitabilityClaimAllowed` are false. Sparse observations and zero trades are not profitability evidence.

Schedule-health JSON reports 3 observed scheduled runs vs 192 configured opportunities (1.5625% diagnostic ratio), creation gaps 441.03 and 328.63 minutes; it explicitly does **not** verify exact missed cron slots. Its 24-hour collection window ended 2026-12-31 03:44:58 UTC. Daily workflow cron is `28 23 * * *` UTC. The next nominal daily opportunity after this checkpoint is 2027-01-01 23:28 UTC / **2027-01-02 07:28 Manila**; daily #51 is not yet due. The #50 run's creation time was 03:44:47 UTC, so scheduled event provenance is retained but run creation is not itself proof of on-time cron delivery.

## Source, CI and safeguards

Inspected main workflow YAML and `research/classic_macro_off.py` / `research/classic_decision.py`. Macro-Off remains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On's eight-factor path and BTC-only experimental Lab remain separate. Original Pine parity remains unverified (including VWAP/session, HTF RSI merge, DMI/ADX initialization and ATR warmup).

The #624 capture job and #50 daily-audit job each completed successfully, including their compile/unit-test preflight steps. Exact-head research-safety CI [#1363](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53037622455) passed for PR #209 head `b16a6332ee851ab3a5d242ec24aa4eb03a6cf52b` (pull_request event, not a scheduled capture). PR #209 remains open and unmerged. No deterministic source/test defect was found; no speculative production fix was made.

November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a **push** smoke with two observations, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture. No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or unverified profitability claims.


## January 1, 2027 — 06:59 Manila connected audit

Fresh Actions inventory: GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100 reports **2,178 total**; latest 100 contain **78 pull_request + 22 schedule**, all 100 successful. This is a bounded latest-100 sample, not a complete historical failure audit. A separate schedule-event query reports **777 total schedule runs**; latest returned 100 are completed successes. Latest capture remains **#624 / 53023347538**, main/event=schedule, created 2026-12-31 19:13:10 UTC (2027-01-01 03:13:10 Manila). At 06:59 Manila it is about **226.7 minutes old**; no #625 is present. #623→#624 was **440.50 minutes**. In the latest 10 capture runs, 9 intervals: min **248.77m**, median **440.50m**, P90 **475.33m**, max **477.85m**; **9/9** exceed 15 minutes. No failed scheduled capture appears in the latest 100 overall runs or latest 100 schedule-event runs. GitHub cron remains best-effort; absence of failed runs does not resolve missed/late collection.

### Actual #624 artifact re-download and integrity

Downloaded all four actual ZIPs from GitHub and independently checked ZIP CRC, JSON parsing, and archive SHA-256 against the artifact API digest:
- Raw btc-research-candles-53023347538, artifact **18353628132**, **152,298 B**, SHA-256 c8af8d48be16303c2c35f7350e2fc97e3ff689f43dab057b65084466c270c24c.
- Historical-only btc-historical-candles-53023347538, artifact **18354535606**, **4,776 B**, SHA-256 fb769ea4f0c943cb4eeb441179bdadfb59195762cf69d99077bd7db5a08bf361.
- Liquidity Lab btc-liquidity-forward-53023347538, artifact **18353957303**, **708 B**, SHA-256 207e93408aabaf85a4c5a98fec9d64925ddb54fc23995ecbfbef5df4d5e74528.
- Compact Classic evidence btc-paper-evidence-53023347538, artifact **18352863897**, **890 B**, SHA-256 cbe3ec87fda5dc7e83684e56f45e17f43136bf04ce0907e4c77c6f960f234598.

Raw closed candle counts remain 15m/30m/1h **2,600/1,300/650**. Independent parse found zero duplicate timestamps, zero interval gaps and zero invalid OHLCV/negative volume in each timeframe. All four ZIP CRC and JSON checks passed; computed digests match GitHub artifact metadata. Historical-only recovery remains explicitly non-forward.

### Daily paper audit #50 — actual scheduled JSON

Latest daily audit in the current Actions window remains [#50 / 52896081020](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52896081020), main/event=schedule. Re-downloaded actual btc-paper-audit-52896081020, artifact **18301081999**, **2,490 B**; ZIP CRC and JSON parse passed; SHA-256 4a5cfd079798443935625732555eb496bec42f430510d305ed7871b94c91e658 matched GitHub metadata. JSON: **3 read records**, **0 duplicate observations**; 24h unique closed bars 15m/30m/1h **3/3/3** vs expected **96/48/24**; missing **93/45/21**, coverage **3.125%/6.25%/12.5%**, internal missing **50/24/11**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**, trades array empty. Illustrative cost hypothesis **7 bps one-way per side**, not measured execution. Every timeframe performanceSufficient=false; top-level originalViprasolVerified, discordEligible, automaticTrading, profitableStrategyVerified and profitabilityClaimAllowed are false. Three observations and zero trades are not profitability evidence. Daily #51 is not present; workflow cron 28 23 UTC means next nominal opportunity after this checkpoint is **2027-01-02 07:28 Manila**.

### PR CI and provenance

The latest Actions record is research-safety CI **#1365 / 53045213509**, completed success on pull_request for PR #209 head **db9d6810509491b19efc7600f7074fb1607e3ba2**. This is PR CI, not scheduled capture evidence. PR #209 remains open/unmerged; production main remains 759bf4d563b9e8b079cff65b416ad4d3a75213e1. Main's four project documents still carry the older December 8 checkpoint; this update is committed to the existing PR branch only. The November 21 #44898036259 is a push smoke with two observations; #44897289838 is the first genuine scheduled capture.

No deterministic production source/test defect was established. Capture #624 and daily #50 workflow preflight steps passed. No source, schedule, Pages, strategy settings, secrets, Discord permissions, wallet orders or automatic trading changed. Classic Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R; Macro-On eight-factor and experimental BTC-only Lab remain separate. Original Pine parity and profitability remain unverified.

## January 1, 2027 — connected GitHub audit (current evidence cutoff)

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (last commit 2026-12-07 19:32:02 UTC). The four requested durable documents were read from main before inspection. Main documents remain stale at the Dec 8 checkpoint; this refresh is committed to the existing documentation-only PR #209 branch, not production main.

### Actions inventory and provenance

Fetched pages 1–10 of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`: GitHub reports **2,179 total**; **1,000 unique latest runs** inspected, leaving 1,179 outside this sample. The returned 1,000 comprise **682 pull_request and 318 schedule** executions; all 1,000 concluded success, with no failure in this bounded sample. This is not a complete historical failure audit. Of these, **230** are successful `main/event=schedule` `Capture BTC research candles` runs and **22** are successful `main/event=schedule` `BTC paper research daily audit` runs. Push and pull_request executions are not counted as prospective evidence.

Across the 230 capture runs in this sample, 229 consecutive intervals have min **27.13 min**, median **87.53 min**, P90 **367.98 min**, max **641.50 min**; **229/229** exceed the 15-minute objective. Latest is #624 / run **53023347538**, created **2026-12-31 19:13:10 UTC**, main/event=schedule, SHA `759bf4d5...`; no #625 appears in the inspected Actions inventory. The latest #623→#624 gap is **440.50 minutes**. Workflow cron remains `7,12,22,27,37,42,52,57 * * * *` UTC and explicitly best-effort. Successful runs do not imply reliable cadence. No failed scheduled capture or scheduled daily audit appears in the inspected 1,000-run sample; older runs outside the sample remain unassessed.

November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a **push** smoke, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

### Capture #624 — downloaded artifacts independently checked

Downloaded all four actual ZIPs from GitHub. ZIP CRC checks and JSON parsing passed; locally computed archive SHA-256 matched each artifact API digest:

- Raw candles `btc-research-candles-53023347538`, artifact **18353628132**, **152,298 B**, SHA-256 `c8af8d48be16303c2c35f7350e2fc97e3ff689f43dab057b65084466c270c24c`.
- Historical-only `btc-historical-candles-53023347538`, artifact **18354535606**, **4,776 B**, SHA-256 `fb769ea4f0c943cb4eeb441179bdadfb59195762cf69d99077bd7db5a08bf361`.
- Liquidity Lab `btc-liquidity-forward-53023347538`, artifact **18353957303**, **708 B**, SHA-256 `207e93408aabaf85a4c5a98fec9d64925ddb54fc23995ecbfbef5df4d5e74528`.
- Compact Classic evidence `btc-paper-evidence-53023347538`, artifact **18352863897**, **890 B**, SHA-256 `cbe3ec87fda5dc7e83684e56f45e17f43136bf04ce0907e4c77c6f960f234598`.

Raw closed candle counts are 15m/30m/1h **2,600/1,300/650**. Independent parse found zero duplicate timestamps, zero interval gaps and zero invalid OHLCV/negative volume for each timeframe. Historical-only archive remains explicitly excluded from forward observations.

Classic Macro-Off compact evidence: 15m/30m/1h each **0/7 bull, 6/7 bear**, no new EMA crossover, no hypothetical direction or risk ladder. ADR14 **2,206.3571 USDC**, utilization **130.0333%**. Blocks: `ADR_EXHAUSTED`, `NO_NEW_EMA_CROSS`. This is a research observation, not an original-Pine parity certification or performance result.

### Daily paper audit #50 — actual scheduled JSON

Latest scheduled daily audit in the inspected Actions sample is [#50 / 52896081020](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52896081020), main/event=schedule. Downloaded actual `btc-paper-audit-52896081020`, artifact **18301081999**, **2,490 B**; ZIP CRC and JSON parsing passed; SHA-256 `4a5cfd079798443935625732555eb496bec42f430510d305ed7871b94c91e658` matched GitHub metadata.

JSON: **3 read records**, **0 duplicate observations**; 24h unique closed bars 15m/30m/1h **3/3/3** against expected **96/48/24**, total unobserved **93/45/21**, coverage **3.125%/6.25%/12.5%**, internal gaps **50/24/11**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; trades array empty. Illustrative cost assumption **7 bps one-way per side**, not measured execution. All timeframe `performanceSufficient` flags and top-level original-Viprasol, profitability, Discord and automatic-trading flags are false. Sparse observations and zero trades are not profitability evidence. Daily workflow cron is `28 23 * * *` UTC; #51 is not in the inspected sample and its next nominal opportunity after Jan 1 is Jan 2 07:28 Manila.

### CI, source and safeguards

Research-safety CI **#1366 / 53052300397** passed on **pull_request** for PR #209 head `d342609b6cad85e9a80ff9f4e47bad52d804b857`; this is documentation PR CI, not scheduled capture evidence. Capture #624 and daily #50 both passed their workflow compile/unit-test preflight steps. Main source retains seven-factor Macro-Off, EMA9/21, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R; Macro-On eight-factor and experimental BTC-only Lab remain separate. No deterministic production failure was established; no speculative source or cron change was made. PR #209 remains open/unmerged. Production main, Pages, source settings, secrets and permissions remain unchanged. Original Pine parity and profitability remain unverified.

## January 1, 2027 — 08:59 Manila connected-GitHub checkpoint

Production main remains 759bf4d563b9e8b079cff65b416ad4d3a75213e1. Fresh Actions API reports 2,181 total runs; latest 100 contain 79 pull_request and 21 schedule, all 100 successful, with no failure in this bounded window. This is not a full-history failure reconciliation. Latest genuine main/event=schedule capture is #625 / 53064634260, created 2027-01-01 00:48:20 UTC (08:48:20 Manila), on production main. All 16 substantive capture job steps, including compile/unit-test preflight and four artifact uploads, passed.

Capture #624 / 53023347538 was created 2026-12-31 19:13:10 UTC. The #624→#625 interval is 95.17 minutes; #623→#624 was 440.50 minutes. At this cutoff #625 was about 11.5 minutes old. The 15-minute objective remains unmet; successful individual runs do not establish cadence reliability. #44898036259 (2026-11-21) remains a push smoke, not scheduled evidence; #44897289838 remains the first genuine scheduled capture.

Downloaded actual #625 archives and checked ZIP CRC, JSON parsing and SHA-256 against GitHub artifact metadata; 4/4 passed:
- Raw candles artifact 18369764262, 152,408 B, SHA-256 441403ff9581e9d9e92dca6cb46c811fa3a8296810c62a8b5de72fc705f2adab.
- Historical-only artifact 18370138366, 4,758 B, SHA-256 dc45a711c77cba55c3ed4bdbf12c62a35df06f49fdb49dd460374e2f86a3e953.
- Liquidity Lab artifact 18369774232, 727 B, SHA-256 3ad81a08a06c2b78faa4d7c6bcdf2be9f68672b8a75b3ce942312bb3fd6d56a5.
- Compact Classic evidence artifact 18370881501, 992 B, SHA-256 7a4746cae16fdfabc978804bf542f1ff0d8eb083bde6c6ed2cf7f3ba96215539.

Raw closed candles: 15m/30m/1h 2,600/1,300/650, each ordered and unique with zero interval gaps or invalid OHLCV/negative volume. Compact evidence captured 2027-01-01 00:48:27 UTC. Classic Macro-Off observations: 15m bull/bear 1/5, 30m 3/3, 1h 0/6; no EMA9/21 crossover or hypothetical direction. Blockers include outside-session and no-new-cross; 1h also reports ADR exhaustion. No trade is inferred from factor scores alone.

Latest actual scheduled daily audit in the returned 100-run inventory remains #50 / 52896081020; #49 is the preceding daily run. Daily #51 is not yet due: configured cron 28 23 * * * UTC next fires 2027-01-01 23:28 UTC / 2027-01-02 07:28 Manila. Downloaded actual btc-paper-audit-52896081020 artifact 18301081999, 2,490 B; ZIP CRC and JSON passed, and SHA-256 4a5cfd079798443935625732555eb496bec42f430510d305ed7871b94c91e658 matches GitHub metadata. JSON reports 3 records, 0 duplicate observations; 24h unique bars 15m/30m/1h 3/96, 3/48, 3/24, missing 93/45/21 (internal gaps 50/24/11). Hypothetical candidates/open/closed/resolved/unresolved are all 0. Illustrative cost is 7 bps per side, not measured execution. All performance sufficiency, original Viprasol verification, profitability, Discord and automatic-trading flags remain false. Sparse bars and zero trades are not profitability evidence.

Source review confirms capture cron 7,12,22,27,37,42,52,57 * * * * UTC and daily audit cron above. Classic Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor provenance gating and experimental BTC-only Lab remain separate. Original Pine parity remains unverified. No deterministic source/test failure was found; no production code, scheduler, Pages, strategy setting, secret, Discord alert or wallet permission was changed.

PR #209 remains open and unmerged on branch audit/2026-12-20-capture576-daily39. Exact-head research safety CI #1367 / 53059130768 passed for preceding PR head 3cbeaa6bb49c06b60585a8c10564c053c5415b3b; this is pull_request CI, not scheduled capture evidence. The documentation commits below require their own exact-head CI result before being called verified.

---

# January 1, 2027 — 09:59 Manila autonomous QA refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. This documentation-only checkpoint is being added to PR #209 branch `audit/2026-12-20-capture576-daily39`; production source, Pages, workflows, strategy settings and permissions were not changed.

## Current Actions and CI

Fetched the requested `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100` endpoint. GitHub reports **2,182 total runs**; the latest 100 contain **80 pull_request and 20 schedule** executions, all completed successfully (0 failures in this bounded sample). The latest 100 are not a full-history failure reconciliation.

Research safety CI **#1368 / 53066103022** passed as `pull_request` on exact PR head `887f39987994a7a7dcd0f24afbb65ecd9fe9ea1a` at 2027-01-01 01:00:56 UTC. This is CI evidence, not a scheduled market-data capture. PR #209 remains open and unmerged.

## Capture cadence — correction and current freshness

The schedule-only capture workflow filter reports 778 total scheduled workflow executions; the latest 100 include **52 successful main/event=schedule** runs named `Capture BTC research candles`. Across **51** intervals: minimum **171.00m**, median **344.28m**, P90 **461.25m**, maximum **641.50m**; **51/51** exceed both 15 minutes and 60 minutes.

Latest genuine scheduled captures:
- #623 / 52959700258 — 2026-12-31 11:52:40 UTC
- #624 / 53023347538 — 2026-12-31 19:13:10 UTC
- #625 / 53064634260 — 2027-01-01 00:48:20 UTC

Corrected measured gaps: #623→#624 **440.50 minutes**; #624→#625 **335.17 minutes**. This corrects the prior QA #29 statement of 95.17 minutes, which was an arithmetic/time-difference error. At the 09:59:51 Manila cutoff, #625 was **71.52 minutes old** and #626 was not present. No failed capture appears in the latest 100 overall Actions runs or latest 100 schedule-only records. This is not a claim that no older failures exist. The 15-minute objective remains unmet.

November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a **push** smoke and is excluded from scheduled evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

## Capture #625 actual archive verification

[Run #625 / 53064634260](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53064634260) is completed success on main/event=schedule, production SHA above. All 16 substantive capture job steps passed, including compile/unit-test preflight, candle collection, seven-factor evaluation and all uploads.

Downloaded all four actual ZIPs. Each ZIP CRC test passed, JSON parsed, and computed archive SHA-256 matched GitHub artifact metadata:
- Raw candles artifact **18369764262**, **152,408 B**, SHA-256 `441403ff9581e9d9e92dca6cb46c811fa3a8296810c62a8b5de72fc705f2adab`.
- Historical-only artifact **18370138366**, **4,758 B**, SHA-256 `dc45a711c77cba55c3ed4bdbf12c62a35df06f49fdb49dd460374e2f86a3e953`.
- Liquidity Lab artifact **18369774232**, **727 B**, SHA-256 `3ad81a08a06c2b78faa4d7c6bcdf2be9f68672b8a75b3ce942312bb3fd6d56a5`.
- Compact Classic evidence artifact **18370881501**, **992 B**, SHA-256 `7a4746cae16fdfabc978804bf542f1ff0d8eb083bde6c6ed2cf7f3ba96215539`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**; independently parsed all records and confirmed ordered unique timestamps, zero interval gaps and zero invalid OHLCV/negative volume. Historical-only data remains excluded from forward evidence.

Classic Macro-Off #625: 15m bull/bear **1/5**, 30m **3/3**, 1h **0/6**; no new EMA9/21 crossover on any timeframe. ADR14 15m/30m **2,224.29 USDC** with utilization **12.00%/5.13%**; 1h ADR14 **2,206.36 USDC**, utilization **130.03%**. Blocks include `OUTSIDE_EU_US_SESSION`, `NO_NEW_EMA_CROSS`, and 1h `ADR_EXHAUSTED`. No hypothetical direction or risk ladder. Original Pine parity remains unverified.

## Latest actual scheduled daily paper audit #50

[Run #50 / 52896081020](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52896081020) remains the latest main/event=schedule daily audit. The actual `btc-paper-audit-52896081020` archive (artifact **18301081999**, **2,490 B**) was downloaded and parsed; ZIP CRC passed and SHA-256 is `4a5cfd079798443935625732555eb496bec42f430510d305ed7871b94c91e658`.

JSON: **3 read records**, **0 duplicate observations**. 24h coverage denominator 96/48/24; observed unique bars **3/3/3**, missing **93/45/21**, coverage **3.125%/6.25%/12.5%**. Internal missing counts **50/24/11**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; trades array empty. Illustrative fee assumption **7 bps one-way per side**, not measured execution. All `performanceSufficient`, `originalViprasolVerified`, `profitableStrategyVerified`, `discordEligible`, `automaticTrading` and `profitabilityClaimAllowed` flags remain false. Three observations and zero trades are not profitability evidence.

Latest 100 schedule-only Actions records contain **12** successful main/event=schedule daily audits, #39–#50; no scheduled daily failure in that bounded sample. Daily #51 is not yet due: cron `28 23 * * *` UTC corresponds to **January 2, 07:28 Manila**.

## Source and safeguards

Re-read main capture and daily-audit workflow YAML, `research/classic_macro_off.py`, `research/classic_decision.py`, `research/collect_forward_artifacts.py`, `research/forward_paper_ledger.py` and the ledger tests. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC (best-effort). Macro-Off remains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. No deterministic code/test failure was established; no production code or schedule change was warranted.

No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or unverified profitability claims were introduced. Next: verify capture #626 and daily #51 after their actual schedule opportunities; investigate a dependable 15-minute collection mechanism separately from best-effort Actions; continue independent original Pine parity work.



# January 1, 2027 — 11:59 Manila autonomous QA refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. This is a documentation-only refresh on PR #209 branch `audit/2026-12-20-capture576-daily39`; production source, workflows, Pages and strategy settings were not changed.

## Fresh Actions and scheduled evidence

- Fresh requested latest-100 Actions API: **2,188 total**, 77 `pull_request` and 23 `schedule`; all 100 returned runs completed successfully. This is a bounded latest-100 result, not full historical failure reconciliation. The latest 100 schedule-event records also returned successful conclusions.
- Latest genuine main/event=schedule `Capture BTC research candles` remains [#625 / 53064634260](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53064634260), created 2027-01-01 00:48:20 UTC (08:48:20 Manila). At 11:59 Manila it was about **191.5 minutes** old; #626 was absent. #624→#625 gap **335.17m**. The latest schedule-only page contains 49 capture successes (#577–#625), 48 intervals: minimum **173.93m**, median **365.37m**, maximum **641.50m**; **48/48** exceed 15m and **48/48** exceed 60m. The 15-minute objective remains unmet.
- Capture #625's four actual ZIPs were downloaded and independently checked: CRC passed, JSON parsed, and SHA-256 matched GitHub metadata. Raw archive 152,408 B / `441403ff9581e9d9e92dca6cb46c811fa3a8296810c62a8b5de72fc705f2adab`; historical-only 4,758 B / `dc45a711c77cba55c3ed4bdbf12c62a35df06f49fdb49dd460374e2f86a3e953`; Lab 727 B / `3ad81a08a06c2b78faa4d7c6bcdf2be9f68672b8a75b3ce942312bb3fd6d56a5`; compact Classic evidence 992 B / `7a4746cae16fdfabc978804bf542f1ff0d8eb083bde6c6ed2cf7f3ba96215539`. Raw 15m/30m/1h bars 2,600/1,300/650, unique and ordered, no interval gaps or invalid OHLCV.
- [Daily audit #51 / 53084735934](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53084735934) is a genuine completed main/event=schedule success. Actual `btc-paper-audit-53084735934` artifact ID **18380000308**, 2,531 B, CRC passed, JSON parsed, SHA-256 matched **343d972d27be05c8fd1caee7ee1a9cbedd06deee58fe067c2d1c567d60f25edb**. Audit job steps including safety preflight, artifact collection and upload all passed.
- Daily #51 JSON: **4 read records**, **0 duplicate observations**. Four capture runs in its 24h window, but only **3 unique observed closed bars per timeframe** after same-bar observations are deduplicated. Expected/observed/missing: 15m **96/3/93** (3.125% coverage), 30m **48/3/45** (6.25%), 1h **24/3/21** (12.5%). Internal missing bars 50/24/11; leading 31/15/7; trailing 12/6/3. No hypothetical candidates, open, closed, resolved or unresolved positions. Fee assumption **7 bps one-way per side**, illustrative not measured. All `performanceSufficient`, original-parity, profitability, Discord and automatic-trading flags remain false.
- The #51 schedule-health payload reports 4 observed scheduled captures vs 192 opportunities calculated using the current cron across the full window (2.0833% ratio), run gaps **477.85m, 440.50m, 335.17m**, and explicitly says exact missed cron slots are not verified. Because the cron changed during the long pilot, this configured-opportunity comparison can be misleading; do not call it an exact missed-slot count.

## Provenance and strategy

[#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a Nov 21 push smoke with two observations, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture. Push and pull_request runs are excluded from prospective evidence.

Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor provenance gating and experimental BTC-only Lab remain separate. Original Pine parity and profitability remain unverified. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.

## CI and handoff

Research-safety CI [#1371 / 53079427323](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53079427323) passed on PR head `8469b5244e48d3815c8a6a15fb14a2e80a09121b` (event=pull_request, not scheduled research evidence). The new documentation head requires its own CI. PR #209 remains open/unmerged; production main and Pages unchanged.


# January 1, 2027 — 12:59 Manila connected-GitHub audit

Production main is still `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (commit timestamp 2026-12-07 19:32:02 UTC). Main's four requested audit documents remain stale at the Dec 8 checkpoint. This refresh is committed only to PR #209's documentation branch; production main, source, workflows, Pages and settings are unchanged.

## Latest Actions API (per_page=100)

Fetched `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100`. GitHub reports 2,190 total runs. The latest 100 contain 78 `pull_request` and 22 `schedule` runs; all 100 concluded success. This is a bounded latest-100 sample, not a full historical failure inventory. The 22 scheduled records include 10 successful main/schedule captures (#616–#625), 3 successful main/schedule daily audits (#49–#51), and 9 other scheduled workflows. No failed execution appears in this latest-100 sample.

Latest successful scheduled capture remains [#625 / 53064634260](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53064634260), main/event=schedule, created 2027-01-01 00:48:20 UTC (08:48:20 Manila). At the 12:59:51 Manila cutoff it was 251.5 minutes old; #626 was not present. The 10 capture runs in the latest-100 sample (#616–#625) have 9 intervals: min 248.77m, median 335.17m, max 477.85m; all 9 exceed 15m and 60m. Latest #624→#625 gap is 335.17m. No schedule success is inferred from push or pull_request events.

Historical references remain distinct: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is the Nov 21 push smoke (not scheduled evidence); [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

## Capture #625 actual artifacts

Fetched artifact metadata and downloaded all four actual ZIPs. ZIP CRC and JSON parsing passed; locally computed SHA-256 matched GitHub artifact digests:

- Raw `btc-research-candles-53064634260`, artifact 18369764262, 152,408 B, `441403ff9581e9d9e92dca6cb46c811fa3a8296810c62a8b5de72fc705f2adab`.
- Historical-only `btc-historical-candles-53064634260`, artifact 18370138366, 4,758 B, `dc45a711c77cba55c3ed4bdbf12c62a35df06f49fdb49dd460374e2f86a3e953`.
- Liquidity Lab `btc-liquidity-forward-53064634260`, artifact 18369774232, 727 B, `3ad81a08a06c2b78faa4d7c6bcdf2be9f68672b8a75b3ce942312bb3fd6d56a5`.
- Compact evidence `btc-paper-evidence-53064634260`, artifact 18370881501, 992 B, `7a4746cae16fdfabc978804bf542f1ff0d8eb083bde6c6ed2cf7f3ba96215539`.

Raw closed bars are 2,600/1,300/650 for 15m/30m/1h; each timeframe is ordered, has zero duplicate timestamps, zero interval gaps and zero invalid OHLCV records. The #625 compact evidence reports no new EMA9/21 crossover; no hypothetical entry. The bearish 1h score is not a SHORT authorization. Classic Macro-Off remains 7 factors / 5-of-7, ADR14, ATR14×1.5 and 1R/2R/3R; original Pine parity remains unverified. Macro-On eight-factor and experimental BTC-only Lab remain separate.

## Daily paper audit #51

[Run #51 / 53084735934](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53084735934) is a real main/event=schedule success (created 2027-01-01 03:51:46 UTC / 11:51:46 Manila). All six substantive job steps passed: checkout, Python, safety preflight, artifact collection and upload. Artifact `btc-paper-audit-53084735934`, ID 18380000308, 2,531 B, was downloaded; ZIP CRC and JSON parsing passed; SHA-256 `343d972d27be05c8fd1caee7ee1a9cbedd06deee58fe067c2d1c567d60f25edb` matched GitHub metadata.

The JSON records 4 input records, 0 duplicate observations, 0 hypothetical candidates, 0 resolved/unresolved/awaiting-causal-entry trades, and an empty trade list. Per-timeframe ledger summaries show 4 unique bars, with internal gap counts 81/39/18 for 15m/30m/1h. The separate full 24-hour calendar coverage section counts 3 in-window unique closed bars and 93/45/21 unobserved bars (3.125%/6.25%/12.5% coverage); it includes leading, internal and trailing missing bars, while the ledger gap count is based on gaps between ordered observed timestamps. Four capture records do not mean four complete 24-hour bars. Illustrative cost is 7 bps one-way per side, not measured execution. Performance-sufficiency, original Viprasol verification, profitability, Discord and automatic-trading flags are all false.

## Workflow/source and safety

Main capture cron is `7,12,22,27,37,42,52,57 * * * *` UTC and is explicitly best-effort. Daily audit cron is `28 23 * * *` UTC. Main Classic Macro-Off source keeps seven-factor scoring and incomplete-ADR blocking; Macro-On eight-factor provenance gating remains separate. No deterministic production source/test defect was identified, so no speculative code or cron repair was made. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading were introduced.

## Documentation provenance correction

PR #209's actual head at audit start was `c2c998758b18b16f203c543e6e109981bfd0d6df`, not the later SHA claimed in prior chat-only summaries. The branch did contain the Jan 1 10:59 checkpoint. This report and the following PROJECT_STATE/HANDOFF additions are committed to the existing PR branch; exact-head CI must be observed separately. PR #209 remains open and unmerged.


# January 1, 2027 — 14:59 Manila autonomous QA refresh

Production main was independently confirmed at `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (commit created 2026-12-07 19:32:02 UTC). This update is documentation-only on the existing audit branch; production main, source settings, workflows, Pages and trading permissions are unchanged.

## Fresh connected-GitHub verification

The current schedule-filtered workflow-run lookup returned successful main-branch `Capture BTC research candles` runs #625 and earlier, plus genuine scheduled daily audit #51. Latest observed scheduled capture remains #625 / run `53064634260`, created 2027-01-01 00:48:20 UTC (08:48:20 Manila). No #626 was present in the returned current schedule inventory by 06:59 UTC (14:59 Manila), making #625 approximately 371 minutes old. Recent gaps #622→#623, #623→#624 and #624→#625 were **477.85, 440.50 and 335.17 minutes**. These are materially outside the 15-minute objective. The connector lookup did not expose the exact requested unfiltered latest-100 Actions endpoint total/counts in this run, so no new total-run or all-event failure count is asserted here.

The first genuine scheduled capture remains [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a **push** smoke with two observations and is excluded from scheduled evidence. Pull-request and push runs are not counted as scheduled captures.

## Capture #625 actual archives

Downloaded all four actual GitHub artifact ZIPs. All ZIP CRC checks passed, JSON parsed, and computed SHA-256 matched GitHub artifact metadata:

- Raw candles artifact **18369764262**, 152,408 B, SHA-256 `441403ff9581e9d9e92dca6cb46c811fa3a8296810c62a8b5de72fc705f2adab`.
- Historical-only artifact **18370138366**, 4,758 B, SHA-256 `dc45a711c77cba55c3ed4bdbf12c62a35df06f49fdb49dd460374e2f86a3e953`.
- Liquidity Lab artifact **18369774232**, 727 B, SHA-256 `3ad81a08a06c2b78faa4d7c6bcdf2be9f68672b8a75b3ce942312bb3fd6d56a5`.
- Classic evidence artifact **18370881501**, 992 B, SHA-256 `7a4746cae16fdfabc978804bf542f1ff0d8eb083bde6c6ed2cf7f3ba96215539`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**, ordered and unique, with zero interval gaps and zero invalid OHLCV/negative volume. Classic Macro-Off #625: 15m bull/bear **1/5**, 30m **3/3**, 1h **0/6**; no new EMA9/21 crossover on any timeframe. ADR14 utilization was approximately **12.00% / 5.13% / 130.03%** for 15m/30m/1h; 1h is blocked by `ADR_EXHAUSTED`. No hypothetical direction or risk ladder was emitted.

## Daily audit #51 — corrected field interpretation

Genuine main/event=schedule run [#51 / 53084735934](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53084735934) completed successfully. Actual artifact `btc-paper-audit-53084735934`, ID **18380000308**, 2,531 B, was downloaded; ZIP CRC and JSON parsing passed; SHA-256 **343d972d27be05c8fd1caee7ee1a9cbedd06deee58fe067c2d1c567d60f25edb** matched GitHub metadata.

The JSON contains **4 read records**, **0 duplicate observations**, and **4 unique ledger bars per timeframe**. Ledger-specific missing counts are **81 / 39 / 18** (15m/30m/1h). Separately, the 24-hour closed-candle coverage object counts only bars whose close falls within its window: **3 / 96**, **3 / 48**, **3 / 24**, leaving **93 / 45 / 21** unobserved (3.125% / 6.25% / 12.5% coverage). This explains why ledger and coverage missing counts differ; they are different windows/metrics and must not be conflated.

Hypothetical candidates/open/closed/resolved: **0/0/0/0**; trades array empty; performance sufficiency false for every timeframe. Illustrative fee hypothesis is **7 bps per side**, not measured execution. Flags `originalViprasolVerified`, `profitableStrategyVerified`, `profitabilityClaimAllowed`, `discordEligible` and `automaticTrading` remain false. Four captures in the 24h schedule audit had creation gaps **477.85 / 440.50 / 335.17 minutes**; exact missed cron slots are explicitly unverified because the audit applies the current cron across the whole window despite historical cron changes. The post-rollout pilot is marked `READY_FOR_MANUAL_EVIDENCE_REVIEW`, not passed or reliable; observed coverage is still severely incomplete.

## Source and strategy status

Re-read all four required main-branch documents and inspected both workflow YAMLs plus `research/classic_macro_off.py` and `research/classic_decision.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC (best-effort); daily audit cron remains `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor provenance gating and experimental BTC-only Lab remain separate. Pine parity and profitability remain unverified. No deterministic code/test failure was established, so no speculative code or workflow changes were made. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.

---


# January 1, 2027 — 15:59 Manila audit refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. The four durable documents were read from main before this audit; main still carries its December 8 checkpoint. This update is documentation-only on PR #209 branch `audit/2026-12-20-capture576-daily39`; no production source, workflow, Pages, strategy settings or permissions changed.

## Fresh Actions inventory

Fetched the requested latest-100 endpoint. GitHub reports **2,196 total** Actions runs; the latest 100 contain **22 schedule** and **78 pull_request** events, all 100 successful, with no failure in this bounded page. This is not a full historical census. The relevant returned main/schedule executions include capture #626, #625, #624 and daily audits #51 and #50. The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke, not scheduled evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

## New scheduled capture #626

[Capture #626 / run 53108442270](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53108442270) completed successfully on **main**, **event=schedule**, production SHA above, created 2027-01-01 07:42:40 UTC (15:42:40 Manila). All 16 job steps passed, including compile/test preflight, public candle collection, Classic evaluation, compact evidence and all four uploads. Previous #625 / run 53064634260 was created 00:48:20 UTC; the observed run-creation gap is **414m20s**. At the 15:59 Manila cutoff, #626 was about 17m old; #627 was not present. The 15-minute objective remains unmet.

Downloaded all four actual #626 ZIPs. CRC passed, JSON parsed, and computed SHA-256 matched GitHub artifact metadata:

- Raw candles artifact **18389316417**, **152,153 B**, SHA-256 `c977d93a7b775d669f8acfe52a78d6735be395d93b1b7a041ae29723c5d6f146`.
- Historical-only artifact **18388428857**, **4,716 B**, SHA-256 `f4946af5d75cde90bec0d566ad4e1fbd35ee75b178c3dc54da054d5d0fe9de89`.
- Liquidity Lab artifact **18388952548**, **717 B**, SHA-256 `77b5a255d85361b77f94e4ab4b39c52444f2b983c1b358cf316ae98c49250e4e`.
- Classic evidence artifact **18388379045**, **929 B**, SHA-256 `b28296524f086182e719e575d8a288674556be358824528a41b3e5723d5ec9c3`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**; ordered unique timestamps, zero interval gaps and zero invalid OHLCV. Classic evidence: 15m bull/bear **5/0**, 30m **4/2**, 1h **2/3**; no new EMA crossover. All frames blocked by `OUTSIDE_EU_US_SESSION` and `NO_NEW_EMA_CROSS`; no hypothetical direction or risk ladder. ADR14 **2,224.2857 USDC**, utilization **18.70%**. Pine parity remains unverified.

## Daily paper audit #51 actual JSON

[Daily #51 / run 53084735934](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53084735934) is a genuine main/event=schedule success. Re-downloaded `btc-paper-audit-53084735934` (artifact **18380000308**, **2,531 B**); ZIP CRC and JSON passed; SHA-256 `343d972d27be05c8fd1caee7ee1a9cbedd06deee58fe067c2d1c567d60f25edb` matched metadata.

Actual JSON: **4 read records**, **0 duplicate observations**; ledger unique bars 15m/30m/1h **4/4/4**, ledger missing **81/39/18**. Separate 24h window has **3/3/3** unique bars, missing **93/45/21**, coverage **3.125%/6.25%/12.5%**; internal gaps **50/24/11**, leading **31/15/7**, trailing **12/6/3**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; trades array empty. Fee hypothesis **7 bps per side**, illustrative, not measured. All `performanceSufficient`, original parity, profitability, Discord and automatic-trading flags remain false. Zero trades and sparse coverage are not profitability evidence.

## Source and safeguards

Re-read main capture and daily-audit workflows and `research/classic_macro_off.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC, best-effort. Daily cron remains `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. No deterministic code/test failure was identified; no production code or cron change was made. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.

## PR verification

PR #209 remains open and unmerged. CI [#1378](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53104088425) passed for prior head `5900cb964a1eeec1d1595f0bf296263a950808b3`; a newer PR CI run [#1380 / 53110288427](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53110288427) was in progress for intermediate head `3e89988bbf84e5a72e49f2544de9e56f1b1091ff` at read-back. Neither result certifies the final documentation head created after those runs. This is pull_request CI, not scheduled capture evidence.


---

# January 1, 2027 — 16:59 Manila autonomous QA refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (last main commit 2026-12-07 19:32:02 UTC). PR #209 remains open and unmerged; its actual current head at this audit is `c279bd90f1c93b59cad4b79622ac82769c6c5b8d`. Exact-head research safety CI #1382 passed for that head (pull_request event), not a scheduled market-data run. The latest-100 Actions API reports 2,200 total runs; the returned 100 are 78 pull_request and 22 schedule, all 100 successful. This bounded page is not a complete historical failure census.

## New scheduled capture #626

[Run #626 / 53108442270](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53108442270) is a completed successful **main/event=schedule** capture on production SHA above, created 2027-01-01 07:42:40 UTC / 15:42:40 Manila. It is the latest capture in the latest-100 API page. Previous #625 / 53064634260 was created 00:48:20 UTC / 08:48:20 Manila; the interval is **414.33 minutes**. At the 16:59:56 Manila audit cutoff #626 was about **77.3 minutes old**; #627 was not present. Cadence remains far below the 15-minute objective.

Downloaded all four actual #626 archives. ZIP CRC returned no corrupt members, JSON parsed, and independently calculated SHA-256 matched GitHub artifact metadata:
- Raw candles artifact **18389316417**, **152,153 B**, SHA-256 `c977d93a7b775d669f8acfe52a78d6735be395d93b1b7a041ae29723c5d6f146`.
- Liquidity Lab artifact **18388952548**, **717 B**, SHA-256 `77b5a255d85361b77f94e4ab4b39c52444f2b983c1b358cf316ae98c49250e4e`.
- Historical-only artifact **18388428857**, **4,716 B**, SHA-256 `f4946af5d75cde90bec0d566ad4e1fbd35ee75b178c3dc54da054d5d0fe9de89`.
- Compact Classic evidence artifact **18388379045**, **929 B**, SHA-256 `b28296524f086182e719e575d8a288674556be358824528a41b3e5723d5ec9c3`.

Raw closed candle arrays contain 15m/30m/1h **2,600/1,300/650** bars; timestamps are ordered and unique, with zero duplicate timestamps. The raw archive JSON parsed and all four archive checks passed. Historical-only remains explicitly separate from prospective evidence.

## Daily audit #51 actual JSON

[Daily #51 / 53084735934](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53084735934) is a genuine successful main/event=schedule execution. Actual artifact `btc-paper-audit-53084735934`, ID **18380000308**, **2,531 B**, passed ZIP CRC, JSON parsing and SHA-256 comparison (`343d972d27be05c8fd1caee7ee1a9cbedd06deee58fe067c2d1c567d60f25edb`). JSON: **4 read records**, **0 duplicate observations**. Ledger unique bars/missing: 15m **4/81**, 30m **4/39**, 1h **4/18**. Its separate 24-hour coverage window reports **3/96**, **3/48**, **3/24** observed/expected; missing **93/45/21**; coverage **3.125%/6.25%/12.5%**; internal gaps **50/24/11**. Hypothetical candidates/open/closed/resolved/unresolved are all **0**; trade array empty. Illustrative cost assumption is **7 bps per side**, not measured execution. Assumptions include first-observation deduplication, causal later-candle-open entry, gap restrictions, stop-first same-bar resolution and adverse stop-gap pricing. All performance sufficiency, original parity, profitability, Discord and automatic-trading flags remain false. Sparse data and zero trades do not establish profitability.

## Source and preservation

Main capture workflow cron remains `7,12,22,27,37,42,52,57 * * * *` UTC (best-effort); daily audit cron remains `28 23 * * *` UTC. Classic Macro-Off source remains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. No deterministic source/test failure was established; no production code, cron, Pages, source settings or permissions were changed. November 21 #44898036259 remains a **push** smoke (not scheduled evidence); #44897289838 remains the first genuine scheduled capture. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Original Pine parity and profitability remain unverified.


# January 1, 2027 — 17:59 Manila autonomous QA refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (last main commit 2026-12-07 19:32:02 UTC). This is a documentation-only checkpoint on PR #209; no production code, workflow, Pages, strategy settings, secrets, Discord permissions or wallet permissions changed.

## Fresh Actions inventory

Fetched `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100` at 2027-01-01 09:59 UTC. GitHub reports **2,201** total runs; the latest 100 contain **79 pull_request and 21 schedule**, all 100 completed successfully. No failed execution appears in this bounded latest-100 sample; this is not a full historical failure census.

The latest genuine main/event=schedule capture is [#626 / 53108442270](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53108442270), created 2027-01-01 07:42:40 UTC / 15:42:40 Manila on production SHA `759bf4d`. #627 was not present at the 17:59 Manila cutoff. Latest 10 successful scheduled captures are #617–#626; all nine intervals exceed 15 minutes (and 60 minutes). Interval min **248.77m**, median **414.33m**, P90/max **477.85m**. #625→#626 was **414.33m**. The 15-minute objective remains unmet. GitHub cron remains best-effort; no speculative schedule change was made.

November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a **push** smoke, not scheduled evidence; it had only two observed bars. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture. Push/pull_request/workflow_dispatch and non-main runs are excluded from prospective schedule counts.

## Capture #626 artifact integrity

Fetched all four actual artifact ZIPs and independently checked ZIP CRC, JSON parsing and SHA-256 against GitHub artifact metadata. All four passed:

- Raw candles artifact **18389316417**, **152,153 B**, SHA-256 `c977d93a7b775d669f8acfe52a78d6735be395d93b1b7a041ae29723c5d6f146`.
- Historical-only artifact **18388428857**, **4,716 B**, SHA-256 `f4946af5d75cde90bec0d566ad4e1fbd35ee75b178c3dc54da054d5d0fe9de89`.
- Liquidity Lab artifact **18388952548**, **717 B**, SHA-256 `77b5a255d85361b77f94e4ab4b39c52444f2b983c1b358cf316ae98c49250e4e`.
- Compact Classic evidence artifact **18388379045**, **929 B**, SHA-256 `b28296524f086182e719e575d8a288674556be358824528a41b3e5723d5ec9c3`.

Raw closed bars 15m/30m/1h **2,600/1,300/650**; duplicate timestamps **0/0/0**, interval gaps **0/0/0**, invalid OHLCV **0/0/0**, and all timestamp arrays ordered. Classic Macro-Off scores: 15m bull **5/7**, 30m bull **4/7** / bear **2/7**, 1h bull **2/7** / bear **3/7**. No new EMA crossover on any timeframe; all candidate directions null. ADR14 **2,224.29 USDC**, utilization **18.70%**. Session and crossover gates blocked candidate generation. This is a research observation, not parity or profitability evidence.

## Scheduled daily paper audit #51 — actual JSON

[#51 / 53084735934](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53084735934) is a genuine main/event=schedule success. Downloaded actual artifact `btc-paper-audit-53084735934`, artifact **18380000308**, **2,531 B**; ZIP CRC and JSON parsing passed; SHA-256 matched metadata: `343d972d27be05c8fd1caee7ee1a9cbedd06deee58fe067c2d1c567d60f25edb`.

JSON: **4 read records**, **0 duplicate observations**. Ledger unique bars 15m/30m/1h **4/4/4**, ledger missing bars **81/39/18**. The separate 24h window observed **3/3/3** of **96/48/24**, missing **93/45/21** (coverage **3.125%/6.25%/12.5%**); the fourth ledger observation is outside that coverage window. 24h unobserved bars split into leading/internal/trailing: 15m **31/50/12**, 30m **15/24/6**, 1h **7/11/3**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**. Illustrative fee assumption **7 bps per side**, not measured execution cost. All `performanceSufficient`, original parity, profitable strategy, Discord and automatic-trading flags remain false.

Collector source run IDs in #51 are #625, #624, #623 and #622; capture #626 occurred after the audit's 24h cutoff and is not included. Daily audit #50 artifact was also re-downloaded: **3 records**, **0 duplicates**, coverage **3/96, 3/48, 3/24**, missing **93/45/21**, zero hypothetical trades, illustrative 7 bps/side, all sufficiency/profitability flags false. Both daily audits are schedule events, not push smoke runs. Their creation times are about 4h after the configured 23:28 UTC cron, consistent with substantial scheduling delay; the connector does not expose nominal scheduled-at timestamps, so this remains an observed discrepancy rather than a proven queue-duration measurement.

## CI and source safeguards

PR #209 remains open/unmerged on `audit/2026-12-20-capture576-daily39` at head `52efb6838891e2810a758f46f618b532270589d0`. Research-safety CI [#1383 / 53116435791](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53116435791) passed for that exact head (pull_request event, not scheduled market-data evidence).

Main capture workflow still uses UTC cron `7,12,22,27,37,42,52,57 * * * *`; daily audit workflow uses `28 23 * * *`. `research/classic_macro_off.py` remains EMA9/21, 7 factors, minimum 5/7, ADR14, ATR14×1.5 and 1R/2R/3R; `research/classic_decision.py` preserves separate eight-factor Macro-On provenance gating. BTC-only Lab remains separate. Pine parity and profitability remain unverified.

No deterministic production code/test defect was established. No production source, schedule, Pages, strategy setting, secret, paid feed, live Discord alert, wallet order or automatic-trading permission changed. Next: verify #627 and daily #52 only when they actually occur; investigate the multi-hour capture cadence and audit cron delay; continue independent Classic Macro-Off Pine parity tests.


# January 1, 2027 — 19:59 Manila audit refresh (11:59 UTC)

Production main verified at `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. The four required main documents were read before source/Actions inspection. The latest-100 Actions endpoint was not directly retrievable through the connected GitHub actions-run connector (it exposes per-commit/per-event run queries, not the repository-wide endpoint); therefore no claim is made about a global mixed-event latest-100 census. A fresh connected-GitHub query for `event=schedule` on main returned 100 scheduled workflow runs: all 100 completed successfully, with no scheduled failure or incomplete result in that returned set. Workflow breakdown: Capture BTC research candles 50/50 success; BTC paper research daily audit 12/12; historical-only archive audit 13/13; prospective liquidity Lab paper ledger 13/13; single liquidity entry-swap historical Lab 12/12. A separate push query for the main SHA returned one successful Verify research safety run; pull_request query for that SHA returned none. These filtered results are not the repository-wide mixed-event endpoint.

## Latest scheduled capture #626 — actual archive audit

[Capture #626 / 53108442270](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53108442270) is a completed main/event=schedule success on production SHA above. All 16 job steps passed, including compile/test safety gate, closed-candle collection, seven-factor evaluation, forward evidence generation, and four artifact uploads. Its four actual downloaded ZIPs passed ZIP CRC and JSON parsing; independently computed archive SHA-256 matched GitHub artifact digest metadata:

- Raw candle archive artifact 18389316417, 152,153 B, SHA-256 `c977d93a7b775d669f8acfe52a78d6735be395d93b1b7a041ae29723c5d6f146`.
- Historical-only artifact 18388428857, 4,716 B, SHA-256 `f4946af5d75cde90bec0d566ad4e1fbd35ee75b178c3dc54da054d5d0fe9de89`.
- Liquidity Lab artifact 18388952548, 717 B, SHA-256 `77b5a255d85361b77f94e4ab4b39c52444f2b983c1b358cf316ae98c49250e4e`.
- Compact Classic evidence artifact 18388379045, 929 B, SHA-256 `b28296524f086182e719e575d8a288674556be358824528a41b3e5723d5ec9c3`.

Raw closed candles: 15m/30m/1h 2,600/1,300/650. Independent checks found ordered unique timestamps, zero duplicate timestamps, zero interval gaps, and zero invalid OHLCV/negative volume. Historical-only archive explicitly sets `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`; it is not prospective evidence.

Classic Macro-Off #626 evidence: 15m bull/bear 5/0, 30m 4/2, 1h 2/3; no new EMA9/21 crossover on any timeframe. All three are blocked by session and/or no-new-cross gates; no hypothetical trade or risk ladder. ADR14 2,224.2857 USDC, utilization 18.70%. Macro-On eight-factor remains separately provenance-gated; BTC-only Lab remains separate and experimental. Original Viprasol Pine parity remains unverified.

## Capture cadence — latest ten scheduled captures

Artifact creation timestamps (used as a proxy for run creation; they are a few seconds after the run starts) for #617–#626 yield nine intervals: minimum 248.75m, median 414.33m, maximum 477.90m; all 9/9 exceed 15 minutes and 9/9 exceed 60 minutes. Latest #625→#626 interval is 414.33m. #626 artifact was created 2027-01-01 07:42:52 UTC / 15:42:52 Manila; at the 19:59 Manila cutoff it was about 4h17m old and no #627 appeared in the returned scheduled-run set. The 15-minute collection target remains unmet. GitHub cron is best-effort; no production scheduler change is authorized or implied.

## Scheduled daily paper audits #49–#51 — actual JSON archives

The latest three actual main/event=schedule daily audits were #49 [52672067425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52672067425), #50 [52896081020](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/52896081020), and #51 [53084735934](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53084735934). Their actual `btc-paper-audit-*` ZIPs all passed CRC and JSON parsing; computed ZIP SHA-256 matched GitHub artifact digest metadata:

- #49 artifact 18206764068, 2,517 B, SHA-256 `f53fa55673e18b2aa3a81886aa00d5564c78bca54ba7347411cdfeff58d8bd5e`.
- #50 artifact 18301081999, 2,490 B, SHA-256 `4a5cfd079798443935625732555eb496bec42f430510d305ed7871b94c91e658`.
- #51 artifact 18380000308, 2,531 B, SHA-256 `343d972d27be05c8fd1caee7ee1a9cbedd06deee58fe067c2d1c567d60f25edb`.

JSON results: #49 readRecords=4, duplicateObservations=0, unique ledger bars 4/4/4 and ledger missing 67/32/15; #50 readRecords=3, duplicates=0, unique bars 3/3/3 and ledger missing 50/24/11; #51 readRecords=4, duplicates=0, unique bars 4/4/4 and ledger missing 81/39/18 (15m/30m/1h order). In the separate 24h coverage window, #49 observed 4/4/4 of 96/48/24 (4.17%/8.33%/16.67%); #50 and #51 observed 3/3/3 (3.125%/6.25%/12.5%). #51's 4 ledger records but 3 in-window bars are not contradictory: one record is outside the 24h coverage window. Every timeframe in all three audits has performanceSufficient=false. Each has zero hypothetical candidates, open, closed, resolved or unresolved trades; empty trades arrays. Fee assumption is 7 bps per side, illustrative, not measured execution. Flags originalViprasolVerified, discordEligible, automaticTrading, profitableStrategyVerified and profitabilityClaimAllowed are false. Zero trades and sparse observations are not evidence of profitability.

The daily audit #51 was created 2027-01-01 03:51:46 UTC / 11:51:46 Manila, roughly 4h24m after the configured 23:28 UTC / 07:28 Manila cron time. This is a delayed execution, not a failed run. Next daily scheduled execution #52 was not yet due/observed at cutoff.

## Source and safety

Re-read main capture and daily-audit workflow definitions, `research/classic_macro_off.py` and `research/classic_decision.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron remains `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. No deterministic production source/test failure was identified; capture #626's source/test gate passed. Public Pages, production source settings, cron, secrets, Discord permissions and wallet/trading permissions were not changed. No paid feeds, live Discord trade alerts, wallet orders or automatic trading. Original Viprasol parity and profitability remain unverified.


## January 1, 2027 — 20:59 Manila connected-GitHub QA

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (Dec 7). Re-read main PROJECT_STATE.md, DECISIONS.md, HANDOFF.md and research/VERIFICATION_STATUS.md; the three status documents still carry the Dec 8 checkpoint. PR #209 remains open/unmerged, head `76b078a6e7d8e72021a7365ce9fcbd6f7daa22ea`, base main. CI #1386 passed for that exact prior PR head (pull_request; not market-data evidence).

Fetched exact latest-100 Actions endpoint: total_count 2,205, 100 returned; 22 schedule and 78 pull_request, all 100 successful, no failures in this bounded page. This is not a full-history failure census. Latest ten returned scheduled main captures are #617–#626; all successful. Latest #626 / run 53108442270, created 2027-01-01 07:42:40 UTC (15:42:40 Manila), is main/event=schedule on production SHA. #625→#626 gap is 414.33 minutes; #626 remains latest at 20:59 Manila and is about 5h16m old. #627 not observed. The 15-minute cadence remains unmet.

Downloaded all four actual #626 archives. ZIP CRC and JSON parsing passed; SHA-256 matched GitHub artifact metadata: raw candles artifact 18389316417, 152,153 B, `c977d93a7b775d669f8acfe52a78d6735be395d93b1b7a041ae29723c5d6f146`; liquidity Lab 18388952548, 717 B, `77b5a255d85361b77f94e4ab4b39c52444f2b983c1b358cf316ae98c49250e4e`; historical-only 18388428857, 4,716 B, `f4946af5d75cde90bec0d566ad4e1fbd35ee75b178c3dc54da054d5d0fe9de89`; compact evidence 18388379045, 929 B, `b28296524f086182e719e575d8a288674556be358824528a41b3e5723d5ec9c3`. Raw candle arrays: 15m/30m/1h 2,600/1,300/650; unique ordered timestamps and no interval gaps or invalid OHLCV. Capture job safety/test and substantive collection/evaluation/archive steps all passed.

Actual #626 Classic Macro-Off evidence: 15m bull/bear 5/0, 30m 4/2, 1h 2/3; no crossover, all blocked outside EU/US session and no new EMA cross. ADR14 2,224.2857 USDC, utilization 18.7026%. No hypothetical direction or risk ladder. Macro-On remains separately NQ1!-provenance gated; BTC Lab remains separate. Macro-Off settings remain EMA9/21, seven factors/5-of-7, ADR14, ATR14×1.5, 1R/2R/3R. Pine parity and profitability remain unverified.

Actual scheduled daily audit #51 / run 53084735934 artifact 18380000308, 2,531 B, ZIP CRC/JSON passed, SHA-256 `343d972d27be05c8fd1caee7ee1a9cbedd06deee58fe067c2d1c567d60f25edb`. JSON: 4 read records, 0 duplicate observations; ledger missing 81/39/18 (15m/30m/1h); 24h observed 3/3/3 of 96/48/24, missing 93/45/21, coverage 3.125%/6.25%/12.5%. Candidates/open/closed/resolved/unresolved all zero. Illustrative cost 7 bps per side, not measured. All performanceSufficient flags false; originalViprasolVerified, discordEligible, automaticTrading and profitableStrategyVerified false. Schedule-health section reports four successful scheduled runs, zero failed/incomplete, but exact missed cron slots unverified and its 192-current-cron-opportunity ratio can mislead across cron changes. Zero trades / sparse sample is not profitability evidence. Daily #52 not yet observed.

Historical provenance preserved: #44898036259 is the Nov 21 push smoke (not scheduled); #44897289838 is the first genuine schedule capture. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. No production source, cron, Pages or settings changed; no deterministic source/test defect identified.


---

# January 1, 2027 — 21:59 Manila connected-GitHub audit refresh

Fresh cutoff: 2027-01-01 21:59:59 Manila (13:59:59 UTC). First read production-main PROJECT_STATE.md, DECISIONS.md, HANDOFF.md and research/VERIFICATION_STATUS.md. Current production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`, commit dated 2026-12-07 19:32:02 UTC. Main's four durable documents remain on the December 8 checkpoint; this update is on existing PR #209 branch `audit/2026-12-20-capture576-daily39`, not production main. PR #209 is open and unmerged.

## Exact latest-100 Actions endpoint

Fetched `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100`. GitHub reports **2,206 total** runs. The returned 100 contain **79 pull_request** and **21 schedule**, all **100 success**, **0 failures** in this bounded page. This is not a complete historical failure census. Nine successful main/event=schedule `Capture BTC research candles` runs are present, #618–#626; three successful main/event=schedule daily audits are present, #49–#51. Do not count PR or push runs as scheduled evidence.

Historical provenance remains: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) on 2026-11-21 is a push smoke and not a scheduled paper-audit success; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

## Capture cadence

Latest successful scheduled capture is #626 [run 53108442270](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53108442270), main SHA above, created **2027-01-01 15:42:40 Manila**. #627 is not present in the latest-100 inventory. At cutoff #626 is about **377.3 minutes old**.

The eight intervals across #618–#626 are **461.25, 441.03, 328.63, 248.77, 477.85, 440.50, 335.17 and 414.33 minutes**: minimum **248.77m**, median **427.42m**, maximum **477.85m**; **8/8 exceed 15m** and **8/8 exceed 60m**. The workflow .github/workflows/btc-forward-capture.yml still uses best-effort cron `7,12,22,27,37,42,52,57 * * * *` UTC. This is not a reliable 15-minute collector. No workflow schedule change was made.

## Capture #626 actual archive integrity

Downloaded all four actual GitHub artifact ZIPs, ran ZIP CRC tests, parsed every JSON member, and independently matched whole-archive SHA-256 to GitHub artifact digests. **4/4 passed**:
- Raw candles artifact **18389316417**, **152,153 B**, SHA-256 `c977d93a7b775d669f8acfe52a78d6735be395d93b1b7a041ae29723c5d6f146`.
- Liquidity Lab artifact **18388952548**, **717 B**, SHA-256 `77b5a255d85361b77f94e4ab4b39c52444f2b983c1b358cf316ae98c49250e4e`.
- Historical-only artifact **18388428857**, **4,716 B**, SHA-256 `f4946af5d75cde90bec0d566ad4e1fbd35ee75b178c3dc54da054d5d0fe9de89`.
- Classic evidence artifact **18388379045**, **929 B**, SHA-256 `b28296524f086182e719e575d8a288674556be358824528a41b3e5723d5ec9c3`.

Raw closed candles are 15m/30m/1h **2,600/1,300/650**. Independent validation found zero duplicate or non-increasing timestamps, zero interval gaps, and zero invalid OHLCV/negative volume. Historical-only archive is explicitly excluded from forward observations. Capture job steps, including compileall/unittest, collection, seven-factor evaluation, evidence generation and all four uploads, completed successfully.

Classic Macro-Off #626 evidence: 15m bull/bear **5/0**, 30m **4/2**, 1h **2/3**; no EMA9/21 crossover, so no hypothetical direction or risk ladder. ADR14 **2,224.2857 USDC**, utilization **18.70%**. Session and crossover gates blocked entries. Source research/classic_macro_off.py still documents source-supported macroFactorOnInput=false, seven factors, effective 5/7 threshold, ADR14 gate and ATR14 risk ladder. research/classic_decision.py keeps the eight-factor Macro-On provenance gate separate. Original Pine parity remains false; VWAP/session boundaries, HTF RSI merge, DMI/ADX initialization and ATR warmup remain unverified. Macro-On eight-factor and BTC-only experimental Lab remain separate.

## Scheduled daily paper audit #51 actual JSON

Latest genuine scheduled daily audit is #51 [run 53084735934](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53084735934), event=schedule, branch=main, created **2027-01-01 11:51:46 Manila**. #49 and #50 are also successful scheduled runs in the latest-100 page. #52 is not yet due; workflow cron is `28 23 * * *` UTC (07:28 Manila), so #51's artifact was created about 4h24m after that day's nominal slot. No completed scheduled daily-audit failure appears in the latest-100 page.

Downloaded actual `btc-paper-audit-53084735934` ZIP (artifact **18380000308**, **2,531 B**). ZIP CRC and JSON parsing passed; SHA-256 `343d972d27be05c8fd1caee7ee1a9cbedd06deee58fe067c2d1c567d60f25edb` matches GitHub metadata. JSON reports **4 read records**, **0 duplicate observations**; ledger unique bars 15m/30m/1h **4/4/4**, ledger missing bars **81/39/18**. Separate 24h window has **3/96**, **3/48**, **3/24** unique observed bars; missing **93/45/21**; coverage **3.125% / 6.25% / 12.5%**; internal gaps **50/24/11**. Four ledger records versus three in-window bars is explained by one record outside the 24h window.

Hypothetical candidates/open/closed/resolved/unresolved = **0/0/0/0/0**; trades array empty; all performanceSufficient flags false. Cost assumption is **7 bps per side**, illustrative and not measured. JSON preserves causal later-candle-open entries, deduplication, stop-first same-bar resolution, adverse stop-gap pricing, TP1-to-breakeven on later bars and data-gap restrictions. Its schedule-health report records 4 scheduled successes, 0 failures, 0 incomplete, but explicitly says exact missed cron slots are not verified; configured opportunity ratio is not an exact missed-slot count. Zero trades and sparse observations are not profitability evidence.

## CI and safeguards

Latest-100 contains successful PR safety run #1387 [run 53141994684](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53141994684), testing exact PR head **7ac66d960eb3736c68b6c0395f0ff6bd8f567d9a**. Its offline-tests job passed syntax check, offline market-data/parity tests, and the check that no live alert workflow exists. This is a pull_request CI success, not a scheduled capture. PR #209 remains open/unmerged; production main and Pages remain unchanged.

No deterministic production source/test defect was identified. No production source, cron, Pages, strategy settings, secrets, Discord permissions, wallet orders or trading permissions changed. No paid feeds, secrets, live Discord alerts or automatic trading were introduced. Original Viprasol parity and profitability remain unverified.


# January 1, 2027 — 22:01 Manila connected-GitHub audit refresh

Fresh cutoff: 2027-01-01 22:01 Manila (14:01 UTC). Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; PR #209 remains open/unmerged with head `acbe0538d4c214b1db4be05a32144c60e5fea1f1`. The latest-100 API endpoint reports total_count **2,207**; the returned 100 contain **79 pull_request and 21 schedule**, all 100 completed successfully, with **0 failures in this bounded page**. This is not a complete historical failure census. Scheduled main-branch entries include capture #618–#626 and daily audits #49–#51; push and pull_request executions are not counted as prospective evidence.

## Capture #626 cadence and integrity

Latest genuine scheduled capture remains [#626 / 53108442270](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53108442270), main/event=schedule, SHA `759bf4d...`, created 2027-01-01 07:42:40 UTC / 15:42:40 Manila. No #627 is present in the latest-100 inventory by this cutoff. The nine captures #618–#626 have eight creation-time intervals: minimum **248.77 min**, median **427.42 min**, maximum **477.85 min**; **8/8** exceed 15 minutes and **8/8** exceed 60 minutes. At cutoff #626 is about **379.3 minutes** old. This confirms the 15-minute objective remains materially unmet; GitHub schedule is best-effort and the exact missed cron slots are not established.

Fetched and downloaded all four actual #626 ZIP artifacts. Each ZIP CRC passed, JSON parsed, and independently calculated whole-archive SHA-256 matched GitHub artifact metadata:
- Raw candles artifact **18389316417**, **152,153 B**, SHA-256 `c977d93a7b775d669f8acfe52a78d6735be395d93b1b7a041ae29723c5d6f146`.
- Liquidity Lab artifact **18388952548**, **717 B**, SHA-256 `77b5a255d85361b77f94e4ab4b39c52444f2b983c1b358cf316ae98c49250e4e`.
- Historical-only artifact **18388428857**, **4,716 B**, SHA-256 `f4946af5d75cde90bec0d566ad4e1fbd35ee75b178c3dc54da054d5d0fe9de89`.
- Compact Classic evidence artifact **18388379045**, **929 B**, SHA-256 `b28296524f086182e719e575d8a288674556be358824528a41b3e5723d5ec9c3`.

Raw candle arrays contain 15m/30m/1h **2,600/1,300/650** closed bars. Independent numeric OHLCV checks found zero duplicate timestamps, zero interval gaps, zero non-increasing timestamps and zero invalid OHLCV/negative-volume records. Historical-only JSON remains excluded from prospective observations. Classic Macro-Off #626: 15m bull/bear **5/0**, 30m **4/2**, 1h **2/3**; no EMA9/21 crossover and no hypothetical direction/risk ladder. ADR14 **2,224.2857 USDC**, utilization **18.70%**. No candidate was authorized.

## Daily paper audit #51 — actual JSON

[Daily #51 / 53084735934](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53084735934) is a completed main/event=schedule success. Its actual `btc-paper-audit-53084735934` archive (artifact **18380000308**, **2,531 B**) was downloaded. ZIP CRC passed; JSON parsed; SHA-256 `343d972d27be05c8fd1caee7ee1a9cbedd06deee58fe067c2d1c567d60f25edb` matched GitHub metadata.

JSON: **4 read records**, **0 duplicate observations**. Ledger unique bars 15m/30m/1h **4/4/4**, ledger missing **81/39/18**. Separate 24-hour coverage: **3/96**, **3/48**, **3/24** observed (**3.125%, 6.25%, 12.5%**), missing **93/45/21**; internal gaps **50/24/11**. Four ledger observations versus three in-window observations are consistent because one record lies outside the 24-hour coverage window. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; trades array empty; all `performanceSufficient=false`. Illustrative fee assumption **7 bps per side**, not measured execution cost. The JSON's schedule-health section reports four scheduled captures in its 24h window, four completed successes, zero completed failures and zero incomplete runs; its 192 current-cron opportunity denominator is explicitly potentially misleading across cron changes, and exact missed slots are not verified. Daily #52 is not present; its configured cron is 23:28 UTC (07:28 Manila), which had not yet arrived at this cutoff.

## CI, provenance and safeguards

Latest PR safety run [#1388 / 53148717108](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53148717108) is a successful **pull_request** execution on exact PR head `acbe0538d4c214b1db4be05a32144c60e5fea1f1`; its syntax, offline market-data/parity tests and no-live-alert-workflow checks all passed. It is not a scheduled capture or daily audit.

Historical references were checked directly: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a successful **push** daily-audit smoke; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine **schedule** capture. The two events are not interchangeable.

Main source re-read: capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron remains `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. Original Pine parity, execution-cost validation and profitability remain unverified. No deterministic production source/test failure was established; no production code, workflow, Pages, source settings, credentials, Discord alerts, wallet orders or trading permissions changed.


# January 1, 2027 — 23:59 Manila connected-GitHub audit

Fresh cutoff: 2027-01-01 23:59:51 Manila (15:59:51 UTC). Production main is still `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; PR #209 is open and unmerged. The exact latest-100 Actions endpoint reports total_count **2,208**, with **79 pull_request and 21 schedule** runs; all 100 succeeded and none failed in that bounded page. A separate all-failures query returns **15 historical failures**, all non-scheduled (PR/push); the schedule+failure query returns **0**. Do not describe the repository as having zero historical failures. Latest-100 event/schedule query returned 100 scheduled runs, all successful; capture workflow contributes 50 runs (#577–#626), daily paper audit 12 (#40–#51), and other scheduled research workflows are separate.

## Capture #626 and cadence

Latest main/event=schedule capture is [#626 / 53108442270](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53108442270), created 2027-01-01 07:42:40 UTC / 15:42:40 Manila, on main SHA above. No #627 exists in the current schedule run inventory. Across 50 successful scheduled captures #577–#626, 49 creation-time intervals have min **173.93 min**, median **365.37 min**, P90 **464.52 min**, max **641.50 min**; **49/49** exceed 15 minutes and **49/49** exceed 60 minutes. Latest #625→#626 gap is **414.33 minutes**; at cutoff #626 is about **497.2 minutes** old. Exact missed cron slots are not inferred from this run list.

Downloaded the actual #626 raw-candle ZIP again (artifact **18389316417**, **152,153 B**); ZIP CRC passed, all JSON parsed, and computed SHA-256 **c977d93a7b775d669f8acfe52a78d6735be395d93b1b7a041ae29723c5d6f146** matched GitHub artifact digest. Raw 15m/30m/1h closed arrays contain **2,600/1,300/650** bars; independent timestamp/OHLCV checks found zero duplicates, gaps, out-of-order timestamps or invalid candles. Reconfirmed the other #626 artifact metadata: Lab ID **18388952548**, 717 B; historical-only ID **18388428857**, 4,716 B; compact evidence ID **18388379045**, 929 B. Historical-only remains excluded from prospective observations. #626 compact Classic evidence has 15m/30m/1h bull/bear **5/0, 4/2, 2/3**, no EMA9/21 cross, no candidate or risk ladder; ADR14 **2,224.2857 USDC**, utilization **18.70%**.

## Daily paper audit #51

Latest main/event=schedule daily audit remains [#51 / 53084735934](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53084735934). #52 is not present and is not due until 23:28 UTC / 07:28 Manila on Jan 2. Re-downloaded actual archive **18380000308**, **2,531 B**; CRC passed, JSON parsed, SHA-256 **343d972d27be05c8fd1caee7ee1a9cbedd06deee58fe067c2d1c567d60f25edb** matched metadata. JSON: **4 read records**, **0 duplicates**; ledger unique bars 15m/30m/1h **4/4/4**, ledger missing **81/39/18**. Separate 24h coverage is **3/96, 3/48, 3/24** (3.125%, 6.25%, 12.5%); missing **93/45/21**, with internal gaps **50/24/11**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; trades array empty. Illustrative cost assumption **7 bps per side**, not measured execution. All performanceSufficient flags false. Schedule JSON reports four scheduled successes and zero completed failures in its window, but explicitly does not verify exact missed cron slots. Sparse observations and zero trades are not profitability evidence.

## Source, failures, CI and safeguards

Re-read main capture and daily audit workflows plus Classic Macro-Off source. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron remains `28 23 * * *` UTC. Classic remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. Pine parity is not certified: VWAP/session anchor, HTF RSI/security merge, DMI/ADX and ATR initialization still need independent source parity evidence.

Historical references rechecked: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a successful **push** daily-audit smoke; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine **schedule** capture. The all-failures endpoint lists 15 historical failures, including push daily audit #44897739711 and several push/PR safety or historical-backtest runs; none is a scheduled failure. PR safety CI [#1389 / 53155609431](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53155609431) passed on exact PR head **4a92c158c50a3add61f1884b9be5ef1bc41b2c04**. This is pull_request CI, not market-data evidence.

No deterministic production source/test defect was identified. No production source, workflows, cron, Pages, strategy settings, secrets, Discord permissions, wallet orders or trading permissions changed. No paid feeds, live Discord alerts or automatic trading. Research remains paper-only; original Pine parity and profitability remain unverified.


# January 2, 2027 — 01:59 Manila autonomous audit refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Read the four required documents from main before inspection. Retrieved the exact latest-100 Actions endpoint: GitHub total_count **2,211**; the returned 100 comprise **78 pull_request and 22 schedule**, all **100 successful**, zero failures in this bounded page. No push event appears in this page. This is not a historical all-time failure census.

## New scheduled capture #627

[Capture #627 / 53163568505](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53163568505) is a completed **main/event=schedule** success on production SHA above, created **2027-01-01 16:08:22 UTC / 2027-01-02 00:08:22 Manila**. Its predecessor #626 was created 2027-01-01 07:42:40 UTC, giving an **8h25m42s** interval. The latest ten scheduled captures #618–#627 yield nine intervals: minimum **248.77m**, median **440.50m**, maximum **505.70m**; **9/9 exceed 15 minutes and 9/9 exceed 60 minutes**. At 01:59 Manila, #627 was about **1h51m** old. The 15-minute objective remains critically unmet.

Downloaded the actual raw archive `btc-research-candles-53163568505`, artifact **18411088555**, **151,847 B**. ZIP CRC passed, JSON parsed, and computed SHA-256 **030132ec1497ec40491577d6b050beeff8adccdc435b5538d15a42740e60c95c** matches GitHub artifact metadata. Raw closed candles: 15m/30m/1h **2,600/1,300/650**, each ordered with unique timestamps, zero interval gaps and zero invalid OHLCV/negative volume. The other three #627 artifacts are present and unexpired in GitHub metadata, but their ZIP bytes were not independently downloaded in this audit; metadata digests are not represented as independent byte verification.

Classic Macro-Off #627 evidence: 15m bull/bear **0/6**, 30m **1/5**, 1h **1/5**; no new EMA9/21 crossover and no hypothetical direction/risk ladder. ADR14 **2,224.2857 USDC**, utilization **45.09%**. The record explicitly keeps originalViprasolVerified, Discord eligibility and automatic trading false. Historical-only candles remain excluded from prospective observations.

## Latest scheduled daily paper audit

Latest in the exact latest-100 page remains [daily #51 / 53084735934](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53084735934), a genuine **main/event=schedule** success. Daily #52 is not yet due; configured cron `28 23 * * * UTC` corresponds to **07:28 Manila on January 2**.

Downloaded actual `btc-paper-audit-53084735934`, artifact **18380000308**, **2,531 B**. ZIP CRC passed; JSON parsed; computed SHA-256 **343d972d27be05c8fd1caee7ee1a9cbedd06deee58fe067c2d1c567d60f25edb** matches GitHub metadata. JSON: **4 read records**, **0 duplicate observations**; ledger unique bars 15m/30m/1h **4/4/4**, ledger missing **81/39/18**. Separate 24h window: observed **3/96, 3/48, 3/24**, missing **93/45/21**, coverage **3.125% / 6.25% / 12.5%**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; trades array empty. Illustrative fee assumption **7 bps per side**, not measured execution. All `performanceSufficient` flags false; original Viprasol, Discord, automatic trading and profitability flags false. Zero trades and sparse coverage are not profitability evidence.

## Source, CI and safeguards

Re-inspected main capture and daily-audit workflows and Classic Macro-Off/decision source. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC and explicitly best-effort; daily audit cron remains `28 23 * * *` UTC. Latest Actions page has no failed runs; the November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push smoke (two observations), while [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture. Push/pull_request results are not counted as scheduled evidence. The latest visible PR safety CI #1391 passed on prior PR head `53782be3`; this audit's documentation commits below require a new exact-head CI.

Classic Macro-Off remains EMA9/21, seven factors, minimum 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. No deterministic production source/test defect was established. No production source/settings, cron, Pages, credentials, Discord alerts, wallet orders or trading permissions changed. Original Pine parity and profitability remain unverified; no paid feeds, secrets, live trading or automatic trading.


# January 2, 2027 — 02:59 Manila autonomous QA refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Re-read main PROJECT_STATE.md, DECISIONS.md, HANDOFF.md and research/VERIFICATION_STATUS.md, then fetched the exact repository-wide latest-100 Actions endpoint, current main branch, capture/daily workflows and Classic Macro-Off source. The main documents remain stale at the December 8 checkpoint; this update is documentation-only on PR #209.

## Latest-100 Actions inventory

GitHub reports **2,212** total workflow runs. The latest 100 contain **79 pull_request** and **21 schedule** events; all 100 are completed successfully and **0 failures** appear in this bounded page. This is not a historical all-pages failure census. Within the page, successful main/event=schedule captures are #619–#627 (9 runs), and successful main/event=schedule daily audits are #49–#51 (3 runs). Push and pull_request runs are excluded from scheduled research evidence.

## Capture #627 and cadence

[Capture #627 / 53163568505](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53163568505) is a genuine main/event=schedule success on main SHA above, created 2027-01-02 00:08:22 Manila. Its capture job and all 16 reported job steps completed successfully. The eight intervals across #619–#627 have minimum **248.77 min**, median **440.50 min**, P90 **477.85 min**, maximum **505.70 min**; **8/8** exceed 15 minutes and **8/8** exceed 60 minutes. Latest #626→#627 gap is **505.70 min (8h25m42s)**. At 02:59 Manila, #627 is about **170.5 minutes old**; #628 is not in the latest-100 inventory. This is a confirmed material 15-minute collection failure; do not infer exact missed cron slots from creation-time gaps.

Downloaded all four actual #627 ZIPs. Each passed ZIP CRC, JSON parsing and independent SHA-256 comparison with GitHub artifact metadata:
- Raw candles artifact **18411088555**, **151,847 B**, SHA-256 `030132ec1497ec40491577d6b050beeff8adccdc435b5538d15a42740e60c95c`.
- Historical-only artifact **18411845668**, **4,628 B**, SHA-256 `b2b0a9b98d25e31ce8b558e9ffb3131f240aa977fcaa72d083948b7a77a38cce`.
- Liquidity Lab artifact **18411860234**, **710 B**, SHA-256 `4f65b6f46416e25215985c8fa17cb87505adb10318a6f37c6b416cf937de8bc3`.
- Compact forward evidence artifact **18410949328**, **890 B**, SHA-256 `3cdb50532adcd2488e659ce8f13c61c39887bbedb878bd22be01db76af35b380`.

Raw arrays: 15m/30m/1h **2,600/1,300/650** closed bars; zero duplicate timestamps, out-of-order bars, interval gaps or invalid OHLCV. The forward evidence records no new EMA crossover on any timeframe; 15m bull/bear **0/6**, 30m **1/5**, 1h **1/5**; ADR14 **2,224.29 USDC**, utilization **45.09%**. No hypothetical direction or risk ladder. Historical-only remains excluded from prospective evidence.

## Daily paper audit #51 — actual JSON

[Daily audit #51 / 53084735934](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53084735934) is a genuine successful main/event=schedule run. Downloaded actual `btc-paper-audit-53084735934` artifact **18380000308**, **2,531 B**; ZIP CRC and JSON parsing passed; SHA-256 `343d972d27be05c8fd1caee7ee1a9cbedd06deee58fe067c2d1c567d60f25edb` matched GitHub metadata.

JSON: **4 read records**, **0 duplicate observations**. Ledger unique/missing bars: 15m **4/81**, 30m **4/39**, 1h **4/18**. Separate 24h coverage: observed/expected **3/96**, **3/48**, **3/24**; missing **93/45/21**; coverage **3.125%/6.25%/12.5%**; internal gaps **50/24/11**. One ledger record is outside the 24h coverage window. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; trades array empty. Illustrative cost **7 bps per side**, not measured execution. All `performanceSufficient`, original-parity, profitability, Discord and automatic-trading flags remain false. Schedule report has 4 observed successful runs, 0 completed failures and 0 incomplete; its 192-opportunity ratio is explicitly not an exact missed-cron count. Daily #52 is not due until 2027-01-02 07:28 Manila.

## Source, parity and CI

Main capture cron remains best-effort `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. Pine parity remains unverified, including session/VWAP boundaries, HTF RSI alignment, DMI/ADX initialization and ATR warmup. CI #1392 [run 53177220579](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53177220579) passed as pull_request on preceding PR head `8f91fa4be4e361a7d2a5ccb4aa126f5fb399ed86`; this is not scheduled market-data evidence. No deterministic production source/test failure justified a code change. Production main, Pages, workflows, source settings, secrets, Discord permissions and wallet permissions were not changed. No paid feeds, live alerts, wallet orders or automatic trading. Profitability remains unverified.


# January 2, 2027 — 03:59 Manila connected-GitHub audit

## Fresh repository-wide Actions inventory

Fetched the exact requested `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100` endpoint at 2027-01-01 19:59:51 UTC. GitHub reports **2,213** total runs; 100 returned. The bounded page contains **80 pull_request** and **20 schedule** events; all 100 are completed successes, with **0 failures** in this page. No push event is in the latest 100. This is not a full historical failure census.

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Latest genuine successful main/event=schedule capture is [#627 / 53163568505](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53163568505), created 2027-01-01 16:08:22 UTC / Jan 2 00:08:22 Manila. The nine latest scheduled captures are #619–#627. Across eight intervals, min **248.77m**, median **440.50m**, max **505.70m**; **8/8** exceed both 15m and 60m. Latest #626→#627 gap is **505.70m (8h25m42s)**. At cutoff #627 was **231.48m old**; #628 was not present. The 15-minute collection objective remains unmet.

The latest two main/event=schedule daily audits are #50 / 52896081020 and #51 / 53084735934, both successful. #51 is the latest actual daily audit. Daily #52's configured cron (23:28 UTC Jan 1 / 07:28 Manila Jan 2) was not yet due at this 19:59:51 UTC cutoff. The two observed daily executions were created around 03:45 UTC on consecutive dates, several hours after the nominal 23:28 UTC cron; treat this as a schedule-delay signal, not proof of missed slots. No failed schedule event appears in the latest-100 page.

## Capture #627 actual artifact integrity

Run #627 is on main SHA above, event=schedule, conclusion success. All **16 capture job steps** completed successfully, including compile/unit checks, public candle collection, factor evaluation and four uploads. Downloaded all four actual ZIPs, verified ZIP CRC, parsed JSON and independently matched SHA-256 to GitHub artifact metadata:

- Raw candles artifact **18411088555**, 151,847 B, SHA-256 `030132ec1497ec40491577d6b050beeff8adccdc435b5538d15a42740e60c95c`.
- Historical-only artifact **18411845668**, 4,628 B, SHA-256 `b2b0a9b98d25e31ce8b558e9ffb3131f240aa977fcaa72d083948b7a77a38cce`.
- Liquidity Lab artifact **18411860234**, 710 B, SHA-256 `4f65b6f46416e25215985c8fa17cb87505adb10318a6f37c6b416cf937de8bc3`.
- Compact forward evidence artifact **18410949328**, 890 B, SHA-256 `3cdb50532adcd2488e659ce8f13c61c39887bbedb878bd22be01db76af35b380`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**; unique ordered timestamps, zero interval gaps, zero invalid OHLCV and no negative volume. #627's Classic Macro-Off observation reports no new EMA9/21 crossover on 15m/30m/1h; bull/bear scores 0/6, 1/5, 1/5 respectively. ADR14 **2,224.29 USDC**, utilization **45.09%**. No hypothetical direction or risk ladder. Original Viprasol parity remains false.

## Daily paper audit #51 actual JSON

[Run #51 / 53084735934](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53084735934) is a genuine main/event=schedule success. Downloaded actual artifact **18380000308** (`btc-paper-audit-53084735934`, 2,531 B); ZIP CRC and JSON parsing passed; SHA-256 `343d972d27be05c8fd1caee7ee1a9cbedd06deee58fe067c2d1c567d60f25edb` matches GitHub metadata.

JSON: **4 read records**, **0 duplicate observations**. Ledger unique bars 15m/30m/1h **4/4/4**, ledger missing **81/39/18**. In the 24h window, observed unique bars **3/96, 3/48, 3/24**, missing **93/45/21**, coverage **3.125%/6.25%/12.5%**. Hypothetical candidates/open/closed/resolved/unresolved all **0**; trades array empty. Illustrative cost hypothesis **7 bps per side**, not measured execution. All `performanceSufficient` flags false; `originalViprasolVerified`, `profitableStrategyVerified`, `discordEligible`, `automaticTrading` and `profitabilityClaimAllowed` false. Four scheduled captures were observed by that audit window; the report explicitly does not claim exact missed cron slots. Sparse observations and zero trades are not profitability evidence.

## Provenance, source and safeguards

Historical [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a **push** daily-audit smoke; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine **schedule** capture. They remain distinct. PR safety CI [#1393 / 53184542147](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53184542147) passed on exact PR head `94f5b85e2c520f70db0432e08a64ebb55f2df040`; this is pull_request CI, not scheduled market-data evidence. PR #209 remains open and unmerged.

Re-read current main capture/daily workflows and Classic Macro-Off/decision source. Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. No deterministic source/test defect was found. No production source, workflow schedule, Pages, settings, secrets, Discord permissions or wallet permissions changed. No paid feeds, live alerts, wallet orders or automatic trading. Profitability and original Pine parity remain unverified.


## January 2, 2027 — 04:59 Manila follow-up

Fresh exact Actions API `GET /actions/runs?per_page=100`: GitHub total **2,214**, latest 100 contain **81 pull_request + 19 schedule**, all 100 successful; no push runs in this page. Separate `status=failure` query returns **15 historical failures**: **7 pull_request, 8 push, 0 schedule**. Do not infer no historical failures from the latest-100 success page. Current production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Read current-main PROJECT_STATE, DECISIONS, HANDOFF and research/VERIFICATION_STATUS before checking workflows/source.

Latest genuine main/event=schedule capture remains [#627 / 53163568505](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53163568505), created Jan 2 00:08:22 Manila. No #628 appears by the 04:59 cutoff; #627 is **4h50m38s** old. Latest ten scheduled captures #618–#627 have nine gaps: min **248.77m**, median **440.50m**, max **505.70m**; **9/9** exceed the 15-minute objective. Latest gap #626→#627 is **505.70m**. The 15-minute collector remains operationally inadequate despite successful runs. Capture workflow still has eight best-effort UTC cron opportunities per hour; no schedule/source change was made.

#627 artifact metadata still lists four unexpired archives (raw 151,847 B; historical-only 4,628 B; liquidity Lab 710 B; compact evidence 890 B) and the raw SHA-256 remains `030132ec1497ec40491577d6b050beeff8adccdc435b5538d15a42740e60c95c`. The prior 03:59 audit independently downloaded and verified all four ZIP bytes, CRC, JSON and SHA-256. This 04:59 connector pass rechecked metadata, not ZIP bytes. The prior verified raw counts remain 2,600/1,300/650 closed 15m/30m/1h bars, zero duplicates, gaps or invalid OHLCV. #627 job remains successful across all 16 reported steps.

Latest genuine daily audit remains #51 / 53084735934, event=schedule. #52 is not yet due: configured cron `28 23 * * *` UTC corresponds to 07:28 Manila Jan 2. Its actual JSON was independently downloaded and verified in the prior audit: 4 records, zero duplicate observations; 24h observed 3/96, 3/48, 3/24; missing 93/45/21; zero hypothetical candidates/open/closed/resolved/unresolved trades; illustrative 7 bps per-side fee; all performance-sufficiency and profitability flags false. This turn rechecked artifact metadata only. Sparse data and zero trades are not profitability evidence.

PR #209 remains open/unmerged. Exact-head research safety CI **#1394 / 53191805520** passed on PR head `dc7d8b025423ca0a534b7bfcfd584566f553635d` (pull_request event, not scheduled market-data evidence). Historical provenance remains: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a **push** smoke; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine **schedule** capture.

Classic Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. No source/test defect was established; production main, Pages, source settings, workflows, secrets and trading permissions were untouched. No paid feeds, live Discord alerts, wallet orders or automatic trading. Original Pine parity and profitability remain unverified.


# January 2, 2027 — 05:59 Manila connected GitHub audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. The four required main documents were read before source and Actions inspection. Capture and daily-audit workflow source was re-read; capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC (best-effort), and daily audit cron remains `28 23 * * *` UTC. No production workflow or strategy settings changed.

## Exact latest-100 Actions inventory

The connected GitHub fetch successfully retrieved the exact requested `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100` endpoint at this cutoff. GitHub reports **2,215 total** workflow executions; the returned 100 comprise **82 pull_request** and **18 schedule**, with **100 success and 0 failures**. No push events appear in this bounded latest-100 page. A separate `event=schedule&status=failure` query returned **0 scheduled failures**. The latest-100 page is not a complete historical all-event failure census.

The 18 scheduled runs include nine successful main-branch capture runs **#619–#627**, two successful main-branch daily audits **#50–#51**, and seven other scheduled research runs. Latest capture is [#627 / 53163568505](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53163568505), main/event=schedule, success, created 2027-01-01 16:08:22 UTC (2027-01-02 00:08:22 Manila), SHA above. Latest daily audit is [#51 / 53084735934](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53084735934), main/event=schedule, success, created 2027-01-01 03:51:46 UTC. No #628 or daily #52 appears in this inventory; daily #52's configured 07:28 Manila execution is still in the future at cutoff.

Capture creation intervals #619→#627 (eight gaps): **248.77m minimum, 427.42m median, 505.70m maximum**; **8/8** exceed 15 minutes and 60 minutes. #626→#627 is **505.70m**. At 05:59 Manila, #627 is **351.5m old**. This confirms persistent severe collection under-frequency; it does not prove exact missed cron slots.

## Actual #627 raw archive and job

Fetched artifact metadata and downloaded the actual raw ZIP `btc-research-candles-53163568505`, artifact **18411088555**, **151,847 B**. ZIP CRC passed, all JSON members parsed, and computed SHA-256 **`030132ec1497ec40491577d6b050beeff8adccdc435b5538d15a42740e60c95c`** matched GitHub artifact metadata.

Raw closed bars: 15m/30m/1h **2,600/1,300/650**. Each array has ordered unique timestamps, zero interval gaps and zero invalid OHLCV/negative volume. #627's job reports all 16 steps successful, including compile/unit tests, public candle collection, evaluation and four artifact uploads. Metadata lists the other three archives (historical-only 4,628 B; liquidity Lab 710 B; compact evidence 890 B); their ZIP bytes were not downloaded in this pass, so only raw #627 is independently byte-verified here.

Compact forward evidence records no new EMA9/21 crossover on 15m/30m/1h; bull/bear scores 0/6, 1/5, 1/5; ADR14 2,224.2857 USDC and utilization 45.0931%. No hypothetical direction or risk ladder was emitted. Original Viprasol parity remains false.

## Actual daily #51 JSON

Downloaded `btc-paper-audit-53084735934`, artifact **18380000308**, **2,531 B**. ZIP CRC passed, JSON parsed, and computed SHA-256 **`343d972d27be05c8fd1caee7ee1a9cbedd06deee58fe067c2d1c567d60f25edb`** matched GitHub metadata. The audit job's six substantive steps all succeeded.

JSON reports **4 read records**, **0 duplicate observations**. Ledger unique bars 15m/30m/1h **4/4/4**, ledger missing **81/39/18**. Its 24h coverage has **3/96, 3/48, 3/24** observed unique bars; missing **93/45/21**, coverage **3.125%/6.25%/12.5%**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; trades array empty. Illustrative fee assumption **7 bps per side**, not measured execution. All `performanceSufficient`, `originalViprasolVerified`, `profitableStrategyVerified`, `discordEligible`, `automaticTrading` and `profitabilityClaimAllowed` flags are false. The audit reports four scheduled captures in its 24h window, zero completed failures, and explicitly does not certify exact missed cron slots. Sparse coverage and zero trades are not profitability evidence.

## Provenance, CI and boundaries

Historical [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) was independently checked as a successful **push** daily-audit smoke, not schedule evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine **schedule** capture. Push and pull_request runs remain excluded from prospective capture evidence.

PR #209 remains open and unmerged on `audit/2026-12-20-capture576-daily39`. Latest safety CI [#1395 / 53198951287](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53198951287) passed on exact PR head `8bdfcc51ba0a3eab3f6188009ef4218f75515df3` (pull_request, not scheduled data). This audit is now being added to the PR branch; exact-head CI for the new documentation commit is pending.

Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor/NQ1! provenance gate and experimental BTC-only Lab remain separate. No deterministic source/test defect justified production code repair. Production main, Pages, workflows, source settings, secrets and trading permissions were untouched. No paid feeds, live Discord alerts, wallet orders or automatic trading. Original Pine parity and profitability remain unverified.


## Historical failure inventory clarification — January 2, 2027 05:59 Manila

A separate repository-wide `actions/runs?per_page=100&status=failure` query returned **15 historical failures**: **7 pull_request** and **8 push**, **0 schedule**. The newest-100 unfiltered page contains 100 successes; the schedule+failure filter independently returned zero. The 15 historical failures include PR safety runs #269, #97, #92, #91, #86, #83 and #70; push failures include historical-backtest #5/#2, daily-audit #1, research-safety #56/#39/#38, and Pages deploy #2/#1. In particular, [#44897739711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897739711) was a **push** daily-audit failure; it is not a scheduled failure. [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) was a **push** daily-audit smoke success. First genuine scheduled capture remains [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). No scheduled failure was returned by the current failure filter.


## January 2, 2027 — 06:59 Manila audit: scheduled capture #628

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Re-read main `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md`, and `research/VERIFICATION_STATUS.md`; inspected the exact latest-100 Actions API, schedule inventory, failure inventory, current capture and daily-audit workflow source, and Classic Macro-Off implementation.

### Actions inventory and provenance

The exact `actions/runs?per_page=100` endpoint reports **2,219** total; latest 100 are **100 successes**: **81 pull_request, 19 schedule**. Separate `status=failure` query returns **15 historical failures**: **7 pull_request, 8 push, 0 schedule**. Latest successful scheduled capture is [#628 / 53207671831](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53207671831), main, event=schedule, created **2027-01-02 06:13:37 Manila** (2027-01-01 22:13:37 UTC), SHA `759bf4d`. All 16 job steps passed, including compile/unit tests, candle collection, seven-factor evaluation and all four uploads. Exact-head research safety CI [#1398 / 53206176661](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53206176661) passed on PR head `741e63e424350830206ffef79ad4890072a2245b` (pull_request, not scheduled data).

Latest nine capture intervals #619–#628: **248.77m minimum, 414.33m median, 505.70m maximum; 9/9 exceed 15m and 60m**. Latest #627→#628 gap is **365.25m**. At 06:59 Manila, #628 was ~46m old. The workflow source still has eight best-effort cron opportunities per hour `7,12,22,27,37,42,52,57 UTC`; actual schedule remains far below the 15-minute collection objective. Do not infer exact missed cron slots from run gaps.

Historical provenance remains: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a **push** daily-audit smoke; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine **schedule** capture. Push/PR runs are excluded from prospective evidence.

### Capture #628 artifact integrity

Downloaded all four actual ZIPs, checked CRC, parsed JSON and matched independently calculated SHA-256 to GitHub artifact metadata:

- Raw `btc-research-candles-53207671831`, artifact **18428961699**, **151,748 B**, SHA-256 `379cb61066993a6a094599da55cebedda13cc6cf90c94a21a4476130b12d4b8c`.
- Historical-only artifact **18429046524**, **4,637 B**, SHA-256 `cddf9de7d4c42888b65beb451be149b73c131d520552fd3a2710d2519fb1da42`.
- Liquidity Lab artifact **18428249138**, **716 B**, SHA-256 `ce64d93e5f88ed60f0f74016ad8a66e81a17a57e60d2e2ad458aa850985a6f8f`.
- Compact Classic evidence artifact **18427784549**, **894 B**, SHA-256 `4969022794023ea4c0f88677d3218e5af75f36b7a9819db56f54cda718a7353a`.

Raw closed candles 15m/30m/1h: **2,600/1,300/650**, zero duplicate timestamps, zero interval gaps, zero invalid OHLCV. Forward observation: no new EMA9/21 crossover; 15m bull/bear 1/6, 30m 0/7, 1h 0/6; ADR14 2,224.2857 USDC, utilization 99.043%. No direction or risk ladder emitted. Historical archive remains explicitly historical-only and is not counted as prospective observations.

### Daily paper audit #51

Latest actual main/event=schedule daily audit remains [#51 / 53084735934](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53084735934). #52's configured `28 23 * * * UTC` execution (07:28 Manila) is still in the future at the 06:59 cutoff. Re-downloaded actual `btc-paper-audit-53084735934`, artifact **18380000308**, **2,531 B**; ZIP CRC/JSON passed and SHA-256 `343d972d27be05c8fd7f9fa902444c59a049913e1d00b806c87ee1a222fb0a6dc` matches GitHub metadata. JSON: **4 read records**, **0 duplicate observations**; ledger unique bars 15m/30m/1h **4/4/4**, ledger missing **81/39/18**; 24h coverage **3/96, 3/48, 3/24**, missing **93/45/21**, coverage **3.125%/6.25%/12.5%**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; empty trades array. Illustrative cost assumption **7 bps per side**, not measured execution. `performanceSufficient`, `originalViprasolVerified`, `profitableStrategyVerified`, `discordEligible`, `automaticTrading` and `profitabilityClaimAllowed` are false. Audit's 24h schedule report has 4 scheduled successes, 0 failures, 0 incomplete; exact missed cron slots not verified. Sparse sample and zero trades are not profitability evidence.

### Source and safety boundaries

Main capture cron and daily-audit workflow source were inspected. Classic Macro-Off source remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor/NQ1! provenance and experimental Lab remain separate. No deterministic source/test failure was identified; no production code or scheduler change made. Production main, Pages, strategy settings, secrets and trading permissions unchanged. No paid feeds, live Discord alerts, wallet orders or automatic trading. Original Pine parity and profitability remain unverified.


# January 2, 2027 — 07:59 Manila connected GitHub audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Read main `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md`, and `research/VERIFICATION_STATUS.md` before inspecting current main workflows/source and the exact latest-100 Actions endpoint.

## Actions inventory and failures

Fresh `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100`: GitHub total **2,220**, latest 100 **100 successes** (**81 pull_request, 19 schedule**; no push event in this bounded page). Separate `status=failure` query returns **15 historical failures**: **7 pull_request, 8 push, 0 schedule**. The historical push smoke [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push-triggered daily-audit smoke, not scheduled evidence. First genuine scheduled capture remains [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838).

Latest successful main/event=schedule capture remains [#628 / 53207671831](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53207671831), created **2027-01-02 06:13:37 Manila**, on main SHA above. All **16/16** job steps passed, including compile/unit tests, public candle collection, seven-factor evaluation and all four uploads. No #629 appears in the latest-100 inventory by **07:59:51 Manila**; #628 is **106m14s** old at cutoff.

Latest ten successful scheduled capture runs #619–#628 have nine creation intervals: minimum **248.77m**, median **427.415m**, maximum **505.70m**; **9/9** exceed 15m and **9/9** exceed 60m. The 15-minute collection objective remains critically unmet. These are observed run-creation gaps, not an exact missed-cron-slot count.

## Capture #628 artifact integrity and contents

Downloaded all four actual ZIPs, tested ZIP CRC, parsed JSON and independently matched computed SHA-256 to GitHub artifact metadata:

- Raw `btc-research-candles-53207671831`, artifact **18428961699**, **151,748 B**, SHA-256 `379cb61066993a6a094599da55cebedda13cc6cf90c94a21a4476130b12d4b8c`.
- Historical-only artifact **18429046524**, **4,637 B**, SHA-256 `cddf9de7d4c42888b65beb451be149b73c131d520552fd3a2710d2519fb1da42`.
- Liquidity Lab artifact **18428249138**, **716 B**, SHA-256 `ce64d93e5f88ed60f0f74016ad8a66e81a17a57e60d2e2ad458aa850985a6f8f`.
- Classic evidence artifact **18427784549**, **894 B**, SHA-256 `4969022794023ea4c0f88677d3218e5af75f36b7a9819db56f54cda718a7353a`.

Raw closed candle counts 15m/30m/1h **2,600/1,300/650**; zero duplicate timestamps, out-of-order timestamps, interval gaps or invalid OHLCV. Classic Macro-Off #628 forward evidence: bull/bear scores 15m **1/6**, 30m **0/7**, 1h **0/6**; no new EMA9/21 crossover; no hypothetical direction or risk ladder. ADR14 **2,224.2857 USDC**, utilization **99.043%**. Historical archive remains historical-only and excluded from prospective observations.

## Daily paper audit #51 and overdue #52

Latest actual main/event=schedule daily audit remains [#51 / 53084735934](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53084735934). Daily #52 was **not present** in the latest-100 Actions inventory at **07:59:51 Manila**, although configured `28 23 * * * UTC` corresponds to **07:28 Manila**; it is at least **31m51s past nominal schedule** at cutoff. Treat this as a missing/late scheduled execution, not a recorded failed run. No scheduled failure appears in the historical failure query.

Downloaded actual `btc-paper-audit-53084735934`, artifact **18380000308**, **2,531 B**. ZIP CRC and JSON parsing passed; SHA-256 **`343d972d27be05c8fd1caee7ee1a9cbedd06deee58fe067c2d1c567d60f25edb`** matched GitHub artifact metadata. JSON: **4 read records**, **0 duplicate observations**; ledger unique bars 15m/30m/1h **4/4/4**, ledger missing **81/39/18**. Separate 24h coverage **3/96, 3/48, 3/24**, missing **93/45/21**, coverage **3.125%/6.25%/12.5%**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**, empty trades array. Illustrative fee hypothesis **7 bps per side**, not measured execution. All `performanceSufficient`, `originalViprasolVerified`, `profitableStrategyVerified`, `discordEligible`, `automaticTrading`, and `profitabilityClaimAllowed` flags false. Audit schedule section reports four successful captures in its own 24h window, zero completed failures and zero incomplete runs; exact missed cron slots are not certified. Sparse sample and zero trades are not profitability evidence.

## CI, source and boundaries

Research safety CI [#1399 / 53213158451](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53213158451) passed on exact PR head `9e4a62abe03ea0629c432f88a4c38baa0fd13af9`; its offline tests, syntax check and no-live-alert check all succeeded. This is pull_request CI, not scheduled market-data evidence. PR #209 remains open/unmerged; this checkpoint is being appended to its branch and requires a new exact-head CI run.

Re-inspected main capture/daily-audit workflows and Classic Macro-Off decision/parity source. Capture cron remains eight best-effort UTC opportunities per hour; daily audit cron remains `28 23 * * * UTC`. Classic remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor/NQ1! provenance gate and experimental Lab remain separate. No deterministic source/test defect was established; no production code, cron, Pages, strategy settings, secrets or trading permissions changed. No paid feeds, live Discord alerts, wallet orders or automatic trading. Original Pine parity and profitability remain unverified.


### Daily schedule-delay interpretation correction — 07:59 Manila

Daily #52 is absent 31m51s after its nominal 23:28 UTC cron, but this alone is not evidence of a missed/failed execution: the preceding genuine scheduled daily runs were also delayed. #50 was created 2026-12-31 03:44:47 UTC, about **4h16m47s** after its nominal 2026-12-30 23:28 UTC slot; #51 was created 2027-01-01 03:51:46 UTC, about **4h23m46s** after its nominal 2026-12-31 23:28 UTC slot. Continue treating #52 as pending/delayed, not failed, unless a failure or a materially longer absence is observed. The workflow's `sourceRunsMayBeDelayed=true` flag is consistent with this caution.


# January 2, 2027 — 08:59 Manila connected GitHub audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. At the 08:59:51 Manila cutoff, fetched the exact latest-100 Actions endpoint: GitHub total **2,222**; the returned 100 contain **81 pull_request successes and 19 schedule successes**, with no failures in this bounded page. All scheduled entries are classified by workflow name, event, branch and conclusion. The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push smoke; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

## Capture cadence and current gap

Latest successful main/event=schedule capture remains [#628 / 53207671831](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53207671831), created **2027-01-02 06:13:37 Manila** on main. The latest-100 inventory contains #628, #627 and #626, but no #629 by **08:59:51 Manila**. #628 is **166m14s old** at cutoff. #627→#628 was **365m15s**; #626→#627 was **505m42s**. The latest ten captures #619–#628 span nine intervals, all above 15 minutes; the previously calculated median is **414.33m** and maximum **505.7m**. This is a persistent severe cadence failure relative to the 15-minute goal, but run-creation gaps do not prove the exact number of missed cron slots. No scheduled failure is present in the latest-100 page.

## Capture #628 actual artifact verification

Downloaded all four actual ZIPs again, ran ZIP CRC tests, parsed JSON and independently matched each ZIP SHA-256 against GitHub artifact metadata:

- Raw candles artifact **18428961699**, **151,748 B**, SHA-256 `379cb61066993a6a094599da55cebedda13cc6cf90c94a21a4476130b12d4b8c`.
- Historical-only artifact **18429046524**, **4,637 B**, SHA-256 `cddf9de7d4c42888b65beb451be149b73c131d520552fd3a2710d2519fb1da42`.
- Liquidity Lab artifact **18428249138**, **716 B**, SHA-256 `ce64d93e5f88ed60f0f74016ad8a66e81a17a57e60d2e2ad458aa850985a6f8f`.
- Classic evidence artifact **18427784549**, **894 B**, SHA-256 `4969022794023ea4c0f88677d3218e5af75f36b7a9819db56f54cda718a7353a`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**. Rechecked timestamps with correct timeframe-specific intervals (900,000/1,800,000/3,600,000 ms): each is ordered, unique, gap-free, and has no invalid OHLCV or negative volume. Cross-timeframe reconstruction reports 1,300 complete 30m groups and 650 complete 1h groups, zero partial groups and zero mismatches. Historical-only data is excluded from forward observations.

Classic Macro-Off #628: bull/bear scores 15m **1/6**, 30m **0/7**, 1h **0/6**; no new EMA9/21 crossover and no hypothetical direction/risk ladder. ADR14 **2,224.2857 USDC**, utilization **99.043%**. Original Pine parity remains unverified.

## Daily paper audit #51 and #52 delay

Latest actual main/event=schedule daily audit remains [#51 / 53084735934](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53084735934). No #52 appears by **08:59:51 Manila**, about **91m51s after** its nominal 07:28 Manila / 23:28 UTC schedule. This is an overdue/pending execution, not a recorded failure; the latest-100 inventory has no schedule conclusion=failure. The previous #50 and #51 executions were themselves created roughly 4h17m and 4h24m after their respective nominal daily cron times, so retain the workflow's delayed-run caution.

Downloaded the actual `btc-paper-audit-53084735934` ZIP (artifact **18380000308**, **2,531 B**). ZIP CRC and JSON parsing passed; SHA-256 **`343d972d27be05c8fd1caee7ee1a9cbedd06deee58fe067c2d1c567d60f25edb`** matched GitHub artifact metadata. JSON: **4 read records**, **0 duplicate observations**; ledger unique bars 15m/30m/1h **4/4/4**, ledger missing **81/39/18**. Separate 24h coverage **3/96, 3/48, 3/24**, missing **93/45/21**, coverage **3.125%/6.25%/12.5%**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**, empty trades array. Illustrative fee assumption **7 bps per side**, not measured execution cost. All performance-sufficiency, original-parity, profitability, Discord and automatic-trading flags false. Its schedule audit reports four successful captures, zero completed failures and zero incomplete runs in its own 24-hour window, with exact missed cron slots unverified. Sparse sample and zero trades are not profitability evidence.

## CI and source boundaries

Research safety CI [#1401 / 53220029814](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53220029814) passed on exact PR head `f19283067ff29cf9e5f3ebc06c9471b07c563c14`. This is pull_request CI, not scheduled market-data evidence. PR #209 remains open/unmerged; production main is unchanged.

Re-read main capture/daily workflows and `research/classic_macro_off.py` / `research/classic_decision.py`. Classic Macro-Off remains EMA9/21, seven factors, 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R; Macro-On eight-factor/NQ1! provenance and experimental Lab remain separate. Capture cron remains best-effort. No deterministic source/test defect was established, so no production code, cron, Pages chart, strategy settings, secrets or permissions changed. No paid feeds, live Discord alerts, wallet orders or automatic trading. Original Pine parity and profitability remain unverified.


# January 2, 2027 — 09:59 Manila connected GitHub audit

The exact repository-wide Actions endpoint returned total_count 2,224 and 100/100 successful latest runs: 81 pull_request and 19 schedule. The separate failure filter returned 15 historical failures (7 pull_request, 8 push, 0 schedule). Push and pull_request are not scheduled evidence. [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push smoke; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

Latest successful main/schedule capture remains [#628 / 53207671831](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53207671831), created 2027-01-01 22:13:37 UTC (Jan 2 06:13:37 Manila). At 09:59:56 Manila it was 226m19s old; #629 is absent. #627→#628 gap was 365m15s. Latest ten captures #619–#628 have nine intervals, median 414.33m, maximum 505.70m, and 9/9 exceed 15m. No scheduled failure appears in the historical failure filter. Exact missed cron slots are not claimed.

Re-downloaded all four actual #628 ZIPs; CRC, JSON and SHA-256 matched GitHub metadata: raw 151,748 B 379cb61066993a6a094599da55cebedda13cc6cf90c94a21a4476130b12d4b8c; historical-only 4,637 B cddf9de7d4c42888b65beb451be149b73c131d520552fd3a2710d2519fb1da42; liquidity Lab 716 B ce64d93e5f88ed60f0f74016ad8a66e81a17a57e60d2e2ad458aa850985a6f8f; Classic evidence 894 B 4969022794023ea4c0f88677d3218e5af75f36b7a9819db56f54cda718a7353a. Raw closed bars 15m/30m/1h 2,600/1,300/650, ordered and unique, zero interval gaps, invalid OHLCV or negative volume. All four archive JSON payloads parsed. Capture compilation, unit tests, evaluation and upload steps passed.

Latest daily audit remains [#51 / 53084735934](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53084735934); #52 is absent. Its nominal Jan 2 Manila 07:28 / Jan 1 23:28 UTC schedule was 151m56s overdue at cutoff. This is pending/delayed, not a recorded failed execution. Re-downloaded artifact 18380000308, 2,531 B; CRC passed, JSON parsed, SHA-256 343d972d27be05c8fd1caee7ee1a9cbedd06deee58fe067c2d1c567d60f25edb matched metadata. JSON: 4 read records, 0 duplicate observations; unique ledger bars 4/4/4, missing ledger bars 81/39/18; 24h observed 3/96, 3/48, 3/24, missing 93/45/21, coverage 3.125%/6.25%/12.5%. Candidates/open/closed/resolved/unresolved 0/0/0/0/0. Fee hypothesis 7 bps per side, illustrative only. All performance sufficiency, original parity, profitability, Discord and automatic-trading flags false. Sparse coverage and zero trades are not profitability evidence.

Research safety CI [#1403 / 53226606455](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53226606455) passed on exact PR head 849ce0500d3427dc5374dd24469824975d6355d1 (pull_request event, not market-data evidence). PR #209 remains open/unmerged; production main remains 759bf4d563b9e8b079cff65b416ad4d3a75213e1. Main's four project documents remain older than this PR checkpoint; this entry updates the PR branch only. Classic remains EMA9/21, 7 factors/5-of-7, ADR14, ATR14×1.5 and 1R/2R/3R; Macro-On eight-factor and experimental Lab remain separate. No deterministic production defect was established; no production source, cron, Pages, strategy settings or permissions changed. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Original Pine parity and profitability remain unverified.


# January 2, 2027 — 10:59 Manila connected GitHub audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. All four requested durable documents were fetched from main before inspecting source and Actions. The GitHub connector's commit/event workflow-run endpoint returned the latest 100 main/schedule runs; all 100 were successful. This per-head/event response is not the repository-wide unfiltered `actions/runs?per_page=100` page or a full historical failure census; do not infer a global zero-failure count from it. A direct public web open of the exact API URL was inaccessible on this run. The historical reference [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push smoke, while [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture. Push and pull_request runs are excluded from prospective capture evidence.

## New scheduled capture #629

[Capture #629 / run 53237549079](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53237549079) is a completed successful main/event=schedule run. Its four artifacts were created 2027-01-02 02:44:31–02:44:34 UTC (10:44:31–10:44:34 Manila). All 16 capture job steps passed, including research preflight, public closed-candle collection, seven-factor evaluation and four uploads. The preceding #628 raw archive was created 2027-01-01 22:14:00 UTC; #628→#629 run-artifact creation gap is **270.57 minutes**.

The latest seven measured intervals #622→#629 are **477.90, 440.73, 334.82, 414.33, 505.70, 365.43 and 270.57 minutes**; min **270.57m**, median **414.33m**, max **505.70m**. All 7/7 exceed both 15 and 60 minutes. This confirms no improvement to the 15-minute objective.

Downloaded all four actual #629 ZIPs; CRC passed, JSON parsed, and computed SHA-256 matched GitHub artifact metadata:

- Raw candles artifact **18441635369**, **151,863 B**, SHA-256 `66f5dd01a810b70c41b340afddffe271022ff7526908b027d2c2afa6ae0be87b`.
- Historical-only artifact **18441580691**, **4,686 B**, SHA-256 `99d9f5603cfcfeff75051e9f25f91e72ef377c895fc828def5bd04737c06dead`.
- Liquidity Lab artifact **18441365821**, **716 B**, SHA-256 `f7c257fcab847a1846d509a08d19ed6d4b617b1c951b6cf2e8128f337d10d291`.
- Compact forward evidence artifact **18441296705**, **916 B**, SHA-256 `ac426139d2f0c106674b55debf7228811fc44ff72c5197bd988b6fcc3e9abc2d`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**; zero duplicate timestamps, interval gaps or invalid OHLCV; timestamp arrays are ordered. Classic Macro-Off evidence: 15m bull/bear **3/3**, 30m **1/5**, 1h **1/5**; no new EMA9/21 crossover. All three hypothetical directions and risk ladders are null, blocked by `OUTSIDE_EU_US_SESSION` and `NO_NEW_EMA_CROSS`. ADR14 **2,241.2857 USDC**, utilization **43.5464%**. This is a research observation, not parity or profitability evidence.

## Daily paper audit

The latest 100 main/schedule runs still show [daily #51 / run 53084735934](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53084735934) as the newest `BTC paper research daily audit`; #52 is absent at 10:59 Manila. Its configured 07:28 Manila / 23:28 UTC opportunity is approximately **3h31m overdue**. This is pending/delayed, not a recorded failure.

Re-downloaded actual `btc-paper-audit-53084735934` artifact **18380000308**, **2,531 B**; CRC passed, JSON parsed, SHA-256 `343d972d27be05c8fd1caee7ee1a9cbedd06deee58fe067c2d1c567d60f25edb` matched metadata. JSON reports **4 read records**, **0 duplicate observations**; unique ledger bars 15m/30m/1h **4/4/4**, ledger missing bars **81/39/18**. Separate 24h window: observed **3/96, 3/48, 3/24**, missing **93/45/21**, coverage **3.125%/6.25%/12.5%**; leading/internal/trailing missing 15m **31/50/12**, 30m **15/24/6**, 1h **7/11/3**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; trades array empty. Fee assumption **7 bps per side**, illustrative, not measured execution. All performance-sufficiency, original-parity, profitability, Discord and automatic-trading flags false. Sparse coverage and zero trades are not evidence of profitability.

## Source, CI and safety

Re-read main `research/classic_macro_off.py`, `research/classic_decision.py`, `research/adr_gate.py`, `research/risk_ladder.py` and `research/factors.py`. Classic Macro-Off remains EMA9/21, seven factors/5-of-7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor remains separate; BTC-only experimental Lab remains separate. Original Pine parity remains false; VWAP/session anchoring, HTF RSI merge, DMI/ADX, ATR warmup and source-export comparison remain outstanding. No deterministic production code/test failure was established; no production source, workflow, cron, Pages, strategy settings or permissions changed.

PR #209 remains open/unmerged on `audit/2026-12-20-capture576-daily39` at head `037ee30946dc6b5eaf59a0d4103fcae9a6485e83`. No pull_request CI run for this exact head was returned; the latest observed PR run is not exact-head certification. This audit entry is documentation-only on the PR branch. Production main and Pages remain unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability remains unverified.


# January 2, 2027 — 11:59 Manila autonomous audit refresh

Fresh cutoff: 2027-01-02 11:59:51 Manila (03:59:51 UTC). Re-read production-main PROJECT_STATE.md, DECISIONS.md, HANDOFF.md and research/VERIFICATION_STATUS.md before checking the current main SHA, source and exact latest-100 Actions endpoint. Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. The latest-100 endpoint reports 2,230 total runs; its 100 returned runs are 79 pull_request and 21 schedule, all completed successfully. This is a bounded page, not a complete historical failure census. A separate failure query returns 15 historical failures: 7 pull_request and 8 push, zero schedule; push/PR failures are not scheduled failures.

## Capture #629 and cadence

Latest successful main/event=schedule `Capture BTC research candles` is [#629 / 53237549079](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53237549079), created 2027-01-02 02:44:23 UTC / 10:44:23 Manila on main SHA above. Its capture job succeeded. #630 is absent at cutoff; #629 is 75m28s old. Recent intervals #626→#627, #627→#628 and #628→#629 are **505.70m, 365.25m and 270.77m** (median 365.25m); all exceed the 15m objective. Workflow cron remains `7,12,22,27,37,42,52,57 * * * *` UTC and is best-effort. Do not claim exact missed cron slots from run timestamps.

Downloaded all four actual #629 ZIPs; ZIP CRC passed and independent SHA-256 matched GitHub artifact metadata: raw artifact 18441635369, 151,863 B, `66f5dd01a810b70c41b340afddffe271022ff7526908b027d2c2afa6ae0be87b`; historical artifact 18441580691, 4,686 B, `99d9f5603cfcfeff75051e9f25f91e72ef377c895fc828def5bd04737c06dead`; liquidity artifact 18441365821, 716 B, `f7c257fcab847a1846d509a08d19ed6d4b617b1c951b6cf2e8128f337d10d291`; Classic evidence artifact 18441296705, 916 B, `ac426139d2f0c106674b55debf7228811fc44ff72c5197bd988b6fcc3e9abc2d`. Raw JSON parsed: 15m/30m/1h 2,600/1,300/650 closed bars, zero duplicates, interval gaps or invalid OHLCV. Classic forward evidence has no new EMA9/21 crossover; 15m bull/bear 3/3, 30m 1/5, 1h 1/5; ADR14 2,241.2857 USDC, utilization 43.546%. No hypothetical direction/risk ladder. Original Pine parity remains false.

## Daily paper audit #52

New genuine scheduled main run [#52 / 53242571838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53242571838), created 2027-01-02 03:32:41 UTC / 11:32:41 Manila, completed successfully. All nine reported job steps succeeded. Downloaded actual `btc-paper-audit-53242571838` artifact **18442959053**, **2,512 B**; ZIP CRC passed, JSON parsed, whole-ZIP SHA-256 `02bb5cfc13f29ac2ad74a87b8ef8189a5947dd02446eb4c192eedd6022e9a85a`, matching GitHub metadata.

JSON reports 4 read records, 0 duplicate observations; unique ledger bars 4/4/4 (15m/30m/1h), ledger missing bars 73/35/16. In the separate rolling 24h window, expected 96/48/24, observed 4/4/4, unobserved 92/44/20; coverage 4.17%/8.33%/16.67%, with internal gaps 73/35/16. Four observations are not adequate coverage. Hypothetical candidates/open/closed/resolved/unresolved all 0; trades array empty. Illustrative one-way cost hypothesis is 7 bps per side, not measured execution cost. Causal next-open entry, stop-first same-bar, adverse stop-gap and DATA_GAP handling are assumptions. `performanceSufficient`, `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified` and `profitabilityClaimAllowed` remain false. Zero trades and sparse bars are not profitability evidence.

The audit's own schedule diagnostic reports 4 successful scheduled captures in the rolling 24h sample, 192 configured cron opportunities, run-to-opportunity ratio 2.08%, largest creation gap 505.70m, and explicitly says exact missed slots are not verified. This diagnostic uses the current cron for the whole window and warns comparisons can mislead across cron changes; treat as a rough run-count indicator, not exact slot accounting. Push/manual runs are excluded.

## Provenance, baseline and safeguards

Nov 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a **push** daily-audit smoke; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture. The current main source preserves Classic Macro-Off EMA9/21, 7 factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. Source-level Pine parity remains unverified (session/VWAP, HTF merge, DMI/ADX and ATR initialization). No deterministic code/test failure was identified; no production source, workflow, Pages, cron, strategy settings, secrets or permissions changed. No paid feeds, live Discord alerts, wallet orders or automatic trading.

This is a documentation-only checkpoint on PR #209, still open/unmerged, branch `audit/2026-12-20-capture576-daily39`. Exact-head CI for the new documentation commit must be observed separately; prior PR CI is not certification of this head. Production main remains unchanged. Profitability remains unverified.


---

# January 2, 2027 — 12:59 Manila fresh audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. The exact latest-100 Actions endpoint reports 2,232 total runs; the latest 100 contain 79 successful pull_request and 21 successful schedule executions, with no failures in that page. A separate failure query returned 15 historical failures: 7 pull_request and 8 push; none were schedule. The first scheduled capture remains [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838); [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push smoke and is excluded from scheduled evidence.

Latest successful main/event=schedule capture is [#629 / 53237549079](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53237549079), created 2027-01-02 02:44:23 UTC (10:44:23 Manila). No #630 was present by 12:59:51 Manila; #629 was 135m28s old. Across latest #620–#629, nine intervals are 328.63, 248.77, 477.85, 440.50, 335.17, 414.33, 505.70, 365.25 and 270.77 minutes; min 248.77m, median 365.25m, max 505.70m; 9/9 exceed 15m. The configured 8 best-effort cron opportunities/hour are not a reliable 15-minute collector.

Downloaded all four actual #629 ZIPs and verified ZIP CRC, JSON members and SHA-256 against GitHub metadata. Raw archive artifact 18441635369 (151,863 B) SHA-256 `66f5dd01a810b70c41b340afddffe271022ff7526908b027d2c2afa6ae0be87b`; historical-only 18441580691 (4,686 B) `99d9f5603cfcfeff75051e9f25f91e72ef377c895fc828def5bd04737c06dead`; Lab 18441365821 (716 B) `f7c257fcab847a1846d509a08d19ed6d4b617b1c951b6cf2e8128f337d10d291`; Classic evidence 18441296705 (916 B) `ac426139d2f0c106674b55debf7228811fc44ff72c5197bd988b6fcc3e9abc2d`. Raw closed bars 15m/30m/1h = 2,600/1,300/650; unique ordered timestamps, zero interval gaps, zero invalid OHLCV.

Latest actual scheduled daily audit is [#52 / 53242571838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53242571838), successful on main/event=schedule at 2027-01-02 03:32:41 UTC (11:32:41 Manila), not push. Its actual `btc-paper-audit-53242571838` artifact 18442959053 (2,512 B) was downloaded; ZIP CRC and JSON parsing passed; SHA-256 `02bb5cfc13f29ac2ad74a87b8ef8189a5947dd02446eb4c192eedd6022e9a85a` matched GitHub metadata. JSON: 4 read records, 0 duplicate observations; unique bars 4/4/4; missing ledger bars 73/35/16. 24h expected/observed/missing: 96/4/92 (4.17%), 48/4/44 (8.33%), 24/4/20 (16.67%); internal gaps 73/35/16. Hypothetical candidates/open/closed/resolved/unresolved all zero. Fee hypothesis 7 bps one-way per side, explicitly illustrative. All performanceSufficient, originalViprasolVerified, discordEligible, automaticTrading, profitableStrategyVerified and profitabilityClaimAllowed flags false. Zero trades and this sparse sample are not profitability evidence. Its schedule diagnostic records 4 successful scheduled captures among 192 current-cron opportunities (2.08% observed ratio), largest run-creation gap 505.70m, and explicitly says exact missed cron slots are not verified.

Exact-head research CI [#1407 / 53245397734](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53245397734) passed for PR head `b9c3e2f64a182eacadc0f25fe110d2edf35a4a35`. PR #209 remains open/unmerged; main and Pages are unchanged. Main workflow cron remains `7,12,22,27,37,42,52,57 * * * *`; daily audit cron remains `28 23 * * *` UTC. Macro-Off EMA9/21, 7 factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R remain unchanged; Macro-On eight-factor and experimental Lab remain separate. Pine parity and profitability remain unverified. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.


---

# January 2, 2027 — 13:00 Manila fresh Actions and artifact audit

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. The four requested durable documents were fetched from main before source/workflow inspection. The exact repository Actions endpoint `actions/runs?per_page=100` reports 2,233 total; its latest 100 contain 79 successful pull_request and 21 successful schedule runs, no failures. The separate `status=failure` endpoint returns 15 historical failures: 7 pull_request and 8 push, zero schedule. The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first actual scheduled capture.

Paginated the schedule-filtered Actions endpoint across all 8 pages: **789/789** returned schedule runs are successful. Of these, **623** are successful main/event=schedule `Capture BTC research candles` runs and **42** are successful main/event=schedule `BTC paper research daily audit` runs. Across 622 consecutive capture intervals: minimum **27.13m**, median **63.02m**, P90 **173.93m**, P95 **334.20m**, maximum **641.50m**; **622/622** exceed the 15-minute target and **359** exceed 60 minutes. Latest capture [#629 / 53237549079](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53237549079) was created 2027-01-02 02:44:23 UTC (10:44:23 Manila); no #630 was present at the 13:00 Manila cutoff, so #629 was about **135.6 minutes old**. Latest #620–#629 interval median is **365.25m**. The configured eight best-effort cron opportunities/hour are not delivering a reliable 15-minute collector.

## Capture #629 actual artifact integrity

All four actual ZIPs were downloaded. ZIP CRC and JSON parsing passed; each computed SHA-256 matched GitHub artifact metadata:

- Raw artifact **18441635369**, **151,863 B**, `66f5dd01a810b70c41b340afddffe271022ff7526908b027d2c2afa6ae0be87b`.
- Historical-only artifact **18441580691**, **4,686 B**, `99d9f5603cfcfeff75051e9f25f91e72ef377c895fc828def5bd04737c06dead`.
- Liquidity Lab artifact **18441365821**, **716 B**, `f7c257fcab847a1846d509a08d19ed6d4b617b1c951b6cf2e8128f337d10d291`.
- Classic compact evidence artifact **18441296705**, **916 B**, `ac426139d2f0c106674b55debf7228811fc44ff72c5197bd988b6fcc3e9abc2d`.

Raw closed bars 15m/30m/1h = **2,600/1,300/650**; timestamps are unique and ordered, with zero interval gaps and zero invalid OHLCV/negative volume. Classic Macro-Off observation: bull/bear 3/3 (15m), 1/5 (30m), 1/5 (1h); no new EMA crossover; all candidates blocked by outside-session/no-cross gates. ADR14 **2,241.29 USDC**, utilization **43.55%**. No hypothetical trade was opened. Macro-On eight-factor remains separately blocked by unverified NQ1! provenance; BTC-only Lab remains experimental.

## Daily audit #52 actual JSON

Latest successful main/event=schedule daily audit is [#52 / 53242571838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53242571838), created 2027-01-02 03:32:41 UTC (11:32:41 Manila). Its actual `btc-paper-audit-53242571838` ZIP, artifact **18442959053** (**2,512 B**), passed CRC and JSON parsing; SHA-256 `02bb5cfc13f29ac2ad74a87b8ef8189a5947dd02446eb4c192eedd6022e9a85a` matches GitHub metadata. JSON reports **4** read records, **0** duplicate observations; unique bars 4/4/4; ledger missing bars 73/35/16. 24h expected/observed/missing: 96/4/92 (4.17%), 48/4/44 (8.33%), 24/4/20 (16.67%); internal gaps 73/35/16. Hypothetical candidates/open/closed/resolved/unresolved are all zero. Illustrative cost assumption is **7 bps per side**, not measured execution. Performance sufficiency, original parity, Discord eligibility, automatic trading, profitability verification and profitability-claim flags are false. Sparse observations and zero trades are not profitability evidence. Its schedule diagnostic reports 4 successful captures against 192 current-cron opportunities (2.08% observed ratio), largest creation gap 505.70m, and explicitly does not verify exact missed cron slots. Daily #52 was created about 4h04m after the prior nominal 07:28 Manila opportunity; #53 is not due until Jan 3 07:28 Manila.

## CI, source and safeguards

Research safety CI [#1408 / 53251448631](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53251448631) passed for the then-current PR #209 head `f81a64034ef20a07150954c7e509e367886157e2` (pull_request event). This is not scheduled evidence. The current source keeps Classic Macro-Off EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R separate from Macro-On eight-factor and experimental Lab. Pine parity remains unverified, including VWAP/session anchoring, HTF merge, DMI/ADX and ATR warmup. No deterministic source/test failure was established; both capture and daily jobs' reported steps passed. No production code, workflow, Pages, strategy setting, secret or trading permission changed. This new documentation checkpoint is being added to PR #209; exact-head CI for the resulting commit must be observed separately. Production main remains unchanged. No paid feeds, live Discord alerts, wallet orders or automatic trading; profitability remains unverified.


# January 2, 2027 — 14:59 Manila autonomous QA refresh

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Read all four required durable documents from main before inspection. This checkpoint is documentation-only on PR #209; no production source, workflow, Pages, strategy settings or permissions changed.

## Fresh Actions inventory and scheduled history

Fetched the exact latest-100 repository Actions endpoint: GitHub reports **2,234** total runs; the latest 100 comprise **79 pull_request and 21 schedule**, all successful. This bounded page is not a complete failure census. The separate failure endpoint reports **15** historical failures: **7 pull_request, 8 push, 0 schedule**.

Fetched all **8 pages / 789 records** from the schedule-filtered Actions endpoint. All 789 returned scheduled runs completed successfully; no scheduled failure or incomplete run appears in this inventory. It includes **623** successful main/event=schedule `Capture BTC research candles` runs from first scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) through #629, and **42** successful main/event=schedule daily audits. The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a **push** smoke, not scheduled evidence.

Across **622** consecutive scheduled capture intervals: minimum **27.13m**, median **63.02m**, P90 **181.95m**, P95 **335.17m**, maximum **641.50m**; **622/622** exceed 15 minutes and **359** exceed 60 minutes. Latest capture remains [#629 / 53237549079](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53237549079), main/event=schedule success, created 2027-01-02 02:44:23 UTC / 10:44:23 Manila. At the 14:59:52 Manila cutoff it was **4h15m29s** old; #630 was not present. The cron remains best-effort and the 15-minute objective is not met.

## Capture #629 and daily #52 artifacts

GitHub artifact metadata still lists all four #629 archives as unexpired with these SHA-256 digests: raw **151,863 B**, `66f5dd01a810b70c41b340afddffe271022ff7526908b027d2c2afa6ae0be87b`; historical-only **4,686 B**, `99d9f5603cfcfeff75051e9f25f91e72ef377c895fc828def5bd04737c06dead`; Liquidity Lab **716 B**, `f7c257fcab847a1846d509a08d19ed6d4b617b1c951b6cf2e8128f337d10d291`; Classic compact evidence **916 B**, `ac426139d2f0c106674b55debf7228811fc44ff72c5197bd988b6fcc3e9abc2d`. The prior independent download/CRC/JSON/SHA verification remains valid. Raw 15m/30m/1h closed bars are 2,600/1,300/650 with zero duplicate timestamps, interval gaps or invalid OHLCV.

Latest daily audit remains [#52 / 53242571838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53242571838), genuine main/event=schedule success. Its unexpired `btc-paper-audit-53242571838` artifact **18442959053**, **2,512 B**, digest `02bb5cfc13f29ac2ad74a87b8ef8189a5947dd02446eb4c192eedd6022e9a85a`, was previously independently downloaded and verified. JSON: **4** read records, **0** duplicate observations; unique ledger bars 4/4/4; ledger missing 73/35/16; 24h expected/observed/missing 96/4/92 (4.17%), 48/4/44 (8.33%), 24/4/20 (16.67%). Hypothetical candidates/open/closed/resolved/unresolved all zero. Illustrative fees **7 bps per side**, not measured execution cost. Performance sufficiency, original parity, profitability, Discord and automatic-trading flags remain false. Zero trades and four observations are not profitability evidence. Daily #53 is not due until Jan 3 07:28 Manila.

## Source, parity, CI and safeguards

Re-read main capture and daily-audit workflow files plus Classic Macro-Off decision, ADR and risk modules. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily audit cron remains `28 23 * * *` UTC. Classic Macro-Off remains EMA9/21, seven factors with 5/7 minimum, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor remains separate and provenance-gated; experimental BTC-only Lab remains separate. Original Pine parity remains unverified (VWAP/session anchoring, HTF RSI merge, DMI/ADX initialization and ATR warmup).

Research-safety CI [#1409 / 53257442871](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53257442871) passed for the exact then-current PR #209 head `70f12e06f8965d8b52141777af6d6f3a1e2ae5cf` (pull_request event). This is CI, not scheduled market-data evidence. No deterministic production code/test defect was established. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading; profitability remains unverified.


---

# January 2, 2027 — 15:59 Manila autonomous audit checkpoint

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. The exact latest-100 Actions API reports 2,235 total runs; its latest 100 contain 79 successful pull_request and 21 successful schedule runs. The separate historical failure endpoint reports 15 failures: 7 pull_request, 8 push, 0 schedule. All eight pages of the schedule-filtered endpoint were inspected (789 runs total; all 789 completed successfully). This is a complete scheduled inventory, not a claim that configured cron opportunities all executed.

Across that schedule inventory there are **623 successful main/event=schedule** `Capture BTC research candles` runs, from first genuine scheduled capture [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) through #629, and **42 successful main/event=schedule** `BTC paper research daily audit` runs, #7 through #52. The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push smoke and is excluded from scheduled evidence. The 15-minute capture objective remains unmet; #629 is the latest scheduled capture and no #630 is present at this cutoff. Its latest interval from #628 was 270.77 minutes; the previous 11 intervals have a median of 365.25 minutes. Do not infer exact missed cron slots from run-creation gaps.

## Capture #629 actual artifact re-verification

[Run #629 / 53237549079](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53237549079) is a completed main/event=schedule success, created 2027-01-02 02:44:23 UTC / 10:44:23 Manila, on main SHA above. Downloaded all four actual ZIPs using the connected GitHub artifact download: CRC passed, JSON parsed, and computed ZIP SHA-256 matched GitHub artifact metadata.

- Raw candles, artifact 18441635369, 151,863 B, SHA-256 `66f5dd01a810b70c41b340afddffe271022ff7526908b027d2c2afa6ae0be87b`.
- Historical-only, artifact 18441580691, 4,686 B, SHA-256 `99d9f5603cfcfeff75051e9f25f91e72ef377c895fc828def5bd04737c06dead`.
- Liquidity Lab, artifact 18441365821, 716 B, SHA-256 `f7c257fcab847a1846d509a08d19ed6d4b617b1c951b6cf2e8128f337d10d291`.
- Classic evidence, artifact 18441296705, 916 B, SHA-256 `ac426139d2f0c106674b55debf7228811fc44ff72c5197bd988b6fcc3e9abc2d`.

Raw closed candle arrays contain 15m/30m/1h 2,600/1,300/650 bars, with zero duplicates, interval gaps or invalid OHLCV values. Timestamp ranges run from 2026-12-06 through 2027-01-02. Historical-only recovery remains excluded from prospective observations.

## Daily paper audit #52 actual JSON

[Run #52 / 53242571838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53242571838) is a genuine completed main/event=schedule success, created 2027-01-02 03:32:41 UTC / 11:32:41 Manila. Actual artifact `btc-paper-audit-53242571838`, ID 18442959053, size 2,512 B, ZIP CRC passed, JSON parsed, SHA-256 `02bb5cfc13f29ac2ad74a87b8ef8189a5947dd02446eb4c192eedd6022e9a85a` matched metadata.

JSON evidence: 4 read records, 0 duplicate observations; unique ledger bars 15m/30m/1h 4/4/4; missing ledger bars 73/35/16. In the 24h coverage window, expected bars 96/48/24, observed 4/4/4, missing 92/44/20, coverage 4.17%/8.33%/16.67%; internal gaps 73/35/16. Hypothetical candidates/open/closed/resolved/unresolved are all zero. Illustrative fee hypothesis is 7 bps per side, not measured execution. All performance-sufficiency, original-parity, profitability, Discord and automatic-trading flags remain false. Four observations and zero trades are insufficient for any profitability conclusion. Daily #53 is not yet due at this cutoff.

## PR CI and source safeguards

Research-safety CI [#1410](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53263509793) passed on the exact PR #209 head `8d2b64893485d93009900d6b085468af99ecc864` (pull_request event; not scheduled market evidence). PR #209 remains open and unmerged; production main and Pages are unchanged.

Re-inspected `research/classic_macro_off.py`, `research/classic_decision.py`, `research/adr_gate.py`, and `research/risk_ladder.py`. Classic Macro-Off remains EMA9/21, seven factors with 5/7 minimum, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. ADR code explicitly rejects incomplete 14-day UTC history; UTC day/session equivalence to Pine remains unverified. Original Pine parity remains unverified for VWAP/session anchoring, HTF RSI merging, DMI/ADX initialization and ATR warmup. No deterministic production defect was established, so no speculative production code or scheduler changes were made.

No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading were introduced. Research-only boundary and profitability disclaimers remain in force.


# January 2, 2027 — 16:59 Manila scheduled audit refresh

Fresh connected-GitHub audit cutoff: 2027-01-02 16:59:51 Manila (08:59:51 UTC). Read all four required state/decision/handoff/verification documents from production main before inspecting Actions and source. Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; PR #209 remains open and unmerged.

## Actions and schedule inventory

The exact requested latest-100 Actions endpoint returned GitHub `total_count=2,236`; all 100 listed runs were successful (79 pull_request, 21 schedule). Independently paginated the schedule-filtered endpoint across 8 pages: **789 unique scheduled runs**, all completed successfully. Workflow counts: **623** `Capture BTC research candles`, **42** `BTC paper research daily audit`, and 124 other scheduled research runs. Separate failure inventory: **15 historical failures** — 7 pull_request and 8 push; **zero schedule failures**. Push and pull_request runs are excluded from scheduled research counts.

Latest capture remains [#629 / 53237549079](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53237549079), main/event=schedule, created 2027-01-02 02:44:23 UTC / 10:44:23 Manila. At cutoff it was **375.5 minutes old**; no #630 was observed. Latest daily audit remains [#52 / 53242571838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53242571838), main/event=schedule, created 03:32:41 UTC / 11:32:41 Manila. Daily #53 is not yet due (configured 23:28 UTC / 07:28 Manila next day). Historical references remain: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

## Capture #629 artifact integrity

Fetched artifact metadata and downloaded all four actual ZIPs. All ZIP CRC checks passed, JSON members parsed, and independently computed SHA-256 matched GitHub metadata:
- Raw candles artifact **18441635369**, **151,863 B**, SHA-256 `66f5dd01a810b70c41b340afddffe271022ff7526908b027d2c2afa6ae0be87b`.
- Historical-only artifact **18441580691**, **4,686 B**, SHA-256 `99d9f5603cfcfeff75051e9f25f91e72ef377c895fc828def5bd04737c06dead`.
- Liquidity Lab artifact **18441365821**, **716 B**, SHA-256 `f7c257fcab847a1846d509a08d19ed6d4b617b1c951b6cf2e8128f337d10d291`.
- Classic evidence artifact **18441296705**, **916 B**, SHA-256 `ac426139d2f0c106674b55debf7228811fc44ff72c5197bd988b6fcc3e9abc2d`.

The previously independently validated raw candle set contains 2,600/1,300/650 closed 15m/30m/1h bars with no duplicate timestamps, interval gaps, ordering errors or invalid OHLCV. Historical-only data remains excluded from prospective evidence. Capture #629 Classic evidence: bull/bear 15m 3/3, 30m 1/5, 1h 1/5; no new EMA9/21 crossover. All Macro-On/NQ1! and original parity blockers remain explicit.

## Daily audit #52 actual JSON

Downloaded `btc-paper-audit-53242571838`, artifact **18442959053**, **2,512 B**. ZIP CRC passed, JSON parsed, SHA-256 `02bb5cfc13f29ac2ad74a87b8ef8189a5947dd02446eb4c192eedd6022e9a85a` matched metadata. JSON: **4 read records**, **0 duplicate observations**; unique ledger bars 15m/30m/1h **4/4/4**; missing ledger bars **73/35/16**. 24h expected bars **96/48/24**, observed **4/4/4**, missing **92/44/20**, coverage **4.17%/8.33%/16.67%**; internal gaps **73/35/16**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**. Fee hypothesis **7 bps one-way per side**, illustrative, not measured. All `performanceSufficient`, original parity, profitability, Discord and automatic-trading flags remain false. Four observations and zero trades do not establish profitability. Schedule diagnostic reports 4 observed scheduled runs against 192 opportunities (2.08% ratio); it explicitly does not verify exact missed cron slots.

## Exact-head PR CI and source safeguards

New [research-safety CI #1411](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53269462179) completed successfully for the exact PR #209 head `e24942e4dfd1d6ce9649443a5a5762ff06ebfa95` (pull_request event; not scheduled market evidence). This resolves the prior exact-head CI pending state. PR #209 remains open and unmerged; production main and Pages are unchanged.

Re-inspected main `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml` and `research/classic_macro_off.py`. Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. Original Pine parity remains unverified. No deterministic production source/test defect was established; no production code, cron, Pages, strategy settings, permissions or secrets changed. No paid feeds, live Discord alerts, wallet orders or automatic trading.


# January 2, 2027 — 17:59 Manila scheduled QA refresh

Fresh connected-GitHub cutoff: 2027-01-02 17:59:51 Manila (09:59:51 UTC). Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. The four required documents were read from main first; main's copies of PROJECT_STATE/HANDOFF/VERIFICATION_STATUS are still dated Dec 8, while PR #209's documentation branch contains the Jan 2 16:59 checkpoint. No PR was merged and no production files changed.

## Actions inventory and provenance

The exact latest-100 Actions endpoint reports **2,238 total runs**; its 100 returned entries were successful (79 pull_request, 21 schedule). The schedule-filtered endpoint was paginated across all 8 pages: **790 unique scheduled runs**, including **624** successful main/event=schedule captures and **42** successful main/event=schedule daily paper audits; 124 other scheduled research runs. No schedule failure in this full schedule inventory. Separate failure endpoint: **15** historical failures (7 pull_request, 8 push; 0 schedule). November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push smoke, not schedule evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

## Capture #630 — new actual scheduled success

[Capture #630 / 53279596170](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53279596170) is main/event=schedule, completed success, created **2027-01-02 09:39:17 UTC / 17:39:17 Manila**, main SHA above. All 16 job steps passed, including research unit tests, public closed-candle collection, Classic Macro-Off evidence generation and all four uploads. Previous #629 was created 02:44:23 UTC / 10:44:23 Manila: the #629→#630 gap is **414.90 minutes**. At cutoff #630 was 20.6 minutes old. Across all 624 scheduled captures (623 intervals): minimum **27.13m**, median **63.02m**, P90 **181.95m**, P95 **335.17m**, maximum **641.50m**; **623/623** intervals exceed 15m and **360** exceed 60m. The 15-minute collection objective remains unmet despite this new success.

All four actual #630 archives were downloaded. ZIP CRC passed, JSON members parsed, and independently computed SHA-256 matched GitHub artifact metadata:
- Raw candles artifact **18457844454**, **151,919 B**, SHA-256 `51714d946dda18e5b54630e560a1ba54163f2874cd023d7197d28a4466eaa0d1`.
- Historical-only artifact **18457159870**, **4,723 B**, SHA-256 `5fa8616cab02fb74849691f35d67c91e054a20433606b34b3890d51b6764f67a`.
- Liquidity Lab artifact **18457993813**, **720 B**, SHA-256 `5d0eee4eac2472ef548da1baa03f262f28240a523b93b9474333c41034bbd030`.
- Classic evidence artifact **18457484213**, **909 B**, SHA-256 `4680965e7c1e82885a34df19b17ef4a55b7d30833a935fa50c3ae41ac84d3b60`.

Raw closed candles: 15m/30m/1h **2,600/1,300/650**; all timestamps unique and ordered, zero interval gaps, zero invalid OHLCV/negative volume. Historical recovery is explicitly marked historical-only and excluded from forward evidence. Classic Macro-Off #630: 15m bull/bear 3/3, 30m 3/3, 1h 0/6; all three blocked by WEEKEND and NO_NEW_EMA_CROSS. No hypothetical direction or risk ladder. Original Viprasol parity remains false.

## Daily paper audit #52 — latest real schedule

[Daily #52 / 53242571838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53242571838) remains latest main/event=schedule daily audit; #53 is not yet due (23:28 UTC / 07:28 Manila next day). Actual artifact **18442959053**, 2,512 B, ZIP CRC/JSON pass; SHA-256 `02bb5cfc13f29ac2ad74a87b8ef8189a5947dd02446eb4c192eedd6022e9a85a` matches metadata. JSON: **4** read records, **0** duplicate observations; unique bars 15m/30m/1h **4/4/4**, ledger missing **73/35/16**. In 24h coverage: expected **96/48/24**, observed **4/4/4**, missing **92/44/20**, coverage **4.17%/8.33%/16.67%**; internal gaps **73/35/16**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**. Fee hypothesis **7 bps per side**, illustrative, not measured. All performance sufficiency, original parity, profitability, Discord and automatic-trading flags false. Four observations and zero trades are not profitability evidence. Audit's schedule diagnostic says 4 observed scheduled captures / 192 configured opportunities (2.08%), and exact missed cron slots are not verified.

## CI and safeguards

PR #209 remains open/unmerged on `audit/2026-12-20-capture576-daily39`; exact-head research-safety CI [#1412 / 53275574518](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53275574518) passed for head `fb5226363cea413d1cebf4fa577c154cb58ac896` (pull_request event, not scheduled market evidence). This documentation refresh creates a newer head and therefore needs its own exact-head CI. Re-inspected main capture/daily workflows and Classic modules: capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily cron `28 23 * * *` UTC. Macro-Off remains EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental Lab remain separate. UTC VWAP/day/session and HTF RSI/DMI/ADX/ATR parity remain unverified. No deterministic production defect established; no production source, cron, Pages, strategy settings, secrets, paid feeds, Discord alerts, wallet orders or automatic trading changed.


# January 2, 2027 — 18:59 Manila connected-GitHub QA refresh

Fresh cutoff: 2027-01-02 18:59:51 Manila (10:59:51 UTC). Re-read production-main PROJECT_STATE.md, DECISIONS.md, HANDOFF.md and research/VERIFICATION_STATUS.md, then rechecked current main, source, the exact latest-100 Actions endpoint and all eight pages of the schedule-filtered endpoint.

## Current Actions inventory

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. The exact latest-100 endpoint reports **2,239** total runs; the latest 100 are 79 successful pull_request and 21 successful schedule executions. The complete schedule-filtered inventory contains **790/790 successful** runs: **624** main-branch scheduled `Capture BTC research candles`, **42** main-branch scheduled `BTC paper research daily audit`, and **124** other scheduled research runs. The separate failure endpoint reports **15** failures: **7 pull_request, 8 push, 0 schedule**. No push or pull_request execution is counted as scheduled evidence.

November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a push smoke, not scheduled evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

## Capture #630 and cadence

[Capture #630 / 53279596170](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53279596170) is a completed successful **main/event=schedule** run on production SHA above, created **2027-01-02 09:39:17 UTC / 17:39:17 Manila**. All 16 job steps passed. It is the latest scheduled capture in the current inventory. At the 18:59:51 Manila cutoff it was **80m34s** old; #631 was not present.

Across **624** successful scheduled captures and **623** intervals: minimum **27.13m**, median **63.02m**, P90 **181.95m**, P95 **335.17m**, maximum **641.50m**; **623/623** intervals exceed 15 minutes and **360** exceed 60 minutes. Latest #629→#630 gap is **414.90m**. Current workflow cron remains `7,12,22,27,37,42,52,57 * * * *` UTC and is best-effort; the 15-minute service objective remains unmet.

Downloaded all four actual #630 archives. ZIP CRC passed, JSON parsed, and independently computed SHA-256 matched GitHub artifact metadata:
- Raw candles artifact **18457844454**, 151,919 B, SHA-256 `51714d946dda18e5b54630e560a1ba54163f2874cd023d7197d28a4466eaa0d1`.
- Historical-only artifact **18457159870**, 4,723 B, SHA-256 `5fa8616cab02fb74849691f35d67c91e054a20433606b34b3890d51b6764f67a`.
- Compact Classic evidence artifact **18457484213**, 909 B, SHA-256 `4680965e7c1e82885a34df19b17ef4a55b7d30833a935fa50c3ae41ac84d3b60`.
- Liquidity Lab artifact **18457993813**, 720 B, SHA-256 `5d0eee4eac2472ef548da1baa03f262f28240a523b93b9474333c41034bbd030`.

Raw `closedCandles` arrays independently checked: 15m/30m/1h **2,600/1,300/650**, zero duplicate timestamps, ordered timestamps, zero interval gaps and zero invalid OHLCV/negative volume. Historical-only archive remains separate and is not prospective evidence.

Classic Macro-Off #630: 15m bull/bear **3/3**, 30m **3/3**, 1h **0/6**; no new EMA crossover. All three records are blocked by weekend and no-new-crossover conditions; no hypothetical direction or risk ladder. Original Pine parity remains unverified.

## Scheduled daily paper audit #52

Latest actual daily audit remains [#52 / 53242571838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53242571838), a completed successful **main/event=schedule** run. Its actual `btc-paper-audit-53242571838` archive, artifact **18442959053**, **2,512 B**, passed ZIP CRC and JSON parsing; SHA-256 `02bb5cfc13f29ac2ad74a87b8ef8189a5947dd02446eb4c192eedd6022e9a85a` matched GitHub metadata.

JSON reports **4 read records**, **0 duplicate observations**. Unique 24h bars 15m/30m/1h **4/4/4** of expected **96/48/24**; missing **92/44/20**, coverage **4.17%/8.33%/16.67%**. Ledger-specific missing bars **73/35/16**. Hypothetical candidates/open/closed/resolved/unresolved **0/0/0/0/0**; trades array empty. Illustrative fee assumption **7 bps per side**, not measured execution. All performanceSufficient flags false; originalViprasolVerified, profitableStrategyVerified, discordEligible and automaticTrading false. Four observations and zero trades are not profitability evidence. Daily #53 is not yet due under the configured daily cron `28 23 * * *` UTC.

Observed daily run creation times #51 and #52 are 2027-01-01 03:51:46 UTC and 2027-01-02 03:32:41 UTC, while the current workflow source says 23:28 UTC. The API does not expose a scheduled_at timestamp, so exact queue delay cannot be certified; this material timestamp discrepancy should be investigated rather than silently treated as an ordinary on-time daily run.

## Source, CI and safeguards

Re-read `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, `research/classic_macro_off.py`, `research/classic_decision.py`, `research/factors.py`, `research/adr_gate.py` and `research/risk_ladder.py`. Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor remains separate; experimental BTC-only Lab remains separate. UTC VWAP/session, higher-timeframe RSI merge, DMI/ADX initialization and ATR warmup parity remain unverified. No deterministic production source/test failure was established, so no speculative production code or workflow changes were made.

PR #209 remains open and unmerged. Exact-head research-safety CI [#1413 / 53281823901](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/53281823901) passed for head `86205d8b8572511e444f3a94f6777ca5869ba5b7` (pull_request event, not scheduled market evidence). This documentation-only update creates a newer head and requires its own exact-head CI. Production main and Pages remain unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.
