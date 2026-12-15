"""Theory-neutral cosmology bookkeeping for theories written in Python.

A theory that states how fast the universe expands, E(z) = H(z)/H0, and its
spatial curvature gets every cosmology observable of the suite from here:

    from pe_cosmology import Background, register

    def model(ctx):
        omega_m = ctx.parameters["omega_m"]
        return Background(lambda z: (omega_m * (1 + z) ** 3 + 1 - omega_m) ** 0.5,
                          omega_k=0.0, h0_km_s_mpc=ctx.parameters.get("h0_km_s_mpc"))

    register(model)      # cosmo.distance_modulus, cosmo.bao, cosmo.hubble_rate

A theory that is not an expansion history but states its distance laws
directly uses Distances(dm=..., dh=...) instead, with the same methods.

What is assumed here, and nothing else:

  * distances along the line of sight add up:  D_C(z) = integral_0^z dz'/E(z')
    in units of the Hubble distance c/H0  (light on null rays of a
    Robertson-Walker metric);
  * constant spatial curvature turns D_C into the transverse distance
        D_M = sinh(sqrt(Ok) D_C)/sqrt(Ok)    (sin for Ok < 0, D_C for Ok = 0);
  * photons are conserved, so the luminosity distance is (1+z) D_M
    (Etherington).  The factor is written (1 + z_hel) D_M(z_cmb): the observer's
    own motion changes the observed redshift of the light but not where the
    source is.  A theory that breaks this passes its own dl= to Distances;
  * the baryon-acoustic observables are D_M, D_H = c/H and
    D_V = (z D_M^2 D_H)^(1/3), each divided by the ruler length.

No physical constant and no measured number lives in this file.  All distances
are returned in units of c/H0 unless the theory supplies another unit; the
supernova and BAO evals profile the overall scale, so most theories never need
H0 at all.  Quadrature: 16-point Gauss-Legendre on panels of ln(1+z), relative
error below 1e-12 for smooth E(z) (tests/test_pe_cosmology.py).
"""
import math

import numpy as np

BAO_QUANTITIES = ("DM_over_rd", "DH_over_rd", "DV_over_rd")
OBSERVABLES = ("cosmo.distance_modulus", "cosmo.bao", "cosmo.hubble_rate")

_NODES, _WEIGHTS = np.polynomial.legendre.leggauss(16)
_PANEL = 0.1          # largest quadrature panel in ln(1+z)


def _array(value):
    return np.atleast_1d(np.asarray(value, dtype=float))


def _call(function, z):
    """function(z) for a float array of any shape, tolerating scalar-only callables."""
    z = np.asarray(z, dtype=float)
    flat = z.ravel()
    try:
        value = np.asarray(function(flat), dtype=float)
        if value.shape != flat.shape:
            value = np.broadcast_to(value, flat.shape) if value.size == 1 else None
    except (TypeError, ValueError):
        value = None
    if value is None:
        value = np.array([float(function(float(item))) for item in flat])
    return value.reshape(z.shape)


def integrate_from_zero(integrand_of_u, upper):
    """integral_0^u f(u') du' for every u in 'upper' (any order, u >= 0), f vectorised.

    Fixed panels of width <= _PANEL carry the running total; each requested
    point adds one partial panel.  Both use the same 16-point rule.
    """
    upper = _array(upper)
    if upper.size == 0:
        return upper.copy()
    if np.any(upper < 0) or not np.all(np.isfinite(upper)):
        raise ValueError("integration limits must be finite and non-negative")
    top = float(upper.max())
    panels = max(1, int(math.ceil(top / _PANEL)))
    edges = np.linspace(0.0, top, panels + 1)
    half = 0.5 * (edges[1:] - edges[:-1])
    middle = 0.5 * (edges[1:] + edges[:-1])
    values = _call(integrand_of_u, middle[:, None] + half[:, None] * _NODES[None, :])
    running = np.concatenate([[0.0], np.cumsum(half * (values @ _WEIGHTS))])
    index = np.minimum(np.searchsorted(edges, upper, side="right") - 1, panels - 1)
    half = 0.5 * (upper - edges[index])
    middle = 0.5 * (upper + edges[index])
    values = _call(integrand_of_u, middle[:, None] + half[:, None] * _NODES[None, :])
    return running[index] + half * (values @ _WEIGHTS)


