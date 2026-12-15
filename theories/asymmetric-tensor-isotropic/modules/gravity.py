"""The static field of one body with the isotropic matrix of the Preprint.

Everything except the metric is theories/asymmetric-tensor/modules/gravity.py:
the same scalar admittance alpha_s^2 = 1 - 2GM/(r c^2), the same statements
about bodies, light and clocks, the same abstention on frame dragging.  The
metric is the symmetric sector as the Preprint's Section 3.1 and the Lean
library (U_isotropic_diag) write it, a Cartesian matrix

    diag(-alpha_s^2, 1/alpha_s^2, 1/alpha_s^2, 1/alpha_s^2)

("A single scalar constant occupies all three spatial directions simultaneously",
https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L181-L186, matrix at #L199-L204),
read with r = |x|.  The main theory uses the line element that the author's
other four documents print, which differs in the two transverse directions.
"""
from pe_gravity import register
from pe_theory import borrow

base = borrow("asymmetric-tensor", "modules/gravity.py", only=[])

register(base.isotropic_metric, frame_dragging=base.frame_dragging)
