#!/usr/bin/env python3
"""Ask a theory an eval's questions and print answer, target, error and z, without writing results/ or the scoreboard.

    python3 review/ask.py THEORY EVAL [max_values_per_case]
"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from harness import evalspec, scoring, theory as theory_module
from harness.run import run_cell

def main():
    name, eval_id = sys.argv[1], sys.argv[2]
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else 6
    evaluation = evalspec.load(eval_id)
    manifest = theory_module.load_manifest(name)
    result, answers = run_cell(manifest, evaluation, probes=False)
    s = result["score"]["all"]
    print(f"{name} on {eval_id}: {s['verdict']}  chi2/dof {s['chi2_per_dof']:.4g}  sigma {s['sigma']:.3g}  closeness {100*s['closeness']:.1f}%  median case {s['median_case_chi2_per_n']:.3g}  flags {result['flags']}")
    if "stated" in s:
        print("  within its own +-:", s["stated"]["verdict"], f"vagueness {100*s['stated']['vagueness']:.0f}%")
    for case in evaluation.cases[:40]:
        a = answers.get(case["id"], {})
        if "outputs" not in a:
            print(f"  {case['id']}: {a.get('abstain') or a.get('error')}")
            continue
        for out, target in case["targets"].items():
            t = np.atleast_1d(np.asarray(target, float))
            p = np.atleast_1d(np.asarray(a["outputs"][out], float))
            cov = scoring.case_covariance(case, out, t)
            sig = np.sqrt(np.diag(cov))
            own = a.get("sigma", {}).get(out)
            for i in range(min(limit, t.size)):
                extra = f"  own sigma {np.atleast_1d(own)[min(i, np.atleast_1d(own).size-1)]:.6g}" if own is not None else ""
                print(f"  {case['id']:28s} {out:28s} answer {p[i]:.12g}  target {t[i]:.12g} +- {sig[i]:.4g}  z {(p[i]-t[i])/sig[i]:+.2f}{extra}")

if __name__ == "__main__":
    main()
