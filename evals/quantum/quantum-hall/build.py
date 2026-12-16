"""Nine laboratory values of the quantised Hall resistance (von Klitzing's Table 1), each expressed for the first plateau."""
import yaml

OFF_GRID = [2, 3, 4, 6, 8]            # plateaus that exist; no absolute value for them is printed in the sources


def build(ctx):
    table = yaml.safe_load(ctx.data("quantum-lab/quantum_hall.yaml").read_text(encoding="utf-8"))["von_klitzing2011"]
    cases = []
    for row in table["rows"]:
        slug = row["laboratory"].split(" (")[0].lower().replace(" ", "-").replace(",", "")
        cases.append({
            "id": slug,
            "inputs": {"plateau_index": 1.0, "laboratory": row["laboratory"]},
            "targets": {"hall_resistance_ohm": row["ohm"]["value"]},
            "sigma": {"hall_resistance_ohm": row["sigma_ohm"]},
            "meta": {"laboratory": row["laboratory"], "printed": row["ohm"]["printed"]},
        })
    probes = [{"inputs": {"plateau_index": float(index), "laboratory": "none (off-grid question)"}, "n": {"hall_resistance_ohm": 1}} for index in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
