"""Six runs of the NIST Bell test of September 2015, from the experiment's own count tables.

Each file of Peters_Data_Calculations/Diagnostic_Statistics holds, for one run and for five choices of how many
laser pulses make a trial, the sixteen counts N(outcome | settings): outcomes ++, +0, 0+, 00 (click or no click
at Alice and at Bob) for the setting pairs ab, ab', a'b, a'b'.  The sheet '34567' is the aggregate of five pulses,
the paper's headline choice.  Row 1 is the sixteen counts; row 3 repeats the labels and the trials per pair.
Nothing is retyped: the spreadsheets are read directly.
"""
import math

import openpyxl

DIRECTORY = "16_nist-loophole-free-bell-data/Peters_Data_Calculations/Diagnostic_Statistics"
RUNS = [  # file, case id, what the run is (from the file names of the NIST repository and The_Rate_Estimates_File.xlsx)
    ("02-54.xlsx", "run-02-54", "18 Sep 2015, 02:54, 'afterTimingfix2'"),
    ("03-43.xlsx", "run-03-43", "18 Sep 2015, 03:43, 'afterfixingModeLocking'"),
    ("19-45.xlsx", "run-19-45", "18 Sep 2015, 19:45, 'nolightconeshift'"),
    ("Classical_XOR_1.xlsx", "run-classical-xor-1", "settings from the XOR with a classical random source, first run"),
    ("Classical_XOR_2.xlsx", "run-classical-xor-2", "the same, second run (00:25)"),
    ("Diagnostics_-_Classical_XOR_3.xlsx", "run-classical-xor-3", "the same, third run (02:31)"),
]
SHEET = "34567"
PULSES = 5
LABELS = ["ab", "ab'", "a'b", "a'b'"]


def read_counts(path, sheet=SHEET):
    """{pair: {"pp", "p0", "0p", "00", "trials"}} from rows 1 and 3 of one sheet."""
    book = openpyxl.load_workbook(path, read_only=True, data_only=True)
    rows = []
    for index, row in enumerate(book[sheet].iter_rows(values_only=True)):
        rows.append(row)
        if index == 2:
            break
    book.close()
    counts, labels = rows[0][:16], rows[2][:16]
    table = {}
    for k, label in enumerate(LABELS):
        pp, p0, zp, zz = (int(value) for value in counts[4 * k: 4 * k + 4])
        if labels[4 * k + 2] != label or int(labels[4 * k + 3]) != pp + p0 + zp + zz:
            raise ValueError(f"{path.name}, sheet {sheet}: block {k} is not labelled {label} with the sum of its four counts")
        table[label] = {"pp": pp, "p0": p0, "0p": zp, "00": zz, "trials": pp + p0 + zp + zz}
    return table


def ch_ratio(table):
    """P(++|ab) / [P(+0|ab') + P(0+|a'b) + P(++|a'b')] with each count divided by the trials at its settings,
    and its counting error (the four counts are independent Poisson numbers)."""
    top = table["ab"]["pp"] / table["ab"]["trials"]
    terms = [(table["ab'"]["p0"], table["ab'"]["trials"]), (table["a'b"]["0p"], table["a'b"]["trials"]), (table["a'b'"]["pp"], table["a'b'"]["trials"])]
    bottom = sum(count / trials for count, trials in terms)
    variance = (math.sqrt(table["ab"]["pp"]) / table["ab"]["trials"] / bottom) ** 2 + (top / bottom ** 2) ** 2 * sum(count / trials ** 2 for count, trials in terms)
    return top / bottom, math.sqrt(variance)


def singles(table):
    """Click probabilities per trial: Alice at a and a', Bob at b and b', pooled over the other station's settings."""
    def rate(pairs, key):
        return sum(table[p]["pp"] + table[p][key] for p in pairs) / sum(table[p]["trials"] for p in pairs)
    return ([rate(["ab", "ab'"], "p0"), rate(["a'b", "a'b'"], "p0")], [rate(["ab", "a'b"], "0p"), rate(["ab'", "a'b'"], "0p")])


