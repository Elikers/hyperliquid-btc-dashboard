# Autonomous GitHub audit — 2026-12-04 12:06 Manila / 04:06 UTC

## Repository and provenance
- Main is the signed commit `d458ddf1de95236e078b848e6da6a1c5119f9ce2` (2026-12-03T15:44:29Z). Read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md`, and `research/VERIFICATION_STATUS.md` before live inspection.
- Retrieved all eight pages of the exact Actions runs endpoint and deduplicated by run ID: 797 total (319 schedule, 268 push, 208 pull_request, 2 workflow_dispatch).
- 15 failures: 8 push, 7 pull_request; zero scheduled failures in the inventory.
- Successful main/event=schedule target runs: 269 Capture BTC research candles and 13 BTC paper research daily audits.
- Provenance anchors: #44898036259 (Nov 21) is a push smoke, not scheduled; #44897289838 is the first genuine scheduled capture; #44897739711 is a failed push, not a scheduled failure.

## Latest captures
- #274 [run 47263761326](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47263761326): main / schedule / success, created 2026-12-04 04:04:00Z, completed 04:04:15Z on current main SHA. All 16 job steps succeeded, including compile/test gate, closed public candle collection, seven-factor evaluation, compact evidence, separate Lab evidence and uploads.
- #273 [run 47254869283](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47254869283): main / schedule / success, created 02:52:02Z, completed 02:52:16Z; all 16 steps succeeded.
- Run-creation gap #273→#274: 71.967 minutes. #272→#273: 139.700 minutes.
- Across 269 genuine scheduled capture successes (268 intervals): min 38.867m, median 59.217m, P90 111.833m, P95 132.383m, max 164.667m. All 268/268 intervals exceed 15 minutes; 124 exceed 60 minutes. These are run-creation intervals, not exact missed cron-slot counts. The 15-minute objective remains unmet.
- GitHub artifact metadata for #274:
  - raw `btc-research-candles-47263761326`, ID 15806449416, 152,851 bytes, GitHub digest `sha256:367fd7ddbedbd9c7bbd08c979a420419dd401804db91fbe5ea34ca43c5831f0d`
  - historical-only ID 15806899225, 4,959 bytes, digest `sha256:04f41c8403b2b8021ea4235a58fb30642cae1403ba9fbb485f76fc9b2832063a`
  - compact Classic evidence ID 15806674247, 901 bytes, digest `sha256:9b9b837e561018571ec11e82a011cc6571aa0dcba6c69468a7c4551e41977dcf`
  - separate Lab ID 15806924077, 707 bytes, digest `sha256:dcd2fdf0f3308028f59e8b1f1322da1bf6fda9d1f43eac3872a42fe1dfa7f3fe`
- #273 artifact metadata also lists four non-expired artifacts: raw 152,971 B; historical-only 4,965 B; compact evidence 964 B; Lab 734 B. GitHub exposes SHA-256 digests in artifact metadata.
- **Binary limitation in this audit pass:** connected GitHub fetch returns UTF-8 text only and explicitly does not support binary artifact downloads. Therefore #273/#274 ZIP CRC, member JSON parsing, independent SHA-256 recomputation and raw candle-level duplicate/gap/OHLCV checks could not be repeated here. The listed digests are GitHub-provided metadata, not independently recalculated checksums. Do not label these archives independently integrity-verified in this report.

## Daily paper audit
- Latest actual scheduled run remains daily #23 [run 47244174542](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47244174542): main / schedule / success, created 2026-12-04 01:31:15Z, completed 01:31:38Z. All 9 job steps succeeded. It was delayed by 123.25 minutes from cron 2026-12-03 23:28Z; delayed, not failed.
- Its artifact metadata: `btc-paper-audit-47244174542`, ID 15792981569, 2,672 bytes, GitHub digest `sha256:999e4408666a72a70eb33c515201ce7760287eb0e22fd383228e6447b2b5caba`.
- The prior content-level inspection recorded 11 observations, zero duplicate observations, expected bars 96/48/24, observed 11/11/11, total unobserved 85/37/13 (15m/30m/1h), zero candidates/open/closed/resolved trades, all performance-sufficiency flags false. This audit pass could re-confirm artifact identity/metadata but not reopen its ZIP/JSON bytes.
- Illustrative cost assumption: 7 bps per side, not measured fills. Sparse observations or zero trades do not establish profitability.
- Daily #24 is not due at cutoff; cron is 2026-12-04 23:28Z / Dec 5 07:28 Manila.

## Source and parity review
- Inspected `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, `research/classic_macro_off.py`, `research/factors.py`, `research/adr_gate.py`, `research/risk_ladder.py`, `research/classic_decision.py`, `research/pine_parity_gate.py`, `research/forward_paper_ledger.py`, and `research/DAILY_PAPER_AUDIT.md`.
- Capture cron remains eight best-effort UTC opportunities/hour: `7,12,22,27,37,42,52,57`; daily audit cron remains `28 23 * * *`. Workflows are read-only; daily audit token permissions are contents/actions read only.
- Classic Macro-Off retains EMA9/21, seven factors with 5/7 minimum, ADR14, ATR14×1.5 and 1R/2R/3R. No new compact #274 JSON was readable in this fetch pass, so no fresh signal scores are asserted.
- Source uses UTC-day VWAP and UTC-day ADR grouping, while its own comments correctly say TradingView session/VWAP, lower-timeframe request.security merge and ATR warmup parity are not certified. Independent original Pine export remains unavailable/authenticity-blocked.
- Macro-On eight-factor remains separate and NQ1! provenance-blocked. BTC-only Lab remains separate and experimental. No source or strategy settings changed.

## CI / disposition
- PR #157 remains open, head `f6452cfd79555e076430e57e0ee2c6cc27c80d1f`; its latest known PR verification run #442 [run 47252568881](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47252568881) completed successfully. This is pull_request CI, not a scheduled data run.
- No deterministic production source/test defect was established. No production repair justified.
- Documentation-only audit refresh; no workflow, cron, Pages asset, source setting, alert permission, wallet permission or execution behavior changed.
- No paid feed, secret, live Discord signal, wallet order or automatic trading was introduced. Profitability remains unverified.
