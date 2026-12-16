#!/usr/bin/env python3
"""audit-rows-b: predictions a row lists as untested for which the board now has an eval the row does not answer.

For every claims block, each line under untested_predictions is matched against a short list of measurements
that have an eval tonight; where the row has no answer on that eval (no result file, or an abstention) the
line is printed.  A match is a prompt to read, not a finding: the row may decline for a good reason, or the
line may already say TESTED.     python3 review/audit3b_untested_but_on_the_board.py
"""
import json
import re
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from harness import theory

TOPICS = [
    (r"wide binar", ["galaxies/wide-binaries-banik2024", "galaxies/wide-binaries-chae2023"]),
    (r"time dilation|light curves? (are|is) not stretched|stretch", ["cosmology/supernova-time-dilation", "cosmology/supernova-spectral-aging"]),
    (r"surface brightness|tolman", ["cosmology/tolman-surface-brightness", "cosmology/tolman-uv-surface-brightness"]),
    (r"proton decay|proton (is )?(un)?stable|proton lifetime", ["particle/proton-decay-superkamiokande"]),
    (r"inverse.square|short.range|sub-?millimet|yukawa|fifth force", ["gravity/short-range-inverse-square"]),
    (r"graviton mass|massive graviton|dispersion of gravitational waves|gravitational-wave dispersion", ["dynamics/gw-graviton-mass"]),
    (r"spontaneous radiation|collapse.*radiat|x-ray emission", ["quantum/collapse-radiation-gran-sasso"]),
    (r"helium|nucleosynthesis|primordial abundance", ["cross/primordial-helium"]),
    (r"external.field|quadrupole", ["dynamics/saturn-external-field-quadrupole"]),
    (r"neutrality|charge of (the )?neutron|net charge", ["particle/neutrality-of-matter-sf6"]),
    (r"drift of (alpha|the fine)|varying (alpha|constants)|fine.structure constant (changes|varies|drift)", ["lorentz/fine-structure-drift"]),
    (r"spectrum of the (cmb|microwave)|black.?body spectrum|firas|spectral distortion", ["cosmology/cmb-spectrum-firas"]),
    (r"time.of.flight|energy.dependent speed|vacuum dispersion|arrival time of photons", ["lorentz/vacuum-dispersion-grb", "lorentz/vacuum-dispersion-lhaaso"]),
    (r"bell|chsh|loophole", ["quantum/bell-photons-nist-2015", "quantum/bell-atoms-munich-2016"]),
    (r"tully.fisher.*redshift|rotation.*z = 1|high.redshift (disc|disk|galax)", ["galaxies/kmos3d-peak-speed"]),
    (r"radiation density|extra neutrino|N_eff|relativistic species", ["cosmology/planck2018-radiation-density"]),
]


def answered(row, eval_id):
    path = ROOT / "results" / row / (eval_id.replace("/", "__") + ".json")
    if not path.exists():
        return "no result"
    verdict = json.loads(path.read_text())["score"]["all"]["verdict"]
    return None if verdict not in ("ABSTAIN", "ERROR") else "out of scope"


for name in theory.discover():
    if name.startswith("_"):
        continue
    claims = theory.load_manifest(name).get("claims") or {}
    for line in claims.get("untested_predictions") or []:
        text = " ".join(str(line).split())
        if re.search(r"\bTESTED\b|no longer untested|scored on|Tested:|Tested by", text):
            continue
        for pattern, evals in TOPICS:
            if re.search(pattern, text, re.I):
                missing = [(eval_id, answered(name, eval_id)) for eval_id in evals]
                missing = [(eval_id, why) for eval_id, why in missing if why]
                if len(missing) == len(evals):
                    print(f"{name}: '{text[:230]}'\n      -> {', '.join(f'{eval_id} ({why})' for eval_id, why in missing)}")
