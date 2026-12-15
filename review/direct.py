#!/usr/bin/env python3
"""Call a Python theory in-process (no sandbox, nothing written) with some declared parameters overridden.

    from review.direct import Direct
    t = Direct("fluid4d")
    score = t.score("galaxies/sparc-rar-binned", H0_km_s_mpc=67.4, Omega_m=0.315)

One theory per process (the SDK's registry is global).
"""
import os, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "sdk" / "python")]
os.environ.setdefault("PE_THEORIES", str(ROOT / "theories"))
import pe_theory
from harness import constants, evalspec, scoring
from harness import theory as theory_module
from harness.run import outputs_request, calibration_request

class Direct:
    def __init__(self, name):
        self.manifest = theory_module.load_manifest(name)
        self.constants = constants.select(self.manifest["constants"])
        self.parameters = {p["name"]: p["value"] for p in self.manifest["parameters"] if "value" in p}
        pe_theory._load_modules(Path(self.manifest["directory"]) / "modules")
        self._evals = {}

    def answers(self, eval_id, **overrides):
        ev = self._evals.setdefault(eval_id, evalspec.load(eval_id))
        pe_theory.Context.constants = self.constants
        pe_theory.Context.parameters = dict(self.parameters, **overrides)
        out = {}
        f = pe_theory._REGISTRY.get(ev.observable)
        for case in ev.cases:
            if f is None:
                out[case["id"]] = {"abstain": "not implemented"}
                continue
            request = {"observable": ev.observable, "outputs": outputs_request(ev, case), "calibration": calibration_request(case)}
            try:
                result = f(evalspec.canonical(case["inputs"]), pe_theory.Context(request))
            except pe_theory.Abstain as reason:
                out[case["id"]] = {"abstain": str(reason)}
                continue
            extras = {}
            if isinstance(result, tuple):
                result, extras = result
            message = {"outputs": pe_theory._plain(result)}
            message.update({k: pe_theory._plain(extras[k]) for k in ("sigma", "fitted") if k in extras})
            out[case["id"]] = message
        return ev, out

    def score(self, eval_id, **overrides):
        ev, out = self.answers(eval_id, **overrides)
        return scoring.score_eval(ev, out)
