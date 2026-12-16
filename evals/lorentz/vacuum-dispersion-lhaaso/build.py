"""One gamma-ray burst seen at TeV energies; two lag coefficients.  Off-grid probes at other redshifts."""
import yaml

TWO_SIDED_95 = 1.959963984540054        # standard normal quantile of 0.975
METHOD = "ml_minos"                     # the only method of Table I printed with both a best fit and limits after bias subtraction


def load(ctx):
    return yaml.safe_load(ctx.data("lhaaso-grb221009a/liv.yaml").read_text(encoding="utf-8"))


def lag_per_unit_eta(ctx, data, order, redshift=None):
    """Eqs. (3)-(5) of 2402.06009: tau_n = Delta t / (E_h^n - E_l^n) for eta_n = 1, in s/GeV^n."""
    shared = ctx.pack_module()
    cosmology = data["cosmology"]
    z = data["redshift"] if redshift is None else redshift
    kappa = shared.kappa(z, order, cosmology["omega_m"], 1.0 - cosmology["omega_m"])
    hubble_time = shared.hubble_time_s(cosmology["hubble_constant_km_s_mpc"])
    planck = data["planck_energy_gev"]
    if order == 1:
        return kappa, kappa * hubble_time / planck
    return kappa, 1.5 * kappa * hubble_time / (data["eta_2_scale"] * planck ** 2)


def lags(ctx):
    """tau_1, tau_2 with Gaussian errors (error model ours, see eval.yaml): centre = best fit of the
    likelihood method, sigma = half the 95% interval / 1.96, the linear one enlarged by the larger of
    the two background-light systematics the paper quotes."""
    data = load(ctx)
    out = {"data": data}
    for order, name in ((1, "eta_1"), (2, "eta_2")):
        low, best, high = data["eta"][METHOD][name]
        sigma_eta = (high - low) / 2.0 / TWO_SIDED_95
        if order == 1:
            sigma_eta *= 1.0 + max(data["ebl_systematic"]["eta_1_limits_enlarged_by"].values())
        kappa, per_eta = lag_per_unit_eta(ctx, data, order)
        out[order] = {"kappa": kappa, "per_eta": per_eta, "eta": best, "sigma_eta": sigma_eta,
                      "tau": best * per_eta, "sigma": sigma_eta * per_eta}
    return out


def build(ctx):
    shared = ctx.pack_module()
    result = lags(ctx)
    data = result["data"]
    cosmology = data["cosmology"]
    case = {
        "id": data["burst"],
        "inputs": {"redshift": data["redshift"], "kappa_1": round(result[1]["kappa"], 4), "kappa_2": round(result[2]["kappa"], 4),
                   "hubble_constant_km_s_mpc": cosmology["hubble_constant_km_s_mpc"]},
        "targets": {"lag_linear_s_per_gev": result[1]["tau"], "lag_quadratic_s_per_gev2": result[2]["tau"]},
        "sigma": {"lag_linear_s_per_gev": result[1]["sigma"], "lag_quadratic_s_per_gev2": result[2]["sigma"]},
        "meta": {"eta_1": [result[1]["eta"], result[1]["sigma_eta"]], "eta_2": [result[2]["eta"], result[2]["sigma_eta"]],
                 "lag_per_unit_eta_1_s_per_gev": result[1]["per_eta"], "lag_per_unit_eta_2_s_per_gev2": result[2]["per_eta"],
                 "method": METHOD},
    }
    probes = []
    for redshift in (0.05, 0.5, 3.0):
        probes.append({"inputs": {
            "redshift": redshift,
            "kappa_1": round(shared.kappa(redshift, 1, cosmology["omega_m"], 1.0 - cosmology["omega_m"]), 4),
            "kappa_2": round(shared.kappa(redshift, 2, cosmology["omega_m"], 1.0 - cosmology["omega_m"]), 4),
            "hubble_constant_km_s_mpc": cosmology["hubble_constant_km_s_mpc"]}})
    return {"cases": [case], "probe_inputs": probes}
