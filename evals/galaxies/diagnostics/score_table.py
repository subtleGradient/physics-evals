#!/usr/bin/env python3
"""Markdown tables of the galaxy evals from results/ (run ./pe run -e 'galaxies/*' first).

    python3 evals/galaxies/diagnostics/score_table.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from harness import evalspec, scoring  # noqa: E402

EVALS = ["galaxies/sparc-rotation-curves", "galaxies/sparc-outer-from-inner", "galaxies/sparc-btfr",
         "galaxies/sparc-rar-binned", "galaxies/kids-lensing-rar", "galaxies/slacs-light-vs-matter"]
ORDER = ["newton", "asymmetric-tensor", "status-quo", "mond", "_spline", "_halofit", "_noise", "_oracle"]
BAND = {"chi2_per_dof_max": 2.0}


def band(value):
    return "PASS" if value <= 2.0 else ("TENSION" if value <= 4.0 else "FAIL")


def main():
    names = ORDER + sorted(p.name for p in (ROOT / "results").iterdir()
                           if p.is_dir() and p.name not in ORDER and not p.name.startswith("_cheat_"))
    for eval_id in EVALS:
        spec = evalspec.load_spec(eval_id)[1]
        rule = spec["scoring"].get("pass", {})
        both = "chi2_per_dof_max" in rule and eval_id in EVALS[:2]
        print(f"### {eval_id}\n")
        header = "| theory | verdict | closeness | pooled χ²/dof | median galaxy χ²/n |" + (" pooled rule | median rule |" if both else "") + " holdout χ²/dof | fitted dof per galaxy (measured) | flags |"
        print(header)
        print("|" + "---|" * (header.count("|") - 1))
        for name in names:
            path = ROOT / "results" / name / (eval_id.replace("/", "__") + ".json")
            if not path.exists():
                continue
            result = json.loads(path.read_text())
            score = result["score"]["all"]
            if score["verdict"] in ("ABSTAIN", "ERROR", "UNSCORED"):
                if name in ORDER:
                    print(f"| {name} | {score['verdict'].lower()} |" + " |" * (header.count("|") - 3))
                continue
            median = score.get("median_case_chi2_per_n") if score["cases"] > 1 else None
            gdf = (result.get("probes") or {}).get("fit")
            holdout = result["score"].get("holdout", {})
            row = [name, f"**{score['verdict']}{' (marginal)' if score.get('marginal') else ''}**", f"{100 * score['closeness']:.1f}%", f"{score['chi2_per_dof']:.3g}",
                   "" if median is None else f"{median:.3g}"]
            if both:
                row += [band(score["chi2_per_dof"]), band(median)]
            row += [f"{holdout['chi2_per_dof']:.3g}" if holdout.get("chi2_per_dof") == holdout.get("chi2_per_dof") and holdout else "",
                    f"{gdf['rank_per_case']:.2f} of {gdf['points_per_case']:.1f} points" if gdf else "",
                    ", ".join(result.get("flags", []))]
            print("| " + " | ".join(row) + " |")
        print()


if __name__ == "__main__":
    main()
