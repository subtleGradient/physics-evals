"""Friction factor of smooth-pipe flow against Reynolds number: the Oregon numbers shipped in the 'fluids' package.

Three cases, one per observed state of the flow.  The groups are cut by the data alone: the intermittent group
runs from the first point at which the friction factor rises with the Reynolds number to the last such point.
Errors: point-to-point scatter within a group (see eval.yaml, theory_laden); nothing is fitted.
"""
import math

NAMES = ("laminar", "intermittent", "turbulent")
# Reynolds numbers with no measured answer here (round numbers, not data), one set per regime.
OFF_GRID = {"laminar": [5.0, 50.0, 500.0], "turbulent": [5.0e3, 5.0e4, 5.0e6]}


def _scatter(reynolds, friction):
    """Root mean square of (point minus log-linear interpolation of its neighbours), scaled to the variance of one point."""
    scaled = []
    for index in range(1, len(reynolds) - 1):
        before, here, after = (math.log(reynolds[k]) for k in (index - 1, index, index + 1))
        weight_before, weight_after = (after - here) / (after - before), (here - before) / (after - before)
        difference = math.log(friction[index]) - weight_before * math.log(friction[index - 1]) - weight_after * math.log(friction[index + 1])
        scaled.append(difference / math.sqrt(1.0 + weight_before ** 2 + weight_after ** 2))
    return math.sqrt(sum(value ** 2 for value in scaled) / len(scaled))


def build(ctx):
    rows = [line.split(",") for line in ctx.data("fluids-oregon/oregon_smooth_pipe.csv").read_text(encoding="utf-8").splitlines()
            if line and not line.startswith("#") and not line.startswith("reynolds")]
    reynolds, friction = [float(row[0]) for row in rows], [float(row[1]) for row in rows]
    rises = [index for index in range(1, len(friction)) if friction[index] > friction[index - 1]]
    first, last = rises[0], rises[-1]
    groups = {"laminar": range(0, first), "intermittent": range(first, last + 1), "turbulent": range(last + 1, len(friction))}
    cases = []
    for name in NAMES:
        group_re = [reynolds[index] for index in groups[name]]
        group_f = [friction[index] for index in groups[name]]
        if name == "intermittent":
            logs = [math.log(value) for value in group_f]
            mean = sum(logs) / len(logs)
            relative = math.sqrt(sum((value - mean) ** 2 for value in logs) / (len(logs) - 1))
        else:
            relative = _scatter(group_re, group_f)
        cases.append({"id": name,
                      "inputs": {"reynolds_number": group_re, "relative_roughness": 0.0, "flow_regime": name},
                      "targets": {"darcy_friction_factor": group_f},
                      "sigma": {"darcy_friction_factor": [relative * value for value in group_f]},
                      "meta": {"relative_sigma": relative, "points": len(group_f), "reynolds_range": [group_re[0], group_re[-1]]}})
    probes = [{"inputs": {"reynolds_number": values, "relative_roughness": 0.0, "flow_regime": name}, "n": {"darcy_friction_factor": len(values)}}
              for name, values in OFF_GRID.items()]
    return {"cases": cases, "probe_inputs": probes}
