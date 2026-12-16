"""Incoherent (Compton) scattering cross section per electron, 14 elements, 0.1 to 100 MeV,
from the NIST XCOM tables (a calculation and compilation, not a measurement: the eval is not counted).
One case per element; the energies are the standard grid of the table (absorption-edge rows left out).
"""
import csv

AVOGADRO_PER_MOL = 6.02214076e23     # exact (SI definition)
BARN_PER_CM2 = 1.0e24
LOWEST_MEV, HIGHEST_MEV = 0.1, 100.0
RELATIVE_ERROR = 0.01                # ours: see eval.yaml


def build(ctx):
    ratio = {}
    with open(ctx.data("nist-xcom/z_over_a.csv"), newline="") as handle:
        for row in csv.DictReader(handle):
            ratio[int(row["z"])] = float(row["z_over_a_mol_per_g"])
    table = {}
    with open(ctx.data("nist-xcom/xcom_elements.csv"), newline="") as handle:
        for row in csv.DictReader(handle):
            energy = float(row["energy_mev"])
            if row["edge"] or not LOWEST_MEV <= energy <= HIGHEST_MEV:
                continue
            table.setdefault((int(row["z"]), row["symbol"]), []).append((energy, float(row["incoherent_cm2_g"])))
    cases = []
    for (z, symbol), rows in sorted(table.items()):
        rows.sort()
        electrons_per_gram = AVOGADRO_PER_MOL * ratio[z]
        per_electron = [value / electrons_per_gram * BARN_PER_CM2 for _, value in rows]
        cases.append({
            "id": "%02d-%s" % (z, symbol),
            "inputs": {"atomic_number": z, "photon_energy_mev": [energy for energy, _ in rows]},
            "targets": {"incoherent_barn_per_electron": per_electron},
            "sigma": {"incoherent_barn_per_electron": [RELATIVE_ERROR * value for value in per_electron]},
            "meta": {"symbol": symbol, "z_over_a_mol_per_g": ratio[z]},
        })
    probes = [{"inputs": {"atomic_number": z, "photon_energy_mev": [0.3, 3.0, 30.0]}} for z in (3, 47, 79)]
    return {"cases": cases, "probe_inputs": probes}
