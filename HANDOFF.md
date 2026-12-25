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
