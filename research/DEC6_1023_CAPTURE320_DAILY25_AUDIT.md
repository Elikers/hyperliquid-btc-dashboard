# Capture #320 and Daily #25 audit — 2026-12-06 10:23 Manila

## Scope and provenance

Read the four required project documents before inspecting main, source, workflows and all 10 Actions API pages. Main after merging PR #171: cc3109d6757dca779c0dcd78deb9d898f49a3ce6. Post-merge CI #47597947470 subsequently completed successfully; PR #171 exact-head CI #47591207137 passed before merge.

Actions inventory: 933 unique runs (372 schedule, 278 push, 281 pull_request, 2 workflow_dispatch). Fifteen failures (8 push, 7 pull_request), zero scheduled. Successful main/schedule counts: 314 captures and 15 daily paper audits. #44898036259 is the Nov 21 push smoke with only two observations; #44897289838 is the first genuine scheduled capture; #44897739711 is failed push.

## Capture #320

[Scheduled run #47594325751](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47594325751) was main/event=schedule/success, created 01:40:56Z on main SHA fc24e5cf335a387119594e130186ce52ab23fb9e. All 16 capture steps passed.

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 15963903522 | 154044 | 24c90031683eeef1a9454162feefc46440bc16d9fc3fe6ee7e505746fae7a8b0 |
| Historical-only | 15963484552 | 4887 | ff947d22cb9342341a2ad1adbe20ea0dca857c3e92faa87d95a9d0c460674267 |
| Classic evidence | 15963893561 | 959 | 387b6d687ed36dbc1db6de94251f61edbf8d19528a12bf0666b6b5e4141f9245 |
| Liquidity Lab | 15964087862 | 721 | ae7b0a6fa75e38dc9c9cdf453aed4125815cc7881689529b36db49a4fb4327c8 |

All four ZIPs passed CRC; JSON parsed; local SHA-256 matched GitHub metadata. Raw bars 15m/30m/1h: 2600/1300/650. Duplicates, internal gaps and invalid OHLCV: zero. Cross-timeframe reconstruction passed with 1300 complete 30m groups, 649 complete 1h groups plus one partial boundary, zero mismatches. Historical recovery is not forward evidence.

## Schedule reliability

Across 313 intervals between 314 successful main/schedule captures: min 38.05m, median 59.583m, P90 104.017m, P95 131.517m, max 164.667m. All 313 exceed 15m; 148 exceed 60m. Latest #319→#320: 82.15m. Run-creation gaps do not prove exact missed cron slots. Current cron 7,12,22,27,37,42,52,57 UTC is best-effort and does not meet the 15-minute objective.

## Daily #25

[Scheduled run #47585731885](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47585731885), artifact btc-paper-audit-47585731885, ID 15959838887, 2959 bytes. Fresh download passed ZIP CRC and JSON parsing; SHA-256 b06d423f37c12f078789c9f16f8f3225581263388901c51c49289fad3e17dfe5 matched GitHub metadata.

- 25 read records; 2 duplicate observations.
- Unique observed bars 15m/30m/1h: 25/25/23; expected 96/48/24.
- Full-window missing: 71/23/2; leading/internal/trailing: 1/67/3, 0/21/2, 1/0/1.
- Ledger internal-missing field: 67/21/1. Distinct from full-window missing.
- Hypothetical candidates/open/closed/resolved: 0/0/0/0.
- Illustrative fee hypothesis: 7 bps one-way per side on entry plus exit notional, not measured execution cost.
- Original Viprasol verified, Discord eligible, automatic trading, profitable strategy verified, profitability claim allowed: all false.

Schedule-health subreport: 192 configured opportunities, 25 observed scheduled runs, 25 successes, zero failures/incomplete, largest run-creation gap 91.57m, observed/opportunity ratio 13.02%. Exact missed slots are not verified. Daily #26 is not yet due; cron is 23:28 UTC.

## Classic Macro-Off

Source inspection covered classic_macro_off.py, factors.py, adr_gate.py, atr_reference_alignment.py, Pine parity matrix, and both workflow definitions. #320 scores: 15m 4/7 bull and 1/7 bear; 30m 3/7 and 2/7; 1h 1/7 and 5/7. No new EMA9/21 crossover. All frames blocked by outside EU/US session, weekend and no new EMA cross. ADR14 3940.0714 USDC; UTC-day utilization 19.9996% on 15m/30m and 9.6445% on 1h. No direction or risk ladder.

Original Classic Macro-Off settings remain EMA9/21, seven factors with 5/7 minimum, ADR14, ATR14 x1.5, 1R/2R/3R. Macro-On eight-factor remains separate and NQ1! provenance unverified. BTC-only Lab remains separate and experimental. Exact Pine parity remains unverified for VWAP anchor/session, confirmation RSI security merge, DMI/ADX and ATR initialization/warmup, and ADR session alignment.

## Changes and next checks

PR #171 merged as cc3109d6757dca779c0dcd78deb9d898f49a3ce6; post-merge main CI #47597947470 completed successfully. This PR records evidence in PROJECT_STATE.md, HANDOFF.md, research/VERIFICATION_STATUS.md and this report. No production code, cron, Pages chart, original settings or permissions changed. Next: verify main CI, inspect next scheduled capture and four artifacts, then daily #26 after its scheduled run. No source edit was justified by a deterministic failure.

Research-only: no paid feeds, secrets, live Discord trading alerts, wallet orders or automatic trading. Sparse data and zero trades do not prove profitability or its absence.