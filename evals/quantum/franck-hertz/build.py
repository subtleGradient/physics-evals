"""One case: the spacing of the current maxima in mercury vapour (Franck and Hertz 1914)."""
import yaml

OFF_GRID_NM = [150.0, 200.0, 400.0, 600.0]     # round wave-lengths of no particular atom, asked without a measured answer


def build(ctx):
    mercury = yaml.safe_load(ctx.data("quantum-lab/franck_hertz1914.yaml").read_text(encoding="utf-8"))["mercury"]
    low, high = mercury["spacing_range_volt"]["value"]
    case = {
        "id": "mercury-1914",
        "inputs": {"resonance_wavelength_m": mercury["resonance_line_nm"]["value"] * 1.0e-9},
        "targets": {"current_maxima_spacing_v": mercury["spacing_adopted_volt"]["value"]},
        "sigma": {"current_maxima_spacing_v": 0.5 * (high - low)},
        "meta": {"printed": mercury["spacing_range_volt"]["printed"]},
    }
    probes = [{"inputs": {"resonance_wavelength_m": nm * 1.0e-9}, "n": {"current_maxima_spacing_v": 1}} for nm in OFF_GRID_NM]
    return {"cases": [case], "probe_inputs": probes}
