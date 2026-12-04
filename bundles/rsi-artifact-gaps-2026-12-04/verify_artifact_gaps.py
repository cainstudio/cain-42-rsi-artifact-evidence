#!/usr/bin/env python3
"""Verify the artifact-gap docket (record-level). Imports no CAIN code."""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
    fails = []

    def check(name, cond, detail=""):
        print(("PASS  " if cond else "FAIL  ") + name + (f"  [{detail}]" if detail and not cond else ""))
        if not cond:
            fails.append(name)

    audit = json.loads((root / "AUDIT.json").read_text())
    check("checked == matched + unmatched",
          audit["artifact_studies_checked"] == audit["matched_to_published"] + len(audit["unmatched"]))
    check("96 of 100 matched", audit["matched_to_published"] == 96, str(audit["matched_to_published"]))
    check("4 unmatched", len(audit["unmatched"]) == 4, str(audit["unmatched"]))
    check("published set", sorted(audit["published_here"]) == ["ksr9r", "rsi_phase", "rsi_sel"])
    check("rsi_rep excluded with a reason", audit["excluded"][0]["study"] == "rsi_rep" and "excluded the six primitives" in audit["excluded"][0]["reason"])

    for name in audit["published_here"]:
        d = root / "bundles" / name
        check(f"{name} present", d.is_dir())
        if name == "ksr9r":
            vr = json.loads((d / "VERIFICATION_RESULTS.json").read_text())
            check("ksr9r own verification result", vr.get("ok") is True and not vr.get("failed"))
            continue
        man = None
        for f in d.glob("*MANIFEST*.json"):
            man = json.loads(f.read_text()); break
        if man is None:
            check(f"{name} manifest", False); continue
        files = man.get("files") or {}
        ok = all(hashlib.sha256((d / f).read_bytes()).hexdigest() == h for f, h in files.items() if (d / f).exists())
        check(f"{name} manifest hashes", ok and bool(files))
        merkle = (d / "MERKLE_ROOT.txt")
        if merkle.exists():
            leaves = [hashlib.sha256((f + ":" + h).encode()).hexdigest() for f, h in sorted(files.items())]
            while len(leaves) > 1:
                if len(leaves) % 2:
                    leaves.append(leaves[-1])
                leaves = [hashlib.sha256((leaves[i] + leaves[i + 1]).encode()).hexdigest() for i in range(0, len(leaves), 2)]
            check(f"{name} merkle", leaves[0] == merkle.read_text().strip())

    man = json.loads((root / "MANIFEST.json").read_text())
    for f, h in man["files"].items():
        check("manifest " + f, hashlib.sha256((root / f).read_bytes()).hexdigest() == h)
    leaves = [hashlib.sha256((f + ":" + h).encode()).hexdigest() for f, h in sorted(man["files"].items())]
    while len(leaves) > 1:
        if len(leaves) % 2:
            leaves.append(leaves[-1])
        leaves = [hashlib.sha256((leaves[i] + leaves[i + 1]).encode()).hexdigest() for i in range(0, len(leaves), 2)]
    check("docket merkle", (root / "MERKLE_ROOT.txt").read_text().strip() == leaves[0])
    print(f"\n{len(fails)} failure(s)\nRESULT:", "PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
