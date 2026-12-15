#!/usr/bin/env python3
"""Lean's numbers against the implementations' numbers.

    python3 formal/crosscheck.py [--claims FILE] [--json OUT] [--no-sandbox] [--selftest]

claims.json is what Lean prints from Theories.registry (formal/EmitClaims.lean;
formal/run.sh checks the two are identical).  For every implementation named
there this script asks the harness, through pe.theory.Theory, the same
questions the evals ask, and compares:

  metric   gravity.static_metric at the sampled w = mu/(r c^2)  against the
           rational line element the Lean theorems are about (exact rationals)
  gamma, beta
           gravity.ppn where the implementation answers it directly, and the
           harness's own numerical reading of the metric
           (pe.adapters.solar._expansion)                        against the proved values
  perihelion, deflection
           the harness's answer over its general-relativistic value
                                                                 against the proved factor
  Mercury  the prediction the mercury-perihelion eval scores, next to the
           measurement: theory text, code and data in one row

and, for the two capillary response functions of claude-medium, that the
numbers returned for gravity.weak_field.acceleration_relation satisfy the
equations proved about the stated formulas (Theories/ClaudeMedium/Challenge.lean).

Exit status 1 on any mismatch.  --selftest is the control: it tampers with the
claims in memory (a wrong beta, a wrong gamma, one metric sample off by one part
in 10^9) and succeeds only if each tampering is reported.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(REPO))

from pe import constants, units                       # noqa: E402
from pe.theory import Theory, TheoryDeclined          # noqa: E402

TOL_SAMPLE = 1e-12      # double-precision evaluation of a rational function, relative
TOL_DIRECT = 1e-12      # a number the implementation states outright
TOL_FIT = 1e-6          # gamma, beta read numerically off the sampled metric
TOL_FACTOR = 1e-6       # first post-Newtonian observables; neglected terms are O(mu/(c^2 a)) ~ 1e-8 at the probe
PROBE_W = 2.5e-8        # mu/(c^2 a) of the probe orbit and ray (the order of Mercury's)
PROBE_LENGTH = 1.0e11   # metres; only the dimensionless ratio above matters


def frac(text):
    return Fraction(text)


def fmt(x, digits=6):
    if x is None:
        return "-"
    if isinstance(x, Fraction):
        return str(x)
    if isinstance(x, str):
        return x
    return f"{x:.{digits}g}"


def close(a, b, tol):
    return abs(a - b) <= tol * max(1.0, abs(b))


def open_theory(label, sandbox):
    tid, _, variant = label.partition("@")
    return Theory(REPO / "theories" / tid, variant or "default", sandbox=sandbox)


def ask_or_none(theory, capability, inputs):
    """(answer, route) or (None, reason)."""
    if not theory.can(capability):
        return None, "no route"
    try:
        out = theory.call(capability, inputs)
    except TheoryDeclined as reason:
        return None, f"declined: {reason}"
    return out, theory.stats["routes"].get(capability, "?")


def own_fit(theory, c, mu):
    """Fallback if the harness adapter is not importable: Taylor coefficients of the
    deviations in x = mu/(r c^2) by a polynomial fit, then the formulas of StaticMetric.lean."""
    x = np.linspace(1e-4, 2e-2, 15)
    out = theory.call("gravity.static_metric", {"mu": mu, "r": mu / (c * c) / x})
    co = {k: np.polynomial.polynomial.polyfit(x, np.asarray(out[k], dtype=float) / x, 8) for k in ("dA", "dB", "dC")}
    a1, a2, b1, c1 = co["dA"][0], co["dA"][1], co["dB"][0], co["dC"][0]
    gamma = -b1 / a1
    return {"gamma": gamma, "beta": gamma + (2 * a2 + a1 * c1) / a1 ** 2, "kappa": -a1 / 2}


def read_metric(theory, const, mu):
    ask = lambda name, **kw: theory.call(name, kw)
    try:
        from pe.adapters.solar import _expansion
        return _expansion(ask, const, mu), "pe.adapters.solar._expansion"
    except ImportError:
        return own_fit(theory, const["c"], mu), "crosscheck.own_fit"


def mercury_eval():
    try:
        from pe import evals
        ev = evals.load(REPO / "evals" / "solar" / "mercury-perihelion")
        q = ev.requests()[0]
        if q.capability != "gravity.orbit.periapsis_advance":
            return None
        return ev, q
    except Exception as problem:                       # the eval is optional for this script
        print(f"note: mercury-perihelion eval not used ({type(problem).__name__}: {problem})")
        return None


def check_static(entry, label, const, sandbox, mercury):
    c = const["c"]
    row = {"id": label, "problems": []}
    bad = row["problems"].append
    lean = {k: frac(entry[k]) for k in ("gamma", "beta", "perihelion_factor", "deflection_factor")}
    row["lean"] = {k: str(v) for k, v in lean.items()}
    mu = PROBE_W * c * c * PROBE_LENGTH
    with open_theory(label, sandbox) as t:
        # 1. the line element itself
        worst = 0.0
        for s in entry["static_metric_samples"]:
            w = frac(s["w"])
            out = t.call("gravity.static_metric", {"mu": mu, "r": [mu / (c * c) / float(w)]})
            for key in ("dA", "dB", "dC"):
                want, got = float(frac(s[key])), float(np.asarray(out[key]).ravel()[0])
                dev = abs(got - want) / abs(want) if want != 0.0 else abs(got)
                worst = max(worst, dev)
                if dev > TOL_SAMPLE:
                    bad(f"static_metric {key} at w={w}: implementation {got!r}, Lean {want!r}")
        row["metric_dev"] = worst
        # 2. gamma and beta
        ppn, route = ask_or_none(t, "gravity.ppn", {})
        row["ppn_route"] = route
        if ppn is not None:
            row["gamma_ppn"], row["beta_ppn"] = float(ppn["gamma"]), float(ppn["beta"])
            for name in ("gamma", "beta"):
                if not close(float(ppn[name]), float(lean[name]), TOL_DIRECT):
                    bad(f"gravity.ppn {name}: implementation {float(ppn[name])!r}, Lean {lean[name]}")
        fit, how = read_metric(t, const, mu)
        row["gamma_metric"], row["beta_metric"], row["metric_reader"] = float(fit["gamma"]), float(fit["beta"]), how
        if not close(float(fit["kappa"]), 1.0, TOL_FIT):
            bad(f"metric is not Newtonian-normalised: -A'(0)/2 = {float(fit['kappa'])!r}")
        for name in ("gamma", "beta"):
            if not close(float(fit[name]), float(lean[name]), TOL_FIT):
                bad(f"{name} read off the implementation's metric: {float(fit[name])!r}, Lean {lean[name]}")
        # 3. observables through the harness (direct answer or adapter, whichever the harness uses)
        extra = label in entry.get("extra_pull", [])
        a, e, b = PROBE_LENGTH, 0.2, PROBE_LENGTH
        out, route = ask_or_none(t, "gravity.orbit.periapsis_advance", {"mu": mu, "a": a, "e": e})
        row["perihelion_route"] = route
        if out is not None:
            row["perihelion"] = float(out["advance_per_orbit"]) / (6 * math.pi * mu / (c * c * a * (1 - e * e)))
            if not extra and not close(row["perihelion"], float(lean["perihelion_factor"]), TOL_FACTOR):
                bad(f"perihelion factor: harness {row['perihelion']!r}, Lean {lean['perihelion_factor']}")
        out, route = ask_or_none(t, "gravity.light.deflection", {"mu": mu, "b": [b]})
        row["deflection_route"] = route
        if out is not None:
            row["deflection"] = float(np.asarray(out["angle"]).ravel()[0]) / (4 * mu / (c * c * b))
            if not close(row["deflection"], float(lean["deflection_factor"]), TOL_FACTOR):
                bad(f"deflection factor: harness {row['deflection']!r}, Lean {lean['deflection_factor']}")
        row["extra_pull"] = extra
        # 4. the number an eval scores
        if mercury is not None:
            ev, q = mercury
            i = q.inputs
            einstein = 6 * math.pi * i["mu"] / (c * c * i["a"] * (1 - i["e"] ** 2))
            predicted_lean = float(np.ravel(ev.model({q.key: {"advance_per_orbit": float(lean["perihelion_factor"]) * einstein}}))[0])
            out, _ = ask_or_none(t, q.capability, dict(i))
            row["mercury"] = {"lean": predicted_lean, "measured": float(ev.y[0]),
                              "sigma": float(ev.sigma[0]) if ev.sigma is not None else None}
            if out is not None:
                predicted = float(np.ravel(ev.model({q.key: out}))[0])
                row["mercury"]["harness"] = predicted
                score = ev.chi2([predicted])
                row["mercury"]["passes"] = bool(score.p_value() >= ev.pass_p)
                if not extra and not close(predicted, predicted_lean, TOL_FACTOR):
                    bad(f"Mercury: harness {predicted!r}, Lean factor times the Einstein value {predicted_lean!r}")
    return row


# -- claude-medium, capillary: the stated formulas (Theories/ClaudeMedium/Defs.lean), transcribed ----

def simple_mu(x):
    return x / (1.0 + x)


def simple_g(a0, g_bar):
    return 0.5 * (g_bar + np.sqrt(g_bar * g_bar + 4.0 * g_bar * a0))


def screened_g(a0, g_bar):
    return g_bar / -np.expm1(-np.sqrt(g_bar / a0))


def check_response(label, sandbox):
    """Numbers from gravity.weak_field.acceleration_relation against what Challenge.lean states."""
    rows = []
    kind = "simple" if label.endswith("capillary-simple") else "screened"
    with open_theory(label, sandbox) as t:
        a0 = float(t.params["a0"])
        y = np.logspace(-8, 8, 65)
        g_bar = y * a0
        g = np.asarray(t.call("gravity.weak_field.acceleration_relation", {"g_bar": g_bar})["g_obs"], dtype=float)

        def add(theorem, what, value, bound):
            rows.append({"id": label, "theorem": theorem, "what": what, "value": float(value), "bound": bound,
                         "ok": bool(value <= bound)})

        if kind == "simple":
            add("simple_eq_response", "max |g_impl / simpleG - 1|", np.max(np.abs(g / simple_g(a0, g_bar) - 1)), 1e-12)
            add("simple_solves", "max |mu(g/a0) g / g_bar - 1|", np.max(np.abs(simple_mu(g / a0) * g / g_bar - 1)), 1e-12)
            add("simple_response (Newtonian)", "|g/g_bar - 1| at g_bar = 1e8 a0", abs(g[-1] / g_bar[-1] - 1), 2e-8)
            add("simple_response (deep)", "|g/sqrt(g_bar a0) - 1| at g_bar = 1e-8 a0",
                abs(g[0] / math.sqrt(g_bar[0] * a0) - 1), 1e-4)
            add("simple_excess", "|(g - g_bar)/a0 - 1| at g_bar = 1e8 a0", abs((g[-1] - g_bar[-1]) / a0 - 1), 1e-6)
        else:
            add("screened_eq_response", "max |g_impl / screenedG - 1|", np.max(np.abs(g / screened_g(a0, g_bar) - 1)), 1e-12)
            decay = np.exp(-np.sqrt(y))
            big = y >= 1.0
            excess = g[big] - g_bar[big]
            closed = g_bar[big] * decay[big] / (1.0 - decay[big])
            add("screened_excess_eq", "max |excess - closed form| / g_bar, g_bar >= a0",
                np.max(np.abs(excess - closed) / g_bar[big]), 1e-14)
            add("screened_response (Newtonian)", "|g/g_bar - 1| at g_bar = 1e8 a0", abs(g[-1] / g_bar[-1] - 1), 1e-15)
            add("screened_response (deep)", "|g/sqrt(g_bar a0) - 1| at g_bar = 1e-8 a0",
                abs(g[0] / math.sqrt(g_bar[0] * a0) - 1), 1e-4)
            add("screened_excess", "(g - g_bar)/a0 at g_bar = 1e8 a0", abs(g[-1] - g_bar[-1]) / a0, 1e-15)
    return rows


def selftest(claims, const, sandbox):
    """Each tampering must produce a mismatch; the untouched claims must not."""
    import copy
    entry = next(e for e in claims if "binyamin-at@isotropic" in e["ids"])
    label = "binyamin-at@isotropic"
    cases = {"untouched": (lambda e: None, False)}

    def wrong_beta(e):
        e["beta"] = "1/1"
        e["perihelion_factor"] = "1/1"

    def wrong_gamma(e):
        e["gamma"] = "999/1000"

    def wrong_sample(e):
        s = e["static_metric_samples"][2]
        s["dC"] = str(frac(s["dC"]) * (1 + Fraction(1, 10 ** 9)))

    cases.update({"beta 0 -> 1 (the value of general relativity)": (wrong_beta, True),
                  "gamma 1 -> 999/1000": (wrong_gamma, True),
                  "one sample of dC off by 1e-9": (wrong_sample, True)})
    ok = True
    for name, (tamper, expect) in cases.items():
        e = copy.deepcopy(entry)
        tamper(e)
        found = bool(check_static(e, label, const, sandbox, None)["problems"])
        print(f"{'ok  ' if found == expect else 'FAIL'}  {name}: mismatch {'reported' if found else 'not reported'}")
        ok = ok and found == expect
    return 0 if ok else 1


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--claims", default=str(HERE / "claims.json"))
    parser.add_argument("--json", help="also write the rows to this file")
    parser.add_argument("--no-sandbox", action="store_true", help="run theories without landrun")
    parser.add_argument("--selftest", action="store_true", help="check that tampered claims are caught")
    args = parser.parse_args(argv)
    sandbox = not args.no_sandbox
    claims = json.loads(Path(args.claims).read_text())
    const = constants.in_system(units.SI)
    if args.selftest:
        return selftest(claims, const, sandbox)
    mercury = mercury_eval()

    rows = []
    for entry in claims:
        for label in entry["ids"]:
            try:
                rows.append(check_static(entry, label, const, sandbox, mercury))
            except Exception as problem:
                rows.append({"id": label, "problems": [f"{type(problem).__name__}: {problem}"], "lean": {}})

    head = ["implementation", "gamma Lean", "ppn", "metric", "beta Lean", "ppn", "metric",
            "metric max dev", "perihelion Lean", "harness", "deflection Lean", "harness", ""]
    table = [head]
    for r in rows:
        lean = r.get("lean", {})
        table.append([r["id"], lean.get("gamma", "-"), fmt(r.get("gamma_ppn")), fmt(r.get("gamma_metric"), 9),
                      lean.get("beta", "-"), fmt(r.get("beta_ppn")), fmt(r.get("beta_metric"), 9),
                      fmt(r.get("metric_dev"), 2), lean.get("perihelion_factor", "-"),
                      fmt(r.get("perihelion"), 9) + ("*" if r.get("extra_pull") else ""),
                      lean.get("deflection_factor", "-"), fmt(r.get("deflection"), 9),
                      "ok" if not r["problems"] else "MISMATCH"])
    widths = [max(len(str(line[i])) for line in table) for i in range(len(head))]
    print("Static line element: proved in Lean (exact) against returned by the implementation\n")
    for n, line in enumerate(table):
        print("  ".join(str(cell).ljust(w) for cell, w in zip(line, widths)).rstrip())
        if n == 0:
            print("  ".join("-" * w for w in widths))
    print("\n'ppn': gravity.ppn answered by the theory ('-' = not answered).  'metric': read by the harness off"
          "\ngravity.static_metric.  'metric max dev': largest relative difference between the implementation's"
          "\ndA, dB, dC and Lean's rational line element over the sampled radii.  '*': this variant adds a"
          "\nnon-metric pull to orbits; the orbital factor is shown, not compared (see the response table).")

    if any("mercury" in r for r in rows):
        print("\nMercury's perihelion, arcsec per century: Lean factor times the Einstein value, what the harness"
              "\nscores, and the measurement (evals/solar/mercury-perihelion)\n")
        m_table = [["implementation", "Lean", "harness", "measured", "sigma", "eval verdict"]]
        for r in rows:
            m = r.get("mercury")
            if m:
                verdict = "-" if "passes" not in m else ("pass" if m["passes"] else "fail")
                m_table.append([r["id"] + ("*" if r.get("extra_pull") else ""), fmt(m["lean"], 8), fmt(m.get("harness"), 8),
                                fmt(m["measured"], 8), fmt(m["sigma"], 2), verdict])
        widths = [max(len(str(line[i])) for line in m_table) for i in range(len(m_table[0]))]
        for n, line in enumerate(m_table):
            print("  ".join(str(cell).ljust(w) for cell, w in zip(line, widths)).rstrip())
            if n == 0:
                print("  ".join("-" * w for w in widths))

    response_rows = []
    for label in ("claude-medium@capillary-simple", "claude-medium@capillary"):
        try:
            response_rows += check_response(label, sandbox)
        except Exception as problem:
            response_rows.append({"id": label, "theorem": "-", "what": f"{type(problem).__name__}: {problem}",
                                  "value": float("nan"), "bound": 0.0, "ok": False})
    print("\nWeak-field response: the numbers returned for gravity.weak_field.acceleration_relation against"
          "\nthe statements proved in Theories/ClaudeMedium (65 values of g_bar/a0 from 1e-8 to 1e8)\n")
    r_table = [["implementation", "theorem", "quantity", "value", "bound", ""]]
    for r in response_rows:
        r_table.append([r["id"], r["theorem"], r["what"], fmt(r["value"], 3), fmt(r["bound"], 3), "ok" if r["ok"] else "MISMATCH"])
    widths = [max(len(str(line[i])) for line in r_table) for i in range(len(r_table[0]))]
    for n, line in enumerate(r_table):
        print("  ".join(str(cell).ljust(w) for cell, w in zip(line, widths)).rstrip())
        if n == 0:
            print("  ".join("-" * w for w in widths))

    problems = [(r["id"], p) for r in rows for p in r["problems"]]
    problems += [(r["id"], f"{r['theorem']}: {r['what']} = {r['value']!r} exceeds {r['bound']!r}")
                 for r in response_rows if not r["ok"]]
    if args.json:
        Path(args.json).write_text(json.dumps({"static": rows, "response": response_rows}, indent=1, default=str))
    print()
    if problems:
        for label, text in problems:
            print(f"MISMATCH {label}: {text}")
        return 1
    print(f"all {len(rows)} implementations agree with the Lean claims; {len(response_rows)} response checks hold")
    return 0


if __name__ == "__main__":
    sys.exit(main())
