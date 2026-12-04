# Connected GitHub audit — December 4, 2026 10:32 Manila

## Repository
- Main: `d458ddf1de95236e078b848e6da6a1c5119f9ce2`, signature verified.
- PR #157 remains open/unmerged; head `440b1a2271c19d55531b586392facd1599c90b80`, commit status pending.

## Actions inventory
- Eight pages, 793 unique runs: 317 schedule, 268 push, 206 pull_request, 2 workflow_dispatch.
- 15 failures: 8 push, 7 pull_request; zero scheduled failures.
- 267 successful scheduled captures; 13 successful scheduled daily audits.
- #44898036259 is push smoke; #44897289838 first scheduled capture; #44897739711 failed push.

## Capture #272
[Run #47236983455](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47236983455), main/schedule/success. Four ZIP archives downloaded, all CRC checks passed and SHA-256 matched GitHub artifact digests. Raw bars 2,600/1,300/650 for 15m/30m/1h; no duplicates, interval gaps or invalid OHLCV. At 02:32:20Z the run was 120 minutes old; #273 not yet present.

Across 266 run-creation intervals: min 38.867m, median 59.208m, P90 111.400m, P95 132.167m, max 164.667m; all 266 exceed 15m and 122 exceed 60m. These are not exact missed cron slots.

## Daily #23
[Run #47244174542](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47244174542), main/schedule/success, created 01:31:15Z. Delay from 23:28Z cron: 123.25 minutes. Artifact `btc-paper-audit-47244174542` (ID 15792981569, 2,672 B) passed CRC and SHA-256 verification; JSON parsed.

11 read records; zero duplicate observations. Expected/observed bars: 96/11 (15m), 48/11 (30m), 24/11 (1h). Internal missing 76/33/11; total unobserved 85/37/13; coverage 11.46%/22.92%/45.83%. Zero hypothetical candidates, open/closed/resolved trades; all performance sufficiency flags false. Fee assumption 7 bps per side is illustrative. The 24h run report counted 11 successful scheduled captures, zero failures/incomplete, 192 cron opportunities using current schedule and does not verify exact missed slots.

## Strategy and safety
Classic Macro-Off retains EMA9/21, 5/7 factors, ADR14, ATR14×1.5 and 1R/2R/3R. Latest capture has no crossover/candidate. Macro-On eight-factor and experimental BTC Lab remain separate. Exact original Pine parity and profitability remain unverified. No source/workflow/settings changes; research-only boundaries preserved.
