# KSR-9R — sealed reduced re-run (fresh salts, immutable rows)

**Status:** AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED

**Verdict:** **NO_SEPARATION**. No meta claim. Later phases stopped.

## Integrity
- Fresh salts committed: `5522457be9f5b6eba45963bbb144bb2d…`
- Training rows written and **checksummed into `ROWS_MANIFEST.json` before any sealed scoring**.
- Row hashes/merkle: **True**; admissions re-derived from dev/verify rows: **True**.
- Standalone stdlib verifier (no CAIN imports): clean copy **exit 0**; tamper suite **4/4 rejected** (admission, sealed generation, manifest, H05 rows).

## Results
- Instrumentation: **0.20** of generations changed selection (gate 0.50) — **INSTRUMENT_INVALID**.
- H1 wired vs non-recursive restart: **identical by construction** (n=400, sd=0, p=1).
- H2 two admissions: **False**.
- H05 held-out deeper family (3 fresh salts × 120, n=360): admitted **0.6194** vs P0 **0.6194** vs random **0.6194**; diff **+0.0000**, MDE **0.0000** (powered: True) → **NO_SEPARATION**.

## Conclusion
The priority-program channel does not separate value from null, even with repaired proxy and immutable evidence. The result is negative and preserved. The next experiment must change the **object-level mechanism family** (KSR-11/12/13), not the meta-priority.

AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED.
