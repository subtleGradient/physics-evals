Source: [[log/2026/12/2026-12-20-2206-aylott-one-stretch/2026-12-20-2206-aylott-one-stretch|One-stretch argument, §4]]

# What can a detector reveal alongside the bit?

**Decision.** Retire the blanket claim of safe drive readout. For an ideal unequal stretch with the existing binary mechanism, one fixed local analyzer suffices to test a whole class of detectors. If the instrument always reveals the true bit, no-signalling requires that the rest of its response be independent of the driven offset once the bit is fixed. A detector that hides the bit on some trials has more options.

## Numerically checked on synthetic pairs

All trials count. Drive is high when $\cos\delta>1/\sqrt 2$. The primary statistic is the largest absolute change in any probability of a complete local record as the remote setting changes.

* **Stretch.** At the earlier ideal NIST geometry, Alice stays at −25.9° and Bob switches from −4.2° to 25.9° from vertical. Pass and high rates separately stay at 23.79% and 70.71%. Their intersection moves from 8.71794% to 10.80928%. The change is zero with Alice first and 4.18269 percentage points with Bob first. Equal order weights give **2.09134 points**. On a 13 × 17 angle grid the largest binary pair cell difference between orders is $1.22\times10^{-15}$. Local bit and drive cells differ between orders by up to 0.05965.
* **Noise.** Independent pulse flips with probability $r$ and whole-record erasure with probability $e$ scale the local change by $(1-e)|1-2r|$. At 10% and 20% the change is still **1.33846 points**. Recording the bit only on high trials and recording “missing” otherwise preserves the entire 2.09134-point change. A fair independent switch revealing either bit or drive, including the switch label, gives zero change to numerical precision.
* **Balanced Ψ− control.** Use equiprobable angles $A\in\{0,45\}$ and $B\in\{-22.5,22.5\}$ degrees. Win on opposite bits except at $(45,-22.5)$ where equal bits win. On low drive each party substitutes a fixed output, Alice 0 and Bob 1. Change only the first end's drive, leaving the driven end and both binary laws alone.

| First drive | Raw wins | Recoded wins | Both high | Largest change of full pair cell between orders |
|---|---:|---:|---:|---:|
| Same draw as driven end | 85.35534% | 92.67767% | 70.71068% | 0 |
| Independent Lambert draw | 85.35534% | 77.14466% | 50% | 0.05178 |

Both local bit × high distributions stay fixed at each lab. With a shared draw, all high trials win and low trials win on three of four settings. With independent draws, mixed high/low trials win half the time. For $q=1/\sqrt 2$ the two predictions are $q+3(1-q)/4$ and $q+3(1-q)^2/4$. These are extra assumptions about an ideal instrument and the pairing of hidden draws. The tests use no measured analog records.

## Conditional proof for an arbitrary noisy detector

**Assumed.** One intact real stretch $T=\mathrm{diag}(a,b)$ with $a>b>0$, perpendicular ports, C5 first probabilities, driven Lambert offset $\delta$ and sign $\mathrm{sgn}\cos(\delta+2u)$ when the anchor is $u$ and Alice is horizontal. The order weights are fixed and positive. Alice’s record when she goes first is remote-blind. When driven, her complete report has a fixed conditional distribution given just the sign and $z=\sin\delta$, which is uniform on $[-1,1]$. The channel must include timing, missing readings and any locally visible noise source if those are recorded. The numerical examples use only a bit, a pulse bin, a switch label or a missing marker. Dependence on the absolute anchor, force or an additional branch variable is outside this model.

**Claim.** For any event $D$ of the record write $K_\pm(z)=P(D\mid\pm,z)$ for the instrument response. No-signalling at the strong axis across all Bob angles holds exactly when, for every event,

$$K_+(z)-K_-(z)\ \text{is constant almost everywhere in }z.$$

**Derivation.** Let $g=K_+-K_-$, let $\bar g$ be its uniform mean and define $F(s)=\tfrac12\int_{-1}^s(g-\bar g)\,dz$. In the Bob-first contribution, the unconditional integral of $K_-$ and the term $\bar g\,P(A+)$ are fixed by normalization and the binary law. The remaining term is zero at $\beta=0$, since the two ports then always pass or always fail, respectively.

