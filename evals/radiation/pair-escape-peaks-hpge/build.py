"""Escape peaks and the annihilation line in raw germanium spectra.

One case per question (a line and a number of escaped quanta, or the annihilation line); each
case asks for one number.  A question measured in several spectra is scored on the weighted mean.
The reduction (energy scale, peak search, which peaks are scored, error model) is in
../_shared.py and in the README, and was fixed before any theory was run.
"""
import math

# (IAEA file stem, integer label of the line): the two strongest lines above the pair threshold
# in natural-background spectra.  The energy is read from the IAEA table.
PARENT_LINES = [("40k", 1461), ("208tl", 2614)]
WINDOW_KEV = 20.0          # half-width of the search window around each expected position
MIN_SIGNIFICANCE = 5.0     # fitted height over its error
ASSIGNED_WITHIN_KEV = 1.0  # a found peak this close to a listed gamma line is that line
MAX_CONTAMINATION = 0.25   # a peak expected to hold more than this fraction of listed gamma lines is not scored


def _unassigned(shared, ctx, spectrum, lo, hi):
    lines = shared.assigned_lines(ctx)
    out = []
    for peak in shared.all_peaks(spectrum):
        if lo < peak[0] < hi and not any(abs(peak[0] - line[0]) < ASSIGNED_WITHIN_KEV for line in lines):
            out.append(peak)
    return out


def _annihilation_peak(shared, spectrum):
    """The strongest peak between 450 and 570 keV, refitted alone as one Gaussian in +-6 keV."""
    found = [p for p in shared.all_peaks(spectrum) if 450.0 < p[0] < 570.0]
    if not found:
        return None
    strongest = max(found, key=lambda p: p[3])
    return shared.refit_single(spectrum, strongest[0], 6.0)


def measurements(ctx):
    """Every scored peak: {question key: [one dict per spectrum]}."""
    shared = ctx.pack_module()
    found = {}
    for name in shared.SPECTRA:
        spectrum = shared.load(ctx, name)
        if spectrum is None:
            continue
        scale_rms = spectrum["scale_rms_kev"]
        top = float(spectrum["energy"][-10])
        annihilation = _annihilation_peak(shared, spectrum)
        if annihilation is None:
            continue
        for stem, label in PARENT_LINES:
            line_kev, line_unc, _ = shared.line_energy(ctx, stem, label)
            if line_kev > top:
                continue
            for quanta in (1, 2):
                # The window is centred with the position of the annihilation peak of the same
                # spectrum, not with a constant: no energy is typed here.
                centre = line_kev - quanta * annihilation[0]
                candidates = [p for p in _unassigned(shared, ctx, spectrum, centre - WINDOW_KEV, centre + WINDOW_KEV)
                              if p[4] >= MIN_SIGNIFICANCE]
                if not candidates:
                    continue
                energy, stat, width, area, significance = max(candidates, key=lambda p: p[4])
                shift, fraction, neighbours = shared.contamination(ctx, spectrum, energy, area)
                if fraction > MAX_CONTAMINATION:
                    continue
                found.setdefault((stem, label, quanta), []).append({
                    "spectrum": name, "energy_kev": energy, "statistical_kev": stat, "scale_rms_kev": scale_rms,
                    "hidden_line_bound_kev": shift, "hidden_lines": neighbours, "fitted_width_kev": width,
                    "area_counts": area, "significance": significance, "line_kev": line_kev, "line_unc_kev": line_unc,
                    "other_unassigned_peaks_in_window_kev": [round(p[0], 2) for p in candidates if p[0] != energy]})
        energy, stat, width, area, significance = annihilation
        shift, fraction, neighbours = shared.contamination(ctx, spectrum, energy, area, resolved_kev=0.0)
        if significance >= MIN_SIGNIFICANCE and fraction <= MAX_CONTAMINATION:
            found.setdefault("annihilation", []).append({
                "spectrum": name, "energy_kev": energy, "statistical_kev": stat, "scale_rms_kev": scale_rms,
                "hidden_line_bound_kev": shift, "hidden_lines": neighbours, "fitted_width_kev": width,
                "area_counts": area, "significance": significance, "line_unc_kev": 0.0})
    return found


def combine(rows):
    """Weighted mean over spectra.  Weights from the errors that differ from spectrum to spectrum
    (statistical, scale); if the spectra scatter by more than those errors allow, the error of the
    mean is multiplied by sqrt(chi2/(N-1)).  The hidden-line bound pulls every spectrum the same
    way, so its weighted mean is added as it is, and so is the uncertainty of the line energy."""
    weights = [1.0 / (r["statistical_kev"] ** 2 + r["scale_rms_kev"] ** 2) for r in rows]
    total = sum(weights)
    mean = sum(w * r["energy_kev"] for w, r in zip(weights, rows)) / total
    chi2 = sum(w * (r["energy_kev"] - mean) ** 2 for w, r in zip(weights, rows))
    scale = math.sqrt(chi2 / (len(rows) - 1)) if len(rows) > 1 and chi2 > len(rows) - 1 else 1.0
    common = sum(w * r["hidden_line_bound_kev"] for w, r in zip(weights, rows)) / total
    sigma = math.sqrt(scale ** 2 / total + common ** 2 + rows[0]["line_unc_kev"] ** 2)
    return mean, sigma, {"spectra": rows, "chi2_between_spectra": chi2, "scale_factor": scale,
                         "hidden_line_bound_kev": common, "uncorrelated_kev": scale / math.sqrt(total)}


def build(ctx):
    cases = []
    for key, rows in measurements(ctx).items():
        mean, sigma, meta = combine(rows)
        if key == "annihilation":
            cases.append({
                "id": "annihilation-line",
                "inputs": {"annihilating_pair": "electron and positron, both at rest in matter", "photons": 2},
                "targets": {"annihilation_photon_kev": mean},
                "sigma": {"annihilation_photon_kev": sigma},
                "meta": meta,
            })
        else:
            stem, label, quanta = key
            cases.append({
                "id": f"{stem}-{label}:{'single' if quanta == 1 else 'double'}-escape",
                "inputs": {"gamma_energy_kev": rows[0]["line_kev"], "escaped_annihilation_quanta": quanta},
                "targets": {"escape_peak_kev": mean},
                "sigma": {"escape_peak_kev": sigma},
                "meta": meta,
            })
    probes = [{"inputs": {"gamma_energy_kev": energy, "escaped_annihilation_quanta": quanta}, "n": {"escape_peak_kev": 1}}
              for energy in (1800.0, 3500.0) for quanta in (1, 2)]
    return {"cases": cases, "probe_inputs": probes}
