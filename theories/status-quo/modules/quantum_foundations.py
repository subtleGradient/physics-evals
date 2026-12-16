"""Quantum mechanics of two or more entangled two-level systems (evals/quantum: Bell, GHZ, Leggett, eraser).

Postulates used: a composite system has a state in the tensor product of the parts' spaces; a measurement
along a direction is a projection (Born rule); imperfect apparatus is a classical mixture on top of that.
No constants and no parameters: every number is an input of the question.
"""
import math

from pe_theory import Abstain, observable


def correlation(theta_a, theta_b, zz, xx):
    """E(a, b) = <(n_a . sigma) x (n_b . sigma)> for directions in the Z-X plane at angles theta from Z,
    in a two-qubit state whose correlation tensor is diagonal: T_zz = zz, T_xx = xx.

    (n . sigma) = cos(theta) sigma_z + sin(theta) sigma_x, so the average of the product is
    cos a cos b T_zz + sin a sin b T_xx + cross terms T_zx, T_xz, which are taken to vanish.
    For the singlet T = -1 on the diagonal and E = -cos(a - b).
    """
    return zz * math.cos(theta_a) * math.cos(theta_b) + xx * math.sin(theta_a) * math.sin(theta_b)


def readout_factor(fidelity_a, fidelity_b):
    """An analyser that reports the wrong sign with probability 1 - F multiplies its outcome's average by 2F - 1."""
    return (2.0 * fidelity_a - 1.0) * (2.0 * fidelity_b - 1.0)


def chsh_combination(a, b, zz, xx, fidelity_a, fidelity_b):
    e = [[correlation(math.radians(x), math.radians(y), zz, xx) for y in b] for x in a]
    return readout_factor(fidelity_a, fidelity_b) * (e[0][0] + e[0][1] + e[1][0] - e[1][1])


@observable("bell.chsh")
def chsh(inputs, ctx):
    """|E(a0,b0) + E(a0,b1) + E(a1,b0) - E(a1,b1)| from the Born rule; 2 sqrt 2 for the singlet at the best angles."""
    a, b = inputs["setting_a_deg"], inputs["setting_b_deg"]
    if len(a) != 2 or len(b) != 2:
        raise Abstain("two settings per station are needed")
    value = chsh_combination(a, b, inputs["correlation_zz"], inputs["correlation_xx"],
                             inputs["readout_fidelity_a"], inputs["readout_fidelity_b"])
    return {"chsh_s": abs(value)}


def pair_probabilities(angle_a, angle_b, weight_hh, weight_vv, coherence):
    """For a pair in the state sqrt(w_hh)|HH> + sqrt(w_vv)|VV> whose coherence is reduced to the factor given
    (a mixture with the incoherent state of the same weights), and linear polarizers at angles from vertical:
    the probabilities that Alice's photon passes, that Bob's passes, and that both pass.

    A polarizer at angle t from vertical passes cos t |V> + sin t |H>.  The amplitude for both to pass is
    sqrt(w_hh) sin a sin b + sqrt(w_vv) cos a cos b; its square has the cross term that carries the entanglement.
    """
    sa, ca, sb, cb = math.sin(angle_a), math.cos(angle_a), math.sin(angle_b), math.cos(angle_b)
    pass_a = weight_hh * sa * sa + weight_vv * ca * ca
    pass_b = weight_hh * sb * sb + weight_vv * cb * cb
    both = (weight_hh * (sa * sb) ** 2 + weight_vv * (ca * cb) ** 2
            + 2.0 * coherence * math.sqrt(weight_hh * weight_vv) * sa * sb * ca * cb)
    return pass_a, pass_b, both


