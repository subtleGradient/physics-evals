Source: [[log/2026/12/2026-12-20-2206-aylott-one-stretch/2026-12-20-2206-aylott-one-stretch|One-stretch argument, §3]]

# R01 · How much can the force tell the driven end?

**Result.** The original argument survives my review. If force magnitude may change the driven density, there is an exact rival with the same binary singles at every setting and different joint cells. It changes the density at just two force values. Smoothing those changes makes the signalling arbitrarily small while preserving a fixed joint discrepancy at a chosen setting. With reflection symmetry of the first law, continuity restores exact uniqueness for every unequal full-rank stretch. These are conditional calculations on ideal pairs, outside the Lean proofs. The entire accessible record here is one sign per lab.

## A smaller test of the original claim

**Proved under the note’s premises.** Use the note’s fixture $a=\cos(\pi/8)$, $b=\sin(\pi/8)$. Let $U=2u$, $V=2v$ denote doubled anchor angles and $w=\|Te_\beta\|^2/(a^2+b^2)$ the squared force fraction. Comparing just Bob’s **0° and 22.5°** for **every Alice angle** already determines Alice’s driven law and Bob’s first probabilities at those two settings.

The first Fourier coefficient of the driven response has positive real part by half-circle support and absolute continuity. The imaginary and real parts of the divided first-mode equation give $p_{22.5°}=w=3/4$ and $2p_0-1=1/\sqrt2$. At 22.5°, the squared sine of the anchor gap is $a^2b^2/[w(1-w)]=2/3$ by the determinant of the two transported ports. Hence $D=U-V$ has $\cos D=-1/3$.

Any other nonzero mode $n>1$ would require $\cos(nD)=\cos D$ by the squared-modulus step. Put $z_n=2\cdot3^n\cos(nD)$. Then $z_0=2$, $z_1=-2$, $z_{n+2}=-2z_{n+1}-9z_n$. Induction gives $z_n\equiv1$ modulo 3 for $n\ge1$. Equality would instead make $z_n=-2\cdot3^{n-1}$ divisible by 3. Negative modes are conjugates. Continuity, saturation at alignment and arc inversion now give Lambert as in §3. Untested first settings still need their own equations. A finite set of Alice angles does not supply Fourier coefficients.

I also checked the remaining steps of §3. Subtraction needs a fixed positive order weight. Density excludes an atom on a sign boundary. The endpoint gap is taken modulo the director period. The first probability need not be continuous in the original argument. An equal stretch collapses the gap interval.

## Exact counterexample after dropping only force independence

**Assumed rival.** Keep the same fixture, first probability $w$, equal order weights, and all trials. Let $w_\pm=(1\pm1/\sqrt3)/2$. On either driven end use $c(w)=0$ except at these two values, where $c(w_\pm)=\pm0.01(1-w_\pm)$. The density on $|\delta|\le\pi/2$ and its mean sign at doubled offset $t$ are

$$
\rho_w(\delta)=\tfrac12[\cos\delta-c(w)(3\cos3\delta+9\cos9\delta)],
\qquad f_w(t)=\cos t+c(w)h(t),\quad h(t)=\cos3t-\cos9t.
$$

**Proved.** The perturbation integrates to zero. For odd $j$, $|\cos j\delta|\le j\cos\delta$ on the support, so the density is at least $0.05\cos\delta$. Integrating the positive arc gives the stated mean. At either exceptional force the determinant gives $\sin^2(u-v)=3/4$, so $U-V=\pm2\pi/3$ modulo $2\pi$. The two translated copies of $h$ coincide. Their coefficients $w c(w)$ and $(1-w)c(1-w)$ cancel exactly. The same argument works in either direction for **all** analyzer pairs.

**Predicted witness.** Choose $y=\frac12\arccos\sqrt{2/3}$ (Bob, 17.632194841°), $x=u(y)+\pi/9$ (Alice, 27.5°). Only Bob-first excites the perturbation. Because $h(2\pi/9)=-3/2$, the Bob-first ++ cell shifts by $-1/800$ and the equal mixture by $-1/1600$ compared with Lambert. The two orders disagree. The point change has zero probability under continuous setting jitter.

The same construction works for any unequal full-rank stretch. Choose an odd $n$ large enough that $D_*=(n-1)\pi/n$ lies strictly inside the doubled gap interval. Use $h(t)=\cos(nt)-\cos(3nt)$ at the two complementary force fractions producing that gap. Invert the sign arc with $\rho(\delta)=-f'(\delta+\pi/2)/2$ and choose the coefficient bound below $1/(10n^2)$ to preserve positivity. Both frequencies repeat at $D_*$. A local analyzer avoiding the two exceptional forces and the isolated zeros of $h$ separates the joint cells.

## Smooth near misses

Replace the signed point gate by two opposite smooth bumps of width $s\le0.01$ in $w$ (see [force.py](force.py)). The witness remains unchanged. Within the bumps $w(1-w)>0.16$ and $|2w-1|<0.60$. For the smaller doubled gap, $\sin^2(D/2)=1/[8w(1-w)]$, so $|D'|=|2w-1|\tan(D/2)/[w(1-w)]<8$. Since $|h'|\le12$, the mixed plus-probability shift against an unperturbed remote setting is bounded by $0.01\, w(1-w)\,12\cdot8s/4\le0.06s$ uniformly. Two arbitrary remote settings differ by at most $0.12s$. The factor $1/4$ includes the conversions from mean sign to probability and from one order to the mixture. Arbitrarily narrow gates cost arbitrarily fine force resolution.

