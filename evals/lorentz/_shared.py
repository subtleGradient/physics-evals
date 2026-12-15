"""Shared reductions for the Lorentz pack.

Everything here turns published numbers (data/lorentz-tests/*.yaml) into the one
quantity each eval scores.  Conventions, once:

frame     Sun-centred celestial equatorial frame: X to the vernal equinox
          (right ascension 0), Z to the celestial north pole.
lab       colatitude chi, sidereal angle a (a = 0 when local east is +Y):
          up = (sin chi cos a, sin chi sin a, cos chi), east = (-sin a, cos a, 0),
          north = (-cos chi cos a, -cos chi sin a, sin chi).
A         the dimensionless anisotropy coefficient of a preferred-frame effect,
          defined by  [c2(perp) - c2(par)] / c = A (v/c)^2  for the two-way speed of
          light measured against a solid length standard moving at v through the
          frame.  Special relativity: A = 0.  Rigid ether (no contraction): A = +1/2.
          If matter obeys Lorentz invariance with limiting speed r c (r = 1 + kappa_tr
          in the language of the Standard-Model Extension): A = (1 - 1/r^2)/2.
K         the symmetric traceless tensor kappa_e- of the photon sector in the lab:
          a cavity along the unit vector p has  d(nu)/nu = (1/2) p.K.p ,  so a
          preferred-frame effect is  K = -2 A (b b^T - |b|^2/3),  b = v/c.
c_jk      the electron tensor (sector-combined c + k/2):  dH = -c_jk p_j p_k / m, so
          c_jk = -(e/2) (b_j b_k - ...)/|b|^2 where e is the fractional excess of the
          kinetic energy for momentum along v over momentum across v.
"""
import datetime
import math

import numpy as np
import yaml

SOURCE = "lorentz-tests"
C_KMS = 299792.458                       # exact (SI)
SIDEREAL_DAY_S = 23.93 * 3600.0          # as printed in 1002.1284 p.3 and 1412.2194 p.5
HARMONICS = ("0", "s1", "c1", "s2", "c2")


def load(ctx, name):
    return yaml.safe_load(ctx.data(f"{SOURCE}/{name}.yaml").read_text(encoding="utf-8"))


# ---------------------------------------------------------------- geometry

def unit(ra_deg, dec_deg):
    ra, dec = math.radians(ra_deg), math.radians(dec_deg)
    return np.array([math.cos(dec) * math.cos(ra), math.cos(dec) * math.sin(ra), math.sin(dec)])


def ecliptic_basis(obliquity_deg):
    """(a, b, e): a, b span the ecliptic plane, e is the ecliptic north pole."""
    eta = math.radians(obliquity_deg)
    a = np.array([1.0, 0.0, 0.0])
    b = np.array([0.0, math.cos(eta), math.sin(eta)])
    e = np.array([0.0, -math.sin(eta), math.cos(eta)])
    return a, b, e


def lab_axes(colatitude_deg, angle):
    chi = math.radians(colatitude_deg)
    east = np.array([-math.sin(angle), math.cos(angle), 0.0])
    north = np.array([-math.cos(chi) * math.cos(angle), -math.cos(chi) * math.sin(angle), math.sin(chi)])
    return north, east


def traceless(matrix):
    matrix = np.asarray(matrix, dtype=float)
    return matrix - np.eye(3) * np.trace(matrix) / 3.0


def earth_velocity_kms(year, month, day, hour=0.0):
    """Barycentric velocity of the Earth in equatorial axes (km/s), from the analytic ephemeris
    in ERFA (epv00, Simon et al.); good to a few mm/s, no data files needed."""
    import erfa
    moment = datetime.datetime(year, month, day) + datetime.timedelta(hours=hour)
    days = (moment - datetime.datetime(2000, 1, 1, 12)).total_seconds() / 86400.0
    _, barycentric = erfa.epv00(2451545.0, days)
    au_km = 149597870.7                  # exact (IAU 2012)
    return np.asarray(barycentric[1], dtype=float) * au_km / 86400.0


def earth_rotation_speed_kms(colatitude_deg):
    from astropy.constants import R_earth      # IAU 2015 nominal equatorial radius
    return 2.0 * math.pi * R_earth.to_value("km") / SIDEREAL_DAY_S * math.sin(math.radians(colatitude_deg))


# ------------------------------------------------- rotating-cavity amplitudes

