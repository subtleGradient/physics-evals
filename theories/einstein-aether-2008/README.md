# einstein-aether-2008

`theories/einstein-aether` at the couplings its own 2008 status report
(Jacobson, arXiv:0801.1547) described as passing everything then known:

- c₊ = c₁ + c₃ = 0.01 and c₋ = c₁ − c₃ = 0.003 (so c₁ = 0.0065, c₃ = 0.0035);
- c₂ and c₄ computed from c₁ and c₃ by the two conditions that set the
  preferred-frame parameters α₁ and α₂ exactly to zero (his Eqs. 2.4–2.5);
- inside the region where all wave speeds are at least the speed of light
  and all mode energies are positive (his Eqs. 4.10–4.11:
  0 ≤ c₋ ≤ c₊/(3(1 − c₊)) = 0.0034);
- "c_i ≲ 0.01", which his Sec. 6.2 gives as sufficient for the binary pulsars.

Nothing is implemented here: `main.py` borrows the module of
`theories/einstein-aether` and the manifest declares two numbers.

What the board shows for it: it passes the planets, the Nordtvedt test, the
preferred-frame limits (by the tuning of c₂ and c₄, and it is flagged
`asserted-null` for that), G-dot, and, as far as the sources allow one to
compute, the binary pulsars. It fails `dynamics/gw170817-speed`: its tensor
waves travel at 1/√(1 − 0.01), half a percent faster than light, against a
measured difference below 10⁻¹⁴. One event in 2017 removed the whole region
in which the theory was distinguishable from general relativity.
