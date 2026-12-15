"""PSR B1913+16 (Hulse-Taylor): five post-Keplerian observables, two unknown masses.

Observables: periastron advance, Einstein delay amplitude, intrinsic orbital period derivative
(observed value minus the published Galactic-acceleration and Shklovskii correction), Shapiro
range and shape.  The two masses are solved for by the eval (see ../_tools/pk.py); three degrees
of freedom remain.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("pe_strong_pk_tools", Path(__file__).resolve().parent.parent / "_tools" / "pk.py")
_pk = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_pk)


class Eval(_pk.PostKeplerianEval):
    DATA = "system.yaml"
