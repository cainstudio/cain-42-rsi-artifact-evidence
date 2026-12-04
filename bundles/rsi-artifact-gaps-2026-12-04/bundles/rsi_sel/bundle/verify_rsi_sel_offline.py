#!/usr/bin/env python3
"""Standalone verifier for RSI-SEL-1. Stdlib only."""
import json,hashlib,math,statistics,sys,os
def main(root="."):
    root=os.path.abspath(root)
    rows=[json.loads(l) for l in open(os.path.join(root,"ROWS.jsonl"))]
    an=json.load(open(os.path.join(root,"ANALYSIS.json")))
    pre=json.load(open(os.path.join(root,"PREREGISTRATION.json")))
    salts=json.load(open(os.path.join(root,"SALTS.json")))
    checks=[];fail=[]
    def ck(n,ok,d=""):
        checks.append({"check":n,"ok":bool(ok),"detail":str(d)[:120]})
        if not ok: fail.append(n)
    ck("salt commitment",hashlib.sha256(salts["salt"].encode()).hexdigest()==pre["salt_commitment"])
    seeds=sorted({r["seed"] for r in rows}); ck("seeds",len(seeds)==20,len(seeds)); ck("rows",len(rows)==an["rows"],len(rows))
    def final(s,c,a):
        xs=[r for r in rows if r["seed"]==s and r["cap"]==c and r["arm"]==a]
        return max(xs,key=lambda r:r["gen"])["sealed_solved"]
    def col(c,a): return [final(s,c,a) for s in seeds]
    def paired(a,b):
        d=[x-y for x,y in zip(a,b)];w=sum(1 for x in d if x>0);l=sum(1 for x in d if x<0);n=w+l
        p=sum(math.comb(n,k) for k in range(w,n+1))/2**n if n else 1.0
        return round(statistics.mean(d),4),w,l,round(p,8)
    for c in [12,24]:
        for a in ["RANDOM","DEV","HELDOUT","PAIRED","VOI","ORACLE"]:
            m=round(statistics.mean(col(c,a)),4)
            ck(f"cell {c}|{a}",abs(m-an["cells"][f"{c}|{a}"]["mean_final"])<1e-6,m)
    def h(k,a,b):
        md,w,l,p=paired(col(24,a),col(24,b)); ref=an["hypotheses"][k]
        ck(k,abs(md-ref["mean_diff"])<1e-6 and w==ref["wins"] and l==ref["losses"],md)
    h("H1_heldout_vs_random","HELDOUT","RANDOM")
    h("H2_paired_vs_dev","PAIRED","DEV")
    h("H3_voi_vs_random","VOI","RANDOM")
    h("H4_heldout_vs_dev","HELDOUT","DEV")
    viol=[f"{c}|{a}" for c in [12,24] for a in ["RANDOM","DEV","HELDOUT","PAIRED","VOI"] if statistics.mean(col(c,"ORACLE"))<statistics.mean(col(c,a))]
    ck("H5 oracle",viol==an["hypotheses"]["H5_oracle_bound"]["violations"],viol)
    man=json.load(open(os.path.join(root,"MANIFEST.json")))
    for f,hh in man["files"].items():
        ck("manifest "+f,hashlib.sha256(open(os.path.join(root,f),"rb").read()).hexdigest()==hh)
    leaves=[hashlib.sha256((f+":"+hh).encode()).hexdigest() for f,hh in sorted(man["files"].items())]
    while len(leaves)>1:
        if len(leaves)%2: leaves.append(leaves[-1])
        leaves=[hashlib.sha256((leaves[i]+leaves[i+1]).encode()).hexdigest() for i in range(0,len(leaves),2)]
    ck("merkle",leaves[0]==open(os.path.join(root,"MERKLE_ROOT.txt")).read().strip())
    print(json.dumps({"schema":"cain42.rsi_sel.verify.v1","ok":not fail,"checks":len(checks),
      "passed":sum(1 for c in checks if c["ok"]),"failed":fail,"verdict":an["verdicts"]},indent=1))
    return 0 if not fail else 1
if __name__=="__main__": raise SystemExit(main(sys.argv[1] if len(sys.argv)>1 else "."))
