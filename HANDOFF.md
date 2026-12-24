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
