"""Command line:  python3 -m pe {list,run,report,check,explain,diff}"""
from __future__ import annotations

import argparse
import json
import sys

from . import evals as evals_module
from . import report, run as run_module, spec
from .theory import Manifest, discover


def main(argv=None):
    parser = argparse.ArgumentParser(prog="pe", description="Theory-agnostic physics evals.")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list", help="list capabilities, evals and theories")
    r = sub.add_parser("run", help="run theories against evals; writes results/latest.json and LEADERBOARD.md")
    r.add_argument("-t", "--theory", action="append", help="only theories whose label contains this (repeatable)")
    r.add_argument("-e", "--eval", action="append", help="only evals whose domain/id contains this (repeatable)")
    r.add_argument("--no-sandbox", action="store_true")
    r.add_argument("--no-probes", action="store_true")
    r.add_argument("--noise-seeds", type=int, default=15)
    r.add_argument("-j", "--jobs", type=int, default=None, help="theories run in parallel (default: up to 4)")
    r.add_argument("--no-save", action="store_true", help="print the table, leave results/ alone")
    r.add_argument("--out", help="write the results JSON here instead of results/latest.json (no leaderboard)")
    sub.add_parser("report", help="regenerate LEADERBOARD.md from results/latest.json")
    k = sub.add_parser("check", help="verify the controls: noise fails everywhere, references pass, the table is flagged")
    k.add_argument("--results", help="check this results JSON instead of results/latest.json")
    x = sub.add_parser("explain", help="why a theory gets its verdict on an eval: route, parameters, largest pulls")
    x.add_argument("theory")
    x.add_argument("eval")
    d = sub.add_parser("diff", help="what changed between two results files (default: git HEAD version vs working copy)")
    d.add_argument("old", nargs="?")
    d.add_argument("new", nargs="?")
    args = parser.parse_args(argv)

    if args.command == "explain":
        from . import explain
        explain.explain(args.theory, args.eval)
        return 0

    if args.command == "diff":
        import subprocess
        from . import history
        latest = run_module.RESULTS / "latest.json"
        new = json.loads(open(args.new or latest).read())
        if args.old:
            old = json.loads(open(args.old).read())
        else:
            shown = subprocess.run(["git", "-C", str(run_module.ROOT), "show", "HEAD:results/latest.json"],
                                   capture_output=True, text=True)
            if shown.returncode != 0:
                print("no committed results/latest.json to compare with")
                return 2
            old = json.loads(shown.stdout)
        return 1 if history.diff(old, new) else 0

    if args.command == "list":
        catalogue = spec.load()
        print(f"{len(catalogue)} capabilities")
        for name, cap in catalogue.items():
            print(f"  {name}({', '.join(cap.inputs)}) -> {', '.join(cap.outputs)}")
        evs = evals_module.load_all()
        print(f"{len(evs)} evals")
        for ev in evs:
            print(f"  {ev.domain}/{ev.id}  [{ev.split}, {ev.y.size} points]  needs {', '.join(ev.capabilities())}")
        print("theories")
        for directory in discover():
            m = Manifest(directory)
            print(f"  {m.id} ({m.kind}) variants: {', '.join(m.variants)}")
        return 0

    if args.command == "run":
        results = run_module.run(args.theory, args.eval, sandbox=not args.no_sandbox,
                                 do_probes=not args.no_probes, noise_seeds=args.noise_seeds, jobs=args.jobs)
        if args.out:
            run_module.save(results, args.out)
        elif not args.no_save:
            previous = None
            latest = run_module.RESULTS / "latest.json"
            if (args.theory or args.eval) and latest.is_file():
                previous = json.loads(latest.read_text(encoding="utf-8"))
            if args.eval and previous is not None:
                print("(partial eval selection: results/latest.json left unchanged)")
            else:
                results = run_module.merge(previous, results) if args.theory else results
                run_module.save(results)
                report.write(results)
                if not args.theory:
                    from . import history
                    history.append(results)
        _print(results)
        return 0

    if args.command == "report":
        print(report.write())
        return 0

    if args.command == "check":
        from . import controls
        problems = controls.check(json.loads(open(args.results).read()) if args.results else None)
        for problem in problems:
            print("CONTROL FAILED:", problem)
        print("CONTROLS_OK" if not problems else f"{len(problems)} control failure(s)")
        return 1 if problems else 0


def _print(results):
    rows = report.summarise(results)
    width = max(len(r["label"]) for r in rows) if rows else 10
    print(f"\n{'theory'.ljust(width)}  pass part fail none  skill  params  digits  probes(R/U/C)")
    for r in rows:
        c = r["counts"]
        flags = "".join({True: "+", False: "x", None: "?"}[r["probes"][k]]
                        for k in ("determinism", "unit_covariance", "continuity"))
        print(f"{r['label'].ljust(width)}  {c['pass']:4d} {c['partial']:4d} {c['fail'] + c['error']:4d} {c['declined']:4d}  "
              f"{r['overall_skill']:.2f}   {r['k_free']:3d}+{r['k_local']:<3d} {r['typed_digits']:6d}  {flags}")


if __name__ == "__main__":
    sys.exit(main())
