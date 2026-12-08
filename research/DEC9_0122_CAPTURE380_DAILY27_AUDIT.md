# December 9, 2026 — 01:22 Manila audit refresh

Main SHA: 759bf4d563b9e8b079cff65b416ad4d3a75213e1. Documentation-only evidence refresh on PR #203; production main/source/scheduler/Pages/settings unchanged.

## Verified capture #380
Run 48112280074 is completed success, main/event=schedule, created 2026-12-08 16:57:08 UTC (Dec 9 00:57:08 Manila). All 16 job steps passed. Previous #379 was 63m10s earlier.
Downloaded all four actual ZIPs. CRC, JSON parsing and SHA-256 vs GitHub artifact metadata passed:
- Raw artifact 16189834066, 154632 B, a630eab434ffba56d43d76e831a055d5b2a68069fc3d90da8f6b4a9b514f2d26
- Historical artifact 16191631675, 4767 B, 6c77bd303de70244701f50923f61446952ec5bcca0ad2e0b106bbb04355c7c63
- Liquidity Lab artifact 16190657536, 732 B, 4c3b509ffa1ce246569622d490d9107a0965273514661b03d522d1cc5c09a00c
- Compact evidence artifact 16191990352, 1086 B, 80c8ce3f3638c92599514ed447526bb9668e6c2dea0ea4488409bb5143c33152
Raw 15m/30m/1h bars: 2600/1300/650; ordered, unique, exact interval spacing; zero gaps, duplicates or invalid OHLCV. Historical-only data stays excluded from forward evidence.
Macro-Off #380: 1h hypothetical SHORT, bear 6/7, threshold 5; entry 46361, risk 893.31, stop 47254.31, targets 45467.69 / 44574.37 / 43681.06 USDC. 15m and 30m have no new crossover. Candidate is not source/parity verified; Discord and automatic trading remain false.

## Daily audit #27
Run 47951893541 is genuine main/event=schedule/success. Actual 3237-byte JSON ZIP artifact 16119761513 passed CRC, parsing and SHA-256 (3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0).
20 read records; 1 duplicate. 24h unique bars 15m 20/96, 30m 20/48, 1h 19/24; missing 76/28/5. Ledger-specific missing 71/26/5. Two hypothetical LONGs remain open/unresolved DATA_GAP (one and two forward bars); zero closed. Fee hypothesis 7 bps one-way per side, illustrative only. All performance sufficiency and profitability flags false.
17 successful scheduled daily audits (#7–#13, #15, #17, #20–#27) in the returned 1000-run window. Daily #28 is scheduled for Dec 9 23:28 UTC / Dec 10 07:28 Manila.

## Actions inventory and source
Fetched all 10 pages of actions/runs?per_page=100. GitHub total_count 1120; newest 1000 unique inspected. Events: 426 schedule, 355 pull_request, 219 push. Outcomes: 996 success, 4 failure; all four non-scheduled (2 PR, 2 push). 359 successful main/event=schedule capture runs in window; 358 consecutive intervals all exceed 15m, median 59.92m, max 164.67m; 179 exceed 60m. The first scheduled capture #44897289838 predates this newest-1000 window. #44898036259 is a push-triggered smoke, not schedule evidence.
Re-read PROJECT_STATE.md, DECISIONS.md, HANDOFF.md and research/VERIFICATION_STATUS.md before inspection. Inspected current capture and daily workflows plus classic_macro_off.py and classic_decision.py. Capture cron remains 7,12,22,27,37,42,52,57 UTC (best effort); daily cron 23:28 UTC. Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14 x1.5 and 1R/2R/3R. Macro-On eight-factor and BTC-only Lab remain separate.
PR #203 head a272086e77c16a30fd521aedb39bd31dacb2b010 had successful exact-head CI #48103777343 (pull_request). This new docs commit requires its own CI. No deterministic current production defect found; no production code change. Pine parity and profitability remain unverified. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.