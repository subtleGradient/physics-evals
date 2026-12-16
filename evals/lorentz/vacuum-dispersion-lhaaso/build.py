"""One burst, two lag coefficients: GRB 221009A seen by LHAASO.  Off-grid probes at other redshifts."""
import yaml

TWO_SIDED_95 = 1.959964           # standard normal quantile of 0.975, the only number here not from the paper
BEST, LOW, HIGH = 4, 3, 5         # columns of Table I for the maximum-likelihood (MINOS) fit


def build(ctx):
    shared = ctx.pack_module()
    numbers = yaml.safe_load(ctx.data("modified-gravity-tests/lhaaso_grb221009a.yaml").read_text(encoding="utf-8"))["lhaaso2024"]["numbers"]
    value = {name: entry["value"] for name, entry in numbers.items()}
    omega_m, hubble, planck = value["omega_m"], value["hubble_constant_km_s_mpc"], value["planck_energy_gev"]
    redshift = value["redshift"]

    def kappas(z):
        return [shared.kappa(z, order, omega_m, 1.0 - omega_m) for order in (1, 2)]

    kappa_1, kappa_2 = kappas(redshift)
    # Lag per unit of the paper's dimensionless parameters (its Eq. 3 with Eqs. 4-5).
    per_eta = {1: shared.lag_coefficient(1, kappa_1, planck, hubble),
               2: shared.lag_coefficient(2, kappa_2, planck, hubble) / value["eta2_scale"]}
    # Check of the conversion against the limits on the energy scale that the paper prints.
    assert abs(planck / value["eta1_row"][HIGH] / (value["linear_limit_subluminal_1e20_gev"] * 1e20) - 1.0) < 0.05
    assert abs(planck * (value["eta2_scale"] / value["eta2_row"][HIGH]) ** 0.5 / (value["quadratic_limit_subluminal_1e11_gev"] * 1e11) - 1.0) < 0.05

    targets, sigma, meta = {}, {}, {}
    for order, row, name in ((1, value["eta1_row"], "lag_linear_s_per_gev"), (2, value["eta2_row"], "lag_quadratic_s_per_gev2")):
        targets[name] = row[BEST] * per_eta[order]
        sigma[name] = 0.5 * (row[HIGH] - row[LOW]) / TWO_SIDED_95 * per_eta[order]
        meta[f"eta_{order}"] = {"best_fit": row[BEST], "interval_95": [row[LOW], row[HIGH]], "lag_per_unit_eta": per_eta[order]}

    def inputs(z, k1, k2):
        return {"redshift": z, "kappa_1": k1, "kappa_2": k2, "hubble_constant_km_s_mpc": hubble}

    case = {"id": "grb221009a-lhaaso", "inputs": inputs(redshift, kappa_1, kappa_2), "targets": targets, "sigma": sigma, "meta": meta}
    probes = [{"inputs": inputs(z, *[round(k, 3) for k in kappas(z)])} for z in (0.5, 3.0, 8.0)]
    return {"cases": [case], "probe_inputs": probes}
