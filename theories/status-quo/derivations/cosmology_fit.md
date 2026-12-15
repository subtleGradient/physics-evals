# Output of cosmology_fit.py

Run on 2026-12-15 against the evals as committed with this file.

```
joint fit on cosmology/cmb-temperature, cosmology/cosmic-chronometers, cosmology/des-dovekie-nodes, cosmology/desi-dr2-bao, cosmology/pantheonplus-nodes, cosmology/planck2018-acoustic-scale, cosmology/shoes-distance-ladder
  Omega_m = 0.2950 +- 0.0061      H0 = 68.846 +- 0.437 km/s/Mpc      chi2 = 117.97
  (H0 moves by -0.71 for +0.01 in Omega_m; at fixed Omega_m it is fixed to +- 0.041)
  declared (rounded): Omega_m = 0.295, H0_km_s_mpc = 68.85   (chi2 rises by 0.002)

the same fit without cosmology/shoes-distance-ladder:
  Omega_m = 0.3099 +- 0.0071      H0 = 67.816 +- 0.472      chi2 = 89.51
  distance-ladder chi2 at that point: 34.12; at the joint fit: 23.79

chi2 of every cosmology eval at the declared values:
  cosmology/cmb-temperature              chi2 =     24.64  dof =    40   no fitted number enters
  cosmology/cosmic-chronometers          chi2 =      6.33  dof =    15   fitted on this
  cosmology/des-dovekie                  chi2 =   1637.03  dof =  1819   out of sample (uncounted)
  cosmology/des-dovekie-nodes            chi2 =     21.72  dof =    19   fitted on this
  cosmology/des-sn5yr                    chi2 =   1652.44  dof =  1828   out of sample (uncounted)
  cosmology/des-sn5yr-nodes              chi2 =     35.41  dof =    19   out of sample (uncounted)
  cosmology/desi-dr1-bao                 chi2 =     12.38  dof =    11   out of sample (uncounted)
  cosmology/desi-dr2-bao                 chi2 =     10.34  dof =    12   fitted on this
  cosmology/desi-dr2-bao-absolute        chi2 =     10.35  dof =    13   out of sample (uncounted)
  cosmology/pantheonplus                 chi2 =   1407.14  dof =  1589   out of sample (uncounted)
  cosmology/pantheonplus-nodes           chi2 =     31.14  dof =    19   fitted on this
  cosmology/planck2018-acoustic-scale    chi2 =      0.05  dof =     1   fitted on this
  cosmology/sdss-eboss-bao               chi2 =     10.10  dof =    12   out of sample (uncounted)
  cosmology/shoes-distance-ladder        chi2 =     23.76  dof =     4   fitted on this
  cosmology/union3-nodes                 chi2 =     29.56  dof =    21   out of sample (uncounted)

for the record, Omega_m preferred by each shape eval alone (scale profiled, H0 irrelevant):
  cosmology/des-dovekie                  Omega_m = 0.330 +- 0.015   chi2 =  1631.42
  cosmology/des-dovekie-nodes            Omega_m = 0.330 +- 0.015   chi2 =    16.10
  cosmology/des-sn5yr                    Omega_m = 0.352 +- 0.017   chi2 =  1640.08
  cosmology/des-sn5yr-nodes              Omega_m = 0.352 +- 0.017   chi2 =    23.04
  cosmology/desi-dr1-bao                 Omega_m = 0.294 +- 0.015   chi2 =    12.37
  cosmology/desi-dr2-bao                 Omega_m = 0.297 +- 0.009   chi2 =    10.26
  cosmology/pantheonplus                 Omega_m = 0.331 +- 0.018   chi2 =  1402.92
  cosmology/pantheonplus-nodes           Omega_m = 0.331 +- 0.018   chi2 =    27.05
  cosmology/sdss-eboss-bao               Omega_m = 0.299 +- 0.017   chi2 =    10.03
  cosmology/union3-nodes                 Omega_m = 0.356 +- 0.027   chi2 =    23.96
```
