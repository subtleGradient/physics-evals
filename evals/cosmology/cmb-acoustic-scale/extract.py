"""Build data/ for the CMB acoustic-scale eval.  Run once:

    python3 evals/cosmology/cmb-acoustic-scale/extract.py

Source: Planck Collaboration, "Planck 2018 results. VI. Cosmological parameters",
arXiv:1807.06209, Eq. (9) (Sec. 3.1, "Acoustic scale"):
    100 theta_* = 1.04109 +- 0.00030   (68 %, TT,TE,EE+lowE)
read from ~/Uploads/35_reference-pdfs-3/1807.06209_Planck2018-VI-cosmological-parameters.pdf
with pdftotext; nothing is typed by hand except the assertion that guards the parse.
"""
import re
import subprocess
from pathlib import Path

PDF = Path.home() / "Uploads/35_reference-pdfs-3/1807.06209_Planck2018-VI-cosmological-parameters.pdf"
OUT = Path(__file__).resolve().parent / "data"

text = subprocess.run(["pdftotext", "-layout", str(PDF), "-"], capture_output=True, text=True).stdout
matches = re.findall(r"100θ∗ = ([0-9.]+) ± ([0-9.]+)\s+\(68 %, TT,TE,EE\+lowE\),\s+\(9\)", text)
assert len(matches) == 1, matches
value, error = matches[0]
assert (value, error) == ("1.04109", "0.00030")
(OUT / "theta_star.csv").write_text("quantity,value,sigma,source\n"
                                    f"100_theta_star,{value},{error},Planck 2018 VI Eq. (9) TT+TE+EE+lowE\n")
print((OUT / "theta_star.csv").read_text())
