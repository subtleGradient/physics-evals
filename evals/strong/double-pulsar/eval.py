"""PSR J0737-3039A/B (the double pulsar): seven post-Keplerian observables and the mass ratio,
two unknown masses.

Observables: periastron advance (with the published spin-orbit contribution of pulsar A removed),
Einstein delay amplitude, orbital period derivative due to gravitational radiation (observed value
minus the published kinematic and mass-loss corrections), Shapiro range and shape, relativistic
orbital deformation, spin precession rate of pulsar B, and the mass ratio from the two projected
semi-major axes.  The two masses are solved for by the eval (see ../_tools/pk.py); six degrees of
freedom remain.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("pe_strong_pk_tools", Path(__file__).resolve().parent.parent / "_tools" / "pk.py")
_pk = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_pk)


class Eval(_pk.PostKeplerianEval):
    DATA = "system.yaml"
