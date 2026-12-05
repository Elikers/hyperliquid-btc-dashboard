# December 4, 2026 23:02 Manila — Capture #284 follow-up audit

## Capture #284 follow-up — 2026-12-04 23:02 Manila / 15:02 UTC

- Main SHA: `d458ddf1de95236e078b848e6da6a1c5119f9ce2`. Re-read all four required documents before live checks. Inspected Classic Macro-Off factor, ADR, ATR/risk-ladder and causal paper-ledger modules. Main source/settings remain unchanged.
- Connected GitHub commit-scoped Actions retrieval for this exact main SHA returned 20 recent runs. Genuine scheduled capture #284 [run #47358395064](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47358395064) is main/event=schedule/success; all 16 steps succeeded. #283 [run #47347156214](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47347156214) is the previous genuine capture. #284 artifacts were created 14:51:37–14:51:41 UTC; #283 raw artifact was created 13:47:12 UTC, an observed run/artifact interval of about 64.5 minutes. At 15:02:06 UTC, #284 was about 10.5 minutes old; #285 was not yet due (next configured :07 UTC opportunity). Do not call it a missed/failed run.
- Important retrieval limitation: the connected GitHub Actions function exposes commit-scoped runs (20 returned here), not the requested repository-wide paginated `actions/runs?per_page=100` endpoint. The public API URL was inaccessible through the web connection. Therefore this pass does not claim a fresh all-history run count, complete failure inventory, or all-history cadence percentiles. The prior full inventory recorded in the #283 report remains a prior-cutoff result, not a refreshed count.
- #284 jobs: capture job completed successfully; all 16 listed steps succeeded, including research verification, closed candle collection, Classic evaluation, separate Lab capture and uploads.
- Downloaded four #284 ZIP artifacts and the latest available daily #23 JSON artifact. All five ZIP CRC tests passed; all five independent SHA-256 hashes matched GitHub artifact metadata; JSON members parsed. Hashes: raw `acfd44c2efd907df688bf619e886d1bdfd4f8526719724cb70651aa39c1e4846` (153,036 B); historical-only `9e46061dda6248f096dd49ba7e872814f850e9516d0a1fd5ab9d39b13c62f523` (4,899 B); Lab `1e31c1d0a30dbe3e0645694a94eb2340cfc16dd21bc1350b3f9486ed6d6f84a1` (732 B); Classic `5c34beadbc0174cedaa1499fa9e9f5f3c5d9aa32271d109d44d9e383e3d80687` (937 B); daily #23 `999e4408666a72a70eb33c515201ce7760287eb0e22fd383228e6447b2b5caba` (2,672 B).
- #284 raw closed candles: 15m/30m/1h = 2,600/1,300/650; zero duplicate timestamps, internal step gaps or invalid OHLCV. Independent 15m aggregation reproduced 1,299 complete 30m and 649 complete 1h groups, zero mismatches; partial boundary groups excluded. Historical-only archive is not prospective evidence.
- Classic #284: no new EMA9/21 crossover. Bull/bear scores 15m 2/4, 30m 3/3, 1h 4/2; threshold 5/7. ADR14 3,485.785714 USDC; UTC-day utilization 101.583984%. All frames blocked by `ADR_EXHAUSTED` and `NO_NEW_EMA_CROSS`; no hypothetical entry/risk ladder. Original EMA9/21, seven-factor 5/7, ADR14, ATR14×1.5, 1R/2R/3R settings preserved. UTC VWAP/session anchoring, Pine HTF merging and ATR initialization remain unverified. Macro-On eight-factor and BTC-only Lab remain separate.
- Latest genuine daily audit remains #23 [run #47244174542], main/event=schedule/success. Daily #24 is due 2026-12-04 23:28 UTC / Dec 5 07:28 Manila, so it is not yet due at this cutoff. JSON: 11 read records, 0 duplicate observations; expected/observed 96/48/24 vs 11/11/11; internal missing 76/33/11, leading 5/2/1, trailing 4/2/1; coverage 11.46%/22.92%/45.83%. Candidates/open/closed/resolved trades all 0; all performanceSufficient flags false. 7 bps per-side fee remains illustrative, not measured.
- Historical provenance retained: #44898036259 (2026-11-21) is a push smoke with two observations, not scheduled; #44897289838 is the first genuine scheduled capture. #44897739711 is a failed push, not scheduled.
- No deterministic production defect found; no source/workflow/cron/Pages/settings change made. Research-only, no secrets, paid feeds, live Discord alerts, wallet orders or automatic trading. Sparse bars and zero trades do not establish profitability.


## Verification detail

Run #47358395064 is a genuine main-branch scheduled capture. Job-step results were all successful. Artifact digests were independently calculated from downloaded ZIP bytes and compared with the GitHub artifact metadata. ZIP CRC tests and JSON parsing passed for all five downloaded archives.

Raw candle continuity was checked by timestamp step and OHLCV validity. Complete 30m and 1h bars were independently aggregated from the 15m archive; the incomplete first boundary groups were excluded from comparison.

The daily #23 archive is the latest available scheduled daily audit at this cutoff. Daily #24's configured opportunity is in the future; no result is claimed.

## Limitation

The connected GitHub action available in this run returns runs by a specified commit and event, up to 100, but does not expose repository-wide page/per_page pagination. A web open of the exact public API URL was inaccessible. Accordingly, this report does not refresh the full 100-per-page inventory or claim complete current historical failure counts.
