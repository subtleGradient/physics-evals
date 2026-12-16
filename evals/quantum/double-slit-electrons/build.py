"""One case from Bach et al. (2013): how many fringe spacings of the two-slit pattern fit in the width of the one-slit pattern."""
import yaml

NM = 1.0e-9
OFF_GRID = [(50.0, 150.0, 600.0), (30.0, 300.0, 600.0), (100.0, 1000.0, 50.0), (75.0, 280.0, 600.0)]   # (width nm, separation nm, energy eV)


def build(ctx):
    data = yaml.safe_load(ctx.data("quantum-lab/bach2013.yaml").read_text(encoding="utf-8"))
    geometry, figure = data["geometry"], data["figure_2"]
    case = {
        "id": "bach2013-electrons-600ev",
        "inputs": {"slit_width_m": geometry["slit_width_nm"]["value"] * NM, "slit_separation_m": geometry["slit_separation_nm"]["value"] * NM,
                   "kinetic_energy_ev": float(geometry["electron_energy_ev"]["value"]), "particle": "electron"},
        "targets": {"single_slit_fwhm_over_fringe_spacing": figure["ratio_fwhm_over_spacing"]},
        "sigma": {"single_slit_fwhm_over_fringe_spacing": figure["ratio_reading_sigma"]},
        "meta": {"fringe_spacing_pixels": figure["fringe_spacing_pixels"], "single_slit_fwhm_pixels": figure["single_slit_fwhm_pixels"],
                 "read_by": figure["read_by"]},
    }
    probes = [{"inputs": {"slit_width_m": width * NM, "slit_separation_m": separation * NM, "kinetic_energy_ev": energy, "particle": "electron"},
               "n": {"single_slit_fwhm_over_fringe_spacing": 1}} for width, separation, energy in OFF_GRID]
    return {"cases": [case], "probe_inputs": probes}
