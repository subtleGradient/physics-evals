"""The muonic Lamb shift from its two leading terms, computed by status-quo's code without its typed numbers."""
from pe_theory import borrow, observable

leptons = borrow("status-quo", "modules/leptons.py", only=[])


@observable("atom.muonic_lamb_shift")
def muonic_lamb_shift(inputs, ctx):
    leading = leptons.leading_order_mev(float(inputs["lepton_mass_mev"]), float(inputs["nuclear_mass_mev"]),
                                        int(round(inputs["nuclear_charge"])), float(inputs["nuclear_charge_radius_fm"]), ctx)
    # Left out: everything of relative order alpha beyond the Uehling term (two-loop vacuum polarization,
    # the muon's self-energy, relativistic recoil, nuclear polarizability).
    return {"lamb_shift_mev": leading}, {"sigma": {"lamb_shift_mev": abs(leading) * ctx.constants["alpha"]}}
