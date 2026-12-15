"""How much room do the evals leave the Einstein-aether couplings?

The harness fits the four couplings of theories/einstein-aether on the evals that respond to
them and finds chi-squared flat around the best fit (the data give upper limits, not values),
so its results carry no 'parameter_sigma'.  This script asks the same theory, through the same
harness code, two questions:

  1. one coupling at a time, the others held at the harness's fitted values: at what value has
     the summed chi-squared of the responding evals risen by 3.84 (95 per cent, one parameter)?
  2. along the tuned branch c14 = c2 with c13 -> 0, where alpha2 vanishes identically
     (Oost, Mukohyama & Wang 2018, Eq. 3.23): how far can c14 go?

Run from the repository root (after a run that includes einstein-aether):
    python3 evals/preferred-frame/_tools/aether_limits.py [results.json]
"""
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from pe import evals as pe_evals                      # noqa: E402
from pe.theory import Theory, TheoryDeclined          # noqa: E402

RISE = 3.84


def main():
    results = json.loads(Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "results" / "latest.json").read_text())
    entry = results["theories"]["einstein-aether"]
    fitted = {name: p["value"] for name, p in entry["parameters"].items()}
    used = sorted({e for p in entry["parameters"].values() for e in p.get("responds", [])})
    evs = [ev for ev in pe_evals.load_all() if ev.id in used]
    with Theory(ROOT / "theories" / "einstein-aether") as theory:
        priors = {p.name: (p.lo, p.hi) for p in theory.manifest.parameters}

        def chi2(**values):
            theory.params.update(fitted)
            theory.params.update(values)
            total, parts = 0.0, {}
            for ev in evs:
                try:
                    parts[ev.id] = ev.evaluate_theory(theory).chi2
                except TheoryDeclined:
                    parts[ev.id] = 0.0
                total += parts[ev.id]
            return total, parts

        base, _ = chi2()
        print(f"evals: {', '.join(ev.id for ev in evs)}")
        print(f"fitted by the harness: " + ", ".join(f"{k} = {v:.3g}" for k, v in fitted.items()) + f"   (chi2 {base:.3f})")

        def crossing(make):
            """Smallest x in the scanned range at which chi2 rises by RISE, by bisection in log x."""
            lo, hi = make.range
            xs = [lo * (hi / lo) ** (i / 400) for i in range(401)]
            previous = None
            for x in xs:
                total, parts = chi2(**make(x))
                if total - base > RISE:
                    if previous is None:
                        return x, parts
                    a, b = previous, x
                    for _ in range(60):
                        m = math.sqrt(a * b)
                        if chi2(**make(m))[0] - base > RISE:
                            b = m
                        else:
                            a = m
                    total, parts = chi2(**make(b))
                    return b, parts
                previous = x
            return None, None

        def report(label, make):
            x, parts = crossing(make)
            if x is None:
                worst = max(chi2(**make(v))[0] - base
                            for v in [make.range[0] * (make.range[1] / make.range[0]) ** (i / 200) for i in range(201)])
                print(f"  {label:<34} no limit inside the prior [{make.range[0]:g}, {make.range[1]:g}] "
                      f"(largest rise of chi2: {worst:.2g})")
            else:
                _, at_base = chi2()
                culprit = max(parts, key=lambda k: parts[k] - at_base[k])
                print(f"  {label:<34} < {x:.2e}   (limited by {culprit})")

        print("1. one coupling at a time, the others at their fitted values; 95 per cent upper limits:")
        for name in ("c13", "c14", "c1", "c2"):
            make = lambda x, name=name: {name: x}
            make.range = (max(priors[name][0], fitted[name]), priors[name][1])
            report(name, make)
        print("   and downwards:")
        for name in ("c1", "c2"):
            make = lambda x, name=name: {name: fitted[name] * priors[name][0] / x}
            make.range = (priors[name][0], fitted[name])
            x, parts = crossing(make)
            if x is None:
                print(f"  {name:<34} no lower limit inside the prior")
            else:
                print(f"  {name:<34} > {fitted[name] * priors[name][0] / x:.2e}")
        print("2. the tuned branch c14 = c2 (alpha2 = 0 identically when c13 = 0), c13 and c1 as fitted:")
        make = lambda x: {"c14": x, "c2": x}
        make.range = (1.0e-12, 1.0)
        report("c14 = c2", make)
        print("   and how finely c2 must follow c14 there (c14 = 1e-6, c2 = c14 (1 + d)):")
        make = lambda d: {"c14": 1.0e-6, "c2": 1.0e-6 * (1.0 + d)}
        make.range = (1.0e-8, 1.0)
        report("d = c2/c14 - 1", make)


if __name__ == "__main__":
    main()
