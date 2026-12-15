"""Nuclear Geometry (Binyamin): published ground-state energies and charge radii, as printed.

This is a table, not a theory.  Each row is copied from the manuscript at upstream commit 1e07bee;
the number after 'L' is the line of
https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Nuclear%20Geometry/Nuclear%20Geometry.tex#L<line>
Energies are E_0 in MeV as printed (negative = bound; binding energy B = -E_0) and radii are r_E
in fm as printed.  Nothing is computed, corrected or interpolated.  A request that includes a
nuclide not listed here is declined as a whole.

Notes on the sources
  * 2H: E_d = -2.2246 MeV is a calibration input of the model (it fixes G_S), not a prediction
    (.tex#L909).  Its r_E = 2.208 fm is printed only in the committed script output:
    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Nuclear%20Geometry/trefoil_00_Output.txt#L7
    The Cavitation Mechanics manuscript of the same author prints a different deuteron radius,
    2.1750 fm (Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1126); not used here.
  * 4He: the table value -28.243 MeV (LOCV) is used; the same row also quotes -25.95 MeV and
    1.646 fm from the correlated-Gaussian basis (.tex#L925).
  * 8Be: 3.590 fm is printed for the unbound resonance (.tex#L1312).
  * 16O to 56Ni and 56Fe: the table has two energy columns, E_C3 and E_LOCV4, and prints one of
    them in bold in each row; 24Mg and 28Si have a second row each (Kramers spin-orbit pass).
    The variants 'headline', 'locv4' and 'c3' are the three ways of reading it (ctx.options).
"""
import numpy as np

from pe.sdk import Declined

# (Z, N): (E_0 [MeV], r_E [fm], tex line)
LIGHT = {
    (1, 1): (-2.2246, 2.208, 909),       # calibrated, see the note above
    (1, 2): (-8.117, 1.821, 919),
    (2, 1): (-7.346, 2.006, 921),
    (2, 2): (-28.243, 1.690, 925),       # also L1302
    (2, 4): (-27.680, 2.036, 1304),
    (3, 3): (-31.981, 2.655, 1306),
    (3, 4): (-39.049, 2.544, 1308),
    (4, 3): (-37.262, 2.712, 1310),
    (4, 4): (-56.226, 3.590, 1312),
    (4, 5): (-57.874, 2.546, 1314),
    (5, 5): (-62.130, 2.490, 1316),
    (6, 6): (-92.288, 2.538, 1318),
    (6, 7): (-95.650, 2.445, 1320),
    (6, 8): (-105.469, 2.432, 1322),
    (7, 7): (-104.999, 2.466, 1324),
}

# (Z, N): (E_C3 [MeV], E_LOCV4 [MeV], r_E [fm], which column is bold, tex line)
CORES = {
    (8, 8): (-129.31, -130.79, 2.558, "c3", 1469),
    (10, 10): (-154.18, -155.23, 3.019, "locv4", 1470),
    (12, 12): (-179.29, -181.65, 2.953, None, 1471),
    (14, 14): (-209.11, -211.59, 3.178, None, 1473),
    (16, 16): (-254.98, -260.02, 3.126, "locv4", 1475),
    (18, 18): (-282.39, -286.21, 3.341, "locv4", 1476),
    (20, 20): (-336.30, -342.10, 3.427, "locv4", 1477),
    (26, 26): (-441.37, -449.38, 3.663, "locv4", 1478),
    (28, 28): (-462.90, -475.14, 3.740, "locv4", 1479),
    (26, 30): (-440.24, -449.03, 3.689, "locv4", 1481),
}

# second rows of the same table (Kramers spin-orbit pass), bold in E_LOCV4
KRAMERS = {
    (12, 12): (-179.78, -182.17, 2.952, "locv4", 1472),
    (14, 14): (-218.46, -221.04, 3.168, "locv4", 1474),
}


def _row(Z, N, column):
    key = (int(Z), int(N))
    if key in LIGHT:
        energy, radius, _ = LIGHT[key]
        return energy, radius
    if key in CORES:
        e_c3, e_locv4, radius, bold, _ = KRAMERS[key] if column == "headline" and key in KRAMERS else CORES[key]
        if column == "headline":
            return (e_c3 if bold == "c3" else e_locv4), radius
        return (e_c3 if column == "c3" else e_locv4), radius
    raise Declined(f"the manuscript prints no value for Z={key[0]}, N={key[1]}")


def _table(ctx, Z, N):
    Z, N = np.atleast_1d(Z), np.atleast_1d(N)
    rows = [_row(z, n, ctx.options.get("column", "headline")) for z, n in zip(Z, N)]
    return np.array(rows, dtype=float).reshape(-1, 2)


def register(T):

    @T.capability("nucleus.binding_energy")
    def binding_energy(ctx, Z, N):
        return {"B": -_table(ctx, Z, N)[:, 0] * ctx.params["MeV"]}

    @T.capability("nucleus.charge_radius")
    def charge_radius(ctx, Z, N):
        return {"r_rms": _table(ctx, Z, N)[:, 1] * ctx.params["fm"]}
