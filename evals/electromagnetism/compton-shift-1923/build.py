"""Two cases from Compton's 1923 paper: the wavelength of X-rays and of gamma rays after scattering by light elements.

  mo-kalpha-graphite   one angle; wavelengths read on a crystal spectrometer
  rac-gamma            three angles; wavelengths inferred from absorption in lead (Table I)

Error model (ours; the paper prints none; fixed before any theory was run, see README):
  X-ray line     0.002 A, two units of the last printed figure
  gamma rays     10 percent of each inferred wavelength, independent, plus 0.0025 A common to the three
                 angles for the primary wavelength, which is an input: the three determinations of it that
                 the paper quotes are 0.022, 0.025 and 0.020 A
"""
import yaml

XRAY_SIGMA_A = 0.002
GAMMA_FRACTION = 0.10
GAMMA_COMMON_A = 0.0025


def build(ctx):
    data = yaml.safe_load(ctx.data("tabletop-originals/compton1923.yaml").read_text(encoding="utf-8"))
    xray, gamma = data["xray"], data["gamma"]
    cases = [{
        "id": "mo-kalpha-graphite",
        "inputs": {"scatterer": xray["scatterer"], "primary_wavelength_angstrom": xray["primary_wavelength_angstrom"],
                   "scattering_angle_deg": [float(xray["angle_deg"])]},
        "targets": {"scattered_wavelength_angstrom": [xray["scattered_wavelength_angstrom"]]},
        "sigma": {"scattered_wavelength_angstrom": [XRAY_SIGMA_A]},
        "meta": {"printed_shift": xray["printed_shift_angstrom"], "printed_theory_shift": xray["printed_theory_angstrom"]},
    }]
    rows = [row for row in gamma["rows"] if row[0] != 0]
    primary = [row for row in gamma["rows"] if row[0] == 0][0][3]
    observed = [row[3] for row in rows]
    cov = [[(GAMMA_FRACTION * observed[i]) ** 2 * (i == j) + GAMMA_COMMON_A ** 2 for j in range(len(rows))] for i in range(len(rows))]
    cases.append({
        "id": "rac-gamma",
        "inputs": {"scatterer": "iron, aluminium and paraffin (mean)", "primary_wavelength_angstrom": primary,
                   "scattering_angle_deg": [float(row[0]) for row in rows]},
        "targets": {"scattered_wavelength_angstrom": observed},
        "cov": {"scattered_wavelength_angstrom": cov},
        "meta": {"printed_calc": [row[4] for row in rows], "mass_absorption_in_lead": [row[1] for row in rows]},
    })
    probes = [{"inputs": {"scatterer": "graphite", "primary_wavelength_angstrom": 0.708, "scattering_angle_deg": [30.0, 150.0]}},
              {"inputs": {"scatterer": "graphite", "primary_wavelength_angstrom": 0.2, "scattering_angle_deg": [90.0]}}]
    return {"cases": cases, "probe_inputs": probes}