def cavity_pattern(matrix, colatitude_deg):
    """The ten sidereal amplitudes (C0, Cs1, Cc1, Cs2, Cc2, S0, Ss1, Sc1, Ss2, Sc2) of the beat
    signal at twice the turntable frequency, for unit coefficient P and velocity tensor
    M = v v^T/c^2 fixed in the sidereal frame:

        C(a) = -(1/2) (n.M.n - e.M.e),   S(a) = + n.M.e

    expanded as X0 + Xs1 sin a + Xc1 cos a + Xs2 sin 2a + Xc2 cos 2a.  Derived from
    d(nu)/nu = -P p.M.p for a horizontal cavity axis p; the sign of S (the sense of rotation)
    is the one that reproduces Table II of 1002.1284 for K = -2 P M.  See check_table_iii for
    the comparison with the printed Table III."""
    angles = np.linspace(0.0, 2.0 * math.pi, 16, endpoint=False)
    design = np.column_stack([np.ones_like(angles), np.sin(angles), np.cos(angles), np.sin(2 * angles), np.cos(2 * angles)])
    c_values, s_values = [], []
    for angle in angles:
        north, east = lab_axes(colatitude_deg, angle)
        c_values.append(-0.5 * (north @ matrix @ north - east @ matrix @ east))
        s_values.append(north @ matrix @ east)
    c_coefficients = np.linalg.lstsq(design, np.array(c_values), rcond=None)[0]
    s_coefficients = np.linalg.lstsq(design, np.array(s_values), rcond=None)[0]
    return np.concatenate([c_coefficients, s_coefficients])


def table_iii(ra_deg, dec_deg, colatitude_deg):
    """The expressions printed in Table III of 1002.1284 for unit (beta+delta-1/2) v^2/c^2."""
    psi, phi, chi = (math.radians(value) for value in (ra_deg, dec_deg, colatitude_deg))
    g0 = 0.25 * math.sin(chi) ** 2
    g1 = 0.5 * math.sin(chi) * math.cos(chi)
    g2 = 0.25 * (1.0 + math.cos(chi) ** 2)
    g3 = -0.5 * math.sin(chi)
    g4 = 0.5 * math.cos(chi)
    c0 = 0.5 * g0 * (-1.0 + 3.0 * math.cos(2 * phi))
    cs1 = -g1 * math.sin(psi) * math.sin(2 * phi)
    cc1 = -g1 * math.cos(psi) * math.sin(2 * phi)
    cs2 = -g2 * math.sin(2 * psi) * math.cos(phi) ** 2
    cc2 = -g2 * math.cos(2 * psi) * math.cos(phi) ** 2
    return np.array([c0, cs1, cc1, cs2, cc2, 0.0, g3 / g1 * cc1, -g3 / g1 * cs1, -g4 / g2 * cc2, g4 / g2 * cs2])


def check_table_iii():
    """Compare cavity_pattern with the printed Table III over a grid of directions and latitudes.

    Returns (largest difference with the table as printed, largest difference with the table
    evaluated at the opposite declination).  The second is zero to rounding: the printed table
    agrees with the geometry in the six amplitudes that are even in declination (C0, Cs2, Cc2,
    S0, Ss2, Sc2) and has the opposite sign in the four that are odd (Cs1, Cc1, Ss1, Sc1)."""
    as_printed = mirrored = 0.0
    for ra in (0.0, 40.0, 100.0, 168.0, 250.0, 333.0):
        for dec in (-60.0, -7.0, 0.0, 25.0, 66.0):
            for chi in (20.0, 37.0, 52.0):
                direction = unit(ra, dec)
                ours = cavity_pattern(np.outer(direction, direction), chi)
                as_printed = max(as_printed, float(np.max(np.abs(ours - table_iii(ra, dec, chi)))))
                mirrored = max(mirrored, float(np.max(np.abs(ours - table_iii(ra, -dec, chi)))))
    return as_printed, mirrored


def herrmann_amplitudes(data):
    table = data["modulation_amplitudes_1e-18"]
    names = [prefix + suffix for prefix in ("C", "S") for suffix in HARMONICS]
    values = np.array([table[name][0] for name in names]) * 1e-18
    sigmas = np.array([table[name][1] for name in names]) * 1e-18
    return names, values, sigmas


