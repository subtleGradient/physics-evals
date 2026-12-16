#!/usr/bin/env python3
"""Write blondin2008.yaml from Table 3 of Blondin et al. 2008 (arXiv:0804.3595, p.8) as pdftotext -layout gives it.

    python3 data/des-time-dilation/extract_blondin_table3.py [uploads root] > data/des-time-dilation/blondin2008.yaml

The table is read by a regular expression (name, z, 1/(1+z), aging rate, error in brackets), not typed.  Each row
is stored with the string as printed, so that check_typed_numbers.py can find it on the page again, and the
number of rows in each block is checked against the table's two headings (22 at low redshift, 13 at high).
"""
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path.home() / "Uploads"
PDF = ROOT / "06_arxiv-alt-cosmologies/static-plasma-cosmologies/crit__0804.3595.pdf"
ROW = re.compile(r"(?<![\w.])((?:19|20)\d\d[A-Za-z]{1,2}|b027|04D2an)\s+(0\.\d{3})\s+(0\.\d{3})\s+(\d\.\d{3}) \((0\.\d{3})\)")

page = subprocess.run(["pdftotext", "-layout", str(PDF), "-"], capture_output=True, text=True, check=True).stdout.split("\f")[7]
rows = ROW.findall(" ".join(page.split()))
low = [row for row in rows if float(row[1]) < 0.04]
high = [row for row in rows if float(row[1]) > 0.2]
assert (len(low), len(high), len(rows)) == (22, 13, 35), (len(low), len(high), len(rows))

print("""# Table 3 of Blondin et al. 2008, "Time dilation in type Ia supernova spectra at high redshift", arXiv:0804.3595, p.8:
# the rate at which the spectrum of each supernova is seen to age (rest-frame days of spectral age per observed day),
# with its 1-sigma error.  Written by extract_blondin_table3.py from the text layer of the PDF; not typed.
# 'printed' is the row as pdftotext -layout gives it, whitespace collapsed; check_typed_numbers.py finds it on the page.
root: 06_arxiv-alt-cosmologies/static-plasma-cosmologies
""")
for block, members, what in (("low_redshift", low, "22 supernovae at z < 0.04"), ("high_redshift", high, "13 supernovae at z > 0.2")):
    print(f"{block}:\n  pdf: crit__0804.3595.pdf\n  cite: \"S. Blondin et al., arXiv:0804.3595, Table 3\"\n  what: {what}\n  numbers:")
    for name, z, inverse, rate, error in members:
        printed = f"{name} {z} {inverse} {rate} ({error})"
        key = "sn" + name
        print(f"    {key}_z: {{value: {z}, digits: \"{z}\", printed: \"{printed}\", page: 8}}")
        print(f"    {key}_rate: {{value: {rate}, digits: \"{rate}\", printed: \"{printed}\", page: 8}}")
        print(f"    {key}_sigma: {{value: {error}, digits: \"{error}\", printed: \"{printed}\", page: 8}}")
print("""
printed_checks:
  pdf: crit__0804.3595.pdf
  cite: "S. Blondin et al., arXiv:0804.3595, Sec. 5 and Table 4"
  what: the paper's own chi-squared of the 35 rates against 1/(1 + z) and against no time dilation, and its fitted exponent; used by the build as a check
  numbers:
    chi2_time_dilation: {value: 27.0, digits: "27.0", printed: "= 27.0 for 35 degrees of freedom", page: 8}
    chi2_no_time_dilation: {value: 150.3, digits: "150.3", printed: "= 150.3 for 35 degrees of freedom", page: 8}
    b_all: {value: 0.97, digits: "0.97", printed: "b = 0.97 ± 0.10 for the en-", page: 8}""")
