# December 5, 2026 — Capture #286 and complete Actions audit

Audit cutoff: 2026-12-05 01:26 Manila / 2026-12-04 17:26 UTC. Repository: Elikers/hyperliquid-btc-dashboard.

## Repository and Actions

- Current main SHA remains `d458ddf1de95236e078b848e6da6a1c5119f9ce2`, committed 2026-12-03 15:44:29Z. Required documents were read before live inspection: PROJECT_STATE.md, DECISIONS.md, HANDOFF.md, research/VERIFICATION_STATUS.md.
- Retrieved all nine pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100`: 829 unique runs (331 schedule, 268 push, 228 pull_request, 2 workflow_dispatch).
- Fifteen historical failures: 8 push, 7 pull_request, zero scheduled failures. No scheduled target workflow failures.
- 280 successful main-branch/event=schedule Capture BTC research candles runs; 13 successful main-branch/event=schedule BTC paper research daily audit runs. Other events were not counted as scheduled successes.
- November 21 provenance: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke with two observations, not scheduled; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture; [#44897739711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897739711) is a failed push, not a scheduled failure.

## Capture #286

- Genuine main/event=schedule/success: [run #47379165655](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47379165655), run number 286, created 2026-12-04 16:43:33Z. All 16 job steps succeeded. The job log reports 319 tests in 0.342s, OK.
- Previous genuine capture #285: [run #47368880403](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47368880403), created 15:48:27Z. #285→#286 interval: 55.10 minutes.
- Downloaded all four #286 artifacts. Each ZIP CRC passed and calculated SHA-256 matched GitHub artifact metadata:
  - raw candles, artifact 15861029312, 153,037 bytes, `8ab5980dad542ea0fcc141b2581fd5d3799af846eb6f830a9414f5c1294e3935`
  - historical-only, artifact 15861648828, 4,886 bytes, `853df6186642802bbb58f286d840869a8e03329e80839d2efc2f96055b108d72`
  - Classic forward, artifact 15861428898, 919 bytes, `bf01652c946ff03c91cde7adddac17c4bc1c48296dd4c0d0fc9b690b92c49a2c`
  - Liquidity Lab, artifact 15861104207, 720 bytes, `f2b490b56b546fad6441f7a55ea2aac144652c9737f232e64f6ac129c983ed4d`
- All JSON members parsed. The Classic compact record SHA-256 was independently recomputed and matched its embedded `recordSha256`.
- Raw closed candles: 15m/30m/1h = 2,600/1,300/650; zero duplicate timestamps, non-step gaps or invalid OHLCV. Independent 15m aggregation matched all 1,300 complete 30m groups and 649 complete 1h groups, with zero OHLCV/volume/trade-count mismatches.
- Across 280 scheduled capture successes: 279 run-creation intervals, minimum 38.867m, median 59.667m, P90 111.833m, P95 132.983m, maximum 164.667m; all 279 exceed 15m and 133 exceed 60m. These are run-creation intervals, not exact missed-cron-slot attribution. The 15-minute target remains unmet.
- At cutoff #286 was 43m old. The next configured capture opportunity at 17:27Z had not yet occurred; do not call #287 missing or failed. Run number #280 is absent from the Actions run-number sequence; this is a run-number gap, not proof of a missed scheduled execution.

## Classic Macro-Off

- #286 forward evidence: 15m bull/bear 0/5, 30m 1/4, 1h 1/5; no new EMA9/21 crossover. Threshold is 5/7.
- ADR14: 3,485.785714 USDC; UTC-day utilization 101.583984%. All timeframes blocked by `ADR_EXHAUSTED` and `NO_NEW_EMA_CROSS`; no hypothetical direction or risk ladder.
- Original configuration remains unchanged: EMA9/21 crossover, seven factors/minimum 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Source inspection confirms research-only Macro-Off path; UTC VWAP/session anchoring, Pine HTF merging and exact ATR initialization remain uncertified.
- Macro-On eight-factor remains separate; BTC-only Liquidity Lab remains separate and experimental. No settings or source changed.

## Daily paper audit

- Latest genuine scheduled daily audit is #23 [run #47244174542](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47244174542). Daily #24 is scheduled for 2026-12-04 23:28Z / 2026-12-05 07:28 Manila and is not due at this cutoff.
- Downloaded daily #23 artifact 15792981569, `btc-paper-audit-47244174542`, 2,672 bytes. ZIP CRC passed; SHA-256 matched GitHub metadata: `999e4408666a72a70eb33c515201ce7760287eb0e22fd383228e6447b2b5caba`. JSON parsed.
- Daily #23: 11 read/unique observations, zero duplicates. Expected/observed bars 96/48/24 vs 11/11/11; total unobserved 85/37/13; internal missing 76/33/11; leading 5/2/1; trailing 4/2/1. Coverage 11.46%/22.92%/45.83%.
- Hypothetical candidates/open/closed/resolved trades: 0/0/0/0. All performanceSufficient flags false. Illustrative fee hypothesis: 7 bps one-way per side, not measured execution cost. The JSON retains explicit no-parity/no-profitability/no-Discord/no-automation flags.
- Prior audit rechecked 13 successful daily archives (#7–#13, #15, #17, #20–#23) with CRC, GitHub SHA-256 and JSON parsing; this pass re-downloaded #23 only. Rolling daily windows overlap; do not sum their observations as independent samples. Prior ledger anomalies remain: DATA_GAP records, one OPEN after two bars, and one legacy SL lacking causal-entry metadata; none is a valid resolved causal outcome.

## Source and workflow inspection

- Inspected `.github/workflows/btc-forward-capture.yml` (cron `7,12,22,27,37,42,52,57 * * * *` UTC; best-effort) and `.github/workflows/btc-paper-audit.yml` (cron `28 23 * * *` UTC), plus Classic Macro-Off, seven-factor, ADR14 and ATR/risk-ladder modules.
- No deterministic source/test defect justified production edits. No source, workflow, cron, Pages asset, strategy setting or trading permission changed.
- No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Sparse bars and zero trades are not profitability evidence.

## CI and documentation

- Existing documentation PR #158 [open, unmerged](https://github.com/Elikers/hyperliquid-btc-dashboard/pull/158) received this follow-up on its existing audit branch. Prior branch CI [#47368157399](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47368157399) passed; the new commit requires its own CI before merge.
- This report and the PROJECT_STATE.md, HANDOFF.md and research/VERIFICATION_STATUS.md appendices are documentation-only. Main and GitHub Pages remain untouched.
