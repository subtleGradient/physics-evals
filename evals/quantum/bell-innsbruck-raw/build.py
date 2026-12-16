"""The Innsbruck 1998 Bell test recomputed from its time tags (Zenodo record 7185335).

Each station wrote, for every detected photon, a time (8-byte big-endian float, seconds) and a code (2-byte
big-endian integer 0..3): the setting of the modulator is the low bit, the detector the high bit.  That reading
of the code is fixed by the record itself: with it, the experimenters' own 4 x 4 coincidence matrix for the run
longdist35 (Alice/longdist35_R.dat) has the structure their file lists.

The analysis (README; rules 1 to 3 were fixed before any S was computed here, rules 4 and 5 were rewritten after
the first look at the eight tables of correlations, before any theory was run; the README says what changed):
  1. time differences Bob - Alice of all pairs closer than 100 ns, histogram in 0.5 ns bins; the shift is the
     mean of the differences within 3 ns of the centre of the fullest bin, found twice over;
  2. a coincidence is a pair within 3 ns of the shift (the paper: "a window of 6 ns"); every such pair counts;
  3. E = (same detector - different detector)/total for each of the four pairs of settings, binomial errors;
  4. the eight runs longdist30..37 are two passes through four configurations, in the order the headers give
     for the first pass: no offset, offset at Alice, offset at Bob, offset at both.  An offset turns both
     settings of a station by 22.5 degrees.  With none or both, the two stations measure along the same two
     directions (0 and 45 degrees apart from each other): these four runs give the contrast of the source and
     are inputs.  With one, the settings are those of the paper (0, 45 and 22.5, 67.5 degrees): these four runs
     are the targets, two per configuration;
  5. S = |three correlations minus the odd one|; the odd one is (bit 0 at Alice, bit 1 at Bob) when the offset
     is at Bob and (bit 1 at Alice, bit 0 at Bob) when it is at Alice, as the angles require.
Nothing is retyped from the record: the files are read directly.
"""
import math

import numpy as np
import yaml

DIRECTORY = "17_zenodo-quantum-foundations-data/Innsbruck_Bell-test_Weihs-1998_7185335"
# run -> (offset at Alice, offset at Bob), rule 4.  The header of each run is checked against this in build().
CONFIGURATION = {"longdist30": (False, False), "longdist31": (True, False), "longdist32": (False, True), "longdist33": (True, True),
                 "longdist34": (False, False), "longdist35": (True, False), "longdist36": (False, True), "longdist37": (True, True)}
HEADER_EXCEPTION = {"longdist35": "off off"}       # its header repeats that of longdist34; see README
SEARCH_NS = 100.0
BIN_NS = 0.5
SQRT8 = 2.0 * math.sqrt(2.0)


def read_station(ctx, station, run):
    base = f"{DIRECTORY}/{station}/Timetags/longdist/{run}"
    times = np.fromfile(ctx.uploads(f"{base}_V.dat"), dtype=">f8")
    codes = np.fromfile(ctx.uploads(f"{base}_C.dat"), dtype=">u2").astype(int)
    if times.size != codes.size or codes.min() < 0 or codes.max() > 3:
        raise ValueError(f"unexpected time-tag files for {station} {run}")
    order = np.argsort(times, kind="stable")
    return times[order], codes[order]


def header_offsets(ctx, station, run):
    """The two words after 'offset:' in the run's header file, e.g. 'on off'."""
    raw = ctx.uploads(f"{DIRECTORY}/{station}/Timetags/longdist/{run}_H.txt").read_bytes().decode("latin-1")
    words = raw.split("offset:")[1].replace("CountA", " CountA").split()
    return f"{words[0]} {words[1]}"


def pairs_within(alice, bob, centre_ns, half_width_ns):
    """Index arrays (i, j) of all pairs with |t_bob[j] - t_alice[i] - centre| <= half width, and the differences in ns."""
    lo = np.searchsorted(bob, alice + (centre_ns - half_width_ns) * 1e-9, side="left")
    hi = np.searchsorted(bob, alice + (centre_ns + half_width_ns) * 1e-9, side="right")
    counts = hi - lo
    i = np.repeat(np.arange(alice.size), counts)
    j = np.concatenate([np.arange(a, b) for a, b in zip(lo[counts > 0], hi[counts > 0])]) if counts.sum() else np.zeros(0, dtype=int)
    return i, j, (bob[j] - alice[i]) * 1e9


def find_shift(alice, bob, half_width_ns):
    _, _, diff = pairs_within(alice, bob, 0.0, SEARCH_NS)
    edges = np.arange(-SEARCH_NS, SEARCH_NS + BIN_NS, BIN_NS)
    histogram, _ = np.histogram(diff, bins=edges)
    shift = float(edges[int(np.argmax(histogram))] + BIN_NS / 2.0)
    for _ in range(2):
        shift = float(diff[np.abs(diff - shift) <= half_width_ns].mean())
    return shift


def coincidence_table(alice, codes_a, bob, codes_b, shift, half_width_ns):
    """{(setting_a, setting_b): [n_same_detector, n_different_detector]}"""
    i, j, _ = pairs_within(alice, bob, shift, half_width_ns)
    a, b = codes_a[i], codes_b[j]
    table = {}
    for sa in (0, 1):
        for sb in (0, 1):
            chosen = ((a & 1) == sa) & ((b & 1) == sb)
            same = int(np.sum(chosen & ((a >> 1) == (b >> 1))))
            table[(sa, sb)] = [same, int(np.sum(chosen)) - same]
    return table


def correlations(table):
    out = {}
    for key, (same, different) in table.items():
        total = same + different
        e = (same - different) / total
        out[key] = (e, math.sqrt((1.0 - e * e) / total))
    return out


