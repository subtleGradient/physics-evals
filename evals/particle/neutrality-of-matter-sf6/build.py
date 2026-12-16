"""One case: the net charge of a sulphur hexafluoride molecule (70 protons, 70 electrons, 76 neutrons).

target   146 x epsilon_q, in units of 1e-21 elementary charges: what the experiment measures is the charge
         of the molecule; the paper divides it by the 146 nucleons (data/bressi-2011-neutrality/bressi2011.yaml).
sigma    146 x the paper's error of epsilon_q.
Off-grid questions (asked, not scored): the same molecule with one electron removed, a helium atom, a
hydrogen atom, a free neutron.  A theory that builds the charge from the constituents answers them; a
table of the one measured number cannot.
"""
import yaml

UNIT = 1e-21      # the output is in units of 1e-21 e


def build(ctx):
    typed = yaml.safe_load(ctx.data("bressi-2011-neutrality/bressi2011.yaml").read_text(encoding="utf-8"))
    molecule = typed["molecule"]
    protons, nucleons = molecule["protons"], molecule["nucleons"]
    result = typed["charge_asymmetry_1e-21"]
    inputs = {"protons": protons, "electrons": protons, "neutrons": nucleons - protons}
    case = {
        "id": "sf6",
        "inputs": inputs,
        "targets": {"net_charge_zepto_e": nucleons * result["value"]},
        "sigma": {"net_charge_zepto_e": nucleons * result["error"]},
        "meta": {"epsilon_q_1e-21": [result["value"], result["error"]], "nucleons": nucleons,
                 "polarity_averages_1e-21": [typed["polarity_groups_1e-21"]["negative_bias"]["value"],
                                             typed["polarity_groups_1e-21"]["positive_bias"]["value"]]},
    }
    probes = [{"inputs": {"protons": p, "electrons": e, "neutrons": n}}
              for p, e, n in ((protons, protons - 1, nucleons - protons), (2, 2, 2), (1, 1, 0), (0, 0, 1))]
    return {"cases": [case], "probe_inputs": probes}
