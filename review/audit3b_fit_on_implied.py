#!/usr/bin/env python3
"""audit-rows-b: rows whose fitted parameters were fitted on an eval that the same row answers with 'stated: false'
(an inference of ours, not a printed claim of the theory's authors).  Such a fit lets our inference move the
theory's own stated answers.   python3 review/audit3b_fit_on_implied.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from harness import evalspec, theory

observable_of = {}
for eval_id in evalspec.discover():
    try:
        observable_of[eval_id] = evalspec.load_spec(eval_id)[1]["observable"]
    except Exception:
        pass
for name in theory.discover():
    manifest = theory.load_manifest(name)
    implied = {obs for obs, entry in manifest["observables"].items() if (entry or {}).get("stated") is False}
    for parameter in manifest["parameters"]:
        if parameter.get("status") != "fitted":
            continue
        fitted_on = parameter.get("fitted_on") or []
        fitted_on = fitted_on if isinstance(fitted_on, list) else [fitted_on]
        hits = [eval_id for eval_id in observable_of if any(eval_id in str(item) for item in fitted_on) and observable_of[eval_id] in implied]
        if hits:
            print(f"{name}: {parameter['name']} = {parameter.get('value')} is fitted on {hits}, answered with stated: false")
