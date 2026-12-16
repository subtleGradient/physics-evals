"""One case: the rest mass of the graviton, from the dispersion of 43 binary black hole signals."""
import yaml

GAUSSIAN_90_ONE_SIDED = 1.2816       # standard normal quantile, the only number here not from a paper
OFF_GRID = [50.0, 100.0]             # unscored Hubble constants, km/s/Mpc


def build(ctx):
    shared = ctx.pack_module()
    numbers = yaml.safe_load(ctx.data("modified-gravity-tests/graviton_mass.yaml").read_text(encoding="utf-8"))["gwtc3"]["numbers"]
    value = {name: entry["value"] for name, entry in numbers.items()}
    hubble = float(shared.own(ctx, "sep_gdot_frames")["will2014"]["hubble_constant_km_s_mpc"][0])
    limit = value["graviton_mass_limit_90_ev"]
    case = {
        "id": "gwtc3-43-events",
        "inputs": {"hubble_constant_km_s_mpc": hubble},
        "targets": {"graviton_mass_ev": 0.0},
        "sigma": {"graviton_mass_ev": limit / GAUSSIAN_90_ONE_SIDED},
        "meta": {"limit_90_ev": limit, "solar_system_limit_ev": value["solar_system_limit_ev"],
                 "previous_limit_ev": value["previous_limit_ev"], "events": value["events_combined"]},
    }
    probes = [{"inputs": {"hubble_constant_km_s_mpc": h}, "n": {"graviton_mass_ev": 1}} for h in OFF_GRID]
    return {"cases": [case], "probe_inputs": probes}
