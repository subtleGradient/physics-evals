# Fit of the five parameters

    python3 theories/status-quo/derivations/fit_total_cross_section.py regge-simple-pole

(the script is shared with status-quo; it reads this theory's manifest and module).
It minimizes the eval's χ² on the dev split of `particle/total-cross-section-pp`
(151 points, √s < 1 TeV) and never reads the holdout. Output of 2026-12-15:

    chi2 at the optimum: 177.82 for 151 points
    pomeron_x_mb 23.22, pomeron_epsilon 0.07345, reggeon_eta 0.4806,
    reggeon_y_pp_mb 51.47, reggeon_y_pbarp_mb 102.7

The coefficients Donnachie and Landshoff published in 1992 from the data then
available are not used; the PDG review (2024, Sec. 20.2) quotes their pomeron
term as 21.7 mb × s^0.0808, close to the refit.