def weighted_fit(design, values, sigmas):
    """Generalized least squares with diagonal errors: (coefficients, covariance, chi2)."""
    design = np.atleast_2d(design)
    weights = 1.0 / sigmas ** 2
    normal = design.T @ (design * weights[:, None])
    covariance = np.linalg.inv(normal)
    coefficients = covariance @ (design.T @ (weights * values))
    chi2 = float(np.sum(weights * (values - design @ coefficients) ** 2))
    return coefficients, covariance, chi2


# Sign of the Robertson-Mansouri-Sexl parameter.  1002.1284 calls the fitted combination
# (beta + delta - 1/2) and states that it vanishes for Lorentz transformations; for the Galilean
# transformation (no contraction, beta = delta = 0) it equals -1/2, while the rigid ether has
# A = +1/2 in our definition.  We therefore take A = -(beta + delta - 1/2).  The other reading of
# the paper (its formula dc/c = (beta + delta - 1/2) v^2/c^2 sin^2 theta taken literally) gives
# the opposite sign.  The data are within one sigma of zero, so the choice does not change
# chi-squared of an exact null and changes that of any other prediction by at most the
# published central value.
RMS_SIGN = -1.0


def herrmann_cmb(ctx):
    """Published Robertson-Mansouri-Sexl fit: A and its error for the CMB frame."""
    data = load(ctx, "herrmann2009")
    fit = data["rms_fit"]
    return {"A": RMS_SIGN * fit["value"], "sigma_A": fit["sigma"], "speed_kms": fit["sun_speed_cmb_kms"],
            "how": "published fit, 1002.1284 Sec. II B"}


def herrmann_cmb_refit(ctx, ra_deg=None, printed_table=False):
    """Our fit of the ten published year-mean amplitudes to a constant CMB-velocity pattern, in
    the paper's sign convention for the parameter.  A cross-check of the amplitude model against
    the published fit (which also used the annual terms); not scored."""
    data = load(ctx, "herrmann2009")
    fit = data["rms_fit"]
    _, values, sigmas = herrmann_amplitudes(data)
    ra = fit["apex_right_ascension_deg"] if ra_deg is None else ra_deg
    dec, chi = fit["apex_declination_deg"], data["experiment"]["colatitude_deg"]
    beta = fit["sun_speed_cmb_kms"] / C_KMS
    direction = unit(ra, dec)
    pattern = (table_iii(ra, dec, chi) if printed_table else cavity_pattern(np.outer(direction, direction), chi)) * beta ** 2
    coefficients, covariance, chi2 = weighted_fit(pattern[:, None], values, sigmas)
    return {"P": float(coefficients[0]), "sigma_P": float(math.sqrt(covariance[0, 0])), "chi2": chi2, "dof": 9}


def herrmann_sun(ctx, orbital_beta, obliquity_deg):
    """A for an ether at rest in the solar system, from the ten year-mean amplitudes.  Not scored
    (the published kappa_tr of 1412.6954 answers the same question twelve times more precisely
    and without our reduction); kept as a vacuum-cavity cross-check.

    v v^T of the orbital velocity has a constant part (beta^2/2)(1 - e e^T) and two parts that
    oscillate twice a year.  The 64 days of data are spread unevenly over 13 months and their
    dates are not published, so the mean of the oscillating parts over the data is unknown: both
    are fitted as free nuisance patterns and A is read from the constant part only."""
    data = load(ctx, "herrmann2009")
    _, values, sigmas = herrmann_amplitudes(data)
    chi = data["experiment"]["colatitude_deg"]
    a, b, e = ecliptic_basis(obliquity_deg)
    scale = orbital_beta ** 2 / 2.0
    constant = cavity_pattern(scale * (np.eye(3) - np.outer(e, e)), chi)
    cos2 = cavity_pattern(scale * (np.outer(a, a) - np.outer(b, b)), chi)
    sin2 = cavity_pattern(scale * (np.outer(a, b) + np.outer(b, a)), chi)
    coefficients, covariance, chi2 = weighted_fit(np.column_stack([constant, cos2, sin2]), values, sigmas)
    return {"A": RMS_SIGN * float(coefficients[0]), "sigma_A": float(math.sqrt(covariance[0, 0])),
            "chi2": chi2, "dof": 7, "speed_kms": orbital_beta * C_KMS}


