# Typed numbers read against their sources, third session

Read by the independent reviewer (audit-evals-a) on 2026-12-15/16 with `pdftotext -layout` on the PDFs under
`~/Uploads`, by going to the stated page and reading the printed line, independently of any
`check_typed_numbers.py` of the builders. "ok" means value, error, unit, sign and meaning (1σ or limit;
measurement or theory value) agree with the source and with what the eval does with the number.
Files that are byte-for-byte copies of an upload are checked by sha256 against the upload and are listed in
the second table; they hold no typed number.

## Typed from PDFs or books

| # | file | key | as typed | in the source | where | result |
|---|---|---|---|---|---|---|
| 1 | `data/pdg-2026-typed/muon_listing.yaml` | muon_anomaly | 11659207.15 ± 1.45 (1e-10) | 11659207.15 ± 1.45 AGUILLARD 25 MUG2 ± Combined FNAL and BNL values (units 10⁻¹⁰) | rpp2026-list-muon.pdf p.3 | ok — the one scored number of particle/muon-anomaly |
| 2 | `data/pdg-2026-typed/muon_listing.yaml` | muon_anomaly_fnal_only | 11659207.05 ± 1.48 | 11659207.05 ± 1.48 AGUILLARD 25 MUG2 + Storage ring, below "We do not use" | p.3 | ok — not scored |
| 3 | `data/pdg-2026-typed/muon_listing.yaml` | muon_anomaly_sm_2020_as_quoted_by_listing | 11659181.0 ± 4.3 (theory) | "standard model value of (11659181.0 ± 4.3) × 10⁻¹⁰ (AOYAMA 20) has a significance of 4.2 σ" | p.4 footnote | ok — theory value, used by a row, by no eval |
| 4 | `data/pdg-2026-typed/muon_listing.yaml` | michel_rho | 0.74979 ± 0.00026 | 0.74979 ± 0.00026 OUR AVERAGE | p.9 | ok |
| 5 | `data/pdg-2026-typed/muon_listing.yaml` | michel_eta | 0.057 ± 0.034 | 0.057 ± 0.034 OUR AVERAGE | p.10 | ok |
| 6 | `data/pdg-2026-typed/muon_listing.yaml` | michel_delta | 0.75047 ± 0.00034 | 0.75047 ± 0.00034 OUR AVERAGE | p.10 | ok |
| 7 | `data/pdg-2026-typed/muon_listing.yaml` | michel_xi_times_polarization | 1.0009 +0.0016 −0.0007 | 1.0009 +0.0016 −0.0007 OUR AVERAGE | p.10 | ok — the eval symmetrizes to ±0.00115; for an answer of 1 the relevant side is −0.0007 (1.3σ instead of 0.8σ; PASS either way) |
| 8 | `data/pdg-2026-typed/muon_listing.yaml` | michel_xi_prime | 1.00 ± 0.04 | 1.00 ± 0.04 OUR AVERAGE | p.11 | ok |
| 9 | `data/pdg-2026-typed/muon_listing.yaml` | michel_xi_double_prime | 0.98 ± 0.04 | 0.98 ± 0.04 OUR AVERAGE | p.11 | ok |
| 10 | `data/pdg-2026-typed/g2_review.yaml` | experiment | 116592071.5(14.5) e-11 | a_μ^exp = 116 592 071.5(14.5) × 10⁻¹¹ (56.1); Table 56.3 | rev-g-2 p.1, p.5 | ok |
| 11 | `data/pdg-2026-typed/g2_review.yaml` | sm_total_2025, difference | 116592033(62); 38(63) | (56.2), (56.3); Table 56.3 "Total SM Value", "Difference" | p.1, p.5 | ok — theory values |
| 12 | `data/pdg-2026-typed/g2_review.yaml` | hvp_lo_lattice, hvp_nlo, hvp_nnlo, hvp_lattice_plus_higher_orders | 7132(61); −99.6(1.3); 12.4(1); 7045(61) | identical | Table 56.3 p.5 | ok — theory values |
| 13 | `data/pdg-2026-typed/g2_review.yaml` | hlbl_total, qed, electroweak | 115.5(9.9); 116584718.8(2); 154.4(4) | identical | Table 56.3 p.5 | ok — theory values |
| 14 | `data/pdg-2026-typed/g2_review.yaml` | electroweak_one_loop, electroweak_two_loop | 194.79(1); −40.4(4) | (56.13) "= 194.79(1) × 10⁻¹¹"; "a_μ^EW[2-loop] = −40.4(4) × 10⁻¹¹" | p.6 | ok |
| 15 | `data/pdg-2026-typed/g2_review.yaml` | hvp_lo_dispersive | null | "Estimates not provided at this point" | Table 56.3 p.5 | ok |
| 16 | `data/pdg-2026-typed/g2_review.yaml` | qed_coefficients c2..c5 | 0.765857420; 24.05050977; 130.8782; 750.2 | 0.765 857 420(8)(11); 24.050 509 77(17)(16); 130.8782(60); 750.2(9) | Eq. (56.9) p.5 | ok |
| 17 | `data/principia/phenomena.yaml` | jupiter.periods (4) | 1d18h27m34s; 3d13h13m42s; 7d3h42m36s; 16d16h32m9s | identical | Principia (Motte, Gutenberg 76404) Book III Phen. I, .htm lines 20157-20160, p.386 | ok |
| 18 | `data/principia/phenomena.yaml` | jupiter.distances borelli, townly, cassini ×2 (16) | 5⅔ 8⅔ 14 24⅔; 5.52 8.78 13.47 24.72; 5 8 13 23; 5⅔ 9 14 23/60 25 3/10 | identical (decimal commas in the print) | lines 20168-20200 | ok |
| 19 | `data/principia/phenomena.yaml` | jupiter.newton_from_periods; pound | 5.667 9.017 14.384 25.299; 4′42″ (third), 8′16″ (fourth) | identical; "found about 8′ 16″ … fourth", "4′ 42″ … third"; first and second "found from the periodic times" | lines 20202-20219 | ok — Newton's row is not scored; Pound's first two are rightly left out |
| 20 | `data/principia/phenomena.yaml` | saturn.periods (5), distances cassini (5), newton row | 1d21h18m27s … 79d7h48m00s; 1 19/20, 2½, 3½, 8, 24; 1.93 2.47 3.45 8 23.35 | identical | Phen. II, lines 20263-20284, p.387 | ok |
| 21 | `data/principia/phenomena.yaml` | planets.periods_days (6); kepler, boulliau, newton rows (18) | 10759.275 4332.514 686.9785 365.2565 224.6176 87.9692; 951000 519650 152350 100000 72400 38806; 954198 522520 152350 100000 72398 38585; 954006 520096 152369 100000 72333 38710 | identical | Phen. IV, lines 20375-20435, pp.388-389 | ok |
| 22 | `data/principia/moon_test.yaml` | moon_distance_earth_radii (6), assumed 60 | 59; 60; 60⅓; 60⅖; 56½ (Tycho); 60½ (corrected) | identical; "Let us assume the mean distance of 60 diameters in the syzygies" | Book III Prop. IV, lines 20584-20597, p.391 | ok — "diameters" is the translation's word, as the file says |
| 23 | `data/principia/moon_test.yaml` | sidereal_month, earth_circumference_paris_feet | 27d 7h 43m; 123249600 | identical | lines 20599-20600 | ok |
| 24 | `data/principia/moon_test.yaml` | seconds_pendulum_paris, fall_in_one_second_paris, newton_computed_from_the_moon | 3 ft 8½ lines; 15 ft 1 in 1 7/9 lines; 15 ft 1 in 1 4/9 lines | identical | lines 20611-20628, pp.391-392 | ok — the 7/9 value is the target of mechanics/moon-test; the 4/9 value is Newton's and is not scored |
| 25 | `data/principia/sound.yaml` | quicksilver_to_rainwater, barometer_height_inches, rainwater_to_air, homogeneous_atmosphere_feet, seconds_pendulum_inches | 13⅔; 30; 870; 29725; 39⅕ | identical | Book II Scholium to Prop. L, lines 19373-19385, p.368 | ok |
| 26 | `data/principia/sound.yaml` | measured_sound_speed (English, French), newton_computed, newton_after_two_corrections | 1142; 1070; 979; 1142 | "about 1142 feet of English measure, or 1070 feet of French measure"; "in one second 979 feet"; "By this means the sound will pass through 1142 feet" | lines 19390-19429, pp.368-369 | ok — the measured 1142 is the target of mechanics/sound-speed-air; it equals Newton's corrected value to the foot, as the eval says |
| 27 | `data/tabletop-originals/barnett1915.yaml` | classical_expectation (2); final_series (5) | −1.77e7; −7.1e-7 gauss/r.p.s.; 0.050 and 0.046 mm/r.p.s.; 12 per cent; 1.26e-5 gauss/mm; −3.1₅e-7 | identical on the page images | Phys. Rev. 6, pp.243, 261, 268 (PDF pp.5, 23, 30) | ok — read from the scans, not the OCR |
| 28 | `data/tabletop-originals/compton1923.yaml` | xray (4); gamma rows (4×5); other_primary_wavelengths | 0.708, 0.730, 0.022, 0.024 Å; Table I 0°/45°/90°/135°: μ/ρ .076 .10 .21 .59; τ/ρ .017 .042 .123 .502; λ obs .022 .030 .043 .068; λ calc (.022) .029 .047 .063; 0.025, .020 | identical on the page images | Phys. Rev. 21, pp.495-496 (PDF pp.15-16) | ok — no uncertainty is printed, as the file says |
| 29 | `data/tabletop-originals/michelson_morley1886.yaml` | adopted (4); series (3×3); final (4); air | .00057 cm; 3e10; 1.78; 1.165; l = 3.022, 6.151, 6.151; θ = 8.72, 7.65, 5.67; .1858 .1838 .1800; Δ = .1840; x = .434 ± .02; .437; 25 m/s, 1/100 fringe | identical in the Wikisource transcription | 20_wikisource-original-papers/Influence_of_Motion_of_the_Medium_on_the_Velocity_of_Light.html, text lines 631-697 | ok — against the transcription only; the djvu scan is not on this machine |
| 30 | `data/tabletop-originals/millikan1916.yaml` | sodium_fig5; sodium_table2 (9 rows, mean); sodium_adopted; lithium | 4.124e-15, 0.5%, lines 5461 4339 4047 3651 3125; 4.11 4.14 4.10 4.12 4.24 3.98 4.04 4.24 4.21, mean 4.131, 1 to 4 per cent; 4.128e-15, h = 6.569e-27, e = 4.774e-10; h = 6.584e-27, 1 per cent; 4339 4047 3650 3125 2535 | identical on the page images (my sum of the nine slopes / 9 = 4.131) | Phys. Rev. 7, pp.374-376 (PDF pp.94-96) | ok |

