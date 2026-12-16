# add-large-extra-dimensions

**What it is.** The proposal of Arkani-Hamed, Dimopoulos and Dvali (1998, arXiv:hep-ph/9803315) that the
weakness of gravity is geometry: gravity spreads into n compact extra dimensions of size R, everything else
is confined to a four-dimensional wall, and the only fundamental scale is near 1 TeV. The observed Planck
mass then fixes R (their Eq. 4): R ~ 10^(30/n − 17) cm × (1 TeV/m_EW)^(1+2/n).

**What is declared.** n = 2 and a fundamental scale of 1 TeV, the version the paper calls "particularly
exciting" because it puts R at "100 µm − 1 mm" (PDF p.3) and predicts that "planned sub-millimeter
measurements of gravity may observe the transition from 1/r² → 1/r⁴" (abstract). The two numbers of Eq. (4)
are typed with their page in `data/modified-gravity-tests/theory_coefficients.yaml`.

**Its sharp claim, computed.** `gravity.inverse_square_deviation_range`: a Yukawa departure of range
R = 100 µm and strength 8n/3 = 16/3. The Eöt-Wash experiments allow at most 38.6 µm (strength 1) and 44 µm
(strength 8/3) at 95%: the row fails, at 5.2 and 4.5 of the eval's standard deviations on the two cases. The eval is shown and
not counted (its Gaussian is ours).

**What is honest to say.** Only this version is excluded. Eq. (4) is an order-of-magnitude relation; the
paper's own span for n = 2 reaches 1 mm, which fails harder, and no choice inside it passes. Raising the
fundamental scale to a few TeV or taking n ≥ 3 (R ≤ 10⁻⁷ cm) moves the proposal out of reach of any
torsion balance; it is then tested by missing energy at colliders and by supernova cooling, which no eval
here covers. The kind is `historical` for that reason: the declared version made a prediction and lost.

**How the general-relativity cells are treated.** Borrowed, declared (treatment 1 of 3: borrow / own
calculation / out of scope). The source says four-dimensional gravity is recovered far above R, so the six
observables of the gravity pack are borrowed unchanged from `theories/status-quo` and drawn as the status
quo's. The dynamics pack (waves, binaries) is left out of scope: the paper does not discuss radiation into
the extra dimensions. Everything else is out of scope.

**Stances and invokes.** Six spacetime dimensions; a wall; a tower of light Kaluza–Klein gravitons. None
observed.
