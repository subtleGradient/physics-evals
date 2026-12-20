"""One continuous medium joins the systems that a source or a herald has prepared together (README.md).

Postulates used here (README.md states them in full):
  C1  the medium: between preparation and measurement the n systems are the n ends of one continuous elastic
      medium (a string for n = 2, a junction of n legs otherwise).  At each end it has a transverse displacement
      u, a vector in the plane of that end (a phasor, complex, for time-harmonic motion).  An analyser is a
      boundary that lets the end move along one of two perpendicular directions: its two ports.
  C2  the coupling: what the preparation leaves behind is the medium's coupling energy, a form that is linear
      in the displacement of each end, U(u_1, ..., u_n) = T[i, j, ...] u_1[i] u_2[j] ...  For n = 2 it is
      u_1 . F u_2, F the net deformation gradient of the string from one end to the other.  Scale: the sum
      of |U|^2 over the ports of any choice of analysers is 1.
  C3  transmission: the share of events with a given set of ports is the share of the coupling energy that
      passes through them, |U(e_1, ..., e_n)|^2, e_k the unit displacement of port k.  (Malus's law is the
      case n = 2 with F a rotation.)
  C4  discreteness (not used to compute; derivations/01): each end reports the sign of the projection of a
      hidden phase on its axis, and the medium's configurations are weighted by projected displacement,
      fixed by both ends at once.  For a string this is the measure rho(phi|a,b) = (|cos(phi - 2a)| +
      |cos(phi - 2b)|)/8, and it gives exactly C3.
Apparatus (A1): a fraction V of the strings are intact; a broken string leaves each end free, and a free end
reports +-1 with equal odds.  The second laboratory's reference axis may be turned by eta against the
first's.  V and eta are fitted to the calibration sample when one is offered; nowhere else.

The angle convention: the medium's displacement is a headless direction (a director).  A spin-1/2 analysed
along an angle alpha in spin space is the end of a director at alpha/2; a polarization analyser at an angle
theta is the end of a director at theta.  That is the factor of two between spin space and the plane.
"""
import math

import numpy as np
from pe_theory import Abstain

DIRECTOR_PER_ANALYSER_ANGLE = {"spin-1/2": 0.5, "photon-polarization": 1.0}

# C2 for each preparation the evals name, in the basis (reference direction, perpendicular): the string's
# deformation gradient from end 1 to end 2.
#   psi_minus: a quarter turn of the director (the far end is perpendicular and its sense reversed)
#   psi_plus:  a mirror about the diagonal (the herald splices the two strings with one of them reflected)
STRINGS = {
    "psi_minus": np.array([[0.0, 1.0], [-1.0, 0.0]]) / math.sqrt(2.0),
    "psi_plus": np.array([[0.0, 1.0], [1.0, 0.0]]) / math.sqrt(2.0),
}


def ports(director_angle):
    """The two ports of an analyser: unit displacements along its axis (+1) and across it (-1)."""
    c, s = math.cos(director_angle), math.sin(director_angle)
    return {+1: np.array([c, s]), -1: np.array([-s, c])}


def coupling(tensor, displacements):
    """U(e_1, ..., e_n): the coupling energy for unit displacements of the ends (C2).  Phasors enter
    conjugated, so that a port's own phasor gives |U| = 1 for a single free end."""
    out = np.asarray(tensor)
    for e in displacements:
        out = np.tensordot(np.conj(e), out, axes=([0], [0]))
    return complex(out)


def share(tensor, displacements):
    """C3: the share of the events that pass through these ports."""
    return abs(coupling(tensor, displacements)) ** 2


def string_correlation(F, director_1, director_2):
    """<A B> for a string with gradient F and analysers at these director angles (C1-C3)."""
    p1, p2 = ports(director_1), ports(director_2)
    return sum(s * t * share(F, [p1[s], p2[t]]) for s in (1, -1) for t in (1, -1))


def string_and_factor(inputs):
    try:
        return STRINGS[inputs["state"]], DIRECTOR_PER_ANALYSER_ANGLE[inputs["particle"]]
    except KeyError as missing:
        raise Abstain(f"no string for {missing}")


def correlators(inputs, visibility=1.0, eta_deg=0.0):
    """The four correlators in the eval's order, with A1 (intact fraction, turned second axis)."""
    F, factor = string_and_factor(inputs)
    out = []
    for a in inputs["alice_angles_deg"]:
        for b in inputs["bob_angles_deg"]:
            out.append(visibility * string_correlation(F, math.radians(factor * a),
                                                       math.radians(factor * (b + eta_deg))))
    return np.array(out)


def fit_apparatus(calibration):
    """A1 fitted to the calibration correlators: (V, eta in analyser degrees) and their covariance."""
    from scipy.optimize import least_squares
    target = np.asarray(calibration["targets"]["correlators"], dtype=float)
    sigma = np.asarray(calibration["sigma"]["correlators"], dtype=float)

    def residual(x):
        return (correlators(calibration["inputs"], x[0], x[1]) - target) / sigma

    best = min((least_squares(residual, [0.8, start], bounds=([0.0, -180.0], [1.0, 180.0]))
                for start in (-90.0, -30.0, 0.0, 30.0, 90.0)), key=lambda fit: fit.cost)
    jac = best.jac
    covariance = np.linalg.pinv(jac.T @ jac)
    return best.x, covariance
