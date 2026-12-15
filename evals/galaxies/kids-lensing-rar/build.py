"""One case: the weak-lensing radial acceleration relation of isolated KiDS-bright
galaxies in four stellar-mass bins (Brouwer et al. 2021, Fig. 9), inside the
radius where the authors consider the isolation of the lenses reliable."""
import math

import numpy as np

N_BINS, N_POINTS = 4, 15


def build(ctx):
    kids = ctx.pack_module("_kids")
    paper = kids.paper_values(ctx)
    g_bar, g_lens, log_mass, log_star = [], [], [], []
    for index in range(N_BINS):
        abscissa, esd, _ = kids.read_profile(ctx.data(f"kids-brouwer2021/Fig-9_RAR-KiDS-isolated_Massbin-{index + 1}.txt"))
        g_bar.append(abscissa)
        g_lens.append(kids.acceleration(esd))
        mass = paper["mean_log10_galaxy_mass_msun_per_bin"][index]
        log_mass.append(np.full(N_POINTS, mass))
        log_star.append(np.full(N_POINTS, kids.stellar_mass_from_galaxy_mass(mass, paper["cold_gas_fraction_relation"])))
    g_bar, g_lens, log_mass, log_star = (np.concatenate(part) for part in (g_bar, g_lens, log_mass, log_star))
    cov = kids.read_covariance(ctx.data("kids-brouwer2021/Fig-9_RAR-KiDS-isolated_Massbins_covmatrix.txt"), N_BINS, N_POINTS)
    cov = cov * (4.0 * kids.GM_SUN / kids.PC_M ** 2) ** 2

    # Keep the points between the authors' inner limit (30 kpc, inside which the baryons are not a point
    # mass) and the radius out to which their isolation criterion is reliable (0.3 Mpc).  The radius of a
    # point is sqrt(G M_gal / g_bar) for the mean galaxy mass of its bin.  The cut is on radius only,
    # never on the measured value.
    radius_mpc = np.sqrt(kids.GM_SUN * 10.0 ** log_mass / g_bar) / (1e6 * kids.PC_M)
    keep = (radius_mpc >= paper["inner_radius_mpc"]) & (radius_mpc <= paper["isolation_reliable_radius_mpc"])
    if np.any(g_lens[keep] <= 0):
        raise ValueError("a retained lensing point is not positive; the eval scores log residuals")
    g_bar, g_lens, log_mass, log_star, cov = g_bar[keep], g_lens[keep], log_mass[keep], log_star[keep], cov[np.ix_(keep, keep)]

    # Systematic stellar-mass scale, common to all lenses: the points move along the abscissa by
    # 'stellar_mass_systematic_dex'; seen from a relation of logarithmic slope s that is a vertical
    # shift of s times that.  s is the slope of the retained data themselves.
    slope = float(np.polyfit(np.log10(g_bar), np.log10(g_lens), 1)[0])
    common = slope * paper["stellar_mass_systematic_dex"] * math.log(10.0) * g_lens
    cov = cov + np.outer(common, common)
    return {"cases": [{
        "id": "kids-bright-isolated-massbins",
        "inputs": {
            "g_bar_m_s2": g_bar.tolist(),
            "baryonic_mass_msun": (10.0 ** log_mass).tolist(),
            "stellar_mass_msun": (10.0 ** log_star).tolist(),
            "redshift_lens": paper["mean_lens_redshift"],
        },
        "targets": {"g_lens_m_s2": g_lens.tolist()},
        "cov": {"g_lens_m_s2": cov.tolist()},
        "meta": {"points_per_mass_bin": [int((log_mass == value).sum()) for value in paper["mean_log10_galaxy_mass_msun_per_bin"]],
                 "slope_of_data": slope, "common_mode_dex": slope * paper["stellar_mass_systematic_dex"],
                 "radius_range_kpc": [float(np.sqrt(kids.GM_SUN * 10.0 ** log_mass / g_bar).min() / kids.PC_M / 1e3),
                                      float(np.sqrt(kids.GM_SUN * 10.0 ** log_mass / g_bar).max() / kids.PC_M / 1e3)]},
    }]}
