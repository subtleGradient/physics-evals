"""Partial alpha-decay half-lives of even-even nuclei from the ground state (IAEA LiveChart / ENSDF,
with Q values from AME2020 as served in the same file).  One case per nuclide.

Selection, fixed before any theory was run (see eval.yaml, theory_laden):
  - parent with even Z >= 50 and even N (0+ to 0+ decays: the alpha particle carries no angular momentum);
  - a measured half-life with an uncertainty and no limit sign;
  - an alpha branch listed with its percentage; a branch below 100 percent must carry an uncertainty;
  - Q_alpha from measured masses (not from mass systematics), known to 5 keV or better.
"""
import csv
import math

FILE = "iaea-livechart/ground_states_all_nuclides_incl_charge_radii.csv"
MIN_Z = 50
MAX_Q_UNC_KEV = 5.0


def _alpha_branch(row):
    for slot in "123":
        if row[f"decay_{slot}"] == "A":
            return row[f"decay_{slot}_%"], row[f"unc_{slot}"]
    return None, None


def build(ctx):
    cases = []
    with open(ctx.data(FILE), newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if not row["z"] or not row["n"]:
                continue
            z, n = int(row["z"]), int(row["n"])
            if z < MIN_Z or z % 2 or n % 2:
                continue
            if not row["half_life_sec"] or not row["unc_hls"] or row["operator_hl"]:
                continue
            if not row["qa"] or not row["unc_qa"] or row["me_systematics"] != "N":
                continue
            q_kev, q_unc = float(row["qa"]), float(row["unc_qa"])
            if q_kev <= 0 or q_unc > MAX_Q_UNC_KEV:
                continue
            percent, percent_unc = _alpha_branch(row)
            if not percent:
                continue
            percent = float(percent)
            if percent <= 0 or (percent < 100.0 and not percent_unc):
                continue
            half_life, half_life_unc = float(row["half_life_sec"]), float(row["unc_hls"])
            branch = percent / 100.0
            partial = half_life / branch
            relative = math.hypot(half_life_unc / half_life, (float(percent_unc) / percent) if percent_unc else 0.0)
            cases.append({
                "id": f"{z + n}{row['symbol']}",
                "inputs": {"atomic_number": z, "mass_number": z + n, "q_alpha_kev": q_kev},
                "targets": {"alpha_half_life_s": partial},
                "sigma": {"alpha_half_life_s": partial * relative},
                "meta": {"half_life_s": half_life, "half_life_unc_s": half_life_unc, "alpha_branch_percent": percent,
                         "alpha_branch_unc_percent": float(percent_unc) if percent_unc else None,
                         "q_alpha_unc_kev": q_unc, "jp": row["jp"]},
            })
    probes = [{"inputs": {"atomic_number": z, "mass_number": a, "q_alpha_kev": q}} for z, a, q in
              ((120, 300, 12000.0), (82, 208, 1000.0), (92, 238, 5000.0))]
    return {"cases": cases, "probe_inputs": probes}