def herrmann_earth(ctx):
    """A for an ether carried along with the Earth's centre but not with its rotation.  The lab
    moves east at the rotation speed v_r, so M = (v_r/c)^2 e e^T is fixed in the lab:
    C = +(P/2)(v_r/c)^2 at all times, S = 0.  Only the year-mean C0 responds."""
    data = load(ctx, "herrmann2009")
    amplitude, sigma = data["modulation_amplitudes_1e-18"]["C0"]
    speed = earth_rotation_speed_kms(data["experiment"]["colatitude_deg"])
    response = 0.5 * (speed / C_KMS) ** 2
    return {"A": float(RMS_SIGN * amplitude * 1e-18 / response), "sigma_A": float(sigma * 1e-18 / response), "speed_kms": float(speed),
            "how": "year-mean amplitude C0 of 1002.1284 Fig. 4, C0 = (P/2)(v/c)^2"}


# ------------------------------------------------------- tensor projections

KAPPA_COMPONENTS = ("XY", "XZ", "YZ", "XX-YY", "ZZ")


def tensor_components(matrix, names=KAPPA_COMPONENTS):
    index = {"X": 0, "Y": 1, "Z": 2}
    out = []
    for name in names:
        if "-" in name:
            first, second = name.split("-")
            out.append(matrix[index[first[0]], index[first[1]]] - matrix[index[second[0]], index[second[1]]])
        else:
            out.append(matrix[index[name[0]], index[name[1]]])
    return np.array(out)


def project_kappa(table, scale, velocity_tensor):
    """A from published kappa_e- components (assumed uncorrelated): K = -2 A traceless(M)."""
    values = np.array([table[name][0] for name in KAPPA_COMPONENTS]) * scale
    sigmas = np.array([table[name][1] for name in KAPPA_COMPONENTS]) * scale
    pattern = -2.0 * tensor_components(traceless(velocity_tensor))
    coefficients, covariance, chi2 = weighted_fit(pattern[:, None], values, sigmas)
    return float(coefficients[0]), float(math.sqrt(covariance[0, 0])), chi2


def cmb_direction_scan(function, declination_deg, step_deg=2.0):
    """Value and error of a projection when the right ascension of the CMB apex is unknown.

    function(direction) -> (value, sigma).  Returns (mean value, sqrt(mean sigma^2 + variance of
    the value over right ascension), largest |value/sigma|)."""
    results = np.array([function(unit(ra, declination_deg)) for ra in np.arange(0.0, 360.0, step_deg)])
    values, sigmas = results[:, 0], results[:, 1]
    return float(values.mean()), float(math.sqrt(np.mean(sigmas ** 2) + values.var())), float(np.max(np.abs(values / sigmas)))


def nagel_cmb(ctx):
    """A for the CMB frame from the annual-mean kappa_e- of 1412.6954, right ascension of the apex unknown."""
    data = load(ctx, "nagel2015")
    reference = load(ctx, "herrmann2009")["rms_fit"]
    beta = reference["sun_speed_cmb_kms"] / C_KMS
    _, _, pole = ecliptic_basis(data["experiment"]["obliquity_deg"])
    orbital = data["experiment"]["earth_orbital_beta"] ** 2 / 2.0 * (np.eye(3) - np.outer(pole, pole))

    def at(direction):
        value, sigma, _ = project_kappa(data["kappa_e_minus_1e-18"], 1e-18, np.outer(direction, direction) * beta ** 2 + orbital)
        return value, sigma

    value, sigma, worst = cmb_direction_scan(at, reference["apex_declination_deg"])
    printed = at(unit(reference["apex_right_ascension_deg"], reference["apex_declination_deg"]))
    return {"A": value, "sigma_A": sigma, "speed_kms": reference["sun_speed_cmb_kms"], "max_abs_z_over_ra": worst,
            "at_printed_direction": printed,
            "how": "our projection of kappa_e- (1412.6954 Table 1) on the velocity tensor, apex right ascension marginalized"}


def nagel_sun(ctx):
    """A for the solar-system frame: the published kappa_tr (defined in that frame) is A itself."""
    data = load(ctx, "nagel2015")
    return {"A": data["kappa_tr_1e-10"]["value"] * 1e-10, "sigma_A": data["kappa_tr_1e-10"]["sigma"] * 1e-10,
            "speed_kms": data["experiment"]["earth_orbital_beta"] * C_KMS,
            "how": "published kappa_tr, 1412.6954 Table 1"}


# --------------------------------------------------------- electron sector

ELECTRON_COMPONENTS = ("XX-YY", "XY", "XZ", "YZ")