## When continuity rules out all such rivals

**Conditional proof.** Allow arbitrary force-dependent half-circle densities, add first-law reflection symmetry $p_\beta=p_{-\beta}$ and keep all other premises of §3. Take any $0<r=(a^2-b^2)/(a^2+b^2)<1$. Write $C_n(w)$ for the coefficient of $e^{int}$ in the driven mean as a function of doubled offset. Remote blindness gives a constant $H_n$ for the two reflected remote settings at every $\beta$,

$$
H_n=p_\beta C_n(w)e^{\pm inU}+(1-p_\beta)C_n(1-w)e^{\pm inV}.
$$

At every oblique angle subtracting the two equations at $n=1$ excludes $p_\beta=0,1$ because both sines are nonzero and both first coefficients have positive real part. Use $0<\beta<\pi/2$, $U>0$, $V<0$ and set $M=(U+V)/2$, $D=U-V$, $z=\cos(D/2)$. Projection of the geometric identity $we^{iU}+(1-w)e^{iV}=r$ onto the bisector gives $r\cos M=z$. This identity uses the force fractions, independently of the unknown first law.

**Only finitely many $H_n$ survive.** For every sufficiently large odd $n$ choose $D=(n-1)\pi/n$, possible since the gap spans $2\arccos r$ to $\pi$. The two phases coincide within each equation. The reflected equations force $H_n=0$ unless $\sin(nU)=0$. In that exception $M=U-D/2$ is a multiple of $\pi/n$. With $q=\pi/(2n)$ this requires

$$
\cos M=\sin(q)/r=\sin(jq)
$$

for some positive odd $j\le n$. Then $2jq/\pi\le\sin(jq)\le q/r$, bounding $j$ independently of $n$. Infinitely many exceptions would give a fixed $j>1$ along an infinite subsequence. But $\sin(jq)/\sin q$ tends to $j$ from strictly below as $q\to0$, so it cannot equal the same $1/r$ throughout. Even modes vanish by sign reversal.

**Alignment eliminates the remaining higher modes.** For $D/\pi$ irrational, the reflected equations have nonzero determinant at every positive odd $n$, so $H_n=0$ implies $C_n(w)=C_n(1-w)=0$. The two continuous driven responses therefore equal finite trigonometric polynomials. Multiply the two equations by $e^{\mp inM}$ respectively and add. With $T_n(\cos t)=\cos(nt)$,

$$
p_\beta C_n(w)+(1-p_\beta)C_n(1-w)=H_n R_n(z),\qquad
R_n(z)=T_n(z/r)/T_n(z).
$$

At $t=0$ each driven mean is 1 and has zero derivative because it attains its maximum. Applying these two facts to their weighted average gives the finite rational identities

$$
2\sum_{n>0}\Re(H_n)R_n(z)=1,\qquad
\sum_{n>0}n\Im(H_n)R_n(z)=0.
$$

They hold on a dense subset of $0<z<r$, hence identically after clearing denominators. If the largest nonzero mode were $n>1$, $R_n$ would have a pole at $z=\cos(\pi/(2n))$, the largest root of $T_n$. Its numerator is nonzero there because $r<1$, and every smaller mode has its largest root strictly below that point. At least one identity would have an uncancelled pole. Thus only the first mode remains.

**Scope.** Alignment and arc inversion give Lambert for every irrational gap ratio, then the first-mode equation gives $p_\beta=w$. The excluded forces form a countable set since $\sin^2(D/2)=(1-r^2)/[4w(1-w)]$. Continuity of each $C_n(w)$ extends the driven result to those forces too, after which §3 determines the first law everywhere. The point rival shows why some extra condition matters. Reflection of the first law follows at oblique settings if each driven density is even. In that case the first coefficients and the reference $H_1$ at zero are real, so either reflected equation gives the same unique probability by cancellation of its imaginary part. The proof leaves open allowing both asymmetries simultaneously.

## Reproduction and cost

Parent `23d85c86`, branch `codex/aylott-r01-attack`. From this directory run `python3 -IB force.py` (tested on 3.14.5, standard library, deterministic). [Captured output](results.txt) records the maximum cell gap before averaging, each lab’s mixed singles against remote 0°, then the mixed ++ witness shift. The angle list includes reflected and exchanged resonances and points inside each bump. Floating point groups forces within $2\times10^{-15}$ of the exact targets and uses $2\times10^{-14}$ absolute probability tolerance. The algebra above supplies the continuum claims.

**Numerically checked.** A fixed perturbation produces a 0.00594 singles shift on the stretch and survives the balanced control. With the exact gate, singles drift stays below $7\times10^{-16}$. At width $10^{-5}$ it reaches $1.03\times10^{-7}$ on the sampled grid. Removing the gate and its perturbation restores Lambert, including order agreement.

**Tradeoffs.** No data access, calibration, fitted numbers, published claim or contestant change. One extra force-dependent rule, two designed resonances and one illustrative amplitude, plus a width for smoothing. Constant work per cell. Fragility and order inconsistency are quantified above. Official prediction error, coverage, description bits, runtime, memory and transfer cost are unmeasured because this is an adversarial mathematical fixture outside the harness. Keep it for testing any dynamics that claims approximate no-signalling implies a unique angular spread.