## Copies of uploaded files (no typed number)

| file | upload | result |
|---|---|---|
| `data/hepdata-qcd-jets/ins263579_jade_1988_Table-2.json` | 03_hepdata-gluons-jets-alphas/ (folder of the same INSPIRE number) | sha256 identical |
| `data/hepdata-qcd-jets/ins283783_opal_1990_Table-1.json` | 03_hepdata-gluons-jets-alphas/ (folder of the same INSPIRE number) | sha256 identical |
| `data/hepdata-qcd-jets/ins298078_l3_1990_Table-1.json` | 03_hepdata-gluons-jets-alphas/ (folder of the same INSPIRE number) | sha256 identical |
| `data/hepdata-qcd-jets/ins299833_opal_1991_Table-1.json` | 03_hepdata-gluons-jets-alphas/ (folder of the same INSPIRE number) | sha256 identical |
| `data/hepdata-qcd-jets/ins301659_delphi_1991_Table-1.json` | 03_hepdata-gluons-jets-alphas/ (folder of the same INSPIRE number) | sha256 identical |
| `data/hepdata-qcd-jets/ins333127_aleph_1992_Table-1.json` | 03_hepdata-gluons-jets-alphas/ (folder of the same INSPIRE number) | sha256 identical |
| `data/hepdata-qcd-jets/ins440051_aleph_1997_Table-1.json` | 03_hepdata-gluons-jets-alphas/ (folder of the same INSPIRE number) | sha256 identical |
| `data/hepdata-qcd-jets/ins511099_delphi_2000_Table-7.json` | 03_hepdata-gluons-jets-alphas/ (folder of the same INSPIRE number) | sha256 identical |
| `data/hepdata-qcd-jets/ins552446_opal_2001_Table-1.json` | 03_hepdata-gluons-jets-alphas/ (folder of the same INSPIRE number) | sha256 identical |
| `data/hepdata-qcd-jets/ins552446_opal_2001_record.json` | 03_hepdata-gluons-jets-alphas/ (folder of the same INSPIRE number) | sha256 identical |
| `data/tabletop-originals/water_daimon2007_20C.yml` | 02_refractiveindex-info-optical-constants (to be checked by sha when the eval is committed) | not yet checked |
