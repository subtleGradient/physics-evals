"""Binyamin's Asymmetric Metric-Tensor model: weak-field gravity and relativity tests.

Only what the sources state, each formula with a permalink to upstream commit 1e07bee
(Preprint = AsymmetricTensor/Asymmetric Tensor Preprint.tex, Cheat Sheet =
Continuum Mechanics/Cheat Sheet - Condensed.tex, Lean = AsymmetricTensor/MatrixAlgebra.lean).

Stated, and implemented here:
  * the static metric of a point mass, in the two inequivalent forms the sources contain
    (variants 'isotropic' and 'areal').  The harness derives orbits, light paths, clock rates
    and gyroscope precession from it under the geodesic assumption, which the Preprint also
    states: "The equation of motion for a test coordinate in a continuous metric is governed by
    the geodesic equation"
    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L584
  * the Lorentz factor of a moving clock;
  * a null result for Michelson-Morley interferometry;
  * free fall independent of what falls.

Not stated as a formula anywhere, hence no prediction: frame dragging (the Preprint says only
that the model "structures frame-dragging as metric vorticity",
https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2262 ),
the Nordtvedt effect, any energy dependence of the speed of light in vacuum, post-Newtonian
parameters.

Two inequivalent clock laws.  The Cheat Sheet has d tau = alpha_s dt ("Gravitational Time
Dilation", lines 240 and 1326, used here and implied by both metric forms) and, elsewhere, a
local clock frequency Omega_local = alpha_s^2 Omega_0:
https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L2153-L2155
The second law is not implemented.
"""
import numpy as np
from pe.sdk import Declined


def register(T):

    @T.capability("gravity.static_metric")
    def static_metric(ctx, mu, r):
        # alpha_s^2 = P_static/P_c = alpha_g^2 - P_dyn/P_c - P_shear/Pi_shear (here alpha_g = 1, no shear):
        #   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L155
        # P_c = rho_tau c^2 / 2:
        #   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L153
        # P_dyn(r) = rho_tau G M / r:
        #   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L647
        # hence alpha_s^2 = 1 - 2 G M/(r c^2), used by the author as exact down to alpha_s = 0 at r = 2GM/c^2:
        #   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L750-L754
        #   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L263
        c = ctx.const["c"]
        load = 2.0 * mu / (np.asarray(r, dtype=float) * c * c)       # P_dyn/P_c
        # U_00 = -alpha_s^2:
        #   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L184
        dA = -load
        dB = load / (1.0 - load)                                      # 1/alpha_s^2 - 1, without cancellation
        form = ctx.options.get("static_metric")
        if form == "isotropic":
            # diag(-alpha_s^2, 1/alpha_s^2, 1/alpha_s^2, 1/alpha_s^2) in Cartesian coordinates; "A single scalar
            # constant occupies all three spatial directions"; U_ii = 1/alpha_s^2; eq:unified_matrix; U_isotropic_diag:
            #   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L182-L185
            #   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L197-L204
            #   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/MatrixAlgebra.lean#L141-L145
            dC = dB
        elif form == "areal":
            # [g] = diag(-alpha_s^2, alpha_s^-2, r^2, r^2 sin^2 theta)  (eq:rosetta_metric_matrix):
            #   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L761
            dC = np.zeros_like(load)
        else:
            raise Declined("the sources give two static metrics; choose a variant (isotropic or areal)")
        return {"dA": dA, "dB": dB, "dC": dC}

    @T.capability("relativity.time_dilation")
    def time_dilation(ctx, v):
        # Shear-free translation: alpha_s^2 = 1 - |dh|^2/c^2 = gamma^-2:
        #   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L426
        # gamma = 1/alpha_s; with P_dyn = rho_tau v^2/2 it "recovers the classical Lorentz factor"; "Time
        # dilation evaluates as the physical degradation of available static capacity":
        #   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L2111-L2124
        # clock tick d tau = alpha_s dt:
        #   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L240
        #   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1326
        c = ctx.const["c"]
        load = (np.asarray(v, dtype=float) / c) ** 2                  # P_dyn/P_c
        return {"deficit": -np.expm1(0.5 * np.log1p(-load))}          # 1 - alpha_s

    @T.capability("relativity.light_speed_anisotropy")
    def light_speed_anisotropy(ctx, v):
        # "Michelson-Morley Null Result ... L_par = L_0 alpha_s.  This enforces isotropic acoustic phase
        # invariance (t_par = t_perp), undetectable to internal interferometry."  (Section 16 mapping table):
        #   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2240
        return {"anisotropy": np.zeros(np.shape(v))}

    @T.capability("gravity.free_fall.composition")
    def free_fall_composition(ctx, Z1, N1, m1, Z2, N2, m2):
        # "The inertial density fraction cancels from the gravitational body force, ensuring gravity
        # accelerates all topological defects identically regardless of mass or velocity.":
        #   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L573
        return {"eotvos": np.zeros(np.shape(Z1))}