class Distances:
    """Distance laws stated directly, all in one common unit of the theory's choice.

    dm(z)   transverse comoving distance (what an angle on the sky multiplies)
    dh(z)   radial distance per unit redshift, c/H(z) in an expanding model
    dv(z)   optional volume-averaged distance; default (z dm^2 dh)^(1/3)
    dl(z_cmb, z_hel)  optional luminosity distance; default (1 + z_hel) dm(z_cmb)
    e(z)    optional H(z)/H0, needed only for hubble_rate
    h0_km_s_mpc       optional, needed only for hubble_rate
    """

    def __init__(self, dm, dh, dv=None, dl=None, e=None, h0_km_s_mpc=None):
        self._dm, self._dh, self._dv, self._dl, self._e = dm, dh, dv, dl, e
        self.h0_km_s_mpc = h0_km_s_mpc

    def transverse_distance(self, z):
        return _call(self._dm, _array(z))

    def hubble_distance(self, z):
        return _call(self._dh, _array(z))

    def volume_distance(self, z):
        z = _array(z)
        if self._dv is not None:
            return _call(self._dv, z)
        return np.cbrt(z * self.transverse_distance(z) ** 2 * self.hubble_distance(z))

    def luminosity_distance(self, z_cmb, z_hel=None):
        z_cmb = _array(z_cmb)
        z_hel = z_cmb if z_hel is None else _array(z_hel)
        if self._dl is not None:
            return np.asarray(self._dl(z_cmb, z_hel), dtype=float)
        return (1.0 + z_hel) * self.transverse_distance(z_cmb)

    def distance_modulus(self, z_cmb, z_hel=None, unit_mpc=None):
        """5 log10(d_L) with d_L in the theory's unit; the conventional modulus
        5 log10(d_L / 10 pc) when the unit is given in megaparsecs."""
        modulus = 5.0 * np.log10(self.luminosity_distance(z_cmb, z_hel))
        if unit_mpc is not None:
            modulus = modulus + 5.0 * math.log10(unit_mpc) + 25.0     # 1 Mpc = 1e5 x 10 pc
        return modulus

    def bao(self, z, quantity, ruler=1.0):
        """The requested distance over the ruler, element by element.

        quantity: one name or one name per redshift, from BAO_QUANTITIES.
        """
        z = _array(z)
        names = [quantity] * z.size if isinstance(quantity, str) else list(quantity)
        if len(names) != z.size:
            raise ValueError(f"{z.size} redshifts but {len(names)} quantities")
        unknown = sorted(set(names) - set(BAO_QUANTITIES))
        if unknown:
            raise ValueError(f"unknown BAO quantity {unknown}; known: {', '.join(BAO_QUANTITIES)}")
        methods = {"DM_over_rd": self.transverse_distance, "DH_over_rd": self.hubble_distance,
                   "DV_over_rd": self.volume_distance}
        result = np.empty(z.size)
        for name, method in methods.items():
            mask = np.array([item == name for item in names], dtype=bool)
            if mask.any():
                result[mask] = method(z[mask])
        return result / ruler

    def expansion_rate(self, z):
        """E(z) = H(z)/H0."""
        if self._e is None:
            raise NotImplementedError("this model states distances, not an expansion rate")
        return _call(self._e, _array(z))

    def hubble_rate(self, z, h0=None):
        h0 = self.h0_km_s_mpc if h0 is None else h0
        if h0 is None:
            raise NotImplementedError("no value of H0 was supplied")
        return h0 * self.expansion_rate(z)


class Background(Distances):
    """A homogeneous, isotropic expansion history.

    E         vectorised callable, E(z) = H(z)/H0, with E(0) = 1
    omega_k   curvature density parameter today: 0 flat, > 0 open, < 0 closed
    Distances come out in units of the Hubble distance c/H0.
    """

    def __init__(self, E, omega_k=0.0, h0_km_s_mpc=None):
        super().__init__(dm=None, dh=None, e=E, h0_km_s_mpc=h0_km_s_mpc)
        self.omega_k = float(omega_k)

    def comoving_distance(self, z):
        """Line-of-sight comoving distance, integral_0^z dz'/E(z')."""
        z = _array(z)
        if np.any(z <= -1.0):
            raise ValueError("redshift must exceed -1")
        if np.any(z < 0.0):
            raise ValueError("negative redshifts are not supported")
        return integrate_from_zero(lambda u: np.exp(u) / _call(self._e, np.expm1(u)), np.log1p(z))

    def transverse_distance(self, z):
        distance = self.comoving_distance(z)
        if self.omega_k > 0.0:
            root = math.sqrt(self.omega_k)
            return np.sinh(root * distance) / root
        if self.omega_k < 0.0:
            root = math.sqrt(-self.omega_k)
            return np.sin(root * distance) / root
        return distance

    def hubble_distance(self, z):
        return 1.0 / self.expansion_rate(z)

    def lookback_time(self, z):
        """integral_0^z dz' / [(1+z') E(z')], in units of 1/H0."""
        return integrate_from_zero(lambda u: 1.0 / _call(self._e, np.expm1(u)), np.log1p(_array(z)))


# ---- answering the suite's observables --------------------------------------------------------

def answer_distance_modulus(model, inputs):
    """cosmo.distance_modulus: mu_mag = 5 log10(d_L) + constant; the evals profile the constant."""
    return {"mu_mag": model.distance_modulus(inputs["z_cmb"], inputs.get("z_hel"))}


def answer_bao(model, inputs, ruler=1.0):
    """cosmo.bao: the requested distances over the ruler; the evals profile one common factor."""
    return {"distance_over_rd": model.bao(inputs["z_eff"], inputs["quantity"], ruler)}


def answer_hubble_rate(model, inputs, h0=None):
    """cosmo.hubble_rate: H(z) in km/s/Mpc.  Absolute: the theory has to say what H0 is."""
    return {"H_km_s_Mpc": model.hubble_rate(inputs["z"], h0)}


def register(factory, observables=OBSERVABLES):
    """Register the cosmology observables with pe_theory for the model built by factory(ctx).

    The factory is called per question so that it can read ctx.parameters and
    ctx.constants.  cosmo.hubble_rate abstains when the model carries no H0.
    """
    from pe_theory import Abstain, observable

    def distance_modulus(inputs, ctx):
        return answer_distance_modulus(factory(ctx), inputs)

    def bao(inputs, ctx):
        return answer_bao(factory(ctx), inputs)

    def hubble_rate(inputs, ctx):
        model = factory(ctx)
        if getattr(model, "h0_km_s_mpc", None) is None:
            raise Abstain("the theory does not state a value of H0")
        try:
            return answer_hubble_rate(model, inputs)
        except NotImplementedError as reason:
            raise Abstain(str(reason)) from None

    handlers = {"cosmo.distance_modulus": distance_modulus, "cosmo.bao": bao, "cosmo.hubble_rate": hubble_rate}
    for name in observables:
        observable(name)(handlers[name])
