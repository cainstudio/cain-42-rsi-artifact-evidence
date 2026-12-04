# CAIN-42 RSI — artifact-evidence gaps

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Hash-based audit of 100 artifact studies: 96 duplicate published evidence; 3 unique verifier-passing studies published here; 1 disclosed design defect (rsi_rep).

## What this repository is

Record-level evidence copied byte-for-byte from the CAIN-42 repository. Each bundle keeps
its own `MANIFEST.json`, `MERKLE_ROOT.txt` and standalone verifier. These bundles are
**not** OMEGA-sealed; they are published with that label so nobody mistakes them for a
sealed publication. A seal, when it exists, certifies re-verification at sealing time; it
is never proof that a claim about the world is true.

## Verify

```bash
python3 verify_all.py
```

It runs each bundle's own verifier. A failure is a finding, not a rounding error.

## Honest scope

Constructed microcosms except where a bundle says otherwise (the ARC-AGI-2 result is a
public benchmark). Same team wrote the engines and verifiers. **0 external attestations.**
No third-party audit.

AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED
