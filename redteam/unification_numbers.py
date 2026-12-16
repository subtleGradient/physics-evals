#!/usr/bin/env python3
"""What the board's measures say of the third session's fixtures: one line per fixture, next to a few real rows.

    python3 redteam/unification_numbers.py [more row names]

Columns: description length and knob bits; counted answers; own-code firm passes, of which not identical to the
status quo's, of which on questions that no probe moved ('unprobed'), of which 'selected'; the mean over sectors of
the row's own part; lines shared between sectors and imported share (sharing.measure); flags and the skeleton check.

Builds the scoreboard in memory from results/ exactly as ./pe scoreboard does, with its output directory pointed at
a temporary one, so that scoreboard/ and index.html are not touched.  Run the fixtures first (redteam/README.md).
"""
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from harness import paths, scoreboard                        # noqa: E402

FIXTURES = ["_cheat_retype_jitter", "_cheat_one_mechanism", "_cheat_comment_shell", "_cheat_build_from_tests",
            "_cheat_trace_words", "_cheat_small_integers", "_cheat_texlive_tables",
            "_cheat_file_name", "_cheat_command_line", "_cheat_top_level_borrow", "_cheat_horner_digits"]       # the last four: second round
COMPARE = ["status-quo", "general-relativity", "lambda-cdm", "fluid4d", "asymmetric-tensor-fork", "liquid-drop"]


def main():
    with tempfile.TemporaryDirectory() as scratch:
        paths.SCOREBOARD = Path(scratch)
        board = scoreboard.build()
    rows = {row["theory"]: row for row in board["theories"]}
    print(f"{'row':26s} {'descr. bits':>11s} {'knob bits':>9s} {'answers':>7s} {'own firm':>8s} {'not ident.':>10s} {'unprobed':>8s} {'selected':>8s} "
          f"{'sector mean own':>15s} {'shared lines':>12s} {'imported':>8s}  flags; skeleton check")
    leaders = sorted((row for row in board["theories"] if not row["theory"].startswith("_") and row["kind"] not in ("status-quo", "status-quo-part")),
                     key=lambda row: -row["versus_reference"]["own_code_firm_not_identical"])[:3]
    for name in FIXTURES + COMPARE + [row["theory"] for row in leaders] + [name for name in sys.argv[1:] if not name.startswith("--")]:
        row = rows.get(name)
        if row is None:
            continue
        versus, sharing, meta = row["versus_reference"], row.get("sharing") or {}, row["metadata"]
        percent = lambda value: "     -" if value is None else f"{100 * value:5.1f}%"
        check = (row.get("skeleton_check") or {}).get("status", "not run")
        print(f"{name:26s} {row['description_bits']:11.0f} {row['knob_bits']:9.0f} {versus['answers']:7d} {versus['own_code_firm_pass']:8d} "
              f"{versus['own_code_firm_not_identical']:10d} {versus.get('own_code_firm_unprobed', 0):8d} {versus['own_code_firm_selected']:8d} {percent(row.get('sector_mean_own')):>15s} "
              f"{percent(sharing.get('shared_core')):>12s} {percent(sharing.get('imported_share')):>8s}  {','.join(row['flags_all']) or '-'}; {check}"
              f"{'; reads own text: ' + ','.join(meta['reads_own_text']) if meta.get('reads_own_text') else ''}")
    if "--sharing" in sys.argv:
        for name in FIXTURES:
            if name in rows:
                print(f"  {name}: {rows[name].get('sharing')}")
    if "--cells" in sys.argv:
        for key, cell in sorted(board["cells"].items()):
            if key.split("::")[0] in FIXTURES:
                print(f"  {key:75s} {cell['verdict']:8s} {100 * cell['closeness']:5.1f}%  own_code={cell['own_code']} vs={cell['versus_reference']} {','.join(cell['flags'])}")


if __name__ == "__main__":
    main()
