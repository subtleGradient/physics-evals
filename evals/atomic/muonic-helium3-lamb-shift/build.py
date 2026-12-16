"""The Lamb shift of the muonic helium-3 ion, asked from the helion radius of elastic electron scattering.

One case, built by the case builder of atomic/muonic-hydrogen-lamb-shift (same inputs, same error model).
Target: Eq. 11 of Schuhmann et al. (CREMA), arXiv:2305.11679.  Input radius: Sick 2014 as quoted there.
"""
import importlib.util

import yaml


def build(ctx):
    path = ctx.eval_dir.parent / "muonic-hydrogen-lamb-shift" / "build.py"
    spec = importlib.util.spec_from_file_location("pe_muonic_hydrogen_lamb_shift_build", path)
    hydrogen = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(hydrogen)
    typed = yaml.safe_load(ctx.data(hydrogen.DATA).read_text(encoding="utf-8"))
    constants = ctx.pack_module().codata(ctx)
    case = hydrogen.case("mu3He-from-electron-scattering-2014", typed, constants, "helion", "helion_sick2014_scattering")
    probes = [{"inputs": dict(case["inputs"], nuclear_charge_radius_fm=radius)} for radius in (1.5, 2.5)]   # asked, not scored
    return {"cases": [case], "probe_inputs": probes}
