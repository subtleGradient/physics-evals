"""Number densities of argon, krypton, xenon and helium from the reference equations of state in CoolProp.

Run with the repository's engineering environment (CoolProp is not on the system Python):

    .venv-eng/bin/python data/coolprop-noble-fluids/make_densities.py > data/coolprop-noble-fluids/densities.csv

Two kinds of rows:
  gas     the gas at 273.15 K and 101325 Pa (the conditions of the refractivity tables)
  liquid  the liquid on its saturation line at the temperatures of Sinnock and Smith (1969)

These are inputs of evals, never targets.  They are values of fitted equations of state, not measurements
made with the optical data; see PROVENANCE.md.
"""
import CoolProp
import CoolProp.CoolProp as CP

AVOGADRO = 6.02214076e23          # exact (SI 2019)
GAS = (273.15, 101325.0)
LIQUID = {"Argon": [83.81, 86.0, 88.0, 90.0],
          "Krypton": [115.95, 118.0, 122.0, 126.0],
          "Xenon": [161.35, 166.0, 170.0, 174.0, 178.0]}

print(f"# CoolProp {CoolProp.__version__}; number density = molar density x {AVOGADRO} per mol")
print("fluid,state,temperature_k,pressure_pa,molar_density_mol_m3,number_density_m3,equation_of_state")
for fluid in ("Helium", "Argon", "Krypton", "Xenon"):
    eos = CP.get_fluid_param_string(fluid, "BibTeX-EOS")
    molar = CP.PropsSI("Dmolar", "T", GAS[0], "P", GAS[1], fluid)
    print(f"{fluid},gas,{GAS[0]},{GAS[1]},{molar:.6f},{molar * AVOGADRO:.8e},{eos}")
    for temperature in LIQUID.get(fluid, []):
        molar = CP.PropsSI("Dmolar", "T", temperature, "Q", 0, fluid)
        pressure = CP.PropsSI("P", "T", temperature, "Q", 0, fluid)
        print(f"{fluid},liquid,{temperature},{pressure:.1f},{molar:.4f},{molar * AVOGADRO:.8e},{eos}")