def project_electron(rows, velocity_tensor):
    """e = -2 C from published uncorrelated combinations of the electron tensor, for the model
    c_jk = C M_jk (M = v v^T/c^2; a trace does not enter the four measured components).

    rows: [{"coefficients": [cX-Y, cXY, cXZ, cYZ], "value", "sigma"}].  e |b|^2 is the fractional
    excess of kinetic energy for momentum along v over momentum across v.  Returns (e, sigma, chi2)."""
    pattern = tensor_components(velocity_tensor, ELECTRON_COMPONENTS)
    design = np.array([np.dot(row["coefficients"], pattern) for row in rows])
    values = np.array([row["value"] for row in rows])
    sigmas = np.array([row["sigma"] for row in rows])
    coefficients, covariance, chi2 = weighted_fit(design[:, None], values, sigmas)
    return -2.0 * float(coefficients[0]), 2.0 * float(math.sqrt(covariance[0, 0])), chi2


def cmb_reference(ctx):
    fit = load(ctx, "herrmann2009")["rms_fit"]
    return fit["sun_speed_cmb_kms"], fit["apex_right_ascension_deg"], fit["apex_declination_deg"]


def pruttivarasin(ctx, frame):
    """e for the Ca+ experiment of 19 April 2014.  frame 'sun': the lab velocity is the Earth's
    orbital velocity on that day.  frame 'cmb': that plus the Sun's velocity, apex right ascension
    unknown; e then multiplies (speed/c)^2 of the Sun's velocity, the declared input (the orbital
    velocity of the day is in the pattern).  The answer asked of a theory is e (speed/c)^2."""
    data = load(ctx, "pruttivarasin2015")
    year, month, day, hour = data["experiment"]["start_utc"]
    orbital = earth_velocity_kms(year, month, day, hour + data["experiment"]["duration_h"] / 2.0) / C_KMS
    rows = data["combinations"]["rows"]
    if frame == "sun":
        value, sigma, chi2 = project_electron(rows, np.outer(orbital, orbital))
        return {"e": value, "sigma_e": sigma, "chi2": chi2, "dof": len(rows) - 1, "speed_kms": float(np.linalg.norm(orbital) * C_KMS),
                "how": "our projection of the four combinations of 1412.2194 Table I on the orbital velocity of that day"}
    speed, ra, dec = cmb_reference(ctx)

    def at(direction):
        total = direction * speed / C_KMS + orbital
        value, sigma, _ = project_electron(rows, np.outer(total, total))
        return value, sigma

    value, sigma, worst = cmb_direction_scan(at, dec)
    return {"e": value, "sigma_e": sigma, "speed_kms": speed, "max_abs_z_over_ra": worst, "at_printed_direction": at(unit(ra, dec)),
            "how": "our projection of the four combinations of 1412.2194 Table I, apex right ascension marginalized"}


def sanner_cmb(ctx):
    """e for the Yb+ clock comparison (April-September 2017), CMB frame, apex right ascension unknown.
    Only the Sun's velocity enters: the cross term with the orbital velocity (up to 16% of the
    pattern, varying through the run) is neglected, as it is in the paper's own model, which takes
    c_MN constant in the Sun-centred frame."""
    data = load(ctx, "sanner2019")
    rows = data["combinations"]["rows"]
    speed, ra, dec = cmb_reference(ctx)

    def at(direction):
        value, sigma, _ = project_electron(rows, np.outer(direction, direction) * (speed / C_KMS) ** 2)
        return value, sigma

    value, sigma, worst = cmb_direction_scan(at, dec)
    return {"e": value, "sigma_e": sigma, "speed_kms": speed, "max_abs_z_over_ra": worst, "at_printed_direction": at(unit(ra, dec)),
            "how": "our projection of the four combinations of 1809.10742 Table 2, apex right ascension marginalized"}


# ------------------------------------------------------------ gamma-ray bursts

def hubble_time_s(hubble_constant_km_s_mpc):
    parsec_km = 648000.0 / math.pi * 149597870.7          # exact (IAU 2015)
    return 1.0e6 * parsec_km / hubble_constant_km_s_mpc


def kappa(redshift, order, omega_m, omega_lambda):
    """Eq. (4) of 1305.3463: integral of (1+z)^n / sqrt(Omega_L + Omega_M (1+z)^3) from 0 to z."""
    from scipy import integrate
    return float(integrate.quad(lambda z: (1.0 + z) ** order / math.sqrt(omega_lambda + omega_m * (1.0 + z) ** 3), 0.0, redshift)[0])


