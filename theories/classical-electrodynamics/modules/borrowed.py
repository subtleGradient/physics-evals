"""Everything this row answers is the status quo's calculation, borrowed and declared."""
from pe_theory import borrow

# The electromagnetism pack.  The gyromagnetic ratio is left out: the status quo's answer uses the
# electron's spin, which Maxwell-Lorentz theory does not contain.
borrow("status-quo", "modules/classic_em.py", exclude=["magnet.gyromagnetic_g_factor"])
# The kinematic tests of the Lorentz pack.  Free fall and gravitational waves belong to gravity.
borrow("status-quo", "modules/lorentz.py", exclude=["freefall.eotvos_parameter", "gw.polarization_content"])
# The history-book experiments of electromagnetism (light as an electromagnetic wave, cathode rays).
borrow("status-quo", "modules/eras_electromagnetism.py")
