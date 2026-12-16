"""Shared by the evals of the electromagnetism pack: the typed and copied numbers of data/classic-experiments.

Every number an eval of this pack uses is kept in a YAML file as its source prints it, with the page,
and read here.  Nothing is typed into a build.py.
"""
import yaml

SOURCE = "classic-experiments"


def load(ctx, name):
    return yaml.safe_load(ctx.data(f"{SOURCE}/{name}.yaml").read_text(encoding="utf-8"))


def codata(ctx):
    """{quantity name: (value, uncertainty, unit)} from the CODATA 2022 ASCII table; exact -> uncertainty 0."""
    table = {}
    started = False
    for line in ctx.data("codata-2022/codata_allascii.txt").read_text(encoding="utf-8").splitlines():
        if line.startswith("-----"):
            started = True
            continue
        if not started or not line.strip():
            continue
        name, value, uncertainty, unit = line[:60].strip(), line[60:85], line[85:110], line[110:].strip()
        value = value.replace(" ", "").replace("...", "")
        uncertainty = uncertainty.replace(" ", "")
        table[name] = (float(value), 0.0 if uncertainty == "(exact)" else float(uncertainty), unit)
    return table


def atomic_numbers(ctx):
    """{element symbol: Z} from the IAEA ground-state table vendored for the nuclear pack."""
    import csv
    numbers = {}
    with open(ctx.data("iaea-livechart/ground_states_all_nuclides_incl_charge_radii.csv"), newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            numbers.setdefault(row["symbol"], int(row["z"]))
    return numbers
