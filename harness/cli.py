"""Command line:  ./pe <command>"""
import argparse
import fnmatch
import json
import os
import sys
import time

from . import evalspec, paths, scoreboard, scoring as scoring_module, selftest as selftest_module
from . import theory as theory_module
from .oracle import write_oracle
from .run import run_cell


def _select(available, patterns):
    if not patterns:
        return available
    chosen = [name for name in available if any(fnmatch.fnmatch(name, pattern) or name == pattern for pattern in patterns)]
    missing = [pattern for pattern in patterns if not any(fnmatch.fnmatch(name, pattern) or name == pattern for name in available)]
    if missing:
        sys.exit(f"nothing matches: {', '.join(missing)}")
    return chosen


def command_scan(arguments):
    from . import answer_scan
    answered = {key for key, result in scoreboard.load_results().items() if result["score"]["all"]["verdict"] not in ("ABSTAIN", "ERROR")}
    answer_scan.main(theory_module.discover(), answered, weak=arguments.weak)
    return 0


def command_list(arguments):
    print("evals:")
    for eval_id in evalspec.discover():
        spec = evalspec.load_spec(eval_id)[1]
        print(f"  {eval_id:44s} {spec['observable']:32s} {spec['title']}")
    print("theories:")
    for name in theory_module.discover():
        manifest = theory_module.load_manifest(name)
        print(f"  {name:24s} {manifest.get('kind', 'theory'):12s} {len(manifest['observables']):3d} observables, {len(manifest['parameters'])} parameters")
    return 0


def command_run(arguments):
    eval_ids = _select(evalspec.discover(), arguments.eval)
    # The red team's cheat fixtures (theories/_cheat_*) run only when asked for by name.
    names = [name for name in _select(theory_module.discover(), arguments.theory)
             if arguments.theory or not name.startswith("_cheat_")]
    if any(name == "_oracle" for name in names):
        write_oracle(eval_ids)
    started = time.time()
    for eval_id in eval_ids:
        try:
            evaluation = evalspec.load(eval_id)
        except evalspec.DataMissing as error:
            print(f"SKIP {eval_id}: {error}")
            continue
        except Exception as error:  # a half-written eval must not stop the run
            print(f"BROKEN {eval_id}: {type(error).__name__}: {error}")
            continue
        def one_cell(name):
            try:
                manifest = theory_module.load_manifest(name)
            except Exception as error:  # a manifest being edited while we run
                return f"BROKEN   {name:22s} {eval_id:44s} manifest does not load: {type(error).__name__}: {str(error)[:80]}"
            result, answers = run_cell(manifest, evaluation, sandbox=not arguments.no_sandbox, probes=not arguments.no_probes)
            path = scoreboard.result_path(name, eval_id)
            path.parent.mkdir(parents=True, exist_ok=True)
            slim = dict(result)
            slim["score"] = {key: value for key, value in result["score"].items() if key != "per_case"}
            slim["score"]["per_case"] = [{key: row[key] for key in ("id", "split", "status", "reason") if key in row} |
                                         {"chi2": sum(block["chi2"] for block in row["blocks"].values()),
                                          "n": sum(block["n"] for block in row["blocks"].values())}
                                         for row in result["score"]["per_case"]]
            for key in ("started", "wall_seconds"):
                slim.pop(key, None)
            slim["theory_seconds"] = round(slim.get("theory_seconds", 0.0), 2)
            if result["score"]["all"]["n"] and result["score"]["all"]["n"] <= 200:
                # Small evals keep what the theory actually answered, next to the score.
                slim["answers"] = {case_id: answer.get("outputs") for case_id, answer in answers.items() if "outputs" in answer}
            temporary = path.with_suffix(f".tmp{os.getpid()}")
            temporary.write_text(json.dumps(slim, indent=1, sort_keys=True) + "\n", encoding="utf-8")
            os.replace(temporary, path)         # atomic: a scoreboard built meanwhile never reads half a file
            score = result["score"]["all"]
            flags = f"  [{', '.join(result['flags'])}]" if result["flags"] else ""
            if score["verdict"] in ("ABSTAIN", "ERROR"):
                if score["verdict"] == "ABSTAIN" and arguments.quiet:
                    return None
                reason = next((row.get("reason", "") for row in result["score"]["per_case"] if row["status"] != "ok"), "")
                return f"{score['verdict']:8s} {name:22s} {eval_id:44s} {reason[:160]}"
            return (f"{score['verdict']:8s} {name:22s} {eval_id:44s} closeness {100 * score['closeness']:5.1f}%  "
                    f"chi2/dof {score['chi2_per_dof']:10.4g}  ({score['sigma']:.1f} sigma){flags}")

        scoring_module.available_by_case(evaluation)        # computed once, before the cells share the eval
        if arguments.jobs > 1:
            from concurrent.futures import ThreadPoolExecutor
            with ThreadPoolExecutor(max_workers=arguments.jobs) as pool:
                lines = list(pool.map(one_cell, names))
        else:
            lines = [one_cell(name) for name in names]
        for line in lines:
            if line:
                print(line, flush=True)
    partial = bool(arguments.theory or arguments.eval)
    if arguments.no_board or (partial and not arguments.board):
        # A run of some theories or some evals does not rewrite the page: results/ is not tracked, so in a fresh
        # clone a small run would replace the committed board of the last full run by a board of a few cells.
        why = "--no-board" if arguments.no_board else "a partial run; add --board, or run ./pe scoreboard, to rebuild it from results/"
        print(f"cells written to results/ ({time.time() - started:.1f} s); scoreboard and index.html not rebuilt ({why})")
        return 0
    _write_page(scoreboard.build(record=arguments.record))
    print(f"scoreboard written to scoreboard/SCOREBOARD.md and index.html ({time.time() - started:.1f} s)")
    return 0


