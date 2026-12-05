# Connected GitHub audit — 2026-12-05 10:55 Manila

## Scope and provenance

Repository: [Elikers/hyperliquid-btc-dashboard](https://github.com/Elikers/hyperliquid-btc-dashboard). Main SHA: `d458ddf1de95236e078b848e6da6a1c5119f9ce2`. The four required project documents were read before live inspection.

## Actions inventory

All nine pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100` were retrieved and deduplicated: 857 runs (343 schedule, 268 push, 244 pull_request, 2 workflow_dispatch). Fifteen failures: eight push and seven pull_request; zero scheduled failures in this inventory. There are 289 successful main/event=schedule capture runs and 14 successful main/event=schedule daily audits. The November 21 two-observation run #44898036259 is push, not scheduled; #44897289838 is the first scheduled capture; #44897739711 is a failed push.

## Latest capture

[Capture #295 / run #47465193257](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47465193257) is main/event=schedule/success, created 02:03:23Z. Its capture job and four artifact uploads succeeded. Four artifact names, sizes, IDs and registry SHA-256 digests are recorded in PROJECT_STATE.md. The connector exposes artifact metadata but not ZIP bytes, so this audit did not independently rerun ZIP CRC, parse archive members or recompute archive SHA-256.

Across 289 scheduled captures: 288 intervals; min 38.867m, median 59.708m, P90 110.967m, P95 132.383m, max 164.667m. All 288 exceed 15m; 138 exceed 60m. #294→#295 was 91.567m. At 02:55Z the 02:52Z scheduled opportunity was not yet visible; not classified as failed.

Previous #295 candle inspection reported 2,600/1,300/650 bars (15m/30m/1h), no duplicate timestamps or step gaps, no invalid OHLCV and zero cross-timeframe mismatches. Those byte-level checks were not repeated here.

## Daily paper audit

Latest genuine scheduled daily run is [#24 / #47453259950](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47453259950), with artifact `btc-paper-audit-47453259950` (2,866 B; registry digest `74c7d26c94b241be84ada6b839e63c4ea2f51ee31be6011d57ae6b62fe14d7b6`). Previously inspected JSON: 21 reads; zero duplicates; expected/observed bars 96/48/24 vs 21/21/20; missing 75/27/4; coverage 21.875%/43.75%/83.333%; zero candidates/open/closed/resolved trades; all performance flags false. 7 bps per-side cost is illustrative, not measured. ZIP/JSON bytes were not downloaded again in this pass.

## Strategy/source review

Reviewed Classic Macro-Off evaluator, decision gates, ADR gate, risk ladder, forward ledger, Pine parity gate and input parity checks. Baseline remains EMA9/21, 5/7 of seven factors, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and BTC-only Lab remain separate. Pine factor/VWAP/session/lower-timeframe/ATR parity is not certified. No production source or settings changed.

## CI and safeguards

PR #158 remains open/unmerged. Prior CI #47466578708 passed its offline-tests job; this revision requires a new CI run. Main, Pages, cron and trading permissions were not changed. No paid feeds, secrets, live alerts, wallet orders, automatic trading or profitability claims.
