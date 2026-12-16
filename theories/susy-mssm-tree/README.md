# susy-mssm-tree

The minimal supersymmetric standard model at tree level: a historical row next to
[susy-mssm](../susy-mssm/).

## What is claimed

Supersymmetry fixes the Higgs quartic coupling to (g^2 + g'^2)/8. At tree level the lighter neutral
Higgs boson then obeys

    m_h <= m_Z |cos 2 beta| <= m_Z = 91.19 GeV.

This was the model's prediction through the 1980s.

## What is computed here

The bound, saturated (decoupling limit), at the declared benchmark tan beta = 10: 89.4 GeV. No value
of tan beta brings it above the Z mass.

## What fails

`particle/higgs-mass`: FAIL. The measured mass is 125.20 GeV. The tree-level bound was already
excluded by LEP, which found no Higgs boson below 114 GeV. The repair, known since 1991, is the loop
of top quarks and stops, which is the row `susy-mssm`; the size of that loop correction (the tree
level is wrong by 40%) is the reason the MSSM needs heavy stops.

## Out of scope

Everything else, as for `susy-mssm`.

## References

Cited from memory; none is on this machine.

- K. Inoue, A. Kakuto, H. Komatsu and S. Takeshita, Prog. Theor. Phys. 67, 1889 (1982).
- R. A. Flores and M. Sher, Ann. Phys. 148, 95 (1983).
