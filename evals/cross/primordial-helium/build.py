"""One case: the primordial helium nucleon fraction, the random-effects combination of the three analyses quoted
by Planck 2018, from the baryon density today, the temperature of the microwave background, the neutron lifetime
and the deuteron's binding."""
import csv
import math

import yaml

from harness.constants import CONSTANTS

KEV_PER_MEV = 1000.0
KM_PER_MPC = CONSTANTS["pc"][0] * 1.0e6 / 1000.0          # kilometres in a megaparsec
FAMILIES = 3                                              # light neutrino families

# Questions with no measured answer: (baryon density scale, lifetime scale, neutrino families).
OFF_GRID = [(10.0, 1.0, 3), (0.1, 1.0, 3), (1.0, 1.0, 2), (1.0, 1.0, 4), (1.0, 0.8, 3), (3.0, 1.2, 3)]


def critical_density_h100():
    """Critical density for H0 = 100 km/s/Mpc, kg/m^3: 3 H^2 / (8 pi G)."""
    hubble = 100.0 / KM_PER_MPC
    return 3.0 * hubble ** 2 / (8.0 * math.pi * CONSTANTS["G"][0])


def deuteron_binding_mev(ctx):
    with open(ctx.data("iaea-livechart/ground_states_all_nuclides_incl_charge_radii.csv"), newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if int(row["z"]) == 1 and int(row["n"]) == 1:
                return 2.0 * float(row["binding"]) / KEV_PER_MEV          # the table gives keV per nucleon
    raise KeyError("deuteron")


def build(ctx):
    source = yaml.safe_load(ctx.data("primordial-abundances/planck2018_sec76.yaml").read_text(encoding="utf-8"))
    cmb = yaml.safe_load(ctx.data("planck-2018/cmb_summary.yaml").read_text(encoding="utf-8"))["planck_2018_vi"]
    helium = {m["name"]: m for m in source["helium"]["measurements"]}
    density = cmb["omega_b_h2"]["value"] * critical_density_h100()
    lifetime = source["inputs"]["neutron_lifetime_s"]["value"]
    binding = round(deuteron_binding_mev(ctx), 7)

    def question(density_scale=1.0, lifetime_scale=1.0, families=FAMILIES):
        return {"baryon_density_kg_m3": density * density_scale, "cmb_temperature_k": cmb["T_cmb_K"]["value"],
                "neutron_lifetime_s": lifetime * lifetime_scale, "deuteron_binding_energy_mev": binding,
                "neutrino_families": families}

    # The three analyses disagree; none is preferred.  DerSimonian and Laird's combination (../_shared.py).
    mean, error, tau = ctx.pack_module().random_effects([m["value"] for m in helium.values()], [m["sigma"] for m in helium.values()])
    case = {
        "id": "helium-three-analyses-combined",
        "inputs": question(),
        "targets": {"helium_nucleon_fraction": mean},
        "sigma": {"helium_nucleon_fraction": error},
        "meta": {"omega_b_h2": cmb["omega_b_h2"]["value"], "critical_density_h100_kg_m3": critical_density_h100(),
                 "random_effects_mean": mean, "random_effects_error": error, "tau": tau,
                 "analyses": {name: [m["value"], m["sigma"]] for name, m in helium.items()},
                 "professional_codes": {p["code"]: p["value"] for p in source["helium"]["standard_predictions"]}},
    }
    probes = [{"inputs": question(*scales), "n": {"helium_nucleon_fraction": 1}} for scales in OFF_GRID]
    return {"cases": [case], "probe_inputs": probes}
