"""The one rule by which a printed index of Sinnock and Smith (1969) is left out (shared by two evals)."""
import numpy as np


def monotonic(wavelength, index):
    """True for every point except one that lies BELOW its longer-wavelength neighbour in the same row.
    Every table is in the region of normal dispersion, where n falls as the wavelength rises; of the 36
    rows in the database one value breaks this (liquid argon, 90 K, 0.3612 micrometres: 1.2326 against
    1.2331 at 0.3650, where the three other liquid-argon rows step by -0.0003).  It is probably a misprint
    (in the paper or in the transcription; the paper is not on this machine).  It is left out, not corrected."""
    keep = np.ones(len(index), dtype=bool)
    for i in range(len(index) - 1):
        if index[i] < index[i + 1]:
            keep[i] = False
    return keep
