# Roskilde "Glass and Time" data repository: time scales of shear response in four glass-forming liquids

Eight small text files, copied unchanged out of two zip archives in the owner's uploads, with the
ReadMe of each archive. The archives were downloaded from the "Glass and Time" data repository,
http://glass.ruc.dk/data . The authors hold the copyright, permit further analysis and ask that the
publication be cited whenever the data are used.

| folder | publication | archive in the uploads (sha256) |
|---|---|---|
| `jcp136_081102_2012/` | B. Jakobsen, T. Hecksher, T. Christensen, N. B. Olsen, J. C. Dyre and K. Niss, "Communication: Identical temperature dependence of the time scales of several linear-response functions of two glass-forming liquids", J. Chem. Phys. 136, 081102 (2012) | `15_datasets-extra-hepdata-glass-cavitation/data3/glass-roskilde/roskilde_J_Chem_Phys_136_081102.zip` (e7b3f17c…61dc7b) |
| `jcp154_184508_2021/` | L. A. Roed, J. C. Dyre, K. Niss, T. Hecksher and B. Riechers, "Time-scale ordering in hydrogen- and van der Waals-bonded liquids", J. Chem. Phys. 154, 184508 (2021) | `05b_cavitation-glass-qcd-nuclear-datasets/data2/glass-rheology/roskilde_JCP154_184508_2021_timescale_ordering.zip` (7d038f6e…133c63) |

Files used (the archives hold more: other response functions and the full spectra):

| file | liquid | columns |
|---|---|---|
| `jcp136_081102_2012/dc704_G.dat`, `5PPE_G.dat` | DC704 (tetramethyl-tetraphenyl-trisiloxane), 5PPE (5-polyphenyl-4-ether) | temperature in K; log10 of the frequency in Hz at which the shear loss modulus G'' peaks |
| `jcp136_081102_2012/dc704_tauM.dat`, `5PPE_tau_M.dat` | the same | temperature in K; log10 of 1/(2 pi tau_M) in Hz, tau_M = eta/G_inf the Maxwell time (header of the file) |
| `jcp154_184508_2021/squalane_ts_G`, `hexanetriol_ts_G` | squalane, 1,2,6-hexanetriol | temperature in K; time scale in s of the shear loss peak, 1/(2 pi f_peak). Rows of zeros are padding. |
| `jcp154_184508_2021/squalane_ts_etaGinf`, `hexanetriol_ts_etaGinf` | the same | temperature in K; eta/G_inf in s |

Convention check made here: the squalane spectrum at 180 K in the 2021 archive (`squalane_sp_G`) has its
loss maximum at 141 Hz, and `squalane_ts_G` gives 1.111e-3 s at 180 K, which is 1/(2 pi 143 Hz). So the
tabulated time is 1/(2 pi f_peak), not 1/f_peak.

Neither archive gives an uncertainty for these two time scales (the ReadMe files say that error
estimates exist only for the specific-heat and expansion data).
