"""Four gamma-ray bursts; two lag coefficients each.  Off-grid probes at other redshifts."""


def build(ctx):
    shared = ctx.pack_module()
    data = shared.load(ctx, "vasileiou2013")
    cosmology = data["cosmology"]
    cases = []
    for row in shared.grb_lags(ctx):
        cases.append({
            "id": row["name"],
            "inputs": {"redshift": row["redshift"], "kappa_1": row["kappa_1"], "kappa_2": row["kappa_2"],
                       "hubble_constant_km_s_mpc": row["hubble"]},
            "targets": {"lag_linear_s_per_gev": row["tau_1"], "lag_quadratic_s_per_gev2": row["tau_2"]},
            "sigma": {"lag_linear_s_per_gev": row["sigma_1"], "lag_quadratic_s_per_gev2": row["sigma_2"]},
            "meta": {"interval_90_linear": row["interval_1"], "interval_90_quadratic": row["interval_2"]},
        })
    probes = []
    for redshift in (0.5, 3.0, 8.0):
        probes.append({"inputs": {
            "redshift": redshift,
            "kappa_1": round(shared.kappa(redshift, 1, cosmology["omega_m"], cosmology["omega_lambda"]), 3),
            "kappa_2": round(shared.kappa(redshift, 2, cosmology["omega_m"], cosmology["omega_lambda"]), 3),
            "hubble_constant_km_s_mpc": cosmology["hubble_constant_km_s_mpc"]}})
    return {"cases": cases, "probe_inputs": probes}