def click_probabilities(angle_a, angle_b, inputs):
    """Per trial: P(++), P(+0), P(0+) with one detector per side, lossy detection and independent background.

    A pair arrives with probability mu; each photon that passes its polarizer is detected with the station's
    efficiency; a background click at either station is independent of everything.  Terms of second order in
    the small probabilities (two pairs in a trial, pair and background together) are kept to first order only.
    """
    pass_a, pass_b, both = pair_probabilities(math.radians(angle_a), math.radians(angle_b), inputs["source_weight_hh"],
                                              inputs["source_weight_vv"], inputs["source_coherence"])
    mu, eta_a, eta_b = inputs["pair_probability_per_trial"], inputs["efficiency_alice"], inputs["efficiency_bob"]
    back_a, back_b = inputs["background_alice_per_trial"], inputs["background_bob_per_trial"]
    click_a, click_b, click_both = mu * eta_a * pass_a, mu * eta_b * pass_b, mu * eta_a * eta_b * both
    pp = click_both + click_a * back_b + click_b * back_a + back_a * back_b
    p0 = click_a - click_both + back_a * (1.0 - click_b)
    zp = click_b - click_both + back_b * (1.0 - click_a)
    return pp, p0, zp


@observable("bell.ch_ratio")
def ch_ratio(inputs, ctx):
    """P(++|ab) / [P(+0|ab') + P(0+|a'b) + P(++|a'b')] from the Born rule with the published source and apparatus.
    The measured singles of the run are not used: the published efficiencies and pair rate are taken at their word."""
    a, a_prime = inputs["alice_angle_deg"]
    b, b_prime = inputs["bob_angle_deg"]
    top = click_probabilities(a, b, inputs)[0]
    bottom = (click_probabilities(a, b_prime, inputs)[1] + click_probabilities(a_prime, b, inputs)[2]
              + click_probabilities(a_prime, b_prime, inputs)[0])
    if bottom <= 0:
        raise Abstain("no events in the denominator for this arrangement")
    return {"ch_ratio": top / bottom}


@observable("ghz.four_photon")
def ghz_four_photon(inputs, ctx):
    """Four qubits in a mixture whose only coherence is between |HVVH> and |VHHV>, of real part c/2.

    Each of xxxx, xyxy, xxyy and xyyx flips all four qubits, so its average is +-c: +c for the first three and
    -c for the fourth (the state (|HVVH> + |VHHV>)/sqrt 2 is an eigenstate with eigenvalues +1, +1, +1, -1: the
    product of the first three operators is minus the fourth).  The MABK operator has |<A>| = 4 sqrt 2 c.
    c is taken as the mean of the three measured correlations."""
    measured = [inputs["correlation_xxxx"], inputs["correlation_xyxy"], inputs["correlation_xxyy"]]
    coherence = sum(measured) / len(measured)
    return {"correlation_xyyx": -coherence, "mabk_value": 4.0 * math.sqrt(2.0) * abs(coherence)}


@observable("bell.leggett")
def leggett(inputs, ctx):
    """|E11(phi) + E23(0)| + |E22(phi) + E23(0)| for the singlet with visibility V: E = -V cos(angle between the
    settings), so the value is 2 V (1 + cos phi).  V is the mean of the visibilities given (which basis serves
    which correlation is not stated)."""
    phi = math.radians(inputs["difference_angle_deg"])
    visibility = inputs["visibility"]
    mean = sum(visibility) / len(visibility)
    return {"leggett_s": 2.0 * abs(mean * math.cos(phi) + mean)}


@observable("interference.delayed_choice")
def delayed_choice(inputs, ctx):
    """One photon in a two-path interferometer.  After the input beam splitter its state is a superposition of
    the two paths.  If they are recombined, the amplitudes add at each output with the relative phase and the
    count rate goes as (1 +- cos phi)/2: visibility 1.  If not, each detector sees one path: no dependence on
    the phase.  The state in the interferometer does not depend on what will be done at the output, so it makes
    no difference when the choice is made.  Background light adds to both ports alike and is not modelled."""
    return {"fringe_visibility": 1.0 if inputs["paths_recombined"] else 0.0}
