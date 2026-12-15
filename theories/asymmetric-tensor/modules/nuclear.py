"""Nuclear sector of the Asymmetric Metric-Tensor model: abstentions, with reasons.

The monograph "Nuclear Geometry" reports binding energies and charge radii for
about two dozen named nuclides (2H to 56Ni) and NN phase shifts at three energies:

  https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Nuclear%20Geometry/Nuclear%20Geometry.tex#L901-L930     (A = 2-5, table unified_a2_a5_ledger)
  https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Nuclear%20Geometry/Nuclear%20Geometry.tex#L1294-L1328   (Z = 2-7, table z3_to_z7_quantum_ledger)
  https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Nuclear%20Geometry/Nuclear%20Geometry.tex#L1461-L1485   (Z = 8-28, table macro_core_tournament_ladder)

Every one of those numbers is the printed output of a numerical module
(trefoil_00 ... trefoil_05: correlated-Gaussian few-body solutions, generator-
coordinate cluster calculations and architecture "tournaments", with committed
run times of 52 s, 68 s, 6655 s and 526 s).  Each nuclide is set up by hand with
its own cluster geometry, basis and scale grid.  The manuscripts state no
function E(Z, N) or r(Z, N), and no closed formula from which the value for a
nuclide could be computed in this module.

The rule for this theory is to implement what the manuscripts state as a
formula and to store no results.  So this module answers nothing.  The
committed tables themselves are on the scoreboard as a separate theory,
asymmetric-tensor-tables, declared as a lookup.
"""
from pe_theory import Abstain, observable

REASON = ("Nuclear Geometry gives no formula in Z and N: its values for named nuclides are printed outputs of "
          "per-nuclide numerical runs (trefoil_03/04/05), which this minimal extraction does not port or store; "
          "see theories/asymmetric-tensor-tables for the committed tables")


def _abstain(inputs, ctx):
    raise Abstain(REASON)


for _name in ("nucleus.binding_energy", "nucleus.charge_radius", "nucleus.mirror_binding_difference",
              "nucleus.separation_energies", "nucleus.shell_gaps", "nucleus.excitation_energy"):
    observable(_name)(_abstain)
