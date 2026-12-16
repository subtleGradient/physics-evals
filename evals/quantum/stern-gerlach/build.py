"""Gerlach and Stern (1922): the silver beam splits in two, and the deflection is that of one Bohr magneton within 10 per cent."""
import yaml

BEAM_COUNT_SIGMA = 0.25               # ours: an integer read off a photograph; 1 and 3 are each four sigma away
OFF_GRID = [{"orbital_l": 1.0, "spin_s": 0.5, "total_j": 1.5}, {"orbital_l": 1.0, "spin_s": 0.5, "total_j": 0.5},
            {"orbital_l": 0.0, "spin_s": 1.0, "total_j": 1.0}, {"orbital_l": 2.0, "spin_s": 0.5, "total_j": 2.5}]


def build(ctx):
    data = yaml.safe_load(ctx.data("quantum-lab/gerlach_stern1922.yaml").read_text(encoding="utf-8"))
    moment, splitting = data["moment"], data["splitting"]
    # The ground level of silver (one outer electron with no orbital angular momentum) is today's label of the
    # level, taken from Pakvasa's history of the experiment, not a result of Gerlach and Stern; see theory_laden.
    level = data["ground_level_of_silver"]
    GROUND_LEVEL = {"orbital_l": float(level["orbital_l"]["value"]), "spin_s": float(level["spin_s"]["value"]), "total_j": float(level["total_j"])}
    fraction = moment["error_limit_fraction"]["value"]
    cases = []
    for row in moment["rows"]:
        ratio = row["observed_mm"]["value"] / row["calculated_one_bohr_magneton_mm"]["value"]
        cases.append({
            "id": f"silver-photograph-{row['photograph']}",
            "inputs": dict(GROUND_LEVEL, photograph=row["photograph"]),
            "targets": {"repelled_beam_moment_bohr_magnetons": ratio},
            "sigma": {"repelled_beam_moment_bohr_magnetons": fraction * ratio},
            "meta": {"observed_mm": row["observed_mm"]["value"], "calculated_for_one_bohr_magneton_mm": row["calculated_one_bohr_magneton_mm"]["value"],
                     "distance_from_edge_mm": row["distance_from_edge_mm"]["value"]},
        })
    cases.append({
        "id": "silver-number-of-beams",
        "inputs": dict(GROUND_LEVEL, photograph="III (first note)"),
        "targets": {"number_of_beams": float(splitting["beams"]["value"])},
        "sigma": {"number_of_beams": BEAM_COUNT_SIGMA},
        "meta": {"printed": splitting["beams"]["printed"], "undeflected_atoms": splitting["undeflected"]["printed"]},
    })
    probes = [{"inputs": dict(level, photograph="none (off-grid question)"), "n": {"repelled_beam_moment_bohr_magnetons": 1, "number_of_beams": 1}} for level in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