def lag_coefficient(order, kappa_n, energy_scale_gev, hubble_constant_km_s_mpc):
    """Eq. (3) of 1305.3463: |tau_n| = (1+n)/(2 H0) kappa_n / E_QG^n, in s/GeV^n."""
    return (1.0 + order) / 2.0 * hubble_time_s(hubble_constant_km_s_mpc) * kappa_n / energy_scale_gev ** order


ONE_SIDED_95 = 1.6448536269514722        # standard normal quantile of 0.95


def grb_lags(ctx):
    """Per burst: tau_1 and tau_2 with Gaussian errors, from the one-sided 95% limits on E_QG of
    1305.3463 Table V (source-intrinsic effects included, three methods averaged).

    The subluminal limit is an upper limit on tau, the superluminal one a lower limit; we take the
    interval between them as a central 90% interval of a Gaussian: centre = midpoint,
    sigma = half-width / 1.645.  This is our error model (see the eval README)."""
    data = load(ctx, "vasileiou2013")
    h0 = data["cosmology"]["hubble_constant_km_s_mpc"]
    units = {1: data["planck_energy_gev"], 2: 1.0e10}
    out = []
    for name, burst in data["bursts"].items():
        limits = data["limits_with_intrinsic_effects"][name]
        row = {"name": name, "redshift": burst["redshift"], "kappa_1": burst["kappa_1"], "kappa_2": burst["kappa_2"], "hubble": h0}
        for order in (1, 2):
            upper = lag_coefficient(order, burst[f"kappa_{order}"], limits[f"n{order}_subluminal"] * units[order], h0)
            lower = -lag_coefficient(order, burst[f"kappa_{order}"], limits[f"n{order}_superluminal"] * units[order], h0)
            row[f"tau_{order}"] = 0.5 * (upper + lower)
            row[f"sigma_{order}"] = 0.5 * (upper - lower) / ONE_SIDED_95
            row[f"interval_{order}"] = (lower, upper)
        out.append(row)
    return out


# ------------------------------------------------------------------ free fall

def element_means(ctx):
    """{symbol: (Z, mean N, mean atomic mass in u)} for natural isotopic composition, from the
    IAEA LiveChart ground-state table (abundances in percent, atomic masses in micro-u, AME2020)."""
    import csv
    sums = {}
    with open(ctx.data("iaea-livechart/ground_states_all_nuclides_incl_charge_radii.csv"), newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if not row["abundance"].strip():
                continue
            weight = float(row["abundance"])
            total = sums.setdefault(row["symbol"], [0.0, 0.0, 0.0, 0.0])
            total[0] += weight
            total[1] += weight * int(row["z"])
            total[2] += weight * int(row["n"])
            total[3] += weight * float(row["atomic_mass"]) * 1.0e-6
    return {symbol: (z / w, n / w, m / w) for symbol, (w, z, n, m) in sums.items()}


def alloy(composition, elements):
    """Mean Z, N and atomic mass per atom of an alloy given by mass fractions."""
    atoms = {symbol: fraction / elements[symbol][2] for symbol, fraction in composition.items()}
    total = sum(atoms.values())
    z = sum(count * elements[symbol][0] for symbol, count in atoms.items()) / total
    n = sum(count * elements[symbol][1] for symbol, count in atoms.items()) / total
    mass = sum(count * elements[symbol][2] for symbol, count in atoms.items()) / total
    return z, n, mass


# ------------------------------------------------ gravitational-wave polarizations

TENSORLESS = ("S", "V", "VS")            # scalar only, vector only, vector and scalar


def polarization_evidence(ctx):
    """Summed log10 Bayes factors against pure tensor (GWTC-5.0 = pre-O4a + O4a + O4b) and errors."""
    import json
    total, variance = {}, {}
    for chunk in ("pre_o4a", "o4a", "o4b"):
        data = json.loads(ctx.data(f"lvk-gwtc5-tgr-pol/{chunk}_pol_log_bayes_factor.json").read_text(encoding="utf-8"))
        for key, value in data["log_bayes_factor"].items():
            total[key] = total.get(key, 0.0) + value
            variance[key] = variance.get(key, 0.0) + data["log_bayes_factor_err"][key] ** 2
    return total, {key: math.sqrt(value) for key, value in variance.items()}

