"""The primary circuit of Tesla's "model plant" (U.S. Patent 645,576): capacity, inductance, frequency.

One case.  Inputs: the capacity of the condenser ("about four one-hundredths of a microfarad") and the
total inductance of the primary circuit ("approximately ten thousand centimeters").  Target: the middle
of the range in which the circuit "vibrated generally, according to adjustment" (230,000 to 250,000 per
second).  Errors of print only (README): the frequency uniform over the stated range; the capacity known
to one figure; the inductance to the nearest thousand centimetres.
"""
import math

import yaml

HENRY_PER_CM = 1.0e-9
FARAD_PER_MICROFARAD = 1.0e-6
NAMES = ("inductance_h", "capacitance_f")
# Questions with no measured answer.  Round numbers, not data.
OFF_GRID = [(1.0e-3, 1.0e-9), (2.0e-6, 5.0e-7), (0.5, 1.0e-5)]


def uniform_sd(width):
    return width / math.sqrt(12.0)


def build(ctx):
    spec = yaml.safe_load(ctx.data("hist-tesla-patent-645576/numbers.yaml").read_text(encoding="utf-8"))
    typed = {entry["id"]: entry["value"] for entry in spec["numbers"]}
    low, high = float(typed["frequency_low_per_second"]), float(typed["frequency_high_per_second"])
    frequency = 0.5 * (low + high)
    terms = {
        "stated_range_of_frequency": uniform_sd(high - low) / frequency,
        "capacity_to_one_figure": 0.5 * uniform_sd(0.01) / typed["condenser_capacity_microfarad"],
        "inductance_to_a_thousand_cm": 0.5 * uniform_sd(1000.0) / typed["primary_circuit_inductance_cm"],
    }
    relative = math.sqrt(sum(term ** 2 for term in terms.values()))
    case = {
        "id": "model-plant-primary",
        "inputs": dict(zip(NAMES, (typed["primary_circuit_inductance_cm"] * HENRY_PER_CM, typed["condenser_capacity_microfarad"] * FARAD_PER_MICROFARAD))),
        "targets": {"frequency_hz": frequency},
        "sigma": {"frequency_hz": relative * frequency},
        "meta": {"stated_range_hz": [low, high], "relative_sigma_terms": terms, "relative_sigma": relative},
    }
    probes = [{"inputs": dict(zip(NAMES, values)), "n": {"frequency_hz": 1}} for values in OFF_GRID]
    return {"cases": [case], "probe_inputs": probes}
