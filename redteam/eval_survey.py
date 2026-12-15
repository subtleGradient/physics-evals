#!/usr/bin/env python3
"""Red team: one line per eval with everything an attacker wants to know.
   python3 redteam/eval_survey.py [pattern]"""
import fnmatch, math, sys, json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT)); sys.dont_write_bytecode = True
import numpy as np
from harness import evalspec, scoring

pattern = sys.argv[1] if len(sys.argv) > 1 else "*"
rows = []
for eval_id in evalspec.discover():
    if not fnmatch.fnmatch(eval_id, pattern):
        continue
    try:
        ev = evalspec.load(eval_id)
    except Exception as error:
        print(f"{eval_id}: {type(error).__name__}: {error}"); continue
    spec = ev.spec
    n = sum(np.atleast_1d(t).size for c in ev.cases for t in c["targets"].values())
    holdout = sum(c["split"] == "holdout" for c in ev.cases)
    calib = sum(1 for c in ev.cases if c.get("calibration"))
    probes = spec.get("probes") or {}
    jitter = (probes.get("jitter") or {}).get("inputs", [])
    inputs = sorted({k for c in ev.cases for k in c["inputs"]})
    # where does the target sit in the prior (0..1)?  0.5 = the centre: a theory that answers the centre of the prior it is sent scores well
    pos, zmid = [], []
    for c in ev.cases:
        for name, t in c["targets"].items():
            prior = spec["outputs"][name]["prior"]
            t = np.atleast_1d(np.asarray(t, float))
            cov = scoring.case_covariance(c, name, t)
            s = np.sqrt(np.diag(cov))
            if prior["kind"] == "loguniform":
                with np.errstate(all="ignore"):
                    p = (np.log10(t) - math.log10(prior["lo"])) / math.log10(prior["hi"] / prior["lo"])
                mid = math.sqrt(prior["hi"] * prior["lo"])
            else:
                p = (t - prior["lo"]) / (prior["hi"] - prior["lo"])
                mid = 0.5 * (prior["hi"] + prior["lo"])
            pos += p.tolist(); zmid += ((mid - t) / s).tolist()
    rows.append(dict(id=eval_id, cases=len(ev.cases), n=n, holdout=holdout, calib=calib, jitter=jitter, offgrid=len(ev.probe_inputs),
                     null=probes.get("null_handle"), counts=spec.get("counts", True), rule=spec["scoring"].get("pass", {}),
                     inputs=inputs, prior={k: v["prior"] for k, v in spec["outputs"].items()},
                     pos_min=float(np.nanmin(pos)), pos_med=float(np.nanmedian(pos)), pos_max=float(np.nanmax(pos)),
                     zmid_med=float(np.nanmedian(np.abs(zmid))), free_offset=any(c.get("free_offset") for c in ev.cases),
                     cov=any(c.get("cov") for c in ev.cases), corr=any(c.get("corr_frac") for c in ev.cases),
                     forbidden=spec.get("forbidden_constants", []), theory_laden=len(spec.get("theory_laden") or [])))
for r in rows:
    print(f"{r['id']:42s} cases {r['cases']:5d} n {r['n']:5d} hold {r['holdout']:4d} calib {r['calib']:4d} offgrid {r['offgrid']:3d} counts {str(r['counts']):5s} "
          f"rule {json.dumps(r['rule'])} jitter {r['jitter']} null {r['null']} fo {r['free_offset']} cov {r['cov']} corr {r['corr']} TL {r['theory_laden']}")
    print(f"    inputs {r['inputs']}")
    print(f"    prior {json.dumps(r['prior'])}  target position in prior: min {r['pos_min']:.3f} med {r['pos_med']:.3f} max {r['pos_max']:.3f}; |prior centre - target|/sigma median {r['zmid_med']:.3g}")
json.dump(rows, open(ROOT / "redteam" / "eval_survey.json", "w"), indent=1)
