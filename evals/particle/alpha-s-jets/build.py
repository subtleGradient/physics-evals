"""The strong coupling from jets and from gluonic decays of the Upsilon, 1.5 GeV to 1.4 TeV.

Rule of selection, fixed before any theory was run (see README): every table in the owner's upload
03_hepdata-gluons-jets-alphas that quotes alpha_s at a stated scale other than by extrapolation to M_Z,
one table per analysis, minus the analyses whose events are already counted by particle/colour-factors,
particle/three-jet-rate-energy or particle/alpha-s-running.

One case per analysis.  The middle of the range (ZEUS 2007, DELPHI 1996) is the dev split; the Upsilon
decays below and H1 1999 and CMS 2015 are held out.

Error model: as in particle/alpha-s-running.  All published components in quadrature, an asymmetric
error as the mean of its two sides; within one analysis the components listed under 'correlated' are
common to all its points and the rest are uncorrelated; nothing is correlated between analyses.
"""
import math

OFF_GRID = [3.14159, 27.1828, 161.803, 5772.16]     # scales with no extraction in this eval


def build(ctx):
    hep = ctx.pack_module("_hepdata_json")

    def table(name):
        return hep.load(ctx.data(f"hepdata-qcd-jets/{name}"))

    cases = []

    def add(case_id, split, scales, cells, correlated, source):
        cases.append({
            "id": case_id, "split": split,
            "inputs": {"scale_gev": [float(scale) for scale in scales]},
            "targets": {"alpha_s": [float(cell["value"]) for cell in cells]},
            "cov": {"alpha_s": hep.covariance(cells, correlated).tolist()},
            "meta": {"source": source, "points": len(cells), "correlated_labels": list(correlated)},
        })

    # Crystal Ball 1991: alpha_s at Q^2 = 2.2 GeV^2 from the direct-photon spectrum of the Upsilon(1S)
    (q2, cells), = hep.rows(table("ins315873_crystal-ball_1991_Table-1.json"))
    add("crystal-ball-1991-upsilon", "holdout", [math.sqrt(float(q2))], [cells[0]], (),
        "HEPData ins315873 Table 1 ('Data from T 2'); scale = sqrt(Q2) with Q2 = 2.2 GeV^2 as printed")

    # CLEO 1997: alpha_s at the Upsilon(1S) mass (first row of the table); the mass is read from the PDG table
    mass = None
    for line in ctx.data("pdg-2025/mass_width_2025.txt").read_text().splitlines():
        if line.rstrip().endswith("Upsilon(1S)         0"):
            mass = float(line.split()[1])
    rows = hep.rows(table("ins425927_cleo_1997_Table-1.json"))
    label, cells = rows[0]
    if mass is None or label != "CONST(N=ALPHAS,C=M(UPSI(1S)))":
        raise ValueError("CLEO table or PDG mass table not as expected")
    add("cleo-1997-upsilon", "holdout", [mass], [cells[0]], (),
        "HEPData ins425927 Table 1 ('Data from P 55'), row alpha_s at M(Upsilon(1S)); mass from data/pdg-2025/mass_width_2025.txt")

    # H1 1999: alpha_s in four bins of Q^2 from (2+1)-jet rates in deep inelastic scattering
    rows = hep.rows(table("ins473521_h1_1999_Table-2.json"))
    add("h1-1999-dis-jet-rates", "holdout", [math.sqrt(float(q2)) for q2, _ in rows], [cells[0] for _, cells in rows], (),
        "HEPData ins473521 Table 2; scale = sqrt(Q2) of each bin as printed (54, 209, 440, 1272 GeV^2)")

    # ZEUS 2007: alpha_s against jet transverse energy from inclusive jets in deep inelastic scattering
    rows = hep.rows(table("ins736199_zeus_2007_Table-9.json"))
    add("zeus-2007-dis-jets", "dev", [float(et) for et, _ in rows], [cells[0] for _, cells in rows], ("sys_2",),
        "HEPData ins736199 Table 9 ('Data from T 4,F 4'); scale = jet E_T as printed")

    # DELPHI 1996: alpha_s at the Z from three-jet and photon + two-jet events
    (energy, cells), = hep.rows(table("ins403254_delphi_1996_Table-1.json"))
    add("delphi-1996-z", "dev", [float(energy)], [cells[0]], (),
        "HEPData ins403254 Table 1 ('Data from P 29 (C=PREPRINT)')")

    # CMS 2015: alpha_s(Q) in seven ranges of the three-jet mass at 7 TeV; Q is the second x column, 'value +- error'
    cms = table("ins1332746_cms_2015_Table-5.json")
    scales = [float(row["x"][1]["value"].split("+-")[0]) for row in cms["values"]]
    add("cms-2015-three-jet-mass", "holdout", scales, [row["y"][0] for row in cms["values"]], ("scale", "pdf"),
        "HEPData ins1332746 Table 5 ('Data from Table 4'); scale Q as printed")

    cases.sort(key=lambda case: case["inputs"]["scale_gev"][0])
    probes = [{"inputs": {"scale_gev": OFF_GRID}, "n": {"alpha_s": len(OFF_GRID)}}]
    return {"cases": cases, "probe_inputs": probes}
