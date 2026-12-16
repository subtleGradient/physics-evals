"""One case per odd-A nuclide with a firmly assigned ground-state spin and parity and a measured magnetic moment.

Selection and error model are stated in README.md and were fixed before any theory was run.  Nothing is typed.
"""
import csv
import re

TABLE = "iaea-livechart/ground_states_all_nuclides_incl_charge_radii.csv"
FIRM = re.compile(r"(\d+)/2([+-])")        # '5/2+'; anything in brackets is a tentative assignment and is left out


def _rows(ctx):
    with open(ctx.data(TABLE), newline="") as handle:
        for row in csv.DictReader(handle):
            z, n = int(row["z"]), int(row["n"])
            if z < 1 or (z + n) % 2 == 0 or z + n < 3:
                continue
            match = FIRM.fullmatch(row["jp"].strip())
            if match:
                yield z, n, row, int(match.group(1)) / 2.0, (1 if match.group(2) == "+" else -1)


def build(ctx):
    shared = ctx.pack_module()
    cases, unmeasured = [], []
    for z, n, row, spin, parity in _rows(ctx):
        inputs = {"Z": z, "N": n, "J": spin, "parity": parity}
        moment, error = row["magnetic_dipole"].strip(), row["unc_md"].strip()
        if not moment:
            unmeasured.append(inputs)
            continue
        if not error or float(error) <= 0:
            continue
        cases.append({
            "id": shared.name(z, n, row["symbol"]),
            "inputs": inputs,
            "targets": {"magnetic_moment_nm": float(moment)},
            "sigma": {"magnetic_moment_nm": float(error)},
            "split": shared.split_of((z, n)),
            "meta": {"A": z + n, "odd_nucleon": "proton" if z % 2 else "neutron"},
        })
    return {"cases": cases, "probe_inputs": [{"inputs": inputs} for inputs in shared.spread(unmeasured, 40)]}
