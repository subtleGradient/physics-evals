"""One case: the constant of gravitation read by a cold-atom gravity gradiometer, given the constant read by
macroscopic test bodies.  The reference value and the error floor come from the macroscopic set alone, by the
random-effects estimate written out in ../_shared.py; nothing here depends on any theory's answer."""
import csv
import importlib.util
import math
from pathlib import Path

import yaml

UNIT = 1.0e-11                     # the file is in units of 1e-11 m^3 kg^-1 s^-2
MICRO_U = 1.0e-6                   # the IAEA table gives atomic masses in micro-u

# Questions with no measured answer on this machine: (element, Z, N, bulk G scale, pulse separation in s).
OFF_GRID = [("Cs", 55, 78, 1.0, 0.160), ("n", 0, 1, 1.0, 0.160), ("Rb", 37, 50, 1.1, 0.080), ("H", 1, 0, 0.9, 0.160)]


def independent_rows(table):
    skip = set(table["not_independent"])
    return [row for row in table["rows"] if row[0] not in skip]


def _pack_shared():
    """evals/cross/_shared.py, loaded by path so that the tests can import this file without the harness."""
    spec = importlib.util.spec_from_file_location("pe_pack_cross_shared", Path(__file__).resolve().parents[1] / "_shared.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


weighted_mean = _pack_shared().weighted_mean
random_effects = _pack_shared().random_effects          # DerSimonian and Laird; written out in ../_shared.py


def reference(data):
    """(mean, standard error of the mean, tau) of the macroscopic-body measurements, in the units of the file."""
    quantum = set(data["table_ii"]["quantum_probe"])
    bulk = [row for row in independent_rows(data["table_ii"]) if row[0] not in quantum]
    return random_effects([row[1] for row in bulk], [row[2] for row in bulk]) + (len(bulk),)


def atomic_mass_u(ctx, z, n):
    with open(ctx.data("iaea-livechart/ground_states_all_nuclides_incl_charge_radii.csv"), newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if int(row["z"]) == z and int(row["n"]) == n:
                return float(row["atomic_mass"]) * MICRO_U
    raise KeyError((z, n))


def build(ctx):
    data = yaml.safe_load(ctx.data("big-g/g_measurements.yaml").read_text(encoding="utf-8"))
    atoms = data["atom_interferometer"]
    mean, mean_error, tau, count = reference(data)
    sigma = math.sqrt(atoms["sigma_total"] ** 2 + tau ** 2 + mean_error ** 2)
    z, n = atoms["probe"]["z"], atoms["probe"]["mass_number"] - atoms["probe"]["z"]

    def question(z, n, bulk, pulse):
        return {"g_bulk_m3_kg_s2": bulk * UNIT, "probe_z": z, "probe_n": n, "probe_mass_u": round(atomic_mass_u(ctx, z, n), 9),
                "pulse_separation_s": pulse, "cloud_separation_m": atoms["cloud_separation_m"],
                "source_mass_kg": atoms["source_mass_kg"]}

    case = {
        "id": "florence-rb87-gradiometer-2013",
        "inputs": question(z, n, mean, atoms["pulse_separation_s"]),
        "targets": {"g_read_m3_kg_s2": atoms["g"] * UNIT},
        "sigma": {"g_read_m3_kg_s2": sigma * UNIT},
        "meta": {"g_atoms_1e-11": atoms["g"], "sigma_atoms_1e-11": atoms["sigma_total"],
                 "bulk_measurements": count, "g_bulk_mean_1e-11": mean, "g_bulk_mean_error_1e-11": mean_error,
                 "tau_1e-11": tau, "sigma_used_1e-11": sigma,
                 "ratio_atoms_to_bulk": atoms["g"] / mean, "ratio_sigma": sigma / mean,
                 "ratio_sigma_published_error_only": atoms["sigma_total"] / mean},
    }
    probes = [{"inputs": question(z, n, mean * scale, pulse), "n": {"g_read_m3_kg_s2": 1}} for _, z, n, scale, pulse in OFF_GRID]
    return {"cases": [case], "probe_inputs": probes}
