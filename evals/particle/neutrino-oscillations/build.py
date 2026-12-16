"""Five cases, one per oscillation parameter of three neutrinos (NuFIT 6.0, Table 1, normal ordering).

A case asks for exactly one output, so that a theory which has the angles and not the
splittings (or the reverse) can answer what it has and leave the rest unanswered.

Error model (fixed before any theory was run, see README): the target is the best-fit point
and sigma is one sixth of the printed 3 sigma range.
"""
import yaml

VARIANT = "ic24_with_sk_atm"
# output name, row of the data file, factor from the table's unit to the output's unit
ROWS = [
    ("dm2_21_ev2", "dm2_21", 1.0e-5),
    ("abs_dm2_3l_ev2", "dm2_3l", 1.0e-3),
    ("sin2_theta12", "sin2_theta12", 1.0),
    ("sin2_theta23", "sin2_theta23", 1.0),
    ("sin2_theta13", "sin2_theta13", 1.0),
]


def build(ctx):
    table = yaml.safe_load(ctx.data("nufit-6.0/table1.yaml").read_text(encoding="utf-8"))
    rows = table["variants"][VARIANT]
    other = table["variants"]["ic19_without_sk_atm"]
    cases = []
    for output, row, unit in ROWS:
        best, plus, minus, low, high = rows[row]
        cases.append({
            "id": output,
            "inputs": {"flavours": 3, "ordering": "normal"},
            "targets": {output: best * unit},
            "sigma": {output: (high - low) / 6.0 * unit},
            "meta": {"printed": f"{best} +{plus} -{minus}, 3 sigma range {low} to {high}", "table_unit": unit,
                     "mean_1sigma": 0.5 * (plus + minus) * unit,
                     "other_variant_best_fit": other[row][0] * unit},
        })
    # Off-grid question, asked and not scored: the same five numbers if the ordering is inverted.
    probes = [{"inputs": {"flavours": 3, "ordering": "inverted"}, "n": {output: 1}} for output, _, _ in ROWS]
    return {"cases": cases, "probe_inputs": probes}
