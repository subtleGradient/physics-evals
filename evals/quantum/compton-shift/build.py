"""Four cases from Compton (1923): the molybdenum K-alpha line scattered by graphite at 90 degrees, and the
gamma rays of radium C scattered at 45, 90 and 135 degrees (wave-lengths inferred from absorption in lead)."""
import yaml

ANGSTROM = 1.0e-10
# The paper prints no uncertainty.  The error model below was written down before any theory was run
# (README, "Error model") and is the reason the eval is not counted.
XRAY_SIGMA_ANGSTROM = 0.003          # on the shift of the spectrometer line
GAMMA_SIGMA_FRACTION = 0.15          # of the scattered wave-length inferred from an absorption coefficient
OFF_GRID = [(0.708, 30.0), (0.708, 150.0), (0.022, 60.0), (0.5, 120.0), (0.1, 10.0)]


def build(ctx):
    data = yaml.safe_load(ctx.data("quantum-lab/compton1923.yaml").read_text(encoding="utf-8"))
    xray, gamma = data["molybdenum_k_alpha_on_graphite"], data["gamma_rays_of_radium_c"]
    primary = xray["primary_wavelength_angstrom"]["value"]
    shift = xray["scattered_wavelength_angstrom"]["value"] - primary
    assert abs(shift - xray["shift_angstrom"]["value"]) < 1e-9
    cases = [{
        "id": "mo-k-alpha-graphite-90deg",
        "inputs": {"incident_wavelength_m": primary * ANGSTROM, "scattering_angle_deg": float(xray["scattering_angle_deg"]["value"])},
        "targets": {"wavelength_shift_m": shift * ANGSTROM},
        "sigma": {"wavelength_shift_m": XRAY_SIGMA_ANGSTROM * ANGSTROM},
        "meta": {"method": "calcite spectrometer, position of the K-alpha line in the primary and in the scattered beam",
                 "compton_calculated_shift_angstrom": xray["shift_theory_printed_angstrom"]["value"]},
    }]
    gamma_primary = gamma["primary_wavelength_angstrom"]["value"]
    for row in gamma["rows"]:
        observed = row["observed_angstrom"]["value"]
        cases.append({
            "id": f"radium-c-gamma-{row['angle_deg']}deg",
            "inputs": {"incident_wavelength_m": gamma_primary * ANGSTROM, "scattering_angle_deg": float(row["angle_deg"])},
            "targets": {"wavelength_shift_m": (observed - gamma_primary) * ANGSTROM},
            "sigma": {"wavelength_shift_m": GAMMA_SIGMA_FRACTION * observed * ANGSTROM},
            "meta": {"method": "absorption coefficient in lead converted to a wave-length (Compton's extrapolation)",
                     "observed_wavelength_angstrom": observed, "compton_calculated_wavelength_angstrom": row["compton_calculated_angstrom"]},
        })
    probes = [{"inputs": {"incident_wavelength_m": wavelength * ANGSTROM, "scattering_angle_deg": angle}, "n": {"wavelength_shift_m": 1}}
              for wavelength, angle in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