def command_selftest(arguments):
    failed = 0
    for eval_id in _select(evalspec.discover(), arguments.eval):
        try:
            ok, checks = selftest_module.selftest(eval_id, sandbox=not arguments.no_sandbox)
        except evalspec.DataMissing as error:
            print(f"SKIP {eval_id}: {error}")
            continue
        print(f"{'ok  ' if ok else 'FAIL'} {eval_id}")
        for label, passed, detail in checks:
            print(f"     {'ok  ' if passed else 'FAIL'} {label:30s} {detail}")
        failed += not ok
    return 1 if failed else 0


def _write_page(board):
    """index.html in the repository root, from the board just built.  A failure here must not lose a run."""
    try:
        from . import html
        html.write_index(board)
    except Exception as error:
        print(f"index.html not written: {type(error).__name__}: {error}", file=sys.stderr)
    return board


def command_scoreboard(arguments):
    board = _write_page(scoreboard.build(record=arguments.record))
    print(f"{len(board['theories'])} theories x {len(board['evals'])} evals -> scoreboard/SCOREBOARD.md")
    return 0


def command_dev_data(arguments):
    evaluation = evalspec.load(arguments.eval)
    cases = [{key: case[key] for key in ("id", "inputs", "targets", "sigma", "cov", "corr_frac", "free_offset", "calibration", "meta")
              if key in case} for case in evaluation.cases if case["split"] == "dev"]
    json.dump(evalspec.canonical({"eval": evaluation.id, "observable": evaluation.observable, "split": "dev", "cases": cases}), sys.stdout)
    return 0


def command_doctor(arguments):
    landrun = paths.landrun_binary()
    print(f"sandbox (landrun): {landrun or 'NOT FOUND -- theories would run unsandboxed and every result is flagged; see Requirements in README.md'}")
    print(f"uploads root:      {paths.uploads_root()} ({'present' if paths.uploads_root().exists() else 'absent'})")
    for eval_id in evalspec.discover():
        try:
            evaluation = evalspec.load(eval_id)
            problems = selftest_module.check_provenance(evaluation)
            print(f"  {'ok  ' if not problems else 'WARN'} {eval_id}: {len(evaluation.cases)} cases{'; ' + '; '.join(problems) if problems else ''}")
        except evalspec.DataMissing as error:
            print(f"  SKIP {eval_id}: {error}")
        except Exception as error:
            print(f"  FAIL {eval_id}: {type(error).__name__}: {error}")
    return 0


