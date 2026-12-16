"""The Compton edge of the one line that dominates a raw germanium spectrum.

A line is scored only where its peak holds at least ten times the counts of every other peak
of the spectrum: only there can the largest downward step of the continuum below it be
attributed to it without knowing in advance where to look.  The step is found by a blind scan between half the line energy and 60 keV
below the line, then fitted (../_shared.py, fit_edge).  Fixed before any theory was run.
"""
import math

MIN_SIGNIFICANCE = 5.0     # drop of the step over its error
DOMINANCE = 10.0           # area of the line's peak over the area of the next strongest peak
SCAN_STEP_KEV = 10.0
CLEAR_OF_LINE_KEV = 60.0


def build(ctx):
    shared = ctx.pack_module()
    lines = shared.assigned_lines(ctx, min_intensity=1.0)
    cases = []
    for name in shared.SPECTRA:
        spectrum = shared.load(ctx, name)
        if spectrum is None:
            continue
        peaks = [p for p in shared.all_peaks(spectrum) if p[4] >= MIN_SIGNIFICANCE]
        strongest = max(peaks, key=lambda p: p[3])
        runner_up = max((p[3] for p in peaks if p is not strongest), default=0.0)
        if strongest[3] < DOMINANCE * runner_up:
            continue       # no line dominates: a step could belong to any of several lines
        match = [line for line in lines if abs(line[0] - strongest[0]) < 1.0]
        if not match:
            continue       # the dominant peak is not a listed gamma line (the annihilation peak, an X-ray)
        line_kev, stem, _ = match[0]
        scan = shared.scan_steps(spectrum, 0.5 * line_kev, line_kev - CLEAR_OF_LINE_KEV, step_kev=SCAN_STEP_KEV)
        if not scan or scan[0][1] < MIN_SIGNIFICANCE:
            continue
        fit = shared.fit_edge(spectrum, scan[0][0])
        if fit is None or fit["drop"] / fit["drop_error"] < MIN_SIGNIFICANCE:
            continue
        sigma = math.sqrt(fit["edge_error"] ** 2 + fit["width"] ** 2 + spectrum["scale_rms_kev"] ** 2)
        elsewhere = [(round(edge, 1), round(significance, 1)) for edge, significance, _ in scan
                     if abs(edge - fit["edge"]) > 15.0][:3]
        cases.append({
            "id": f"{name}:{stem}-{round(line_kev)}",
            "inputs": {"gamma_energy_kev": line_kev},
            "targets": {"compton_edge_kev": fit["edge"]},
            "sigma": {"compton_edge_kev": sigma},
            "meta": {"spectrum": name, "statistical_kev": fit["edge_error"], "step_width_kev": fit["width"],
                     "step_width_error_kev": fit["width_error"], "scale_rms_kev": spectrum["scale_rms_kev"],
                     "drop_counts_per_channel": fit["drop"], "drop_significance": fit["drop"] / fit["drop_error"],
                     "fit_chi2_per_dof": fit["chi2_per_dof"], "peaks_masked_kev": fit["peaks_masked"],
                     "line_area_counts": strongest[3], "next_strongest_peak_area_counts": runner_up,
                     "scan_kev": [0.5 * line_kev, line_kev - CLEAR_OF_LINE_KEV],
                     "largest_steps_elsewhere_in_scan": elsewhere},
        })
    probes = [{"inputs": {"gamma_energy_kev": energy}, "n": {"compton_edge_kev": 1}} for energy in (200.0, 662.0, 6000.0)]
    return {"cases": cases, "probe_inputs": probes}
