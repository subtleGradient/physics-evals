"""Galaxies in LambdaCDM: Newtonian gravity of the baryons plus a cold-dark-matter halo.

galaxy.rotation_curve   In the weak-field, slow-motion limit general relativity is Newtonian
                        gravity, and the LambdaCDM statement about a galaxy is that the visible
                        baryons sit in a halo of cold dark matter whose spherically averaged
                        density follows the Navarro-Frenk-White form found in N-body simulations,

                            rho(r) = rho_s / ((r/r_s) (1 + r/r_s)^2).

                        The circular velocity is then

                            v^2 = r (g_gas + g_disk + g_bulge) + v_s^2 (ln(1+x) - x/(1+x)) / x,
                            x = r / r_s,   v_s^2 = 4 pi G rho_s r_s^2.

                        The two halo numbers (halo_rs, halo_vs) are not predicted galaxy by galaxy:
                        they are declared with scope: object and fitted by the eval for each
                        galaxy, so this row carries two free parameters per galaxy.

What is not included.  The mass-concentration relation and the stellar-to-halo mass relation
of LambdaCDM (which would tie the two halo numbers to each other and to the baryons, at the
price of a galaxy-formation model), adiabatic contraction, and the cores that baryonic
feedback is thought to carve in dwarf haloes.  Without a galaxy-formation model the standard
theory has no parameter-free function g_obs(g_bar) and no baryonic Tully-Fisher zero point,
so gravity.weak_field.acceleration_relation, galaxy.outer_circular_velocity and the lensing
relation are not answered.

Expected accuracy: NFW with two free numbers describes most rotation curves to a few per
cent; slowly rising curves of dwarf and low-surface-brightness galaxies are fitted less well
(the cusp-core problem).
"""
import numpy as np


def register(T):

    @T.capability("galaxy.rotation_curve")
    def rotation_curve(ctx, r, g_gas, g_disk, g_bulge, M_bar):
        r = np.asarray(r, dtype=float)
        x = r / ctx.params["halo_rs"]
        v2_halo = ctx.params["halo_vs"] ** 2 * (np.log1p(x) - x / (1 + x)) / x
        v2_baryons = r * (np.asarray(g_gas, dtype=float) + g_disk + g_bulge)
        return {"v_circ": np.sqrt(np.maximum(v2_baryons + v2_halo, 0))}
