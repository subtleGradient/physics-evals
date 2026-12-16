"""Four cases, one per apparatus: the mass-to-charge ratio of the carriers of cathode rays in different gases (Thomson 1897).

Each case asks for m/e in every gas that apparatus was run with; the target for a gas is the mean of
the printed rows for that gas.

Error model (fixed before any theory was run, see README).  Thomson prints no errors and says himself
that the first method reads low and the second high.  So:
  between apparatus   the standard deviation of log10 of the four apparatus means, as a fractional error
                      common to all gases of one apparatus (it is about a factor 1.7)
  within apparatus    the standard deviation of the rows of that apparatus about their gas means, pooled
                      over gases, divided by the square root of the number of rows for the gas
"""
import csv
import math
import statistics

GASES = ("air", "hydrogen", "carbonic acid")


def build(ctx):
    with open(ctx.data("tabletop-originals/thomson1897_tables.csv"), newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    apparatus = {}
    for row in rows:
        apparatus.setdefault((row["method"], row["apparatus"]), {}).setdefault(row["gas"], []).append(float(row["m_over_e_g_per_emu"]))
    means = {key: statistics.mean(value for values in by_gas.values() for value in values) for key, by_gas in apparatus.items()}
    between_dex = statistics.stdev(math.log10(mean) for mean in means.values())
    common_fraction = between_dex * math.log(10.0)
    cases = []
    for (method, name), by_gas in apparatus.items():
        gases = [gas for gas in GASES if gas in by_gas]
        targets = [statistics.mean(by_gas[gas]) for gas in gases]
        deviations = [value - statistics.mean(by_gas[gas]) for gas in gases for value in by_gas[gas]]
        freedom = len(deviations) - len(gases)
        # pooled scatter of single rows; an apparatus with no repeated gas has none of its own and takes a tenth of its mean
        row_sigma = math.sqrt(sum(d * d for d in deviations) / freedom) if freedom > 0 else 0.1 * means[(method, name)]
        row_sigma = max(row_sigma, 0.05 * means[(method, name)])      # the tables print two figures
        cases.append({
            "id": name,
            "inputs": {"method": method, "apparatus": name, "gas": gases, "cathode": "aluminium"},
            "targets": {"mass_to_charge_g_per_emu": targets},
            "sigma": {"mass_to_charge_g_per_emu": [row_sigma / math.sqrt(len(by_gas[gas])) for gas in gases]},
            "corr_frac": {"mass_to_charge_g_per_emu": common_fraction},
            "meta": {"rows_per_gas": {gas: by_gas[gas] for gas in gases}, "between_apparatus_dex": between_dex,
                     "apparatus_mean": means[(method, name)]},
        })
    probes = [{"inputs": {"method": "electric-and-magnetic-deflection", "apparatus": "deflection-tube",
                          "gas": ["methyl iodide", "helium"], "cathode": "iron"}}]
    return {"cases": cases, "probe_inputs": probes}
