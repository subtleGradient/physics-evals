# 0002 — what the first eval packs broke in the harness

Seven packs were written in parallel against the harness of entry 0001. Within an
hour their authors had found six ways in which the scoring was wrong or gameable.
Each is fixed; each fix has a unit test or an eval that exercises it.

| found by | problem | fix |
|---|---|---|
| nuclear | **A theory could pass anything by declaring a large error bar.** The verdict added the theory's stated σ to the data's. | The verdict is strict (prediction taken as exact). A stated σ gives a second verdict, "within its own ±", reported with its *vagueness*: the share of the measurement's bits that the σ declines to predict. |
| cosmology | **A goodness-of-fit verdict dilutes a difference between theories.** On 1,590 Pantheon+ supernovae an empty universe passes (χ²/dof 0.91) although it loses to ΛCDM by Δχ² = 48. | Per-eval tables show Δχ² against the best real theory. Each supernova compilation also has a compressed eval (distance moduli at redshift nodes with covariance) where the same Δχ² falls on about 20 degrees of freedom; the full compilations are shown but not summed (`counts: false`). |
| galaxies | **A pooled χ² can be dominated by a heavy tail that no smooth model fits.** Twenty SPARC galaxies carry 65% of the pooled χ²; a halo with three fitted numbers per galaxy reaches only χ²/dof ≈ 3. | Optional verdict on the median over cases (`statistic: median_case`), thresholds unchanged. The change was made after seeing scores, and the lead's own model benefits; the eval README tabulates every theory under both rules. |
| Lorentz | **A null test can be "passed" by asserting zero**, and the jitter probe cannot tell a derived zero from a table. | Null evals carry a symmetry-breaking handle: an input whose real value is the symmetric one (the ratio of matter's limiting speed to light's) and to which a derivation must respond. A theory dead to every input including the handle is flagged `asserted-null`. |
| nuclear, atomic | **Integer inputs cannot be jittered.** | Evals may ask unscored off-grid questions (an unmeasured nuclide, deuterium instead of hydrogen). A table cannot answer them. |
| gravity | **Two questions with the same inputs and different outputs collided** in the oracle. | Questions are keyed by inputs and requested outputs. |

Also changed: the degrees-of-freedom probe uses ±σ (Rademacher) perturbations,
which make it exact for an interpolator; a theory whose manifest does not load is
skipped with a warning instead of stopping every run; `./pe dev-data` emits
covariances; a theory can `borrow()` another theory's module, which is declared in
its manifest and flagged on every cell it touches.

**Erratum to 0001.** The first eval as committed had 132 galaxies, not 153: a
minimum-points cut silently dropped 21 dwarfs. The galaxies pack restored the
literature selection (149 galaxies, 2,700 points) and replaced the error model.

**What this says about the process.** The harness was wrong in six places after
its own tests passed, and it took people trying to build evals for domains with
different statistics to find them. Evals are attacked too; that is entry 0002 of
a list that should keep growing.
