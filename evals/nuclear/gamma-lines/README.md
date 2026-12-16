# nuclear/gamma-lines

## What is asked

Given a radioactive nuclide, the energies of its two most intense gamma rays. Sixty-odd numbers for
32 nuclides, among them the lines every laboratory calibrates on: 661.657 keV (¹³⁷Cs), 1173.228 and
1332.492 keV (⁶⁰Co), 1460.82 keV (⁴⁰K), 2614.511 keV (²⁰⁸Tl).

## Why it is here

As a record. These numbers are among the best-measured in physics (parts in 10⁶) and the most used,
and no theory in this repository computes one of them. The status quo declines: its nuclear module is
a mass formula with a rotor rule for N = Z nuclei, and in practice the lines are measured and
tabulated. Every other row is out of scope without a stated reason, because the observable does not
exist for it.

The board is out of scope here. That is the finding, and it is an honest one: a spectrum of gamma
lines is where "a theory of everything" would have to become a theory of each nucleus.

The measured spectra of `nuclear/gamma-spectrum-features` are calibrated on twelve of these lines.

## Data

The IAEA LiveChart decay-radiation files of upload folder 06 (ENSDF evaluations), read by `build.py`;
nothing is typed. For each parent the gamma rays of its ground-state decay are ranked by listed
intensity and the first two are kept. Rows without an energy uncertainty are dropped (X-rays, and the
nominal 511 keV entry that the files list for positron emitters).

## Error model

The evaluators' uncertainties, as listed. Nothing is ours.

## Who is favoured

Nobody answers. If a row ever does, the eval favours theories of nuclear structure tuned to the region
of each nuclide; a universal formula would be graded on the logarithm of the energy (closeness), where
a factor of two off everywhere scores a few per cent.

## Known weaknesses

- Intensities are used only to rank and are not scored; the files normalise some decay branches
  separately, so "second strongest" is occasionally a matter of convention.
- The choice of nuclides is that of the upload (calibration sources and natural chains), not a sample
  of the chart.
- A question about ²³²Th or ²³⁸U asks for the weak gamma rays of the parent itself, not for the strong
  lines of its daughters.
