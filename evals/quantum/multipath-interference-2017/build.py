"""Three cases, one per regime of light (laser; unheralded photons; heralded single photons): the normalized
three-, four- and five-path interference terms of a five-path interferometer, corrected for detector
nonlinearity (Kauten et al. 2017, Table II).  The raw values of Table I are in each case's meta."""
import yaml


def build(ctx):
    data = yaml.safe_load(ctx.data("sorkin-kauten-2017/kauten2017.yaml").read_text(encoding="utf-8"))
    cases = []
    for regime in ("classical", "semiclassical", "quantum"):
        info = data["regimes"][regime]
        scale = info["scale"]
        rows = data["table2_corrected"][regime]
        cases.append({
            "id": regime,
            "inputs": {"number_of_paths": data["number_of_paths"]["value"], "wavelength_nm": float(data["wavelength_nm"]["value"]),
                       "source": info["source"], "photon_statistics": info["photon_statistics"],
                       "orders": [3, 4, 5]},
            "targets": {"kappa": [value * scale for value, _ in rows]},
            "sigma": {"kappa": [error * scale for _, error in rows]},
            "meta": {"raw_table1": [[v * scale, e * scale] for v, e in data["table1_raw"][regime]]},
        })
    probes = [{"inputs": {"number_of_paths": 3, "wavelength_nm": 405.0, "source": "heralded single electrons",
                          "photon_statistics": "sub-Poissonian", "orders": [3]}, "n": {"kappa": 1}}]
    return {"cases": cases, "probe_inputs": probes}