def nominal_inputs(n):
    norm = n["amplitude_hh"] ** 2 + n["amplitude_vv"] ** 2
    return {
        "source_weight_hh": n["amplitude_hh"] ** 2 / norm,
        "source_weight_vv": n["amplitude_vv"] ** 2 / norm,
        "source_coherence": n["visibility_diagonal"],
        "alice_angle_deg": [n["alice_angle_a_deg"], n["alice_angle_a_prime_deg"]],
        "bob_angle_deg": [n["bob_angle_b_deg"], n["bob_angle_b_prime_deg"]],
        "efficiency_alice": n["efficiency_alice"],
        "efficiency_bob": n["efficiency_bob"],
        "pair_probability_per_trial": PULSES * n["pair_probability"],
        "background_alice_per_trial": PULSES * n["background_alice"],
        "background_bob_per_trial": PULSES * n["background_bob"],
    }


# Questions with no measured answer (made-up sources and apparatus; a table of six answers cannot reply).
OFF_GRID = [
    {"source_weight_hh": 0.5, "source_weight_vv": 0.5, "source_coherence": 1.0, "alice_angle_deg": [0.0, 45.0], "bob_angle_deg": [22.5, -22.5],
     "efficiency_alice": 1.0, "efficiency_bob": 1.0, "pair_probability_per_trial": 1.0e-3, "background_alice_per_trial": 0.0, "background_bob_per_trial": 0.0},
    {"source_weight_hh": 0.5, "source_weight_vv": 0.5, "source_coherence": 1.0, "alice_angle_deg": [0.0, 45.0], "bob_angle_deg": [22.5, -22.5],
     "efficiency_alice": 0.6, "efficiency_bob": 0.6, "pair_probability_per_trial": 1.0e-3, "background_alice_per_trial": 0.0, "background_bob_per_trial": 0.0},
    {"source_weight_hh": 0.9, "source_weight_vv": 0.1, "source_coherence": 0.0, "alice_angle_deg": [5.0, -25.0], "bob_angle_deg": [-5.0, 25.0],
     "efficiency_alice": 0.9, "efficiency_bob": 0.9, "pair_probability_per_trial": 2.0e-3, "background_alice_per_trial": 1.0e-6, "background_bob_per_trial": 1.0e-6},
    {"source_weight_hh": 0.92, "source_weight_vv": 0.08, "source_coherence": 0.99, "alice_angle_deg": [4.0, -26.0], "bob_angle_deg": [-4.0, 26.0],
     "efficiency_alice": 0.95, "efficiency_bob": 0.95, "pair_probability_per_trial": 2.5e-3, "background_alice_per_trial": 1.0e-6, "background_bob_per_trial": 1.0e-6},
]


def build(ctx):
    shared = ctx.pack_module("_foundations")
    nominal = nominal_inputs(shared.numbers(shared.load(ctx, "bell_tests"), "shalm2015"))
    cases = []
    for name, case_id, what in RUNS:
        table = read_counts(ctx.uploads(f"{DIRECTORY}/{name}"))
        ratio, sigma = ch_ratio(table)
        alice, bob = singles(table)
        inputs = dict(nominal)
        inputs["singles_alice_per_trial"] = alice
        inputs["singles_bob_per_trial"] = bob
        cases.append({
            "id": case_id,
            "inputs": inputs,
            "targets": {"ch_ratio": ratio},
            "sigma": {"ch_ratio": sigma},
            "meta": {"run": what, "file": name, "sheet": SHEET, "counts": table,
                     "n_pp_ab": table["ab"]["pp"], "n_bound": table["ab'"]["p0"] + table["a'b"]["0p"] + table["a'b'"]["pp"]},
        })
    probes = []
    for made_up in OFF_GRID:
        inputs = dict(made_up)
        inputs["singles_alice_per_trial"] = [1.0e-4, 3.0e-4]
        inputs["singles_bob_per_trial"] = [1.0e-4, 3.0e-4]
        probes.append({"inputs": inputs, "n": {"ch_ratio": 1}})
    return {"cases": cases, "probe_inputs": probes}
