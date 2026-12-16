"""Cathode rays as charged molecules of the residual gas.

A molecule of mass M (in atomic mass units) carrying one elementary charge has m/e = M m_u / e.
In Thomson's units, grams per electromagnetic unit of charge: 1 kg/C = 1e4 g/emu."""
from pe_theory import Abstain, observable

G_PER_EMU_PER_KG_PER_C = 1.0e4
MOLECULE = {"hydrogen": "molar_mass_hydrogen", "air": "molar_mass_air", "carbonic acid": "molar_mass_carbonic_acid",
            "helium": "molar_mass_helium", "methyl iodide": "molar_mass_methyl_iodide"}


@observable("cathode_rays.mass_to_charge")
def mass_to_charge(inputs, ctx):
    unknown = [gas for gas in inputs["gas"] if gas not in MOLECULE]
    if unknown:
        raise Abstain(f"out of scope: no molecular mass for {unknown[0]}")
    per_unit = ctx.constants["m_u"] / ctx.constants["e"] * G_PER_EMU_PER_KG_PER_C
    return {"mass_to_charge_g_per_emu": [ctx.parameters[MOLECULE[gas]] * per_unit for gas in inputs["gas"]]}
