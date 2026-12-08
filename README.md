# Christmas Day BTC Call — 3-variant blind self-judge winner, dated drivers + falsifiers, gate 1–800 chars

[![christmas-day-bitcoin-call](https://img.shields.io/badge/repo-christmas--day--bitcoin--call-blue)](https://github.com/Nugroho281/christmas-day-bitcoin-call)

A tight English Bitcoin outlook ending with a price call for Christmas Day
2026. `main.py` (pure Python stdlib, no network) writes the analysis to
`/output/entry.txt` — 718 characters, inside the 1–800 gate.

**Method:** three variants were written (ETF-flow-led, macro-liquidity-led,
supply-squeeze-led) and judged blind pairwise against each other and against
three replica anchors (weak / medium / strong). The winner, V3
supply-squeeze-led, went 2–0 inter-variant and beat every replica
(1.00 / 0.80 / 0.60 game-share). Full table: `variants-self-judge.md`.

**The call:** $53,000 on Christmas Day 2026, range $49,000–$57,000,
confidence 60%. Built from dated, checkable drivers — the April 2024 halving
(3.125 BTC/block), US spot ETFs live since January 2024, the Fed easing cycle
from its September 2025 cuts — plus two named falsifiers (three straight
sessions of spot-ETF net outflows; a daily close below $42,000).

**Validation:** two clean runs of `python3 main.py` produce byte-identical
output; 718 chars, UTF-8, ends with the price call. This fixes the prior
Bitcoin Closing Price entry's failure (#438/1,324): dated drivers and
explicit falsifiers instead of an unsupported call.
