"""One case: the 15 points of the deprojected weak-lensing radial acceleration relation (Mistele et al. 2023, Table 1)."""
import math

import numpy as np
import yaml


def build(ctx):
    kids = ctx.pack_module("_kids")          # only for the constants GM_SUN and PC_M
    document = yaml.safe_load(ctx.data("mistele2023/paper_values.yaml").read_text(encoding="utf-8"))
    values, rows = document["values"], document["table1"]
    if len(rows) != 15:
        raise ValueError(f"expected the 15 rows of Table 1, found {len(rows)}")
    log_bar, log_obs, stat, sys = (np.array([row[key] for row in rows]) for key in ("log10_g_bar", "log10_g_obs", "stat_dex", "sys_dex"))

    # Error model, in dex: published statistical and systematic errors of each point, independent between
    # points (their covariance is not published), plus the authors' fixed 0.1 dex from the stellar-mass scale
    # as ONE mode common to all points.
    common = values["stellar_mass_systematic_on_g_obs_dex"]["value"]
    cov_log = np.diag(stat ** 2 + sys ** 2) + common ** 2 * np.ones((len(rows), len(rows)))
    g_obs = 10.0 ** log_obs
    jacobian = g_obs * math.log(10.0)

    limits = values["isolation_reliable_log10_g_bar"]["value"]
    mass = values["typical_lens_baryonic_mass_msun"]["value"]
    radius_kpc = np.sqrt(kids.GM_SUN * mass / 10.0 ** log_bar) / kids.PC_M / 1e3
    return {"cases": [{
        "id": "kids-isolated-deprojected",
        "inputs": {"g_bar_m_s2": (10.0 ** log_bar).tolist()},
        "targets": {"g_obs_m_s2": g_obs.tolist()},
        "cov": {"g_obs_m_s2": (cov_log * np.outer(jacobian, jacobian)).tolist()},
        "meta": {"log10_g_bar": log_bar.tolist(), "statistical_dex": stat.tolist(), "systematic_dex": sys.tolist(),
                 "common_mode_dex": common,
                 "indicative_radius_kpc_for_5e10_msun": [round(float(r)) for r in radius_kpc],
                 "points_where_isolation_is_in_doubt": int((log_bar < limits["all_lenses"]).sum()),
                 "points_where_isolation_is_in_doubt_for_late_types_too": int((log_bar < limits["late_types"]).sum())},
    }]}
