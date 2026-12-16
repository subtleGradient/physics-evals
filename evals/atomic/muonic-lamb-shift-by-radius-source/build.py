"""The muonic Lamb shift asked from every electron-side radius printed in the owner's papers.  Not counted.

The case builder is the one of atomic/muonic-hydrogen-lamb-shift (same inputs, same error model); only the
list of radius sources differs.
"""
import importlib.util

import yaml

CASES = [   # (case id, nucleus, key under electron_side_radii), oldest first
    ("muH-from-codata-2006", "proton", "proton_codata2006"),
    ("muH-from-mainz-2010-scattering", "proton", "proton_mainz2010_scattering"),
    ("muH-from-codata-2010", "proton", "proton_codata2010"),
    ("muH-from-hydrogen-spectroscopy-2010", "proton", "proton_hydrogen_spectroscopy_2010"),
    ("muH-from-prad-2019-scattering", "proton", "proton_prad2019_scattering"),
    ("muH-from-electronic-spectroscopy-2022", "proton", "proton_codata2022_electronic_spectroscopy"),
    ("muD-from-electronic-spectroscopy-2022", "deuteron", "deuteron_codata2022_electronic_spectroscopy"),
]


def build(ctx):
    path = ctx.eval_dir.parent / "muonic-hydrogen-lamb-shift" / "build.py"
    spec = importlib.util.spec_from_file_location("pe_muonic_hydrogen_lamb_shift_build", path)
    counted = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(counted)
    typed = yaml.safe_load(ctx.data(counted.DATA).read_text(encoding="utf-8"))
    constants = ctx.pack_module().codata(ctx)
    return {"cases": [counted.case(case_id, typed, constants, nucleus, key) for case_id, nucleus, key in CASES]}
