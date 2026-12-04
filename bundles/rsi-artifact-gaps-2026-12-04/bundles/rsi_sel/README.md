# RSI-SEL-1 — Selection under a matched admission budget (sealed)

6 selectors, 40 campaigns, 720 generation rows, 4,320 sealed evaluations, 0 model calls.

`PREREGISTRATION.json`, `SALT_COMMITMENT.txt`, `SALTS.json`, `ROWS.jsonl`, `SUMMARY.json`,
`ANALYSIS.json`, `MANIFEST.json`, `MERKLE_ROOT.txt`, `verify_rsi_sel_offline.py`, `RESULTS.md`.

Verify: `python3 -I verify_rsi_sel_offline.py .` → 27/27.

Headline: HELDOUT +1.40, PAIRED +1.65, HELDOUT vs DEV +1.80 (all p<0.05); DEV is worse
than RANDOM (−0.40); VOI positive but not significant (+0.90, p 0.133); ORACLE 9.25 vs
best 4.40 — selection is a lever, representation is still the ceiling.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL.**
