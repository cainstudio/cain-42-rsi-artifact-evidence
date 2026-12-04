#!/usr/bin/env python3
"""KSR-9R standalone verifier. stdlib only; imports no CAIN code."""
import hashlib, json, math, sys
from pathlib import Path
D = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
L = lambda n: json.loads((D/n).read_text())
def mean(v): return sum(v)/len(v)
ok = True; bad = []
def ck(n, c):
    global ok
    if not c: ok = False; bad.append(n)
rows = L("KSR9R_TRAIN_ROWS.json"); sealed = L("KSR9R_SEALED.json"); man = L("ROWS_MANIFEST.json")
hs = []
for r in rows["runs"]:
    for g in r["rows"]:
        h = hashlib.sha256(json.dumps(g, sort_keys=True).encode()).hexdigest(); hs.append(h)
ck("row_hash_count", len(hs) == len(man["rows"]))
ck("row_hashes", all(e["sha256"] == h for e, h in zip(man["rows"], hs)))
Lm = sorted(hs)
while len(Lm) > 1:
    if len(Lm) % 2: Lm.append(Lm[-1])
    Lm = [hashlib.sha256((Lm[i]+Lm[i+1]).encode()).hexdigest() for i in range(0, len(Lm), 2)]
ck("merkle", Lm[0] == man["merkle"])
for r in rows["runs"]:
    for g in r["rows"]:
        derived = (g["dev"] - g["dev_inc"] >= 0.05) and (g["verify"] > g["verify_inc"])
        if r["arm"] == "FROZEN_G0": derived = False
        ck(f"admission_{r['arm']}_{r['salt'][:6]}_{g['gen']}", derived == g["admitted"])
for s in sealed["sealed"]:
    for g in s["sealed"]:
        ck(f"vec_len_{s['arm']}_{s['salt'][:6]}_{g['gen']}", len(g["inc"]) == 200 and all(v in (0,1) for v in g["inc"]))
a = L("KSR9R_ANALYSIS.json")
for arm in ("WQ_BEST","NR_RESTART","FROZEN_G0"):
    vals = []
    for s in sealed["sealed"]:
        if s["arm"] == arm: vals += s["sealed"][-1]["inc"]
    ck(f"final_mean_{arm}", abs(mean(vals) - a["arms"][arm]["final_mean"]) < 1e-9)
h = L("KSR9R_H05.json")
for e in a["sealed_means"]:
    sg = next(s for s in sealed["sealed"] if s["salt"] == e["salt"] and s["arm"] == e["arm"])
    gg = next(g for g in sg["sealed"] if g["gen"] == e["gen"])
    ck(f"sealed_mean_{e['arm']}_{e['salt'][:6]}_{e['gen']}", abs(mean(gg["inc"]) - e["inc"]) < 1e-9 and abs(mean(gg["cand"]) - e["cand"]) < 1e-9)
for k in ("Q_P0","Q_RANDOM"):
    dif = mean(h["vec"]["Q_ADMITTED"]) - mean(h["vec"][k])
    ck(f"h05_{k}", abs(dif - h[f"ADM_vs_{k}"]["mean_diff"]) < 1e-6)
ck("h05_n", len(h["vec"]["Q_ADMITTED"]) == h["n"])
(D/"VERIFICATION_RESULTS.json").write_text(json.dumps({"ok": ok, "failed": bad}, indent=1))
print(("PASS" if ok else "FAIL"), "checks", len(bad), "failed")
sys.exit(0 if ok else 1)
