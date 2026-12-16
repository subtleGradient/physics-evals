# Pulsar–white-dwarf binaries: orbital decay, masses, periods

Typed by hand on 2026-12-16 (context pk-gravity2b) from two PDFs supplied by the repository owner under
`Uploads/03a_arxiv-gravity-tests-lorentz-extra-dims/`, read with `pdftotext`. Nothing was typed from
memory and nothing was read off a figure.

| file | source | what is taken |
|---|---|---|
| `binaries.yaml` | arXiv:2104.04596v2 (Gupta et al.), `einstein-aether/test__2104.04596.pdf`, sha256 `26811494bb940f3ab71e4de78138e72d58f4cf383d17b8bdcd0d33063fdee90e` | Table 1, p.27: masses, orbital period and orbital period derivative of four binaries; p.26: the sentence on eccentricities |
| `binaries.yaml` | arXiv:1403.7377v1 (Will), `scalar-tensor-horndeski/rev__1403.7377.pdf`, sha256 `66cc17a98d5768c4aeb3c671bdc565bd27ff48607504217a9cdd3815d48f2431` | p.71: the J1738+0333 value is the intrinsic decay after the kinematic correction, and how its masses were obtained; p.72: J0348+0432 masses and eccentricity; Table 8, p.73: J1738+0333 eccentricity and period derivative |

**These are secondary sources.** The measurements were made by Freire et al. 2012 (J1738+0333),
Antoniadis et al. 2013 (J0348+0432), Lazaridis et al. 2009 and Callanan et al. 1998 (J1012+5307); those
papers are not on this machine. Gupta et al. call the fourth column "the observed value" and do not say
whether the kinematic terms (proper motion, Galactic acceleration) have been subtracted. For
J1738+0333 the second file identifies the same number as the intrinsic value. For the other two no
file on this machine says which it is; see the eval's `theory_laden`.

One oddity of the source is recorded in the file (`eccentricity.oddity`): a sentence on p.26 attributes
to the second system an eccentricity and a period that belong to another binary.

Machine check: `python3 evals/dynamics/pulsar-white-dwarf-orbital-decay/check_typed_numbers.py`. The YAML and
the patterns were written by the same context; **not yet checked by a second reader**.

Who is favoured by this file existing: general relativity (all three decays agree with the quadrupole
formula). The rows known to fail when the eval was added are named under `selected_for`.
