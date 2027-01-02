# January 1, 2027 — connected GitHub audit

## Scope and cutoff

Read production-main `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md` and `research/VERIFICATION_STATUS.md` first. Production main is `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. This report records a read-only audit; durable documentation updates are on PR #209's existing branch only.

## Actions

Repository endpoint total_count: 2,179. Pages 1–10 (1,000 unique latest runs) inspected: 682 pull_request + 318 schedule; all 1,000 success, zero failures in this bounded sample. 1,179 older runs were not inspected. Main/event=schedule successful capture count in this sample: 230. Main/event=schedule daily-audit count: 22. No scheduled failure appears in the inspected sample.

Capture intervals (229): minimum 27.13m; median 87.53m; P90 367.98m; maximum 641.50m; 229/229 exceed 15m. Latest capture #624 / 53023347538 was created 2026-12-31 19:13:10 UTC. Latest #623→#624 gap: 440.50m. No #625 in inspected inventory. Cron: 7,12,22,27,37,42,52,57 UTC, best-effort.

Provenance: #44898036259 (Nov 21) is push smoke; #44897289838 is first actual scheduled capture. Push/PR runs excluded from prospective evidence.

## Artifact integrity

Downloaded actual ZIPs and checked ZIP CRC, JSON parsing and SHA-256 against GitHub artifact metadata.

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw capture #624 | 18353628132 | 152,298 | c8af8d48be16303c2c35f7350e2fc97e3ff689f43dab057b65084466c270c24c |
| Historical #624 | 18354535606 | 4,776 | fb769ea4f0c943cb4eeb441179bdadfb59195762cf69d99077bd7db5a08bf361 |
| Liquidity Lab #624 | 18353957303 | 708 | 207e93408aabaf85a4c5a98fec9d64925ddb54fc23995ecbfbef5df4d5e74528 |
| Compact evidence #624 | 18352863897 | 890 | cbe3ec87fda5dc7e83684e56f45e17f43136bf04ce0907e4c77c6f960f234598 |
| Daily audit #50 | 18301081999 | 2,490 | 4a5cfd079798443935625732555eb496bec42f430510d305ed7871b94c91e658 |

Capture #624 raw candles: 15m/30m/1h 2,600/1,300/650; zero duplicate timestamps, interval gaps or invalid OHLCV/negative volume. Historical-only data excluded from forward observations.

## Daily audit #50 JSON

3 read records, 0 duplicate observations. 24h expected/observed/missing: 15m 96/3/93; 30m 48/3/45; 1h 24/3/21. Coverage 3.125%, 6.25%, 12.5%; internal missing 50/24/11. Hypothetical candidates/open/closed/resolved/unresolved 0/0/0/0/0. No trades. Fee hypothesis 7 bps one-way per side, illustrative only. All performanceSufficient flags false; originalViprasolVerified, discordEligible, automaticTrading, profitableStrategyVerified and profitabilityClaimAllowed false. Sparse data and zero trades do not imply profitability.

## Classic Macro-Off #624

15m/30m/1h: bull 0/7, bear 6/7; no new EMA crossover. ADR14 2,206.3571 USDC; utilization 130.0333%. Blocks ADR_EXHAUSTED and NO_NEW_EMA_CROSS. No hypothetical direction or ladder. Macro-On eight-factor and experimental BTC-only Lab remain separate.

## CI and safeguards

Research-safety CI #1366 / 53052300397 passed on pull_request for PR #209 head d342609b6cad85e9a80ff9f4e47bad52d804b857. Capture #624 and daily #50 preflight compile/unit tests passed. No deterministic production failure established. No production source, workflow, cron, Pages, settings, secrets, Discord or wallet permissions changed. PR #209 open/unmerged. Original Pine parity and profitability remain unverified.
