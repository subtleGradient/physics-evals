"""One case per even-even alpha emitter: the partial half-life for alpha decay, given Z, N and the decay energy.

Every rule of selection and every term of the error is stated in README.md and was fixed before any
theory was run.  Nothing here is typed: all numbers come from the two IAEA LiveChart extractions.
"""
import csv
import math

TABLE = "iaea-livechart/ground_states_all_nuclides_incl_charge_radii.csv"      # extraction of 2023-10-18, all nuclides
RECHECK_DIR = "iaea-ground-states-2026"                                         # extraction of 2026-12-16, single nuclides
RECHECK = ["226ra", "232th", "238u", "252cf"]                                   # the even-even alpha emitters among them
MIN_Z = 52                      # the lightest element with a measured ground-state alpha branch in the table is Te
MAX_RELATIVE_ERROR = 0.30       # of the half-life and of the branching ratio, so that the error of a logarithm is well defined
LN10 = math.log(10.0)


def _float(text):
    text = (text or "").strip()
    return float(text) if text else None


def _alpha_branch(row):
    """(percent, uncertainty in percent or None) of the mode 'A', or None when alpha decay is not listed."""
    for slot in "123":
        if row[f"decay_{slot}"].strip() == "A":
            return _float(row[f"decay_{slot}_%"]), _float(row[f"unc_{slot}"])
    return None


def _read(path):
    with open(path, newline="") as handle:
        return list(csv.DictReader(handle))


def _select(rows):
    """Rows that pass the rules of the README, as dicts of numbers; plus the even-even nuclides left for probes."""
    chosen, others = [], []
    for row in rows:
        z, n = int(row["z"]), int(row["n"])
        if z < MIN_Z or z % 2 or n % 2:
            continue
        q_kev, q_unc = _float(row["qa"]), _float(row["unc_qa"])
        branch = _alpha_branch(row)
        half_life, half_life_unc = _float(row["half_life_sec"]), _float(row["unc_hls"])
        ok = (branch is not None and branch[0] is not None and branch[0] > 0
              and (branch[1] is not None or branch[0] == 100.0)
              and not row["operator_hl"].strip() and half_life and half_life_unc
              and q_kev is not None and q_unc and q_kev > 0 and row["me_systematics"].strip() == "N")
        if ok:
            percent, percent_unc = branch[0], (branch[1] or 0.0)
            ok = half_life_unc / half_life <= MAX_RELATIVE_ERROR and percent_unc / percent <= MAX_RELATIVE_ERROR
        if not ok:
            if q_kev is not None and q_unc and q_kev > 0 and row["me_systematics"].strip() == "N":
                others.append((z, n, q_kev))
            continue
        chosen.append({"z": z, "n": n, "symbol": row["symbol"], "q_mev": q_kev * 1e-3, "q_unc_mev": q_unc * 1e-3,
                       "half_life_s": half_life, "rel_t": half_life_unc / half_life,
                       "fraction": percent / 100.0, "rel_b": percent_unc / percent})
    return chosen, others


def _geiger_nuttall_slope(entries):
    """Least-squares slope a of log10(T_alpha) = a * Z_daughter / sqrt(Q) + b over the sample itself.
    Used only to carry the error of the input Q into the error of the target."""
    xs = [(e["z"] - 2) / math.sqrt(e["q_mev"]) for e in entries]
    ys = [math.log10(e["half_life_s"] / e["fraction"]) for e in entries]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)


def build(ctx):
    shared = ctx.pack_module()
    entries, others = _select(_read(ctx.data(TABLE)))
    slope = _geiger_nuttall_slope(entries)
    cases = []
    for e in entries:
        log_t = math.log10(e["half_life_s"] / e["fraction"])
        sigma_q = abs(0.5 * slope * (e["z"] - 2) * e["q_mev"] ** -1.5) * e["q_unc_mev"]
        sigma = shared.quadrature(e["rel_t"] / LN10, e["rel_b"] / LN10, sigma_q)
        cases.append({
            "id": shared.name(e["z"], e["n"], e["symbol"]),
            "inputs": {"Z": e["z"], "N": e["n"], "Q_alpha_MeV": round(e["q_mev"], 7)},
            "targets": {"log10_alpha_half_life_s": round(log_t, 6)},
            "sigma": {"log10_alpha_half_life_s": sigma},
            "split": shared.split_of((e["z"], e["n"])),
            "meta": {"A": e["z"] + e["n"], "alpha_branch": e["fraction"], "sigma_from_Q": sigma_q},
        })
    _recheck(ctx, {(e["z"], e["n"]): e for e in entries})
    probes = [{"inputs": {"Z": z, "N": n, "Q_alpha_MeV": round(q * 1e-3, 7)}} for z, n, q in shared.spread(sorted(others), 40)]
    return {"cases": cases, "probe_inputs": probes}


def _recheck(ctx, by_nuclide):
    """The second extraction (three years later, one file per nuclide) must give the same half-life and decay
    energy for the nuclides it shares with the sample, within three of the larger published errors."""
    for stem in RECHECK:
        row = _read(ctx.data(f"{RECHECK_DIR}/{stem}_ground_state.csv"))[0]
        entry = by_nuclide[(int(row["z"]), int(row["n"]))]
        half_life, half_life_unc = float(row["half_life_sec"]), float(row["unc_hls"])
        if abs(half_life - entry["half_life_s"]) > 3 * max(half_life_unc, entry["rel_t"] * entry["half_life_s"]):
            raise ValueError(f"{stem}: half-life differs between the two extractions: {half_life} vs {entry['half_life_s']}")
        if abs(float(row["qa"]) * 1e-3 - entry["q_mev"]) > 3 * max(float(row["unc_qa"]) * 1e-3, entry["q_unc_mev"]):
            raise ValueError(f"{stem}: Q_alpha differs between the two extractions")
        branch = _alpha_branch(row)
        if abs(branch[0] / 100.0 - entry["fraction"]) > 0.01:
            raise ValueError(f"{stem}: alpha branch differs between the two extractions")
