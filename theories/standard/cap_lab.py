"""Laboratory continuum physics, as a working rheologist would answer today.

continuum.viscoelastic.shear_modulus
    There is no accepted first-principles theory of the structural (alpha) relaxation of a
    supercooled liquid, so the standard answer is a published empirical response function, and
    this file says so rather than dressing it up.  Used here: the alpha part of Eq. 7 of
    Jakobsen, Niss, Maggi, Olsen, Christensen and Dyre, J. Non-Cryst. Solids 357, 267 (2011),

        G(omega) = G_inf / (1 + 1/(i omega tau) + q (i omega tau)^(-a)),

    a Maxwell element (the first two terms) extended by a power-law compliance term.  The two
    shape numbers q and a are declared parameters, fitted by the harness on the train liquid and
    frozen; the two scales follow from the inputs (eta = G_inf tau exactly, and tau from the
    position of the G'' maximum, found numerically).  Not included: a secondary (beta)
    relaxation, and any liquid-to-liquid variation of the shape.  Expected accuracy: the
    published fits describe individual spectra to a few per cent; whether one (q, a) serves
    chemically different liquids is an open question, which the test eval asks.

continuum.relaxation.dielectric_peak_shift
    Debye's model of dipole reorientation (P. Debye, Polar Molecules, 1929): a sphere of fixed
    volume V turning in a continuum of viscosity eta has the relaxation time 3 V eta / (k_B T)
    (rotational Stokes friction with the Einstein relation).  The loss-peak frequency is its
    inverse, so the peak moves in proportion to T / eta and the molecular volume cancels in the
    question asked.  Not included: any change of the effective volume or of dipole correlations
    with temperature.  Expected accuracy: tenths of a decade over many decades in van der Waals
    liquids; known to fail for hydrogen-bonded liquids with supramolecular structure.

continuum.aging.jump_crossing_times
    The Tool-Narayanaswamy material-time formalism in its single-parameter form (O. S.
    Narayanaswamy, J. Am. Ceram. Soc. 54, 491 (1971); T. Hecksher, N. B. Olsen, J. C. Dyre,
    J. Chem. Phys. 142, 241103 (2015); L. A. Roed et al., J. Chem. Phys. 150, 044501 (2019)):
    aging is linear in a material time whose rate depends on the state only through the monitored
    quantity, gamma(t) = gamma_eq exp((X(t) - X_eq)/X_const).  Two jumps to the same temperature
    then trace the same R as a function of material time, so laboratory times map as
        dt = dt_ref * exp((dX_ref - dX) R / X_const)      at equal R,
    integrated along the reference curve.  X_const is a material constant (declared parameter,
    fitted on the train jumps).  Not included: anything before the first sample of the reference
    curve (the curve is treated as starting there), and any second internal variable.  Expected
    accuracy: 10-20 per cent in time for jumps of a few kelvin, worse for larger ones.
"""
import numpy as np


def _response(x, q, a):
    """G/G_inf of the extended Maxwell element at reduced angular frequency x = omega tau."""
    s = 1j * x
    return 1.0 / (1.0 + 1.0 / s + q * s ** (-a))


def _peak_position(q, a):
    """x at which the loss part of _response is largest (grid, then a parabola through the top three points)."""
    grid = np.linspace(-3.0, 3.0, 1201)
    loss = np.log(_response(10.0 ** grid, q, a).imag)
    i = int(np.clip(np.argmax(loss), 1, grid.size - 2))
    y0, y1, y2 = loss[i - 1], loss[i], loss[i + 1]
    step = grid[1] - grid[0]
    return 10.0 ** (grid[i] + 0.5 * step * (y0 - y2) / (y0 - 2.0 * y1 + y2))


def register(T):

    @T.capability("continuum.viscoelastic.shear_modulus")
    def shear_modulus(ctx, omega, eta, omega_peak):
        q, a = ctx.params["shear_alpha_q"], ctx.params["shear_alpha_exponent"]
        tau = _peak_position(q, a) / omega_peak
        g = (eta / tau) * _response(np.asarray(omega, dtype=float) * tau, q, a)
        return {"G_storage": g.real, "G_loss": g.imag}

    @T.capability("continuum.relaxation.dielectric_peak_shift")
    def dielectric_peak_shift(ctx, T, eta, T_ref, eta_ref, omega_ref):
        return {"omega_peak": omega_ref * (np.asarray(T, dtype=float) / T_ref) * (eta_ref / np.asarray(eta, dtype=float))}

    @T.capability("continuum.aging.jump_crossing_times")
    def jump_crossing_times(ctx, R_ref, t_ref, dX_ref, dX, dT_ref, dT, R):
        R_ref, t_ref = np.asarray(R_ref, dtype=float), np.asarray(t_ref, dtype=float)
        rate = np.exp((dX_ref - dX) * R_ref / ctx.params["aging_X_const"])      # dt/dt_ref at each reference sample
        steps = 0.5 * (rate[1:] + rate[:-1]) * np.diff(t_ref)
        t = rate[0] * t_ref[0] + np.concatenate([[0.0], np.cumsum(steps)])
        return {"t": np.exp(np.interp(-np.asarray(R, dtype=float), -R_ref, np.log(t)))}
