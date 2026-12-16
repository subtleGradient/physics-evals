"""35 cases: one Type Ia supernova each, its redshift in, the aging rate of its spectra out."""
import csv


def build(ctx):
    lines = [line for line in ctx.data("supernova-time-dilation/blondin2008_table3.csv").read_text().splitlines()
             if not line.startswith("#")]
    cases = []
    for row in csv.DictReader(lines):
        cases.append({
            "id": "SN" + row["sn"],
            "inputs": {"supernova": row["sn"], "z": [float(row["z"])]},
            "targets": {"aging_rate": [float(row["aging_rate"])]},
            "sigma": {"aging_rate": [float(row["aging_rate_sigma"])]},
            "meta": {"sample": row["sample"], "points": 1},
        })
    # Unscored questions at redshifts where no spectral aging rate has been measured.
    probes = [{"inputs": {"supernova": "none (unscored question)", "z": [redshift]}, "n": {"aging_rate": 1}} for redshift in (0.1, 1.0, 3.0)]
    return {"cases": cases, "probe_inputs": probes}
