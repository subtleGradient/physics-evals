"""The table of art. 787 of Maxwell's Treatise: three electrical determinations of the ratio of the units
against three optical determinations of the velocity of light.

One case.  The input is the array of the three electrical ratios (a velocity, measured with condensers,
electrometers, galvanometers and resistance coils); the question is the velocity of light in air that
goes with each.  The target, the same for all three, is the mean of the three optical determinations.
No errors are printed; the covariance is built from the scatter of the printed values (README):

    variance of one electrical determination  = sample variance of the three ratios      (diagonal)
    variance of the optical mean              = sample variance of the three speeds / 3  (common to all)
"""
import yaml

OPTICAL = ("treatise_light_fizeau", "treatise_light_aberration", "treatise_light_foucault")
ELECTRICAL = ("treatise_ratio_weber", "treatise_ratio_maxwell", "treatise_ratio_thomson")
# Questions with no measured answer (ratios in m/s).  Round numbers, not data.
OFF_GRID = [[1.0e8], [3.0e8, 5.0e8], [2.0e6, 4.0e7, 9.0e9]]


def sample_variance(values):
    centre = sum(values) / len(values)
    return sum((value - centre) ** 2 for value in values) / (len(values) - 1)


def build(ctx):
    spec = yaml.safe_load(ctx.data("hist-maxwell/units_and_light.yaml").read_text(encoding="utf-8"))
    typed = {entry["id"]: entry["value"] for source in spec["sources"] for entry in source["numbers"]}
    optical = [float(typed[name]) for name in OPTICAL]
    electrical = [float(typed[name]) for name in ELECTRICAL]
    light = sum(optical) / len(optical)
    electrical_variance = sample_variance(electrical)
    mean_variance = sample_variance(optical) / len(optical)
    n = len(electrical)
    cov = [[mean_variance + (electrical_variance if i == j else 0.0) for j in range(n)] for i in range(n)]
    case = {
        "id": "treatise-art-787",
        "inputs": {"units_ratio_m_s": electrical},
        "targets": {"light_speed_m_s": [light] * n},
        "cov": {"light_speed_m_s": cov},
        "meta": {"electrical": dict(zip(("Weber and Kohlrausch", "Maxwell", "W. Thomson"), electrical)),
                 "optical": dict(zip(("Fizeau", "aberration and solar parallax", "Foucault"), optical)),
                 "optical_mean": light, "sd_one_optical": sample_variance(optical) ** 0.5,
                 "sd_one_electrical": electrical_variance ** 0.5,
                 "dynamical_theory_1865": {key: value for key, value in typed.items() if key.startswith("dynamical_")}},
    }
    probes = [{"inputs": {"units_ratio_m_s": ratios}, "n": {"light_speed_m_s": len(ratios)}} for ratios in OFF_GRID]
    return {"cases": [case], "probe_inputs": probes}
