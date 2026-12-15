"""Atomic levels as stated in Binyamin's Cheat Sheet, Sec. 'Coulomb's Law & Orbital Shells' (derivation items 6-8).

Only formulas the source writes down are used; nothing is repaired.

[K] Orbital shells, eq. (kelvin_orbitals):  E_n = - Z^2 alpha^2 P_c V_tau / (2 n^2),  with  m_e c^2 = P_c V_tau.
    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4030
    (m_e c^2 = P_c V_tau is stated two lines above, #L4028.)
    The source uses the electron mass, not a reduced mass, for one-electron levels: its own number
    Delta E(1->2) = (3/8) alpha^2 P_c V_tau = 1.6349e-18 J (eq. lyman_isochoric, #L4039) is the infinite-mass value.
    The levels depend on n only: the source gives no fine structure, Lamb shift or nuclear-size term.

[C] 'Relativistic high-Z compliance binding', eq. (heavy_ion_compliance):  E_bind(Z) = P_c V_tau (1 - sqrt(1 - (Z alpha)^2)).
    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4031
    This is a second, inequivalent statement of the n = 1 binding energy (it differs from [K] at relative order
    (Z alpha)^2 / 4).  [K] is used by default because the source's own 1 -> 2 interval uses it; the option
    hydrogenic_ground_state = "compliance" switches the n = 1 level to [C].

[H] Two-electron ground state, eq. (helium_shell_closure):  V_He = [ (Z - I_0)^2 + I_1^2 / (2 I_0) ] alpha^2 V_tau,
    I_0 = 5/16, I_1 = 3/16, and the first ionization energy  I_1,He = (1157/1280) mu_M alpha^2 P_c V_tau  with the
    reduced-mass factor mu_M = (1 + m_e/M)^-1.
    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4054
    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4064
    The source writes the closure with the symbol Z and evaluates it at Z = 2 only.  It is used here as written
    for any Z; the ionization energy is the closure minus the one-electron energy Z^2/2 of [K], both times mu_M,
    which reproduces the source's 1157/1280 at Z = 2.  Excited two-electron levels: the source states nothing.

Many-electron atoms (three or more electrons): the source states nothing; no prediction.
"""
import numpy as np

from pe.sdk import Declined


def register(T):

    @T.capability("atom.hydrogenic.level_energy")
    def hydrogenic(ctx, Z, m_nucleus, r_nucleus, n, l, j):
        alpha, rest_energy = ctx.const["alpha"], ctx.const["m_e"] * ctx.const["c"] ** 2      # P_c V_tau = m_e c^2
        Z, n = np.asarray(Z, dtype=float), np.asarray(n, dtype=float)
        binding = (Z * alpha) ** 2 * rest_energy / (2.0 * n * n)                              # [K]
        if ctx.options.get("hydrogenic_ground_state") == "compliance":
            binding = np.where(n == 1, rest_energy * (1.0 - np.sqrt(1.0 - (Z * alpha) ** 2)), binding)   # [C]
        return {"binding_energy": binding}

    @T.capability("atom.two_electron.level_energy")
    def two_electron(ctx, Z, m_nucleus, r_nucleus, n, L, S, J):
        Z, m_nucleus, n, L, S = (np.asarray(a, dtype=float) for a in (Z, m_nucleus, n, L, S))
        ground = (n == 1) & (L == 0) & (S == 0)
        if not np.any(ground):
            raise Declined("the source gives only the 1s^2 ground level of two-electron atoms")
        alpha, m_e, c = ctx.const["alpha"], ctx.const["m_e"], ctx.const["c"]
        i0, i1 = 5.0 / 16.0, 3.0 / 16.0
        closure = (Z - i0) ** 2 + i1 * i1 / (2.0 * i0)                                        # [H]: 3717/1280 at Z = 2
        mu = 1.0 / (1.0 + m_e / m_nucleus)
        energy = (closure - Z * Z / 2.0) * mu * alpha ** 2 * m_e * c * c
        return {"ionization_energy": np.where(ground, energy, np.nan)}                       # other levels: no statement