def command_skeleton(arguments):
    from . import skeleton_check
    names = sorted(path.name for path in paths.THEORIES.iterdir() if (path / "theory.yaml").exists())
    if arguments.theory:
        import fnmatch
        names = [name for name in names if any(fnmatch.fnmatch(name, pattern) for pattern in arguments.theory)]
    skeleton_check.main(names, sandbox=not arguments.no_sandbox, jobs=arguments.jobs)
    return 0


def command_report(arguments):
    from . import html, report
    board = scoreboard.build()
    print("wrote " + ", ".join("scoreboard/" + name for name in report.build()))
    html.write_index(board)                 # the double-clickable page in the repository root
    print("wrote index.html")
    if arguments.screenshot:
        print("wrote " + ", ".join("scoreboard/" + name for name in html.screenshot()))
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(prog="pe", description="Theory-agnostic physics evals.")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="evals and theories").set_defaults(function=command_list)
    run = commands.add_parser("run", help="run theories against evals and rebuild the scoreboard")
    run.add_argument("--theory", "-t", action="append", help="name or glob; repeatable")
    run.add_argument("--eval", "-e", action="append", help="id or glob; repeatable")
    run.add_argument("--no-probes", action="store_true", help="skip jitter and GDF probes")
    run.add_argument("--no-sandbox", action="store_true", help="run theories without Landlock (flagged)")
    run.add_argument("--record", action="store_true", help="append a line to scoreboard/history.jsonl")
    run.add_argument("--jobs", "-j", type=int, default=1, help="theories run in parallel per eval")
    run.add_argument("--quiet", "-q", action="store_true", help="do not list abstentions")
    run.add_argument("--no-board", action="store_true", help="write the cells and stop: do not rebuild scoreboard/ and index.html (the rebuild reads every theory and takes a while)")
    run.add_argument("--board", action="store_true", help="rebuild scoreboard/ and index.html after a run of some theories or some evals (a full run always does)")
    run.set_defaults(function=command_run)
    test = commands.add_parser("selftest", help="prove that evals are tests: noise fails, the oracle is caught")
    test.add_argument("--eval", "-e", action="append")
    test.add_argument("--no-sandbox", action="store_true")
    test.set_defaults(function=command_selftest)
    board = commands.add_parser("scoreboard", help="rebuild scoreboard/ from results/")
    board.add_argument("--record", action="store_true")
    board.set_defaults(function=command_scoreboard)
    dev = commands.add_parser("dev-data", help="print the dev split of an eval as JSON, for fitting parameters")
    dev.add_argument("eval")
    dev.set_defaults(function=command_dev_data)
    commands.add_parser("oracle", help="regenerate the oracle fixture").set_defaults(function=lambda arguments: print(f"{write_oracle()} answers") or 0)
    commands.add_parser("doctor", help="check sandbox, data and evals").set_defaults(function=command_doctor)
    scan = commands.add_parser("scan", help="list numbers a theory carries that equal a number it is scored on")
    scan.add_argument("--weak", action="store_true", help="compare literals from three digits on (for evals with coarse targets; expect coincidences)")
    scan.set_defaults(function=command_scan)
    skeleton = commands.add_parser("skeleton", help="re-ask every Python theory with its comments and docstrings removed; a changed answer means it reads its own prose")
    skeleton.add_argument("--theory", "-t", action="append", help="name or glob; repeatable")
    skeleton.add_argument("--no-sandbox", action="store_true")
    skeleton.add_argument("--jobs", "-j", type=int, default=4)
    skeleton.set_defaults(function=command_skeleton)
    report = commands.add_parser("report", help="draw scoreboard/*.png and write index.html, the page to open in a browser")
    report.add_argument("--screenshot", action="store_true", help="also draw scoreboard/index.png, index_board.png and index_full.png from index.html with headless Chrome")
    report.set_defaults(function=command_report)
    arguments = parser.parse_args(argv)
    return arguments.function(arguments)


if __name__ == "__main__":
    sys.exit(main())
