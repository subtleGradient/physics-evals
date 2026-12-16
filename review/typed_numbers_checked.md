# Typed numbers read against their sources

Read by the independent reviewer on 2026-12-15 with `pdftotext -layout` on the PDFs under `~/Uploads`
(35_reference-pdfs-3, 38_reference-pdfs-4-invalidation-suite, 12_reference-pdfs-papers-books,
19_reference-pdfs-2), by searching for the printed string and reading the surrounding lines, independently of
`evals/*/check_typed_numbers.py`. One row may cover several numbers of one table; 60 rows, about 270 numbers.
"ok" means value, unit, sign and meaning (1σ or limit; statistical or total) agree with the source and with
what the eval does with the number.

No mismatch was found.

| # | file | key | as typed | in the source | where | result |
|---|---|---|---|---|---|---|
| 1 | `data/gravity-tests/will2014.yaml` | light_deflection.grazing_coefficient_arcsec | 1.7505 | (1/2)(1+γ)1″.7505 | Will 2014 Eq.(60) p.40 | ok |
| 2 | `data/gravity-tests/will2014.yaml` | vlbi_global_2009 γ−1 | (−1.6 ± 1.5)e-4 | (−1.6 ± 1.5) × 10−4 | Will p.41 | ok — 1σ; used as target of solar-light-deflection at 90° |
| 3 | `data/gravity-tests/will2014.yaml` | vlba_2009 γ−1 | (−2 ± 3)e-4 | (−2 ± 3) × 10−4 | Will p.41 | ok — used at the limb |
| 4 | `data/gravity-tests/will2014.yaml` | cassini_2003 γ−1 | (2.1 ± 2.3)e-5 | (2.1 ± 2.3) × 10−5 | Will p.43 | ok |
| 5 | `data/gravity-tests/will2014.yaml` | cassini spacecraft_distance_au / closest approach | 8.43 au; 1.6 R_sun | 8.43 astronomical units; 1.6 R⊙ | Will p.43 | ok |
| 6 | `data/gravity-tests/will2014.yaml` | perihelion.mercury.coefficient | 42.98; J2 coeff 3e-4 | 42″.98 [(1/3)(2+2γ−β) + 3×10−4 J2/10−7] | Will Eq.(65) p.45 | ok |
| 7 | `data/gravity-tests/will2014.yaml` | beta_from_ephemerides | (−4.1 ± 7.8)e-5 | (−4.1 ± 7.8) × 10−5 | Will p.45 | ok |
| 8 | `data/gravity-tests/will2014.yaml` | solar_j2 | (2.2 ± 0.1)e-7 | (2.2 ± 0.1) × 10−7 | Will p.45 | ok |
| 9 | `data/gravity-tests/will2014.yaml` | gravity_probe_a alpha_limit | 2e-4 | |α| < 2 × 10−4 | Will p.14 | ok — limit, no central value |
| 10 | `data/gravity-tests/gpb2011.yaml` | joint_result | −6601.8 ± 18.3; −37.2 ± 7.2 mas/yr | same | Everitt 2011 abstract, Table II | ok — total stat+sys (Table III) |
| 11 | `data/gravity-tests/gpb2011.yaml` | gr_prediction | −6606.1; −39.2 | same | abstract | ok |
| 12 | `data/lorentz-tests/herrmann2009.yaml` | rms_fit (β+δ−1/2) | (4 ± 8)e-12 | (4 ± 8) × 10−12 | 1002.1284 Sec. II B p.7 | ok — 1σ |
| 13 | `data/lorentz-tests/herrmann2009.yaml` | modulation_amplitudes (10 values) | C0 −0.2±11.7 … Sc2 −5.5±6.7 (e-18) | identical, decimal commas in Cc1, Sc1 | Fig. 4 caption | ok |
| 14 | `data/lorentz-tests/nagel2015.yaml` | kappa_e- (5), kappa_o+ (3), kappa_tr | −0.7(1.6), −5.5(4.0), −1.9(3.2), −1.5(3.4), −286(279); −3.0(3.4), 0.2(1.7), −2.0(1.6); −6.0(4.0) | identical | 1412.6954 Table 1 | ok — 1σ statistical only, as the file says |
| 15 | `data/lorentz-tests/pruttivarasin2015.yaml` | combinations rows 1–4 | 0.1±1.0e-18, 2.4±7.4e-19, 5.9±9.5e-19, 0.7±1.2e-18 and coefficients | identical | 1412.2194 Table I | ok |
| 16 | `data/lorentz-tests/sanner2019.yaml` | combinations rows 1–4 | −0.0±1.1e-20, 3.8±9.7e-21, −2.2±9.3e-21, −7.9±5.1e-21 | identical | 1809.10742 Table 2 lower | ok |
| 17 | `data/lorentz-tests/botermann2014.yaml` | frequencies ν1 ν2 νa νp and ε | 546455143.0(0.43), 546474960.7(0.43), 384225534.98(1.6), 777210326.98(1.25); ε=(1.5±2.3)e-9 | identical | 1409.7951 Table I, Eq.(4) | ok |
| 18 | `data/lorentz-tests/free_fall.yaml` | eotwash2008 η(Be,Ti) | (0.3 ± 1.8)e-13 | (0.3 ± 1.8) × 10−13 | 0712.0607 Eq.(2) | ok |
| 19 | `data/lorentz-tests/free_fall.yaml` | eotwash2008-galaxy Δa, η_DM | (−2.1 ± 3.1)e-15 m/s²; (−4 ± 7)e-5; quarter | identical | 0712.0607 p.4, abstract | ok |
| 20 | `data/lorentz-tests/free_fall.yaml` | microscope2022 η(Ti,Pt) | −1.5 ± 2.3 (stat) ± 1.5 (syst) e-15 | identical | 2209.15487 Eq.(5) | ok |
| 21 | `data/lorentz-tests/vasileiou2013.yaml` | bursts redshift, κ1, κ2 | 4 rows | identical | 1305.3463 Table I | ok |
| 22 | `data/planck-2018/cmb_summary.yaml` | n_s | 0.9649 ± 0.0042 | 0.9649 ± 0.0042 | Planck 2018 VI Table 2 / Eq.(21) | ok — 68%, TT,TE,EE+lowE+lensing |
| 23 | `data/planck-2018/cmb_summary.yaml` | theta_star_100 | 1.04110 ± 0.00031 | same | Table 2 | ok |
| 24 | `data/planck-2018/cmb_summary.yaml` | z_star, z_drag, r_star, r_drag, omega_b_h2 | 1089.92±0.25, 1059.94±0.30, 144.43±0.26, 147.09±0.26, 0.02237±0.00015 | same | Table 2 | ok |
| 25 | `data/planck-2018/cmb_summary.yaml` | r_002 limits | <0.10 (Planck), <0.058 (+BK15+BAO), 95% | Eq.(42) 0.10; Eq.(44) 0.058 | pp.39-40 | ok — 95% upper limits |
| 26 | `data/planck-2018/cmb_summary.yaml` | chen_huang_wang R, l_A, ω_b, n_s + correlation | 1.7502±0.0046, 301.471±0.0895, 0.02236±0.00015, 0.9649±0.0043; corr as typed | identical | 1808.05724 Table I | ok |
| 27 | `theories/status-quo/observables.d/particle.yaml` | qed_anomaly_four_loop | -1.912245764926 | A1(8) = −1.912245764926445574… (Laporta 2017; from reviewer's memory, no PDF on disk) | - | ok — cannot be checked against a file on this machine; matches the literature value to all typed digits |
| 28 | `theories/status-quo/observables.d/particle.yaml` | qed_anomaly_five_loop | 6.7 | 6.737(159) (Aoyama–Kinoshita–Nio 2019); 6.793(90) (Volkov 2019) | - | ok — rounded to the digit the two evaluations share |
| 29 | `data/pdg-hadronic-2022 (KEDR ANASHIN 18A)` | sys(ptp,%) column read as absolute | 0.04–0.16 absolute on R≈2.2 | KEDR quote ≈2.4% (1.84–3.05 GeV) and ≈2.1% (3.12–3.72 GeV) systematic: 0.05 and 0.046 absolute; first point 2.226±0.139±0.158 | PLB 788, 42 (from reviewer's memory; paper not on disk) | ok — reading as absolute is right |
| 30 | `theories/liquid-drop/modules (phonon_energy_mev)` | C_λ and D_λ of Bohr–Mottelson | C=(λ−1)(λ+2)R²S − (3/2π)(λ−1)/(2λ+1)(Ze)²/R; B=(3/4πλ)AmR² | B&M vol. II Eqs. 6A-18/6A-31 (reviewer's memory): identical | - | ok |
| 31 | `data/gravity-tests/eht.yaml` | sgr_a shadow_diameter_uas (9 values), theta_g VLTI/Keck, delta | 48.9+5.2−5.1 … ; 5.125±0.009±0.020; 4.92±0.03±0.01; −0.08±0.09, −0.04+0.09−0.10 | identical | 2311.09484 Table 1, Sec. 2.1, Table 2 | ok |
| 32 | `data/gravity-tests/eht.yaml` | m87 theta_g_eht, ring, stellar, gas | 3.8±0.4; 42±3; 3.62+0.60−0.34; 2.05+0.48−0.16 | identical | 1906.11243 Table 7, abstract | ok |
| 33 | `data/gravity-tests/galileo2018.yaml` | delva alpha; per-satellite | (0.19±2.48)e-5; −0.77±2.73, 6.75±5.62 | identical | 1812.03711 abstract, p.5 | ok — total (stat+sys) 1σ |
| 34 | `data/gravity-tests/galileo2018.yaml` | herrmann alpha_rs; combined | (4.5±3.1)e-5; (2.2±1.6)e-5 | identical | 1812.09161 p.5, p.4 | ok |
| 35 | `data/gravity-tests/llr.yaml` | williams2004 K_gp, EP, eta, Gdot | −0.0019±0.0064; (−1.0±1.4)e-13; (4.4±4.5)e-4; (4±9)e-13/yr | identical | gr-qc/0411113 abstract, Eqs. 5,7,9,10 | ok |
| 36 | `data/gravity-tests/llr.yaml` | biskupek2021 Gdot, EP, beta, gamma | (−5.0±9.6)e-15; (−2.1±2.4)e-14; (6.2±7.2)e-5; (1.7±1.6)e-4 | identical | 2012.12032 abstract, Table | ok |
| 37 | `data/gravity-tests/fienga2023.yaml` | Table 10 (6 planets × 2 + Mercury × 2) | 0.03,0.016,0.0019,0.00037,0.28,0.0047 | 0.006,0.015,0.009,0.0015,0.42,0.0065 | 0.02 | 0.015 (mas/yr) | identical; unit mas/yr agrees with Pitjeva&Pitjev 2013 Table 5 and INPOP10a (mas/cy ÷ 100) from memory | 2303.01821 p.117 | ok — 1σ uncertainties only, as the file says |
| 38 | `data/gravity-tests/binary_pulsars.yaml` | b1913+16 x, e, Pb, omega-dot, gamma, Pb-dot obs/intrinsic, obs/GR | as typed | identical (γ printed under "(ms)" as 0.004307(4): the file's reading in seconds is right) | 1606.02744 Table 2, Sec. 4.1 | ok |
| 39 | `data/gravity-tests/binary_pulsars.yaml` | j0737-3039a x, e, Pb, omega-dot, gamma, Pb-dot, z_s, r, R, Eqs. 41–48 | as typed | identical | 2112.06795 Table IV, pp.22-23 | ok |
| 40 | `data/dynamics-tests/binary_pulsars_extra.yaml` | gr_pb_dot B1913+16; pb_dot_gw, gr total J0737 | −2.40263(5)e-12; −1.247782(79)e-12; −1.247827(+6/−7)e-12 | identical | 1606.02744 p.7; 2112.06795 Eqs. 44, 47 | ok |
| 41 | `data/gravity-tests/gw170817.yaml` | delay, distance, bounds | 1.74±0.05 s; 26 Mpc; −3e-15 ≤ Δv/v ≤ +7e-16 | identical | 1710.05834 abstract, p.6, Eq.(1) | ok — an interval from assumed emission lags, not a 1σ; the eval says so |
| 42 | `data/sdss-bao/eboss_dr16_table3.yaml` | MGS DV/rd; Lya DM/rd, DH/rd (auto, cross) | 4.47±0.17; 37.6±1.9, 8.93±0.28; 37.3±1.7, 9.08±0.34 | identical | 2007.08991 Table III | ok |
| 43 | `data/pdg-rpp-typed/alpha_s_points.yaml` | alpha_s charm-semileptonic | 0.445±0.114 at 1.37 GeV | 0.445±0.114 | PDG QCD 2025 p.33 | ok |
| 44 | `data/pdg-rpp-typed/alpha_s_points.yaml` | alpha_s tau | 0.312+0.016−0.013 | same | RPP2024 Eq.(10.45) | ok |
| 45 | `data/pdg-rpp-typed/alpha_s_points.yaml` | alpha_s Z-pole | 0.1221±0.0027 | same | RPP2024 p.200 | ok |
| 46 | `data/pdg-rpp-typed/electroweak_inputs.yaml` | alpha_inverse_rubidium / caesium | 137.035999206(11) / 137.035999046(27) | same; "differ by 5.5 σ" | RPP2024 p.186 | ok |
| 47 | `data/pdg-rpp-typed/electroweak_inputs.yaml` | alpha_inverse_from_electron_anomaly | 137.035999166(15) | same | p.186 | ok |
| 48 | `data/pdg-rpp-typed/electroweak_inputs.yaml` | delta_alpha_had5_mz | 0.02783±0.00006 | same | p.186 | ok |
| 49 | `data/pdg-rpp-typed/electroweak_inputs.yaml` | delta_r_full | 0.03685 ∓0.00020 ±0.00006 (typed 0.00021 total) | same | p.188 | ok |
| 50 | `data/cmb-temperature/tcmb_measurements.csv` | 18 Planck SZ rows: z_eff, T, stat, sys | 0.037, 2.888, 0.039, 0.011 … 0.972, 5.813, 1.025, 0.020 | identical in all 18 rows | 1311.4694 Table 3 (z_eff), Table 4 | ok — sys fully correlated per the caption; eval does that |
| 51 | `data/cmb-temperature/tcmb_measurements.csv` | 12 SPT rows | 3.01+0.14−0.11 @0.129 … 5.37+0.22−0.18 @1.022 | identical | 2211.05377 Table 1 | ok — asymmetric errors symmetrised by the eval (declared) |
| 52 | `data/cmb-temperature/tcmb_measurements.csv` | 15 absorber rows | 5.08±0.10 @0.89 … 23.1+7.1−6.7 @6.34 | identical | 2211.05377 Table 1 | ok |
| 53 | `data/kids-brouwer2021/paper_values.yaml` | mean log M_gal per bin; bin edges; gas relation; 0.2 dex; <z>=0.25; WMAP9 cosmology | [10.14,10.57,10.78,10.96]; [8.5,10.3,10.6,10.8,11.0]; −0.69, 6.63; 0.2; 0.25; Ωm 0.2793 | identical | 2106.11677 pp.3, 8, 10, 12, 13 | ok |
| 54 | `data/sparc/adopted.yaml` | Υ_disk 0.5; Υ_bul = 1.4 Υ_disk; 0.1 dex; 1.33; 10% HI; distance scheme | as typed | identical | 1606.09251 Sects. 2.2, 3.3, 4.2, 5.1, 5.3 | ok |
| 55 | `data/kmos3d-ubler2017/paper_values.yaml` | bTFR slope, zero points, Δb | 3.75; 10.75(3), 10.68(4), 10.85(5); −0.44, −0.27; −0.33, −0.09; v_ref 242 | identical | 1703.04321 Table 2, Fig. 4, Sects. 4.2, 4.3.2 | ok — used only by the preregistration check |
| 56 | `data/pdg-2025/summary_values.csv (by script from the PDG database)` | w_mass, z_mass, higgs_mass, electron_anomaly, muon/tau mean life, tau mass, two tau branching fractions, CDF W mass | 80.3692±0.0133; 91.1880±0.0020; 125.20±0.11 (S=1.4); 1159.65218062(12)e-6; 2.1969811(22)e-6 s; 290.3±0.5 fs; 1776.93±0.09; 17.39±0.04%, 17.82±0.04%; 80.4335±0.0094 | identical | RPP 2024 summary tables and listings (pdg_RPP2024 PDF) | ok — not typed; checked anyway because four single-number evals rest on it |
| 57 | `harness/constants.py` | 13 CODATA 2022 constants | G, alpha, m_e, m_p, m_n, m_mu, m_u, eps0, mu0, R_inf, a_0, MeV/u, G_F | identical to data/codata-2022/codata_allascii.txt to all digits | vendored NIST file | ok — docstring points to data/constants/PROVENANCE.md, which does not exist |
| 58 | `harness/constants.py` | m_Z, Gamma_Z, m_t, m_tau, m_W, m_H; IAU nominal GM_sun, GM_earth, R_sun; au, pc, arcsec | 91.1880; 2.4955; 172.56; 1.77693; 80.369; 125.20; 1.3271244e20; 3.986004e14; 6.957e8 | PDG mass_width_2025.txt rows; IAU 2015 B3 (reviewer's memory); pc and arcsec recomputed | - | ok |
| 59 | `data/dynamics-tests/sep_gdot_frames.yaml` | Will Table 4 (xi, alpha_1 ×2, alpha_2, alpha_3), Table 5 (five G-dot rows), self-energies, Eq. 67, H0 | 4e-9; 1e-4, 7e-5; 2e-9; 4e-20 | 0.1±1.6, 4±9, −7±33, 0±16, 0±4 (1e-13/yr) | 3.6e-6, 1e-8, 4.6e-10, 0.2e-10 | 13.1 m | 73±3 | identical | 1403.7377 pp.44, 46, 48 | ok — Table 4 entries are limits with no stated confidence level, as the file says |
| 60 | `data/dynamics-tests/sep_gdot_frames.yaml` | oost2018 and jacobson2008 limits | |α1|≤1e-4, |α2|≤1e-7; strong-field 1e-5, 1e-9 (95%); |c13|≤1e-15; α2 ≲ 4e-7 | identical | 1802.04303 Eqs. 1.2, 3.8, abstract; 0801.1547 Sec. 2 | ok |

## Items their authors said came from memory

| item | verdict |
|---|---|
| QED four-loop coefficient −1.912245764926 (`theories/status-quo/observables.d/particle.yaml`) | agrees with Laporta 2017 (−1.912245764926445…) to every typed digit; no PDF on this machine, so this is memory against memory |
| QED five-loop coefficient 6.7 | between Aoyama–Kinoshita–Nio 6.737(159) and Volkov 6.793(90); contributes 4.5e-13, below the eval's error |
| two- and three-loop closed forms in `modules/particle.py` | the Petermann–Sommerfield and Laporta–Remiddi expressions; give −0.328478965… and 1.181241456… |
| KEDR (ANASHIN 18A) `sys(ptp,%)` column read as absolute | right: KEDR quote about 2.4% (1.84–3.05 GeV) and 2.1% (3.12–3.72 GeV) systematic on R ≈ 2.2, i.e. 0.05; first point 2.226 ± 0.139 ± 0.158 |
| Bohr–Mottelson surface-phonon formulas in `theories/liquid-drop` | C_λ = (λ−1)(λ+2)R²S − (3/2π)(λ−1)/(2λ+1)(Ze)²/R and D_λ = (3/4πλ)AmR² are the textbook's (vol. II, App. 6A) |
| verlinde-emergent: a0 = cH0/6, regime Σ < a0/8πG, the two 2017 tests | agree with the reviewer's memory of Verlinde 2016, Lelli et al. 2017, Pardo 2017 |
| superfluid-dark-matter: m = 0.6 eV, Λ = 0.2 meV, a0 = α³Λ²/M_Pl with α = 2.5, P = ρ³/(12Λ²m⁶) | agree with the reviewer's memory of Berezhiani & Khoury 2015 (α ≈ 0.86 (Λ/meV)^(−2/3) = 2.5) |
| chaplygin-gas, rh-ct, polarizable-vacuum: citations and the exponential metric | citations as remembered by the reviewer; the exponential metric's shadow is 2e/(3√3) = 1.046 of Schwarzschild's, as the commit says |


# Session 3 (2026-12-15, reviewer audit-3): typed numbers of the new evals

What "read" means here is stated per row, because it differs. **image**: the PDF page was rendered
(pdftoppm) and the numbers were read on the picture; used wherever the YAML says the OCR was garbled.
**text**: `pdftotext -layout` (or the HTML with tags removed) was searched for the printed string and the
surrounding lines were read for meaning (which column, which error, limit or value). **machine only**: the
directory's `check_typed_numbers.py` passes (the string is in the source and spells the value) and I read the
YAML, but did not open the source myself. All 30 checkers passed at 20:48 PST, about 1,250 strings.

No mismatch was found. One misprint of a source was found by its builder and confirmed by me (row 7).

| # | file | what | how | result |
|---|---|---|---|---|
| 1 | data/quantum-lab/millikan1916.yaml | Table II: nine slopes, the mean 4.131, the adopted 4.128 | image, PDF p.95 (journal p.375) | 11 of 11; the four rows whose decimal point the OCR lost are right |
| 2 | data/quantum-lab/gerlach_stern1922.yaml | table of deflections, with the subscript third digits | image, PDF p.362 (p.354) | 0,32 / 0,21 / 0,10_3 / 0,15 / 0,11_1 / 0,14_5: 6 of 6 |
| 3 | data/quantum-lab/compton1923.yaml | Table I: four angles, observed and calculated wave-lengths | image, PDF p.16 (p.496) | all; the angle column the OCR lost is right |
| 4 | data/classic-experiments/cavendish_1798.yaml | table of results, the 29 densities; first rows of the other columns | image, PDF p.52 (p.520), 200 dpi | 29 of 29 |
| 5 | data/classic-experiments/gingerino_2020.yaml | four mean frequencies in the legends of Fig. 2 | image, PDF p.4 | 280.4043, 280.4008, 280.3999, 280.3999: 4 of 4 |
| 6 | data/classic-experiments/boys_1895.yaml | 5.5270, 6.6576e-8, "at the outside 2" | image, PDF p.69 | 3 of 3 |
| 7 | data/hist-pierce-wireless/tables.yaml | Table XIII, both parts (11 rows each) and its heading | image, PDF p.255 (p.237) | 22 rows as printed, including "465" at 40 turns: a misprint of the book (neighbours 685, 660; calculated 686), dropped by the eval and declared |
| 8 | data/hist2-thomson-gases/ion_charge.yaml | Tables I and II (20 values), 1.23 c.c., NE = 1.22e10, mean 1.24e10 | image, PDF p.87 (p.77) | 23 of 23 |
| 9 | data/quantum-foundations/bell_tests.yaml, block rosenfeld2017 | S and error of the four Munich runs, with dates; abstract value | text, pp.24-27, p.1 | 4 of 4 (+1) |
| 10 | same file, block bigbelltest2018 | Table I (Vienna, Munich: S with human and with generator settings), the events | text, pp.4, 21, 25 | 4 values with errors, 2 counts |
| 11 | data/muonic-atoms/typed.yaml | CODATA 2022 Table XVI, columns "no muonic" and "no electronic" (r_p, r_d); the expansion factor 1.7; mu-D Lamb shift | text, pp.21-22 | 6 of 6; columns assigned correctly |
| 12 | data/des-time-dilation/white2024.yaml | b = 1.003 +- 0.005 +- 0.010; 1504; the linear sum 0.015; earlier 1.07 +- 0.06, 0.97 +- 0.10 | text, pp.1, 2, 9 | ok |
| 13 | data/modified-gravity-tests/lhaaso_grb221009a.yaml | Table I, rows eta_1 and eta_2 (8 numbers each) | text, p.6 | ok; the maximum-likelihood columns are the 4th to 6th |
| 14 | data/modified-gravity-tests/solar_system_quadrupole.yaml | Q2 = (3 +- 3)e-27; 0 <= Q2 <= 6e-27; the two external fields; 9 years | text, pp.7-8 | ok |
| 15 | data/modified-gravity-tests/perihelion_residuals.yaml | Table II: six supplementary advances with intervals; "below 5 %" | text, p.8 | 6 of 6 |
| 16 | data/modified-gravity-tests/wide_binaries.yaml | Chae: 1.43 +- 0.06, 26,615; Banik: alpha_grav = -0.021 (+0.065), 8611, 1.4228, 0.193 | text | ok (the lower error -0.045 not seen by me) |
| 17 | data/modified-gravity-tests/graviton_mass.yaml | 2.42e-23 eV at 90 %, 43 events | text, p.23 | ok |
| 18 | data/collapse-underground/donadi2020.yaml | 576 measured, 506 simulated, 88 %, a = 1.8e-29, R0 > 0.54e-10, 508, 617 | text, pp.12-15, 38-39 | 7 of 7 |
| 19 | data/proton-decay/superk2017.yaml | 1.6e34 and 7.7e33 years at 90 %, 306.3 kton-years, 0.87 expected | text | ok |
| 20 | data/classic-experiments/neutrality_2011.yaml | q = (-0.1 +- 1.1)e-21; the SF6 row of Table I | text, pp.2, 13 | ok |
| 21 | data/classic-experiments/gyromagnetic_2022.yaml | 2.00 +- 0.08, 1.53 +- 0.17, 1.15 +- 0.32, 1.76 +- 0.11, bulk 1.916 | text | 5 of 5 |
| 22 | data/hist-principia/book3.yaml | planets by Kepler and Bullialdus, Townly's row, the Moon's distances, the circumference, the fall | text (HTML) | rows read; ok |
| 23 | data/hist2-principia/jupiter_figure.yaml | Pound's four nights (both diameters) | text (HTML); flattenings recomputed | 4 of 4; 0.0836, 0.0701, 0.0793, 0.0682 |
| 24 | evals/atomic/xray-k-lines/build.py (nothing typed) | which column of the NIST pages is read | HTML of the copper page against build.py | cells[2] is "Experimental, Direct"; K-L3 8047.8227(26), K-L2 8027.8416(26) |
| 25 | evals/particle/tau-polarisation (nothing typed) | hemisphere means from ALEPH's fitted asymmetries | recomputed by hand from the two asymmetries | -0.2537 and -0.0328 as built |
| 26 | data/classic-experiments/g_measurements_2015.yaml, fizeau_michelson_morley_1886.yaml, barnett_1915.yaml, kaufmann_planck_1906.yaml, ether_drift_interferometers.yaml | | machine only | 138 of 138 in the directory |
| 27 | data/hist-planck-heat-radiation, data/hist2-planck-thermodynamics, data/hist-maxwell, data/hist-millikan-electron, data/hist2-millikan-electron, data/hist-thomson-cathode-rays, data/hist-principia-collisions, data/hist-lawrence-cyclotron-patent, data/hist-tesla-patent-645576 | | machine only (YAML read) | pass |
| 28 | data/hist-pierce-wireless/tables.yaml, Table XII | eight rows of the condenser discharge | machine only | pass |
| 29 | data/glueballs-typed, data/muon-g2, data/muon-lifetime, data/qg-programmes, data/tolman-surface-brightness, data/zenodo-quantum, data/zou-triboelectric, data/quantum-lab (franck_hertz1914, loparco2016, quantum_hall, bach2013, juffmann2012), data/des-time-dilation/blondin2008.yaml | | machine only (YAML read; Blondin's table is extracted by script and the build reproduces the paper's chi-squared) | pass |

Rows 26 to 29 are what a later reader should open first: they have been read by the person who typed them
and by a script, not by a second person.
