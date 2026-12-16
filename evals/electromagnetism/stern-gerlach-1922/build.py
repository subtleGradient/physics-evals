"""Two cases from Gerlach and Stern's 1922 papers on a beam of silver atoms in an inhomogeneous magnetic field.

  components   into how many separate beams the beam splits (2; no undeflected atoms detectable)
  moment       the magnetic moment of the atom along the field, in Bohr magnetons, from the two
               measured exposures: observed over calculated deflection, the calculation being for
               one Bohr magneton

Error model (fixed before any theory was run, see README):
  components   a count scored as a number with a conventional sigma of 0.25 (one beam more or fewer costs 16)
  moment       the authors' "error limit of about 10 percent" as one standard deviation common to both
               exposures, plus half a unit of the last full printed figure of the observed deflection
               (0.005 mm) as the independent reading error of each
"""
import yaml

COUNT_SIGMA = 0.25
READING_MM = 0.005


def build(ctx):
    data = yaml.safe_load(ctx.data("tabletop-originals/gerlach_stern1922.yaml").read_text(encoding="utf-8"))
    splitting, moment = data["splitting"], data["moment"]
    cases = [{
        "id": "components",
        "inputs": {"atom": splitting["atom"]},
        "targets": {"beam_components": float(splitting["discrete_beams"])},
        "sigma": {"beam_components": COUNT_SIGMA},
        "meta": {"undeflected_atoms_detected": splitting["undeflected_atoms_detected"]},
    }]
    rows = moment["rows"]
    ratios = [observed / calculated for _, _, observed, calculated in rows]
    cases.append({
        "id": "moment",
        "inputs": {"atom": splitting["atom"], "undeflected_beam_distance_from_edge_mm": [row[1] for row in rows]},
        "targets": {"moment_along_field_bohr_magnetons": ratios},
        "sigma": {"moment_along_field_bohr_magnetons": [READING_MM / row[2] * ratio for row, ratio in zip(rows, ratios)]},
        "corr_frac": {"moment_along_field_bohr_magnetons": moment["error_limit_fraction"]},
        "meta": {"observed_mm": [row[2] for row in rows], "calculated_for_one_magneton_mm": [row[3] for row in rows]},
    })
    probes = [{"inputs": {"atom": "hydrogen"}}, {"inputs": {"atom": "zinc"}}]
    return {"cases": cases, "probe_inputs": probes}
