#!/usr/bin/env python3
"""Write lerner2014.yaml from Tables 1 and 5 of Lerner, Falomo and Scarpa (arXiv:1405.0275) as pdftotext -layout gives them.

    python3 data/tolman-surface-brightness/extract_lerner_tables.py [uploads root] > data/tolman-surface-brightness/lerner2014.yaml

Table 1 (PDF p.21): for each of eight sample pairs, the mean, minimum and maximum redshift, the rest wavelength, the
mean absolute magnitude and the number of galaxies, for the HUDF sample and for the GALEX sample.
Table 5 (PDF p.26): mean and median surface brightness (AB mag/arcsec^2) of the two members of each pair, their
difference (HUDF - GALEX) and the chi-squared of that difference.
The rows are read with regular expressions, not typed; each is stored as printed so that check_typed_numbers.py can
find it on its page again.  The script checks the number of rows and the printed total of the chi-squared column.
"""
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path.home() / "Uploads"
PDF = ROOT / "06_arxiv-alt-cosmologies/static-plasma-cosmologies/src__1405.0275.pdf"
pages = [" ".join(page.split()) for page in
         subprocess.run(["pdftotext", "-layout", str(PDF), "-"], capture_output=True, text=True, check=True).stdout.split("\f")]

SAMPLE = re.compile(r"((?:NUV|FUV)[BViz]) (\d\.\d+) (\d\.\d+) (\d\.\d+) (\d+) (-\d+\.\d+) (\d+)")
PAIR = re.compile(r"((?:NUV|FUV)[BViz]) (\d\d\.\d\d) (\d\d\.\d\d) (-?\d\.\d\d) (\d\.\d\d) (\d\d\.\d\d) (\d\d\.\d\d) (-?\d\.\d\d) (\d\.\d\d)")
samples = SAMPLE.findall(pages[20])
pairs = PAIR.findall(pages[25])
assert len(samples) == 16 and len(pairs) == 8, (len(samples), len(pairs))
hudf, galex = samples[:8], samples[8:]
assert [row[0] for row in hudf] == [row[0] for row in galex] == [row[0] for row in pairs]
assert all(float(h[1]) > 0.9 and float(g[1]) < 0.2 for h, g in zip(hudf, galex))
assert abs(sum(float(row[4]) for row in pairs) - 9.04) < 0.006 and "Total 9.04 12.42" in pages[25]

print("""# Tables 1 and 5 of Lerner, Falomo and Scarpa, "UV surface brightness of galaxies from the local Universe to z ~ 5",
# arXiv:1405.0275 (PDF pp.21 and 26).  Written by extract_lerner_tables.py from the text layer of the PDF; not typed.
# 'printed' is the row as pdftotext -layout gives it, whitespace collapsed; check_typed_numbers.py finds it on the page.
# Surface brightnesses are in AB magnitudes per square arcsecond; the difference is HUDF (high z) minus GALEX (low z).
root: 06_arxiv-alt-cosmologies/static-plasma-cosmologies

pairs:
  pdf: src__1405.0275.pdf
  cite: "E. J. Lerner, R. Falomo and R. Scarpa, arXiv:1405.0275, Tables 1 and 5"
  what: eight pairs of samples of disk galaxies matched in ultraviolet absolute magnitude (computed with d = c z / H0), one from the Hubble Ultra Deep Field and one from GALEX
  numbers:""")
for h, g, p in zip(hudf, galex, pairs):
    name = p[0]
    print(f"    {name}_z_high: {{value: {h[1]}, digits: \"{h[1]}\", printed: \"{' '.join(h)}\", page: 21}}")
    print(f"    {name}_z_low: {{value: {g[1]}, digits: \"{g[1]}\", printed: \"{' '.join(g)}\", page: 21}}")
    print(f"    {name}_n_high: {{value: {h[6]}, digits: \"{h[6]}\", printed: \"{' '.join(h)}\", page: 21}}")
    print(f"    {name}_n_low: {{value: {g[6]}, digits: \"{g[6]}\", printed: \"{' '.join(g)}\", page: 21}}")
    print(f"    {name}_delta_mean_sb: {{value: {p[3]}, digits: \"{p[3].lstrip('-')}\", printed: \"{' '.join(p)}\", page: 26}}")
    print(f"    {name}_chi2_mean: {{value: {p[4]}, digits: \"{p[4]}\", printed: \"{' '.join(p)}\", page: 26}}")
print("""
summary:
  pdf: src__1405.0275.pdf
  cite: "E. J. Lerner, R. Falomo and R. Scarpa, arXiv:1405.0275, Sec. 5.1 and Table 5"
  what: the authors' own summary numbers; not scored, used as checks and quoted in the README
  numbers:
    chi2_total_mean: {value: 9.04, digits: "9.04", printed: "Total 9.04 12.42", page: 26}
    mean_difference: {value: 0.027, digits: "0.027", printed: "is 0.027", page: 5, note: "mag/arcsec^2, weighted by the number of galaxies in each pair; the error printed next to it is 0.033 (the plus-minus sign is lost in the text layer)"}
    mean_difference_sigma: {value: 0.033, digits: "0.033", printed: "0.033 mag/arcsec2", page: 5}""")
