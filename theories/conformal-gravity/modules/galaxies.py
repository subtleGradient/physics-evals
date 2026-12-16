"""Mannheim's conformal (Weyl) gravity on galactic rotation curves.

Postulate: the gravitational action is the square of the Weyl tensor (fourth-order field
equations, no Einstein-Hilbert term, no dark matter).  The exact exterior solution of a static
point source (Mannheim and Kazanas 1989) has, besides the Newtonian 1/r potential, a potential that
grows linearly with distance:

    V*(r) = -beta* c^2 / r + gamma* c^2 r / 2            per solar mass.

Because the linear potential does not fall off, a galaxy also feels the rest of the universe.
Mannheim's treatment adds two universal terms, a linear one from the cosmological background
(gamma_0) and a quadratic one from inhomogeneities (kappa).  The rotation curve is then

    v^2(R) = v_N^2(R) + v_lin^2(R) + gamma_0 c^2 R / 2 - kappa c^2 R^2 .

What is computed here:

  v_N^2      the Newtonian speeds of gas, disk and bulge that the eval supplies (the beta* term;
             the fourth-order theory's Newtonian potential is read as the standard one);
  v_lin^2    the linear potential integrated over the visible matter:
               thin exponential disk of N solar masses and scale length R0 (closed form):
                   N gamma* c^2 R^2 / (2 R0) I1(R/2R0) K1(R/2R0)
               applied to the stellar disk (mass = mass-to-light ratio x disk luminosity, the
               scale length given by the eval) and to the gas (mass = helium factor x HI mass, an
               exponential disk with a declared multiple of the stellar scale length);
               bulge: treated as a point, N gamma* c^2 R / 2;
  the two universal terms as written.

The three constants gamma*, gamma_0, kappa are the published values (Mannheim and O'Brien 2011,
2012), fitted by those authors to 111 galaxies; they are declared in the manifest and were not
refitted here.  The closed form for the disk and the constants are typed from memory.
"""
import numpy as np
from pe_theory import observable
from scipy.optimize import minimize_scalar
from scipy.special import i1e, k1e

SOLAR_LUMINOSITIES_PER_UNIT = 1e9           # the eval gives luminosities and HI masses in units of 1e9


def kpc_m(ctx):
    return 1e3 * ctx.constants["pc"]


def newtonian_speed_squared(inputs, stellar_scale):
    """(km/s)^2, from the eval's Newtonian components (as theories/mond reads them)."""
    gas, disk, bulge = (np.asarray(inputs[key], dtype=float) for key in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    stars = inputs["upsilon_disk"] * disk * np.abs(disk) + inputs["upsilon_bulge"] * bulge * np.abs(bulge)
    return gas * np.abs(gas) + stellar_scale * stars


def disk_linear_term(radius_m, solar_masses, scale_length_m, ctx):
    """v^2 in (m/s)^2 from the linear potentials of a thin exponential disk."""
    x = radius_m / (2 * scale_length_m)
    # I1(x) K1(x) = i1e(x) k1e(x): the exponential scalings cancel.
    return solar_masses * ctx.parameters["gamma_star_per_m"] * ctx.constants["c"] ** 2 * radius_m ** 2 / (2 * scale_length_m) * i1e(x) * k1e(x)


def speed(inputs, ctx, stellar_scale=1.0):
    """Circular speed in km/s at the radii of 'inputs'."""
    p, c = ctx.parameters, ctx.constants["c"]
    radius = np.asarray(inputs["radius_kpc"], dtype=float) * kpc_m(ctx)
    scale_length = inputs["disk_scale_length_kpc"] * kpc_m(ctx)
    bulge_mass = stellar_scale * inputs["upsilon_bulge"] * inputs["bulge_luminosity_1e9lsun"] * SOLAR_LUMINOSITIES_PER_UNIT
    disk_mass = stellar_scale * inputs["upsilon_disk"] * (inputs["luminosity_1e9lsun"] - inputs["bulge_luminosity_1e9lsun"]) * SOLAR_LUMINOSITIES_PER_UNIT
    gas_mass = inputs["helium_factor"] * inputs["hi_mass_1e9msun"] * SOLAR_LUMINOSITIES_PER_UNIT
    linear = disk_linear_term(radius, disk_mass, scale_length, ctx) \
        + disk_linear_term(radius, gas_mass, p["gas_to_stellar_scale_length"] * scale_length, ctx) \
        + bulge_mass * p["gamma_star_per_m"] * c ** 2 * radius / 2
    universal = p["gamma_0_per_m"] * c ** 2 * radius / 2 - p["kappa_per_m2"] * c ** 2 * radius ** 2
    squared = newtonian_speed_squared(inputs, stellar_scale) * 1e6 + linear + universal
    return np.sqrt(np.maximum(squared, 1e6)) / 1e3            # token 1 km/s where the net pull is outward


@observable("galaxy.rotation_curve")
def rotation_curve(inputs, ctx):
    if not ctx.calibration:
        return {"v_circ_kms": speed(inputs, ctx)}
    # With calibration data: one number per galaxy, a common scale of the stellar mass-to-light
    # ratios, with the population-synthesis scatter as a prior (the treatment of theories/mond,
    # so that the two rows are comparable; Mannheim and O'Brien fit it freely).
    calibration = ctx.calibration
    target = np.asarray(calibration["targets"]["v_circ_kms"], dtype=float)
    sigma = np.asarray(calibration["sigma"]["v_circ_kms"], dtype=float)
    width = ctx.parameters["upsilon_scatter_dex"]

    def cost(log_scale):
        model = speed(calibration["inputs"], ctx, 10.0 ** log_scale)
        return float(np.sum(((model - target) / sigma) ** 2) + (log_scale / width) ** 2)

    best = minimize_scalar(cost, bounds=(-5.0 * width, 5.0 * width), method="bounded", options={"xatol": 1e-6})
    return {"v_circ_kms": speed(inputs, ctx, 10.0 ** best.x)}, {"fitted": 1}
