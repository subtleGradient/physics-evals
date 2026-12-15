"""Total pp and pbar-p cross sections above sqrt(s) = 5 GeV, one case per energy band.

Everything measured below 1 TeV is the dev split; the Tevatron, the LHC and the
cosmic-ray points above 1 TeV are held out (case["split"], by energy range, not
by hash).  Errors are uncorrelated in this eval, so the bands are only a way of
reporting where a theory fails.
"""

MIN_SQRT_S_GEV = 5.0
HOLDOUT_FROM_GEV = 1000.0

# (case id, projectile, lowest sqrt(s), highest sqrt(s), cosmic-ray points?, description)
COSMIC = {"HONDA", "BALTRUSAITIS", "ABREU", "ABBASI", "AIELLI"}       # air-shower measurements, p-air converted to pp
BLOCKS = [
    ("pp-5-10gev", "p", 5.0, 10.0, False, "proton beams on hydrogen"),
    ("pp-10-20gev", "p", 10.0, 20.0, False, "proton beams on hydrogen: Serpukhov, Fermilab, CERN SPS"),
    ("pp-20-63gev", "p", 20.0, 70.0, False, "Fermilab fixed target up to 27 GeV and the CERN ISR"),
    ("pp-cosmic-argo", "p", 70.0, 1000.0, True, "ARGO-YBJ air showers, 86-386 GeV"),
    ("pp-lhc", "p", 1000.0, 2e4, False, "LHC: TOTEM and ATLAS-ALFA at 2.76, 7, 8 and 13 TeV"),
    ("pp-cosmic-above-1tev", "p", 1000.0, 1e6, True, "Akeno, Fly's Eye, Auger, Telescope Array"),
    ("pbarp-5-10gev", "pbar", 5.0, 10.0, False, "antiproton beams on hydrogen"),
    ("pbarp-10-23gev", "pbar", 10.0, 25.0, False, "antiproton beams on hydrogen"),
    ("pbarp-isr", "pbar", 25.0, 70.0, False, "CERN ISR with antiprotons, 30-63 GeV"),
    ("pbarp-spps", "pbar", 500.0, 1000.0, False, "CERN SppS collider at 540-900 GeV, and CDF at 546 GeV"),
    ("pbarp-tevatron", "pbar", 1000.0, 2000.0, False, "Fermilab Tevatron, 1.8 TeV: E710, CDF, E811"),
]
FILES = {"p": "pdg-hadronic-2022/rpp2022-pp_total.dat", "pbar": "pdg-hadronic-2022/rpp2022-pbarp_total.dat"}
OFF_GRID = [("p", [100.0, 200.0, 510.0]), ("pbar", [100.0, 14000.0])]      # no measurement in the file at these energies


def select(ctx):
    """{projectile: (kept rows above the energy cut, dropped duplicates)}"""
    shared = ctx.pack_module()
    chosen = {}
    for projectile, path in FILES.items():
        rows = [row for row in shared.read_total_cross_section(ctx.data(path)) if row["sqrt_s_gev"] >= MIN_SQRT_S_GEV]
        chosen[projectile] = shared.one_per_group_and_energy(rows)
    return chosen


def build(ctx):
    chosen = select(ctx)
    cases, used = [], set()
    for name, projectile, low, high, cosmic, what in BLOCKS:
        rows = [row for row in chosen[projectile][0] if low <= row["sqrt_s_gev"] < high and (row["group"] in COSMIC) == cosmic]
        rows.sort(key=lambda row: (row["sqrt_s_gev"], row["number"]))
        used.update((projectile, row["number"]) for row in rows)
        cases.append({
            "id": name,
            "split": "holdout" if low >= HOLDOUT_FROM_GEV else "dev",
            "inputs": {"projectile": projectile, "target": "p", "sqrt_s_gev": [row["sqrt_s_gev"] for row in rows]},
            "targets": {"sigma_tot_mb": [row["sigma_mb"] for row in rows]},
            "sigma": {"sigma_tot_mb": [row["error_mb"] for row in rows]},
            "meta": {"what": what, "points": len(rows), "publications": sorted({row["code"] for row in rows})},
        })
    missed = [(projectile, row["number"]) for projectile in chosen for row in chosen[projectile][0] if (projectile, row["number"]) not in used]
    if missed:
        raise RuntimeError(f"rows assigned to no case: {missed}")
    probes = [{"inputs": {"projectile": projectile, "target": "p", "sqrt_s_gev": energies}, "n": {"sigma_tot_mb": len(energies)}}
              for projectile, energies in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
