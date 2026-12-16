"""Shared by the two evals built on J. J. Thomson's "Cathode Rays" (1897): the tables and the error model.

The paper reports four apparatus: three tubes in which the charge Q and the heat W delivered by the rays
and the magnetic rigidity I = H rho are measured (first method), and one tube with crossed electric and
magnetic fields (second method).  Thomson prints no errors.  The error model uses the replicates of the
paper and nothing else (README of either eval):

  m/e of a run     by Thomson's own formulas, I^2 / (2 W/Q) and H^2 l / (F theta), from the raw cells
  within           s_W: the scatter of log10(m/e) of the runs about the mean of their apparatus, pooled over
                   the four apparatus (sum of squares over the number of runs minus four)
  between          s_A: the sample standard deviation of the four apparatus means of log10(m/e)

A quantity that goes as (m/e)^p at fixed inputs gets |p| s_W on each run and |p| s_A in common to the runs
of one apparatus.  Both are in decimal logarithms, and so are the targets of the two evals (the data fix
the answer to a factor, not to a percentage); covariance() returns the matrix for one apparatus.
"""
import math

import yaml

GAS_SEPARATOR = "; "


def read(ctx):
    spec = yaml.safe_load(ctx.data("hist-thomson-cathode-rays/tables.yaml").read_text(encoding="utf-8"))
    apparatus = {"tube-1": [], "tube-2": [], "tube-3": [], "crossed-fields": []}
    for entry in spec["numbers"]:
        name = entry["id"]
        if name.startswith("tube"):
            energy_per_charge, rigidity, printed_ratio, printed_speed = entry["value"]
            apparatus[f"tube-{name[4]}"].append({"gas": entry["gas"], "energy_per_charge": float(energy_per_charge), "rigidity": float(rigidity),
                                                  "mass_to_charge": float(rigidity) ** 2 / (2.0 * float(energy_per_charge)),
                                                  "printed_mass_to_charge": float(printed_ratio)})
        elif name.startswith("crossed"):
            deflexion, magnetic, electric, length, printed_ratio, printed_speed = (float(value) for value in entry["value"])
            apparatus["crossed-fields"].append({"gas": entry["gas"], "cathode": entry["cathode"], "deflexion": deflexion, "magnetic": magnetic,
                                                "electric": electric, "length": length,
                                                "mass_to_charge": magnetic ** 2 * length / (electric * deflexion),
                                                "printed_mass_to_charge": printed_ratio})
    return apparatus


def error_model(apparatus):
    """(s_W, s_A, {apparatus: mean log10 m/e}) in decimal logarithms of m/e."""
    means, squares, runs = {}, 0.0, 0
    for name, rows in apparatus.items():
        logs = [math.log10(row["mass_to_charge"]) for row in rows]
        means[name] = sum(logs) / len(logs)
        squares += sum((value - means[name]) ** 2 for value in logs)
        runs += len(logs)
    within = math.sqrt(squares / (runs - len(apparatus)))
    centre = sum(means.values()) / len(means)
    between = math.sqrt(sum((value - centre) ** 2 for value in means.values()) / (len(means) - 1))
    return within, between, means


def covariance(count, power, within, between):
    """Covariance, in decimal logarithms, of the runs of one apparatus for a quantity that goes as (m/e)^power."""
    run, common = abs(power) * within, abs(power) * between
    return [[common ** 2 + (run ** 2 if i == j else 0.0) for j in range(count)] for i in range(count)]
