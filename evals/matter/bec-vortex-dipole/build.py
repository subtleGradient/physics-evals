"""One case: the vortex dipole of Middelkamp et al. (2011), two measured dimensionless numbers.

Every number comes from data/bec-vortex-dipole/middelkamp2011.yaml, where each carries the page it was
typed from.  Nothing is computed here except the atomic mass in kilograms (AME2020 mass in micro-u times
the CODATA atomic mass constant).  The authors' own model values in the file are not used.
"""
import yaml

# Questions with no measured answer: the same cloud with (radius, radial frequency, axial frequency) scaled.
OFF_GRID_SCALES = [(2.0, 1.0, 1.0), (1.0, 0.5, 1.0), (3.0, 0.25, 0.9), (0.7, 1.0, 3.0)]


def build(ctx):
    table = yaml.safe_load(ctx.data("bec-vortex-dipole/middelkamp2011.yaml").read_text(encoding="utf-8"))
    condensate, measured, mass = table["condensate"], table["measured"], table["atom_mass"]
    inputs = {
        "atom_mass_kg": mass["rb87_micro_u"]["value"] * 1.0e-6 * mass["atomic_mass_constant_kg"]["value"],
        "radial_trap_frequency_hz": condensate["radial_trap_frequency_hz"]["value"],
        "axial_trap_frequency_hz": condensate["axial_trap_frequency_hz"]["value"],
        "thomas_fermi_radius_m": condensate["thomas_fermi_radius_m"]["value"],
    }
    outputs = ("equilibrium_separation_over_radius", "oscillation_over_precession_frequency")
    case = {
        "id": "rb87-hall-2011",
        "inputs": inputs,
        "targets": {name: measured[name]["value"] for name in outputs},
        "sigma": {name: measured[name]["sigma"] for name in outputs},
        "meta": {"where": {name: measured[name]["where"] for name in outputs},
                 "authors_model": {name: table["authors_model"][name]["value"] for name in outputs}},
    }
    probes = []
    for radius, radial, axial in OFF_GRID_SCALES:
        scaled = dict(inputs)
        scaled["thomas_fermi_radius_m"] *= radius
        scaled["radial_trap_frequency_hz"] *= radial
        scaled["axial_trap_frequency_hz"] *= axial
        probes.append({"inputs": scaled, "n": {name: 1 for name in outputs}})
    return {"cases": [case], "probe_inputs": probes}
