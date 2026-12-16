"""One case: the net charge of a molecule of SF6 from the acoustic-resonator experiment of 2011.

The paper gives q = (qp + qe)/e = qn/e (equal under charge conservation in neutron decay) as
(-0.1 +- 1.1)e-21.  Its experiment is sensitive to the charge of the molecule, (Z + N) q e, with
Z + N = 146 for SF6; that product is the target.  The numbers of electrons is the handle: a theory
that derives neutrality has to say that one electron fewer leaves a charge of +e.  Three ions are
asked and not scored.
"""


def build(ctx):
    data = ctx.pack_module().load(ctx, "neutrality_2011")
    protons = data["sf6_row"]["protons"]
    nucleons = data["sf6_row"]["nucleons"]
    scale = 10.0 ** data["result"]["exponent"]
    inputs = {"protons": protons, "neutrons": nucleons - protons, "electrons": protons}
    probes = [{"inputs": dict(inputs, electrons=protons + change), "n": {"net_charge_over_e": 1}} for change in (-1, 1, -2)]
    return {"cases": [{
        "id": "sf6-acoustic-2011",
        "inputs": inputs,
        "targets": {"net_charge_over_e": nucleons * data["result"]["value"] * scale},
        "sigma": {"net_charge_over_e": nucleons * data["result"]["sigma"] * scale},
        # d(net charge)/d ln(electrons) at electrons = protons, for any theory in which the charge of a
        # body is the sum of the charges of its constituents and the electron's is -e: -electrons.
        "meta": {"null_response": float(protons), "q_per_nucleon": data["result"]["value"] * scale,
                 "q_per_nucleon_sigma": data["result"]["sigma"] * scale, "molecule": "SF6"},
    }], "probe_inputs": probes}
