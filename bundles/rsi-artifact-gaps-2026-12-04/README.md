# RSI artifact-evidence gaps — 2026-12-04

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Every artifact study with a verifier was compared to the 658 published bundles by **file
hash**, not by name. **96 of 100** matched a published file (duplicates). Four did not.

Published here (each verifier exits 0):

| study | what it is |
|---|---|
| `ksr9r` | KSR-9r; its own final report says **INCONCLUSIVE** |
| `rsi_phase` | RSI-PD-1 compounding phase diagram |
| `rsi_sel` | RSI-SEL-1 selection under a matched admission budget |

Disclosed, **not** published as evidence:

- `rsi_rep` — its verifier passes, but the engine's solver composed only library items and
  excluded the six primitives, so the depth-3 chunk arms could not reach depth-4 targets.
  The representation comparison is invalid. It is preserved and labelled, not counted.

The three published studies are record-level: the verifier checks the record, not the truth.
No OMEGA seal is implied.

```bash
python3 verify_artifact_gaps.py .
```
