# IAEA LiveChart ground-state files of single nuclides (extraction of 2026-12-16)

Eight files `<nuclide>_ground_state.csv`, one data row each, copied unmodified from
`Uploads/06_iaea-gamma-decay-data/ground_states/` (supplied by the repository owner; 32 files there, one
per calibration nuclide of the gamma-ray files that nuclear/gamma-lines uses).  The eight are the ones
that decay by alpha emission: 214Bi (0.021 percent), 226Ra, 232Th, 235U, 238U, 241Am, 243Am and 252Cf.

Source: IAEA Nuclear Data Section, LiveChart of Nuclides data API,
`https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=<nuclide>`, extraction date in the
last column of each file (2026-12-16).  The columns are those of
`data/iaea-livechart/ground_states_all_nuclides_incl_charge_radii.csv` (extraction of 2023-10-18): half-life
and decay modes from ENSDF adopted values, Q-values and masses from AME2020.

Use: nuclear/alpha-decay-half-lives takes its sample from the 2023 table of all nuclides and uses the four
even-even files here (226Ra, 232Th, 238U, 252Cf) as a second extraction three years later; build.py fails if
half-life, decay energy or alpha branch differ by more than three published errors.  The four odd ones
are kept for an eval of odd nuclei that does not exist yet.  The other 24 files of the folder (beta and
electron-capture emitters) are not copied and no eval uses them; nor the 26 files of
`decay_radiation_xray/` (X-ray energies after decay, listed without uncertainties; the same atomic
transitions as atomic/xray-k-lines, so not an independent measurement of anything new).

Nothing in this directory is typed.  sha256 of the four files used is in
evals/nuclear/alpha-decay-half-lives/eval.yaml.
