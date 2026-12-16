"""One case: the three series of Michelson and Morley's repetition of Fizeau's experiment (1886).

The target of each series is the paper's published drag coefficient, x = 0.434, scaled by the ratio of
the series' mean double displacement (as the paper prints it, reduced to a 10 m tube and 1 m/s) to the
final weighted displacement from which the authors computed 0.434.  The authors' formula is therefore
used only through their own result.  (Recomputing x from the printed constants gives 0.442 once the
wavelength is read in millimetres; the difference, 1.8 %, is in the case meta and inside the error.)

Error model (stated in eval.yaml before any theory was run): the paper's "possible error" of its final
x, common to the three series, plus the scatter of the three series about their mean as the
independent error of one series.
"""
import statistics

MM_PER_M = 1000.0
CM_PER_M = 100.0


def build(ctx):
    data = ctx.pack_module().load(ctx, "fizeau_michelson_morley_1886")
    assert data["wavelength"]["unit_used"] == "mm"
    wavelength_m = data["wavelength"]["value"] / MM_PER_M
    light_speed_m_s = data["light_speed_cm_s"]["value"] / CM_PER_M
    index_squared = data["index_squared"]["value"]
    reduced = data["reduced_double_displacement"]
    final = data["final_double_displacement"]["value"]
    published = data["published_result"]["x"]["value"]
    to = reduced["reduced_to"]

    targets = [published * value / final for value in reduced["values"]]
    common = data["published_result"]["possible_error"]["value"]
    scatter = statistics.stdev(targets)
    cov = [[common ** 2 + (scatter ** 2 if i == j else 0.0) for j in range(len(targets))] for i in range(len(targets))]
    recomputed = wavelength_m * light_speed_m_s * final / (4.0 * to["tube_length_m"] * index_squared * to["water_speed_m_s"])
    return {"cases": [{
        "id": "michelson-morley-1886-water",
        "inputs": {
            "refractive_index_squared": index_squared,
            "medium_speed_m_s": [series["water_speed_m_s"]["value"] for series in data["series"]],
            "wavelength_m": wavelength_m,
        },
        "targets": {"drag_coefficient": targets},
        "cov": {"drag_coefficient": cov},
        "meta": {"series": [series["id"] for series in data["series"]],
                 "tube_length_m": [series["tube_length_m"]["value"] for series in data["series"]],
                 "observations": [series["observations"] for series in data["series"]],
                 "x_published": published, "x_recomputed_from_printed_constants": recomputed,
                 "fresnel_printed": data["published_result"]["fresnel"]["value"],
                 "series_scatter": scatter, "common_error": common},
    }]}
