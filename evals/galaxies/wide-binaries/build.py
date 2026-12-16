"""Two cases, one per published analysis of Gaia DR3 wide binaries.  They disagree; the eval is a record."""
import yaml

KPC_M = 3.0856775814913673e19          # as in evals/galaxies/_shared.py
OFF_GRID = [0.5e-10, 1.0e-9]           # unscored external accelerations, m/s^2


def build(ctx):
    doc = yaml.safe_load(ctx.data("modified-gravity-tests/wide_binaries.yaml").read_text(encoding="utf-8"))
    chae = {name: entry["value"] for name, entry in doc["chae2023"]["numbers"].items()}
    banik = {name: entry["value"] for name, entry in doc["banik2024"]["numbers"].items()}

    # Banik et al.: alpha_grav -> enhancement of the radial gravity, by the paper's Eq. (39).
    slope = banik["sqrt_eta_minus_1_per_alpha"]
    assert abs((1.0 + slope) ** 2 / banik["eta_qumond_simple"] - 1.0) < 2.0e-3          # Eq. (39) against Table 4
    alpha = banik["alpha_grav"]
    alpha_sigma = 0.5 * (banik["alpha_grav_plus"] + banik["alpha_grav_minus"])
    eta = (1.0 + slope * alpha) ** 2
    eta_sigma = 2.0 * (1.0 + slope * alpha) * slope * alpha_sigma
    external_banik = (banik["galactic_rotation_kms"] * 1.0e3) ** 2 / (banik["galactocentric_distance_kpc"] * KPC_M)
    assert abs(external_banik / (banik["external_field_in_a0"] * banik["a0_m_s2"]) - 1.0) < 2.0e-3

    # Chae: 10^(sqrt(2) delta) is printed with its error.
    assert abs(10.0 ** (2.0 ** 0.5 * chae["anomaly_delta"]) / chae["acceleration_ratio"] - 1.0) < 0.01

    rows = [
        ("chae-2023", chae["external_acceleration_m_s2"], chae["separation_max_kau"], chae["acceleration_ratio"],
         chae["acceleration_ratio_sigma"], {"newtonian_acceleration_m_s2": 10.0 ** chae["log10_newtonian_acceleration"]}),
        ("banik-2024", external_banik, banik["separation_max_kau"], eta, eta_sigma, {"alpha_grav": alpha, "alpha_grav_sigma": alpha_sigma}),
    ]
    cases = [{
        "id": case_id,
        "inputs": {"external_acceleration_m_s2": external, "separation_max_kau": float(widest)},
        "targets": {"gravity_boost": value},
        "sigma": {"gravity_boost": sigma},
        "meta": meta,
    } for case_id, external, widest, value, sigma, meta in rows]
    probes = [{"inputs": {"external_acceleration_m_s2": g, "separation_max_kau": float(banik["separation_max_kau"])},
               "n": {"gravity_boost": 1}} for g in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
