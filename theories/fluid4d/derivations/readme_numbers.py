"""The numbers README.md states about the board, read from scoreboard/scoreboard.json.  No physics; run from the
repository root: python3 theories/fluid4d/derivations/readme_numbers.py [cells].  The column for version 0.4 is typed:
0.4 is not on the board; its four numbers by the final board's measure are those of journal/0008, section "Numbers"."""
import json, sys
b = json.load(open("scoreboard/scoreboard.json")); T = "fluid4d"
r = next(x for x in b["theories"] if x["theory"] == T); m, v, s = r["metadata"], r["versus_reference"], r["sharing"]
counted = {e["id"] for e in b["evals"] if e.get("counts")}
cells = {k.split("::")[1]: c for k, c in sorted(b["cells"].items()) if k.startswith(T + "::")}
strict = sum(1 for e, c in cells.items() if e in counted and c["verdict"] == "PASS")
rows = [("description length, bits (own code + borrowed code + parameters + charges + command line)", "122.6 kbit", f"{m['description_bits']:,.0f}"),
        ("of which own code / borrowed code (the SDK's physics helpers included) / command line", "38.5 kbit / – / –", f"{m['own_code_bits']:,.0f} / {m['borrowed_code_bits']:,.0f} / {m['command_bits']:,.0f}"),
        ("knob bits (fitted or carried)", "–", f"{r['knob_bits']:.0f}"),
        ("declared parameters", "18", f"{m['parameters_total']} ({', '.join(f'{n} {k}' for k, n in sorted(m['parameters'].items()))})"),
        ("charged choices", "4", f"{m['declared_charge_bits']:.0f} bits"),
        ("firm passes on counted evals (strict passes)", "–", f"{r['counted_PASS']} ({strict})"),
        ("of those, its own (N) / known beforehand (S) / not its own", "–", f"{r['N']} / {r['S']} / {v['passes_borrowed']}"),
        ("answers on counted evals (identical to the status quo's)", "–", f"{v['answers']} ({v['identical']})"),
        ("where they differ from the status quo's: better / same / worse", "–", f"{v['better']} / {v['same']} / {v['worse']}"),
        ("breadth (mean closeness over counted packs, out of scope = 0)", "–", f"{100 * r['breadth']:.1f}%"),
        ("all evals: PASS / TENSION / FAIL / declined", "–", f"{r['PASS']} / {r['TENSION']} / {r['FAIL']} / {r['ABSTAIN']}"),
        ("imported share of the executed code (in borrowed files / own lines that are another row's physics)", "–", f"{s['imported_share']:.2f} ({s['borrowed_share']:.2f} / {s['retyped_share']:.2f})"),
        ("unseen share of the cosmic energy", "–", f"{r['unseen_share']:.3f}")]
print("| | 0.4 | 0.5 |\n|---|---|---|"); [print("| " + " | ".join(row) + " |") for row in rows]
print(f"\nboard: generated {b['generated']}, commit {b['commit']}; {len(b['evals'])} evals, {len(counted)} counted; version {r['version']}")
if sys.argv[1:] == ["cells"]:
    print("\n| eval | counted | verdict | sigma | closeness | counts as |\n|---|---|---|---|---|---|")
    for e, c in cells.items():
        if c["verdict"] != "ABSTAIN":
            print(f"| `{e}` | {'yes' if e in counted else 'no'} | {c['verdict']} | {c['sigma']:.3g} | {100 * c['closeness']:.1f}% | {c['counts_as'] or '–'} |")
