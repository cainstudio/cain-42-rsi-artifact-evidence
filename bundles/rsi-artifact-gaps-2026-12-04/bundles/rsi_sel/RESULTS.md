# RSI-SEL-1 — Selection under a matched admission budget

- **40 campaigns** (2 capacities × 20 seeds) × **6 selectors** × **3 generations**
- **720 generation rows**, **4,320 sealed evaluations**, 0 model calls, ~109 s
- Preregistered, salt committed then revealed, sealed bundle, **verifier 27/27**
- Merkle `2613e53698c11f0ed15256ebaffe0e0b2b0b3ca60fe9fb43c6457b91adc8321a`

Every selector gets the same candidate pool (32 macros) and may admit exactly **K=4** per
generation. The only difference is how it chooses.

## Sealed result (mean final sealed solves of 12)

| cap | RANDOM | DEV | HELDOUT | PAIRED | VOI | ORACLE |
|---|---|---|---|---|---|---|
| 12 | 2.40 | 2.30 | 3.05 | **3.30** | 2.95 | 8.35 |
| 24 | 3.00 | 2.60 | **4.40** | 4.25 | 3.90 | 9.25 |

## Hypotheses

- **H1 HELDOUT > RANDOM: SUPPORTED** +1.40, 13W/3L, p 0.0106.
- **H2 PAIRED > DEV: SUPPORTED** +1.65, 15W/2L, p 0.00117.
- **H3 VOI > RANDOM: NOT_SUPPORTED** +0.90, 9W/4L, p 0.133 — positive but not significant.
- **H4 HELDOUT > DEV: SUPPORTED** +1.80, 14W/3L, p 0.00636.
- **H5 ORACLE bound: SUPPORTED** — 8.35/9.25 vs best 3.30/4.40, no violations.
- **H6 any selector > RANDOM: SUPPORTED** (HELDOUT, PAIRED).

## What this means

**Selection is a real lever, and the current dev-based selector is the wrong one.**
Dev selection is **worse than random** (−0.40), replicating RSI-PD-1's H4. A held-out or
paired-difference selector recovers **+1.40 to +1.80** tasks. But the oracle still sits
**~4.85 tasks above the best selector**, so **representation/capacity remains the larger
ceiling**. The next experiment should enrich the macro grammar, not add generations.

## Limit

Constructed permutation substrate; K=4 matched admission; 20 seeds per cell; same team
wrote the engine and the verifier; **0 external attestations**. VOI is not significant at
this n and is published as such.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL.**
