"""One case: the 220 quasi-normal mode of the remnant of GW250114 (frequency and damping time, detector frame),
from the masses and spins of the inspiral.  Three binaries that were not observed are asked and not scored."""
import yaml

NINETY = 1.645     # half-width of a 90 % interval of a normal distribution, in sigma


def half(entry):
    return 0.5 * (entry[1] + entry[2]) / NINETY


def build(ctx):
    data = yaml.safe_load(ctx.data("lvk-gw250114/gw250114.yaml").read_text(encoding="utf-8"))
    ring, src = data["ringdown_220_reconstructed"], data["source_properties_nrsur7dq4"]
    inputs = {
        "detector_frame_total_mass_msun": src["detector_frame_total_mass_msun"][0],
        "mass_ratio": src["secondary_mass_msun"][0] / src["primary_mass_msun"][0],
        "chi_eff": src["chi_eff"][0],
        "chi_p": src["chi_p"][0],
    }
    case = {
        "id": "gw250114",
        "inputs": inputs,
        "targets": {"f220_hz": ring["f220_hz"][0], "tau220_ms": ring["tau220_ms"][0]},
        "sigma": {"f220_hz": half(ring["f220_hz"]), "tau220_ms": half(ring["tau220_ms"])},
        "meta": {"f440_hz": ring["f440_hz"], "tau440_ms": ring["tau440_ms"],
                 "detector_frame_final_mass_msun": src["detector_frame_final_mass_msun"],
                 "final_spin": src["final_spin"],
                 "fractional_deviations_220": data["fractional_deviations_220"]},
    }
    probes = []
    for mass, q, chi in [(30.0, 0.5, 0.0), (150.0, 0.9, 0.0), (60.0, 1.0, 0.5)]:
        probes.append({"inputs": {"detector_frame_total_mass_msun": mass, "mass_ratio": q, "chi_eff": chi, "chi_p": 0.0},
                       "n": {"f220_hz": 1, "tau220_ms": 1}})
    return {"cases": [case], "probe_inputs": probes}
