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

# HANDOFF — December 25, 2026 06:59 Manila

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; PR #209 remains open/unmerged on `audit/2026-12-20-capture576-daily39`.

## Latest verified state
- Complete 20-page Actions inventory: **1,939/1,939** unique; 721 schedule, 909 pull_request, 307 push, 2 workflow_dispatch; 1,924 success, 15 failure. All 15 failures are non-scheduled (7 PR, 8 push).
- Capture: **590** successful main/event=schedule runs (#2–#596); 589 gaps, min 27.13m, median 61.93m, P90 119.62m, P95 173.93m, max 584.30m; all 589 exceed 15m. Latest #596 / [51659292892](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51659292892) is 2h47m41s old at cutoff. All four archives downloaded and CRC/JSON/SHA-256 verified; raw 15m/30m/1h 2600/1300/650, no duplicates, gaps or invalid OHLCV.
- Daily paper audit: **33** successful main/event=schedule runs (#7–#43). Latest #43 / [51500880489](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51500880489), actual JSON verified. Four observations, zero duplicates; missing 92/44/20, internal 67/32/14; one unresolved 30m LONG OPEN after one forward bar; no closed trade. 7 bps one-way-per-side cost remains illustrative. Daily #44 due Dec 25 07:28 Manila, not yet due at cutoff.
- #44898036259 is a push smoke with two observations, never scheduled evidence; #44897289838 is the first genuine scheduled capture.
- #596 Macro-Off: ADR14 2419.0714 USDC, utilization 125.2547%; 15m 0/6, 30m 1/5, 1h 3/3 bull/bear; all blocked by ADR_EXHAUSTED and NO_NEW_EMA_CROSS.
- PR #209 current head `a31e5a648e20ce1ce94fc2401fe2bff15a359ee7`; exact-head [CI #51674678543](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51674678543) passed, event=pull_request.
- Capture cron is best-effort, not a reliable 15-minute service. No deterministic source/test failure was found. Do not change production cron, source settings or Pages to disguise missed collection.
- Classic Macro-Off remains EMA9/21, seven factors, 5/7 minimum, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and BTC-only experimental Lab remain separate. Original Pine parity and profitability remain unverified.
- Preserve research-only boundaries: no paid feeds, secrets, live Discord trade alerts, wallet orders or automatic trading.

## Next
1. Verify capture #597 and daily audit #44 only after their actual scheduled executions.
2. Investigate reliable no-cost 15-minute collection architecture separately from production cron.
3. Continue independent Macro-Off Pine parity checks; do not mix Macro-On or Lab results.
4. Keep PR #209 documentation-only; main and Pages unchanged.

---

# HANDOFF — December 25, 2026

Start with `PROJECT_STATE.md`, `DECISIONS.md`, and `research/VERIFICATION_STATUS.md`. Production main is `759bf4d563b9e8b079cff65b416ad4d3a75213e1`; documentation changes are on open, unmerged PR #209, branch `audit/2026-12-20-capture576-daily39`.

## Latest verified GitHub state
- Full Actions API: all 20 pages fetched; **1,937/1,937 unique** run records. Events: 721 schedule, 907 pull_request, 307 push, 2 workflow_dispatch. Results: 1,922 success, 15 failure. All failures are non-scheduled (7 PR, 8 push).
- Historical reference #44898036259 is a **push** smoke with 2 observations; do not count it as a scheduled audit or performance evidence. First genuine scheduled capture is #44897289838.
- Capture workflow: 590 successful main/event=schedule runs (#2–#596), no scheduled failures. 589 intervals: min 27.13m, median 61.93m, P90 119.93m, P95 181.95m, max 584.30m. Every interval exceeds 15m; cadence objective is unmet.
- Latest capture #596: [run 51659292892](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51659292892), created 2026-12-24 20:12:09 UTC, main/event=schedule, success. All four actual artifacts downloaded; ZIP CRC, JSON and SHA-256-vs-GitHub-digest checks passed. Raw bars 2,600/1,300/650, ordered and unique, zero interval gaps or invalid OHLCV.
- Classic Macro-Off #596: ADR14 2,419.0714 USDC, utilization 125.2547%; 15m 0/6, 30m 1/5, 1h 3/3 bull/bear; all blocked by ADR_EXHAUSTED and NO_NEW_EMA_CROSS. No direction or risk ladder.
- Daily paper audit: 33 successful main/event=schedule runs (#7–#43), zero scheduled failures. Latest [#43 / 51500880489](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51500880489). Actual JSON: 4 read records, 0 duplicates; coverage 4/96, 4/48, 4/24 (15m/30m/1h); missing 92/44/20; internal missing 67/32/14. One hypothetical 30m LONG remains OPEN after one forward bar; no target touched, no exit, zero resolved trades. 7 bps one-way fee assumption is illustrative only. All performance, parity, profitability, Discord and automatic-trading flags false.
- Exact-head CI for PR #209: [#51666292202](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/51666292202), event=pull_request, success for head `f2617efcce2322355f222c9a546ae5934d6d40e7`; syntax, offline market-data/parity tests and no-live-alert check all passed.

## Research rules
- Classic Macro-Off remains EMA9/21 crossover, 7 factors, 5/7 minimum, ADR14, ATR14×1.5, 1R/2R/3R.
- Macro-On eight-factor and NQ1! provenance gate stay separate. BTC-only Lab stays experimental and separate.
- No Pine parity certification until VWAP/session, ADR anchoring, HTF/LTF security merge, DMI/ADX and ATR warmup are independently validated.
- Never treat push or pull_request success as scheduled evidence. Never treat two bars, sparse samples, zero trades, or an unresolved trade as profitability evidence.
- Preserve the working public Pages chart and current source settings. Do not modify production scheduling or strategy thresholds merely to make the cadence report look better.
- Research-only: no paid feeds, secrets, live Discord trading alerts, wallet orders or automatic trading.

## Next
1. Investigate why best-effort cron yields multi-hour gaps; a reliable 15-minute collector needs an explicitly supported always-on mechanism, not repeated cron claims.
2. Inspect next actual scheduled capture and daily-audit artifacts; keep event, branch, conclusion and artifact provenance separate.
3. Continue independent Macro-Off Pine parity tests without altering Macro-On or Lab.
4. Keep PR #209 documentation-only; production main and Pages remain unchanged.
