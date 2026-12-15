#!/usr/bin/env python3
"""Copy the polarization log Bayes factors out of the GWTC-5.0 tests-of-GR data release.

Usage: python3 extract.py [path to POL.tar.gz]
Writes data/pol_log10_bayes_factors.json (the three files of the release, verbatim values, merged
under their epoch names) and checks the sums against the release's own pol_macro.tex.
"""
import json
import re
import sys
import tarfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT = Path.home() / "Uploads/33_lvk-tests-of-gr-polarization/GWTC-5.0_TGR_zenodo21454847/POL.tar.gz"
EPOCHS = {"pre_o4a": "POL/pre_o4a_pol_log_bayes_factor.json", "o4a": "POL/o4a_pol_log_bayes_factor.json",
          "o4b": "POL/o4b_pol_log_bayes_factor.json"}


def main():
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT
    out = {"_comment": "log10 Bayes factors of polarization hypothesis X against pure tensor (T), per observing "
                       "epoch, copied verbatim from POL.tar.gz of the GWTC-5.0 tests-of-GR data release "
                       "(Zenodo 21454847).  S scalar, V vector, and mixtures.  See ../SOURCES.md."}
    with tarfile.open(source) as tar:
        for epoch, member in EPOCHS.items():
            out[epoch] = json.load(tar.extractfile(member))
        macro = tar.extractfile("POL/pol_macro.tex").read().decode()
    # cross-check: the sum over epochs reproduces the totals printed in the release's LaTeX macros
    block = macro.split(r"\TGRPOLlogBResults")[1]
    for key in ("S", "V", "VS", "TS", "TV", "TVS"):
        total = sum(out[e]["log_bayes_factor"][key] for e in EPOCHS)
        printed = float(re.search(r"\{%s\}\{\\unreviewed\{(-?[0-9.]+)\}\}" % key, block).group(1))
        assert abs(total - printed) < 0.006, (key, total, printed)
    (HERE / "data").mkdir(exist_ok=True)
    (HERE / "data" / "pol_log10_bayes_factors.json").write_text(json.dumps(out, indent=1) + "\n")
    print("wrote data/pol_log10_bayes_factors.json; totals agree with pol_macro.tex")


if __name__ == "__main__":
    main()
