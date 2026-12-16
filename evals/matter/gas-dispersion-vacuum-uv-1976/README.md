# matter/gas-dispersion-vacuum-uv-1976

**Question.** The refractivity of krypton (or hydrogen) is known from 0.23 µm to the red. What is it at 0.164 to
0.229 µm (0.168 to 0.222 µm), closer to the gas's first absorption?

**Why it is here.** It asks whether the dispersion of a gas follows from a picture of the medium or only from a fit.
An ether without dispersion says the index is constant. Cauchy's series (1836), from an ether with a granular
structure and no resonance, continues as a short polynomial in 1/λ². The resonance picture (Sellmeier 1871,
Lorentz, and quantum mechanics) says the index rises towards a pole at the absorption line, faster than any short
series. The three part company in the vacuum ultraviolet, which was measured a generation after the visible.

## Data

Targets: Smith, Huber and Parkinson (1976), 32 values for krypton and 24 for hydrogen at wavelengths below the older
tables. Known tables: Koch (1949) for krypton, Koch (1913) for hydrogen, each multiplied by the mean ratio of the
two laboratories in their overlap (0.9988, 0.9969), so that the question is about the shape and not about the
scale. All from the refractiveindex.info database, tabulated values only.

## Error model (ours, written before any theory was run)

Point error 1e-7 (one unit of the last printed digit; the scatter about a smooth curve is smaller). Common
fractional error: the standard deviation of the two laboratories' ratio in the overlap, 0.014 % (krypton) and
0.065 % (hydrogen). Verdict by χ² per degree of freedom (PASS ≤ 2, TENSION ≤ 4).

## Weaknesses

- The errors are a few parts in 10⁴. Any continuation that is only approximately right fails the verdict; the eval
  ranks by closeness. That was expected and is stated in eval.yaml.
- The two laboratories' ratio drifts across the overlap; the link is a mean.
- A theory is not told where the absorption lies. One that knows the lines from its own account of the atom has an
  advantage, which is the point.
- Two gases, one target laboratory. The helium table of the same paper is used by another eval
  (helium-refractivity-1976) for a different question; the numbers are disjoint.

## Counted?

No (`counts: false`), by the reviewer's ruling for all four optical evals: the errors are ours and no row can pass
with them.

## Who answers (run of 2026-12-16, with probes): a ranking by closeness

| row | continuation | closeness | at the shortest wavelength: krypton, hydrogen | χ²/dof |
|---|---|---|---|---|
| status-quo | two resonance terms fitted to the known table | 84.0 % | −0.74 %, −0.26 % | 89.7 (hydrogen alone: 1.2 per point) |
| cauchy-dispersion-1836 | A + B/λ² | 52.5 % | −7.6 %, −5.1 % | 1.0e4 |
| non-dispersive-ether | a constant | 31.1 % | −23.6 %, −21.1 % | 9.2e4 |

Computed once for this note, not rows: one fitted resonance gives −3.4 % and −1.0 %; Cauchy's series with three
terms −2.75 % and −1.4 %, with four terms −1.35 % and −0.6 %. So a series without resonances approaches the data
only as fast as terms are added, and two resonances do better than four series terms with the same number of
fitted numbers. The two fitted resonances of krypton sit at 0.102 and 0.027 µm; the gas's first absorption lines
are near 0.12 µm, a fact this continuation does not know and a theory of the atom would.