def chsh(table, odd):
    """|sum of three correlations minus the odd one| and its binomial error."""
    e = correlations(table)
    value = sum((-1.0 if key == odd else 1.0) * e[key][0] for key in e)
    return abs(value), math.sqrt(sum(sigma ** 2 for _, sigma in e.values()))


def analyse(ctx, run, half_width_ns):
    alice, codes_a = read_station(ctx, "Alice", run)
    bob, codes_b = read_station(ctx, "Bob", run)
    shift = find_shift(alice, bob, half_width_ns)
    table = coincidence_table(alice, codes_a, bob, codes_b, shift, half_width_ns)
    at_alice, at_bob = CONFIGURATION[run]
    out = {"run": run, "offset_at_alice": at_alice, "offset_at_bob": at_bob, "shift_ns": round(shift, 3),
           "coincidences": sum(sum(cell) for cell in table.values()),
           "correlations": {f"a{k[0]}b{k[1]}": [round(v[0], 4), round(v[1], 4)] for k, v in sorted(correlations(table).items())},
           "header": header_offsets(ctx, "Alice", run)}
    if at_alice != at_bob:
        out["s"], out["sigma"] = chsh(table, (1, 0) if at_alice else (0, 1))
    else:
        e = correlations(table)
        out["contrasts"] = [-e[(0, 0)][0], -e[(1, 1)][0]]
    return out


def weighted_mean(values, sigmas):
    """Weighted mean of repeated measurements; the error is scaled by sqrt(chi2/dof) when that exceeds 1."""
    weights = 1.0 / np.asarray(sigmas) ** 2
    mean = float(np.sum(weights * values) / weights.sum())
    chi2 = float(np.sum(weights * (np.asarray(values) - mean) ** 2))
    scale = max(1.0, math.sqrt(chi2 / (len(values) - 1)))
    return mean, scale / math.sqrt(weights.sum()), chi2, scale


def build(ctx, half_width_ns=None):
    typed = yaml.safe_load(ctx.data("zenodo-quantum/weihs1998_analysis.yaml").read_text(encoding="utf-8"))["weihs1998"]["numbers"]
    half_width = half_width_ns or typed["coincidence_window_ns"]["value"] / 2.0
    shared = ctx.pack_module("_foundations")
    w = shared.numbers(shared.load(ctx, "bell_tests"), "weihs1998")
    for run, (at_alice, at_bob) in CONFIGURATION.items():
        expected = HEADER_EXCEPTION.get(run, f"{'on' if at_alice else 'off'} {'on' if at_bob else 'off'}")
        for station in ("Alice", "Bob"):
            if header_offsets(ctx, station, run) != expected:
                raise ValueError(f"{run}: header of {station} says offset '{header_offsets(ctx, station, run)}', expected '{expected}'")
    runs = {run: analyse(ctx, run, half_width) for run in CONFIGURATION}

    # The source as the record itself shows it: the contrast of the correlations when both stations measure
    # along the same direction (four runs, two directions each).  Its error is the scatter of the eight values.
    contrasts = np.array([value for r in runs.values() if "contrasts" in r for value in r["contrasts"]])
    contrast = float(contrasts.mean())
    contrast_sigma = float(contrasts.std(ddof=1) / math.sqrt(contrasts.size))
    characterisation = SQRT8 * contrast_sigma

    # Angles on the Bloch sphere (twice the polarizer angles), ordered as in quantum/bell-chsh so that the minus
    # sign of the combination falls on the pair (a1, b1).
    plain = [2 * w["alice_polarizer_deg"][1], 2 * w["alice_polarizer_deg"][0]]          # 45 and 0 degrees
    turned = [2 * w["bob_polarizer_deg"][0], 2 * w["bob_polarizer_deg"][1]]             # 22.5 and 67.5 degrees
    layouts = {"offset-at-bob": ((False, True), plain, turned), "offset-at-alice": ((True, False), turned, plain)}
    cases = []
    for name, (configuration, a, b) in layouts.items():
        chosen = [r for r in runs.values() if (r["offset_at_alice"], r["offset_at_bob"]) == configuration]
        mean, statistical, chi2, scale = weighted_mean([r["s"] for r in chosen], [r["sigma"] for r in chosen])
        cases.append({
            "id": f"innsbruck-1998-{name}",
            "inputs": {"setting_a_deg": a, "setting_b_deg": b, "correlation_zz": -contrast, "correlation_xx": -contrast,
                       "readout_fidelity_a": 1.0, "readout_fidelity_b": 1.0,
                       "measurement": f"innsbruck 1998 time tags, {name.replace('-', ' ')}, runs {' and '.join(r['run'] for r in chosen)}"},
            "targets": {"chsh_s": mean},
            "sigma": {"chsh_s": shared.quadrature(statistical, characterisation)},
            "meta": {"runs": chosen, "chi2_of_the_runs": chi2, "error_scale": scale, "statistical_sigma": statistical,
                     "characterisation_sigma": characterisation, "contrast": contrast, "contrast_sigma": contrast_sigma,
                     "contrast_runs": [r for r in runs.values() if "contrasts" in r], "window_half_width_ns": half_width,
                     "loopholes_open": "detection (5 % collection efficiency; coincidences are post-selected by time)"},
        })
    return {"cases": cases}


def report(ctx):
    """What the README tabulates beyond the cases: S of the four target runs against the half width of the window."""
    out = {}
    for width in (1.0, 2.0, 3.0, 5.0, 10.0, 20.0):
        out[width] = [[r["run"], r["coincidences"], round(r["s"], 3), round(r["sigma"], 3)]
                      for r in (analyse(ctx, run, width) for run, c in CONFIGURATION.items() if c[0] != c[1])]
    return out
