"""Are the charges of an oil drop whole multiples of the charge of one captured ion?  (Millikan, The Electron, Table VII.)

One drop, held for about four hours, was seen in thirteen states of charge.  For each the book prints the
"observed charge": the sum of the drop's speed of fall and its speed of rise in a fixed field, which is
proportional to its total charge.  Separately, "from the change in speed due to the capture of ions", it
prints the number that is proportional in the same way to the charge of one captured ion: 4.917.

One case.  The thirteen observed charges are each divided by 4.917, and the quantity asked for is the mean
square distance of the thirteen quotients from the nearest whole numbers, for an ideal measurement.
Target: that mean square as measured.  Its error is the mean square that the book's stated accuracy of a
charge measurement (one-half of 1 per cent) would produce by itself: 0.005^2 times the mean of the squared
quotients.  A measurement cannot show the charges closer to whole numbers than that.

Nothing is fitted: the unit is the book's, from captures; the whole numbers are the nearest ones.
"""
import math

import yaml

NAMES = ("number_of_states", "smallest_quotient", "largest_quotient")
OFF_GRID = [(5, 1.0, 6.0), (40, 20.0, 150.0), (13, 0.2, 0.9)]          # questions with no measured answer; not data
LEFT = {"row_4_13": 4, "row_5_14": 5, "row_6": 6, "row_7_16": 7, "row_8_17": 8, "row_9": 9, "row_10": 10, "row_11": 11, "row_12": 12}


def typed(ctx, relative):
    spec = yaml.safe_load(ctx.data(relative).read_text(encoding="utf-8"))
    return {entry["id"]: entry["value"] for entry in spec["numbers"]}


def observed_charges(book):
    """{Millikan's n: observed charge} for the thirteen states of Table VII, and a check of his column 4.917 n."""
    unit, charges = float(book["capture_unit"]), {}
    for key, number in LEFT.items():
        row = book[key]
        triples = [(number, row[0], row[1])] + ([(int(row[2]), row[3], row[4])] if len(row) == 5 else [])
        for n, multiple, observed in triples:
            assert abs(multiple - unit * n) < 0.01, f"the printed multiple for n = {n} is not 4.917 n"      # 19.66 is printed for 19.668
            charges[n] = float(observed)
    return unit, dict(sorted(charges.items()))


def build(ctx):
    book = typed(ctx, "hist2-millikan-electron/charge_ladder.yaml")
    unit, charges = observed_charges(book)
    quotients = [charge / unit for charge in charges.values()]
    distances = [quotient - round(quotient) for quotient in quotients]
    mean_square = sum(distance ** 2 for distance in distances) / len(distances)
    accuracy = float(book["stated_accuracy_percent"]) / 100.0
    floor = accuracy ** 2 * sum(round(quotient) ** 2 for quotient in quotients) / len(quotients)
    case = {
        "id": "one-drop-thirteen-charges",
        "inputs": {"number_of_states": len(quotients), "smallest_quotient": min(quotients), "largest_quotient": max(quotients)},
        "targets": {"mean_square_distance_from_whole_numbers": mean_square},
        "sigma": {"mean_square_distance_from_whole_numbers": floor},
        "meta": {"unit_from_captures": unit, "observed_charges": charges, "quotients": quotients, "distances": distances,
                 "nearest_whole_numbers": [round(quotient) for quotient in quotients],
                 "millikan_assigned_numbers": list(charges),
                 "root_mean_square_distance": math.sqrt(mean_square), "stated_accuracy": accuracy,
                 "mean_distance_signed": sum(distances) / len(distances)},
    }
    assert case["meta"]["nearest_whole_numbers"] == case["meta"]["millikan_assigned_numbers"]
    probes = [{"inputs": dict(zip(NAMES, values)), "n": {"mean_square_distance_from_whole_numbers": 1}} for values in OFF_GRID]
    return {"cases": [case], "probe_inputs": probes}


if __name__ == "__main__":            # python3 build.py prints the case
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from harness.evalspec import BuildContext
    for entry in build(BuildContext(Path(__file__).resolve().parent))["cases"]:
        for name, target in entry["targets"].items():
            print(f"{entry['id']:30s} {name} = {target:.5f} +- {entry['sigma'][name]:.5f}")
        print("  inputs:", entry["inputs"])
        for key, value in entry["meta"].items():
            print(f"  {key}: {value}")
