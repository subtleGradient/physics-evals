"""Loading shared by the nuclear evals.

masses(ctx)        AME2020 experimental masses -> {(Z, N): Nuclide}
radii(ctx)         IAEA LiveChart rms charge radii -> {(Z, N): (radius_fm, sigma_fm)}
split_of(...)      one dev/holdout assignment per nuclide, shared by every eval
                   of the pack, so that a mass held out in one eval cannot be
                   recovered from the dev split of another

Conventions (also listed under theory_laden in each eval):

* Binding energy is the AME one, defined with ATOMIC masses:
      B(Z, N) = Z * M(1H) + N * M(n) - M(Z, N),
  computed here from the mass-excess column (more digits than the printed
  binding energy per nucleon, with which it agrees to the last printed digit).
* Only experimental entries are used: AME marks values estimated from
  systematics with '#' in place of the decimal point; those rows are dropped.
* Uncertainty of B: the published mass-excess uncertainty, with the neutron and
  1H uncertainties added in quadrature (Z, N times each).  AME correlations
  between masses are not published in this file and are ignored.
"""
import csv
import hashlib
import math
from collections import namedtuple

AME_FILE = "ame2020/mass_1.mas20.txt"
IAEA_FILE = "iaea-livechart/ground_states_all_nuclides_incl_charge_radii.csv"
HOLDOUT_FRACTION = 0.3          # of nuclides; the same draw for every eval of the pack
LIGHT_MAX_A = 16                # A <= 16 goes to nuclear/light-nuclei-binding, the rest to the bulk eval

Nuclide = namedtuple("Nuclide", "z n a symbol binding_mev sigma_mev")


def _number(field):
    """AME number, or None if estimated ('#') or not calculable ('*')."""
    field = field.strip()
    if not field or "#" in field or "*" in field:
        return None
    return float(field)


def read_ame(path):
    """Rows of mass.mas20 as dicts; estimated values are None.  Fixed-width format
    a1,i3,i5,i5,i5,1x,a3,a4,1x,f14.6,f12.6,f13.5,1x,f10.5,... as stated in the file header."""
    rows = []
    started = False
    for line in path.read_text().splitlines():
        if line.startswith("1N-Z"):
            started = True
            continue
        if not started or len(line) < 54 or not line[4:19].strip() or "keV" in line:
            continue
        rows.append({
            "n": int(line[4:9]), "z": int(line[9:14]), "a": int(line[14:19]), "symbol": line[20:23].strip(),
            "mass_excess_kev": _number(line[28:42]), "mass_excess_unc_kev": _number(line[42:54]),
            "binding_per_a_kev": _number(line[54:67]), "binding_per_a_unc_kev": _number(line[68:78]),
        })
    return rows


def masses(ctx):
    """{(Z, N): Nuclide} for every nuclide with A >= 2 whose mass is experimental in AME2020."""
    rows = read_ame(ctx.data(AME_FILE))
    by_key = {(row["z"], row["n"]): row for row in rows}
    neutron, hydrogen = by_key[(0, 1)], by_key[(1, 0)]
    table = {}
    for (z, n), row in sorted(by_key.items()):
        if z + n < 2 or row["mass_excess_kev"] is None or row["mass_excess_unc_kev"] is None:
            continue
        binding = z * hydrogen["mass_excess_kev"] + n * neutron["mass_excess_kev"] - row["mass_excess_kev"]
        sigma = math.sqrt(row["mass_excess_unc_kev"] ** 2 + (z * hydrogen["mass_excess_unc_kev"]) ** 2
                          + (n * neutron["mass_excess_unc_kev"]) ** 2)
        printed = row["binding_per_a_kev"]
        if printed is not None and abs(binding - printed * row["a"]) > 6e-4 * row["a"] + 1e-3:
            raise ValueError(f"AME consistency check failed for Z={z} N={n}: {binding} vs {printed * row['a']}")
        table[(z, n)] = Nuclide(z, n, z + n, row["symbol"], binding * 1e-3, sigma * 1e-3)
    return table


def estimated_only(ctx):
    """(Z, N) of nuclides that AME lists only with an estimated ('#') mass: known to exist or
    expected to, but with no experimental mass.  Used as off-grid probe questions."""
    rows = read_ame(ctx.data(AME_FILE))
    return sorted((row["z"], row["n"]) for row in rows if row["mass_excess_kev"] is None and row["z"] + row["n"] >= 2)


def spread(items, count):
    """About 'count' items taken at regular intervals from a sorted list."""
    items = list(items)
    step = max(1, len(items) // count)
    return items[step // 2::step][:count]


def probes(pairs):
    return [{"inputs": {"Z": z, "N": n}} for z, n in pairs]


def radii(ctx):
    """{(Z, N): (rms charge radius fm, sigma fm)} for nuclei with A >= 2 (the neutron's
    mean-square radius and the proton are particle properties and are left out)."""
    table = {}
    with open(ctx.data(IAEA_FILE), newline="") as handle:
        for row in csv.DictReader(handle):
            if not row["radius"] or not row["unc_r"]:
                continue
            z, n = int(row["z"]), int(row["n"])
            if z < 1 or z + n < 2:
                continue
            table[(z, n)] = (float(row["radius"]), float(row["unc_r"]), row["symbol"])
    return table


def nuclide_is_holdout(z, n):
    digest = hashlib.sha256(f"nuclear::Z{z}N{n}".encode()).digest()
    return int.from_bytes(digest[:4], "big") / 2 ** 32 < HOLDOUT_FRACTION


def split_of(*nuclides):
    """'holdout' if any of the nuclides (z, n) entering the case is held out, else 'dev'."""
    return "holdout" if any(nuclide_is_holdout(z, n) for z, n in nuclides) else "dev"


def name(z, n, symbol):
    return f"{symbol}-{z + n}" if symbol else f"Z{z}-N{n}"


def quadrature(*values):
    return math.sqrt(sum(value * value for value in values))
