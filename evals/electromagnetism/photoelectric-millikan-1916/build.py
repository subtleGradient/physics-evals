"""Six cases from Millikan's 1916 paper: how much the stopping potential of photoelectrons changes between two spectral lines.

Millikan prints slopes dV/dnu.  Each case asks for the potential difference between two lines he used and
scores slope x (difference of the two frequencies), frequencies taken as c over the printed wavelengths
(air wavelengths; the 0.03 percent between air and vacuum is ignored, as it is far below the errors).

Error model (fixed before any theory was run, see README):
  sodium, Fig. 5      0.5 percent, Millikan's "maximum uncertainty", used as one standard deviation
  sodium, Table II    2.5 percent per row, the middle of the 1 to 4 percent range he prints without saying which row
                      has which; the rows taken with the same line are one case (their mean, 2.5 percent over the
                      square root of their number), because one question can have only one answer
  lithium             1 percent, as printed
"""
import math

import yaml

C_M_S = 299792458.0          # exact by definition of the metre
ANGSTROM = 1.0e-10
SLOPE_UNIT = 1.0e-15         # the tables are in 1e-15 V/Hz
TABLE2_FRACTION = 0.025


def frequency_difference_hz(line, reference):
    return C_M_S / (line * ANGSTROM) - C_M_S / (reference * ANGSTROM)


def case(case_id, metal, line, reference, slope, fraction, printed):
    dnu = frequency_difference_hz(line, reference)
    return {
        "id": case_id,
        "inputs": {"metal": metal, "reference_wavelength_angstrom": float(reference), "wavelength_angstrom": float(line)},
        "targets": {"stopping_potential_difference_v": slope * SLOPE_UNIT * dnu},
        "sigma": {"stopping_potential_difference_v": fraction * slope * SLOPE_UNIT * abs(dnu)},
        "meta": {"printed_slope_1e-15_v_per_hz": slope, "fractional_error_used": fraction, "printed": printed},
    }


def build(ctx):
    data = yaml.safe_load(ctx.data("tabletop-originals/millikan1916.yaml").read_text(encoding="utf-8"))
    cases = []
    fig5 = data["sodium_fig5"]
    cases.append(case("sodium-fig5", "sodium", fig5["lines_angstrom"][-1], fig5["lines_angstrom"][0], fig5["slope"],
                      fig5["max_uncertainty_fraction"], "slope of the line through five wavelengths, printed p.374"))
    table = data["sodium_table2"]
    by_line = {}
    for line, slope in table["rows"]:
        by_line.setdefault(line, []).append(slope)
    for line, slopes in by_line.items():
        cases.append(case(f"sodium-table2-{line}", "sodium", line, table["reference_line_angstrom"], sum(slopes) / len(slopes),
                          TABLE2_FRACTION / math.sqrt(len(slopes)), f"Table II, printed p.375: mean of the {len(slopes)} row(s) taken with line {line}: {slopes}"))
    lithium = data["lithium"]
    # Millikan prints h for lithium, not the slope; convert with his own pair for sodium (same e, same unit factors).
    slope_lithium = lithium["h_erg_s"] / data["sodium_adopted"]["h_erg_s"] * data["sodium_adopted"]["slope"]
    cases.append(case("lithium-mean", "lithium", lithium["lines_angstrom"][-1], lithium["lines_angstrom"][0], slope_lithium,
                      lithium["uncertainty_fraction"], "mean of two determinations of h on lithium, printed p.376, converted to a slope"))
    probes = [{"inputs": {"metal": "sodium", "reference_wavelength_angstrom": 5461.0, "wavelength_angstrom": line}}
              for line in (4800.0, 2800.0)]
    probes.append({"inputs": {"metal": "potassium", "reference_wavelength_angstrom": 5461.0, "wavelength_angstrom": 3650.0}})
    return {"cases": cases, "probe_inputs": probes}