For Bob at $0<\beta<\pi/2$, denote the transported directions by $u=\arg Te_\beta$ and $v=\arg Te_{\beta+\pi/2}$. Write $p=\|Te_\beta\|^2/(a^2+b^2)$. In the two branches Alice passes on $z<s=\cos(2u)$ and $z>t=-\cos(2v)$, respectively. No-signalling forces

$$pF(s)=(1-p)F(t).$$

Double angles give $p\sqrt{1-s^2}=(1-p)\sqrt{1-t^2}$ and

$$\frac{1-t}{1+t}=(a/b)^4\frac{1-s}{1+s}.$$

Every interior $s$ occurs. Thus $F(s)/\sqrt{1-s^2}$ stays constant as we iterate $s\mapsto t$ toward $-1$. Bounded $g$ gives $F(t)=O(1+t)$ there. The constant must vanish, so $F=0$ and $g=\bar g$ almost everywhere. Conversely a constant difference makes the driven event probability $\mathbb E[K_-]+\bar g\,P(A+)$ at any analyzer orientation using that channel, independent of Bob. This analytical proof assumes the Lambert/C5 binary law independently of the proposed uniqueness argument. It has no Lean formalization here.

**Boundary.** If the true sign is always readable, apply the claim to a plus-tagged event. Its minus response is zero, forcing its plus response to be constant. The minus argument is identical. For finite records even with erasures, write the vector difference $\Delta=K_+-K_-$. Subtract its positive part from $K_+$ and its negative part from $K_-$. The common remainder is nonnegative, with constant mass $1-\|\Delta\|_1/2$. Equivalently an independent coin chooses a sign-only channel or an offset-only channel. This describes an equivalent output law. It does not require an actual coin inside a detector.

## Cheapest falsification tests

**Two angles for monotone responses.** For a bit plus a pulse whose high probability depends only and monotonically on $|z|$, compare Bob at 0° and 45° with Alice horizontal. At 45° we have $p=1/2$ and $s=-t=c=(a^2-b^2)/(a^2+b^2)$. Equality requires the pulse response averaged over $[-c,c]$ to equal its full average. Any monotone response that varies on sets of positive measure fails. The ideal threshold gives a **2.69404-point** change at the strengths above. A deliberately nonmonotone pulse high on $|z|<c/2$ or $c<|z|<(1+c)/2$ passes both settings and leaks **1.15707 points** at 22.5°.

**Exactly $m$ angles for arbitrary responses constant on $m$ known intervals of $z$.** Start with Bob at 0°. For each internal boundary $s$ in increasing order choose $\tan\beta=(a/b)\sqrt{(1-s)/(1+s)}$. Then $t<s$. Inductively $F$ vanishes at all previous boundaries and is linear between them. If $t$ is in an earlier interval, $F(t)=0$. Otherwise $F(t)=\lambda F(s)$ by interpolation from the preceding boundary. Strict concavity of $\sqrt{1-z^2}$ gives $\lambda<\sqrt{1-t^2}/\sqrt{1-s^2}=p/(1-p)$. Either way $F(s)=0$. Thus the test forces a constant difference. With fewer than $m$ settings even a bit plus binary pulse has fewer than $m-1$ independent contrasts on its $m$ pulse probabilities. A nonconstant null direction exists and can be scaled around probability $1/2$ to remain physical. The executable nine-bin example has numerical rank eight. Finite counts still require a power calculation and verified instrument calibration.

## Evidence

Based on §§1–4 of the [handoff](../../2026-12-20-2206-aylott-one-stretch/2026-12-20-2206-aylott-one-stretch.md), commit 23d85c86, branch codex/aylott-r01-readout. Run **python3 -IB readout.py** here. [Code](readout.py) integrates exact arc partitions in floating point. [Output](results.txt) uses Python 3.14.5. Assertions use absolute tolerance $2\times10^{-13}$ except rounded historical targets and explicit lower bounds on nonzero effects. No Monte Carlo, data access or fitting. The 10% and 20% noise values are illustrative. The adversarial folded detector was chosen using the preparation and the two settings.

This pilot adds no contestant code or change to the [parent score vector](../../2026-12-20-2206-aylott-one-stretch/2026-12-20-2206-aylott-one-stretch.md#7--what-to-keep-and-what-to-defer). Official scoring, new description bits, empirical transfer, runtime and memory are unmeasured here. The ablation varies one shared draw. Its disputed physical accessibility remains open.
