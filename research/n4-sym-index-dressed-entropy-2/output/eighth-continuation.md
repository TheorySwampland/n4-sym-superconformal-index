# Eighth continuation

Date: 2026-10-28. **The universal entropy equality remains unresolved.** This batch evaluates the full signed index on new nonreal-root domains, removes more of the original Gaussian remainder, and constructs a finite singlet target with a controlled error below gravity. Exact cohomological identities locate further signed contributions without yet evaluating them at the benchmark. New derivations await independent review.

## Original Gaussian restriction on new phase bands

The [integrated canonical theorem](../work/integrated-canonical-pressure.md) proves an exact signed transfer between the asymmetric and balanced Gaussian representations for every bounded insertion depending only on the original Gaussian radii. It preserves the actual annulus cutoff and completes the fixed canonical rank before Gaussian averaging.

Write \(f_m=x^m+g_m\), \(g_m=(1-x^m)h_m\), and
\[
W_0=\sum_{m\ge1}\sqrt{|h_m|/m}\,|Z_m|,
\qquad
G=\sum_mg_m/m,\qquad D_N(x)=\prod_{j=2}^N(1-x^j).
\]
The dependent fugacity remains \(q=xuv/p\).

At the slow radius \(|x|=e^{-1/\log(N+e)}\), \(|u|=|v|=|p|=t\le1/4\), this controls four phase bands across the entire scalar circle:
\[
\min\{|\arg(u/p)|_{\mathbb T},|\arg(v/p)|_{\mathbb T},
|\arg(q/u)|_{\mathbb T},|\arg(q/v)|_{\mathbb T}\}\le1/20.
\]
The complete index has pressure at most \(7/400\). The original annulus \(N/200<W_0<10N\) has the stronger raw cap
\[
\frac7{400}-\frac1{1280000}<\frac{12}{625}.
\]
The dependent radius \(|q|=|x|t\) is included explicitly.

Near either quarter root, \(x=\pm i\,e^{-\delta_N+i\eta}\), \(|\eta|\le\delta_N/4\), write \(\mathfrak k(z)=(|z|+\operatorname{Re}z)/2\). On \(\mathfrak k(g_1)\le4/5\), the annulus has negative raw rate at most \(-1/1280000\). Every fixed margin \(\mathfrak k(g_1)\le1-\epsilon_0\) also gives a negative bound with a smaller tilt.

Together with the evaluated central contribution, this proves the complete nonzero stable amplitude on those source regions:
\[
D_N(x)I_N=e^{-G}\prod_m(1-h_m)^{-1}[1+o(1)].
\]
All Gaussian tails and physical modes remain. The remaining transverse region still requires a signed estimate.

## Nonreal amplitude beyond the Gaussian bound

The [nonreal-root theorem](../work/nonreal-root-amplitude.md) reaches the larger boundary-source domain
\[
\operatorname{Re}g_1(\omega,u,v,p)\le1-\epsilon,\qquad
\omega=\pm i,\quad \epsilon>0\ \text{fixed}.
\]
On the same explicit radius \(\delta_N=1/\log(N+e)\) and arcs \(|\eta|\le\delta_N/4\), it proves the complete stable amplitude with relative error
\[
O_{t,\epsilon}(e^{-c_\epsilon\sqrt N/\log(N+e)}).
\]
Every mode and the full signed Haar integral are included. Exact finite-rank moment agreement and analytic propagation control the contribution beyond the absolute Gaussian criterion.

This contains the entire transverse half-torus
\[
\operatorname{Re}(e^{i\pi/4}uv)\ge0
\]
near \(i\), with the conjugate condition near \(-i\). An explicit point in it has \(\mathfrak k(g_1)>11/10\) and lies outside the earlier flavor and Schur bands.

The same half-torus has complete upper pressure at most \(a/30\) on fixed scalar arcs \(|\eta|\le a\le1/1000\). The nonzero amplitude is proved on the narrower shrinking arcs. Neither theorem covers the full transverse quarter-root torus or the entire scalar circle.

## One joint phase, field, and gauge remainder

The [joint-field estimate](../work/joint-gaussian-contour.md) removes low gauge moments inside the original annulus. Define
\[
V_{11}(U)=\sum_{m=1}^{11}\frac{|h_m|}{m}
\left|\frac{\operatorname{Tr}U^m}{N}\right|^2.
\]
The sector \(V_{11}\le1/7680000\) has raw upper rate at most \(-3/640000\). All higher modes are retained through a complete tail bound.

The [exact common remainder](../work/joint-gaussian-remainder.md) therefore retains the original annulus only where
\[
V_{11}>1/7680000,
\qquad
\max_{1\le m\le11}|\operatorname{Tr}U^m|/N>
1/\sqrt{20480000},
\]
and outside the controlled phase union. That union now includes the old three regions, all four Schur bands, the evaluated Gaussian quarter-root region, the shrinking arcs with fixed boundary margin \(\operatorname{Re}g_1\le99/100\), and the fixed \(1/1000\) half-torus arcs.

Full-index phase cuts are made first. The remaining Schur and Gaussian-source cuts use the entire original annulus, and the gauge-moment selection is made last. This order controls their overlap without transporting a restricted field mask.

The discarded raw cap remains \(12/625\). At
\[
\alpha_\star=(1,544/3375,544/3375,0),\qquad
S_\star=8\pi\sqrt2/75,
\]
the original coefficient error is below gravity by more than \(39/5000\); the entire four-charge Gaussian gap exceeds \(621/320000\) for \(\kappa\ge256\). Both original local-rate equality tests are unchanged. This remainder has no Macdonald row cutoff, and its signed value remains unknown.

## Limit of Gaussian contour optimization

Completing the Gaussian square is legal with the full source and a fixed admissible gauge cycle. The [joint contour theorem](../work/joint-gaussian-contour.md) proves that its centered fibers minimize the absolute Gaussian integral over all homologous fibers above that gauge cycle. The minimum is exactly the original gauge-integrand modulus.

More strongly, after complete signed Gaussian resummation, the actual annulus followed by gauge modulus still has lower rate \(128/2025\) at \(t=1/4\), or \(288/5929\) at \(2/9\), at explicit physical phases. The obstruction survives the low-moment deletion.

A specified class of analytic field-dependent gauge graphs has the same limitation. Its hypotheses include fixed Gaussian and angular complexity, a uniform complex-strip bound, and no scalar-pole crossing. Arbitrary joint cycles and completed scalar-contact deformations remain outside that theorem. These are lower bounds on upper estimators, not on the index.

## Signed source channel near a small hook

The [row resummation theorem](../work/signed-row-resummation.md) refines the absolutely convergent physical trace by an auxiliary Kronecker channel \(\gamma\). Put
\[
h_N=8\left\lceil\frac{2\log(N+e)}{\log4}\right\rceil,
\quad
M_N=\left\lceil\frac{6N^2}{\log(N+e)}\right\rceil,
\quad
\Delta_h(\gamma)=\sum_{i>h}(\gamma_i-h)_+.
\]
All channels with \(\Delta_{h_N}(\gamma)\ge M_N\) have complete raw upper rate below \(-1\), including every Macdonald row, symmetric degree, source mode, and SU factor. Supersymmetric vanishing forces those boxes into the derivative tail before the upper estimate; the tail itself is not omitted.

A separate exact current retains only
\[
\ell(\lambda)>N/14,\qquad
\Delta_{h_N}(\gamma)<M_N
\]
outside the flavor tube, fixed unit-root arc, and antipodal arc. Its discarded cap remains \(5/196\), with coefficient gap greater than \(73/49000\) at \(\alpha_\star\) and full Gaussian transfer for \(\kappa\ge1024\).

The channel \(\gamma\) is neither the physical flavor representation nor the Macdonald shape \(\lambda\). A small auxiliary hook still permits long rows. This current has not been intersected with the Gaussian-field remainder.

Exact stable-packet and vertex resummations are also obtained, but their finite-rank inverse Baxter insertion remains uncontrolled. Packetwise modulus has a positive pressure floor at a physically confined point, and factorwise vertex bounds can lose absolute convergence. Neither is a physical signed-pressure lower bound.

## Complete scalar-divisor channel

The [scalar-divisor theorem](../work/scalar-divisor-signed-entropy.md) regroups the actual collision/normal residual into two complete derived channels. Quotient, annihilator, and torsion corrections remain. On the contracted sector, its signed character satisfies
\[
F_N=A_N-x_2G_N.
\]
At \(|x_2|=1/4\), their global weighted coefficient norms satisfy
\[
\frac35\|F_N\|\le\|A_N\|\le\frac53\|F_N\|,
\qquad
\|A_N\|+\frac14\|G_N\|\le\frac73\|F_N\|.
\]
Thus cancellation between these completed arrays cannot lose an exponential rate in that global norm. This does not establish local-window or Gaussian equality at an uncontrolled charge.

Separately, both physical-divisor channels recover the gravitational local signed rate throughout the inherited high-density onset and scalar-dressed plateau. Every homology class is killed by its divisor at first order. Such support therefore does not force subquadratic signed entropy.

The proof retains the complete inherited contour and root filter, with a new scalar-uniform quotient error. It neither extends the original-index equality region nor separates the saturated channels from their torsion corrections. No high-depth or nilpotent-kernel intersection is assumed.

## Ordinary centralizer descent and its correction

The [centralizer theorem](../work/centralizer-signed-descent.md) proves the exact original cochain identity
\[
C_N=(\mathscr B_N)^J,
\]
where \(\mathscr B_N\) is the full principal-slice complex and \(J\) is its varying universal centralizer. Every transverse matrix entry and nonlinear differential is retained. Taking invariants after contracting the slice is not justified.

The finite Gauss-law complex gives an exact signed decomposition
\[
I_N=\mathcal E_N+\mathcal R_N.
\]
The explicit auxiliary factor \(\mathcal E_N\) is nonzero and has zero original local and full Gaussian rate. The aggregate higher Gauss-law cohomology correction \(\mathcal R_N\) therefore retains both original rates, but its value is not evaluated.

At an inherited ordinary-core center, taking ordinary invariants before cohomology has signed rate \(S>0\), while taking them after unprojected cohomology has ordinary dimension rate zero. This proves an exponential failure of that interchange in the actual family.

A proper Springer resolution also supplies a complete Borel constant term for \(D_NI_N\), with every Jordan boundary retained. Its modulus estimator is no smaller than the normalized original one and inherits the benchmark obstruction. Neither this normalization nor rational derived centralizer invariants are substituted for the original coefficient array.

## Finite original singlet remainder

The [localized-singlet theorem](../work/singlet-localized-pressure.md) gives an independent finite target for the original four-charge norm. Its base remainder retains only
\[
j\le3N^2,\quad N<D\le3N^2/2,\quad
\ell(\lambda)>N,\quad f^\lambda>e^{7N^2/15},\quad
\sum_m\nu_m>N^2/25.
\]
Here \(f^\lambda\) is a symmetric-group dimension, and \(\nu_m\) counts cycles of the complete physical letter.

The complete error has local and full Gaussian cap \(7/15\), with
\[
S_\star-7/15>1/150
\]
for Gaussian strength \(\kappa\ge256\). The physical charge tail alone has negative raw norm rate below \(-1/4\).

A sharper compatible remainder also requires \(\nu_1+\nu_2+\nu_3>N^2/200\). It retains the same \(7/15\) local cap and the same full Gaussian cap for \(\kappa\ge4096\); a slightly larger explicit threshold still stays below gravity for \(\kappa\ge256\).

The positive estimate is applied after the two independent gauge singlet integrations and physical coefficient extraction. It does not use a gauge-diagonal replica trace or delete higher physical modes. The retained finite signed norm remains unevaluated and has not been intersected with the phase or Gaussian masks.

## Completed transverse period

The [coupled-charge theorem](../work/coupled-charge-contour.md) completes all three signed transverse integrals in \(u,v,p\). At both small-charge targets, its subsequent gauge and scalar-phase total variation exceeds gravity by a strict amount.

This excludes every admissible transverse-only contour change followed by those moduli, including finite radius changes and gauge-dependent transverse graphs. The earlier finite-radius escape for one pointwise witness does not estimate this complete period.

The remaining scalar charge is not stationary, and the gauge force has a nonzero imaginary part. The result is therefore an obstruction to those upper estimators, not an original coefficient lower bound.

The same package supplies a complete binary-radius center integral plus all crossed scalar contacts, grouped by confluent divided differences. Its rank-two contact is explicitly nonzero. The all-rank signed center-plus-contact current remains uncontrolled.

## Controlled benchmark exterior family

At the dressed benchmark \((5,3,3,0)\), the [finite-density theorem](../work/moderate-density-index.md) bounds an actual part of the exterior polynomial-filter contour near a fifth root.

For a scalar-string composition, let \(B=\sum_a(\ell_a\bmod5)\). The entire composition family \(B\le N/5\) has raw cap \(21/25\), with all physical modes, signs, and SU factors. Its original polynomial-filter contribution has rate
\[
6\beta+\frac{21}{25}
<\frac{\pi\sqrt{15}}2-\frac9{25},
\qquad \beta=\frac{\pi}{\sqrt{15}}.
\]
This includes every string deficit \(D\ge19N/20\), through all integer ranks.

The larger residual-slot family, complementary scalar arc, and complete root amplitudes remain unbounded. The formal transverse Hessian is nondegenerate, but no new original-index equality density or benchmark lower rate follows.

## Remaining target

All nine final parent packages are included. The joint Gaussian current, row/channel current, and finite singlet array remain separate controlled remainders; none has a proved signed pressure at the gravitational value. The new nonreal amplitude leaves the positive-first-mode phase region unresolved.

The complete benchmark cap remains below \(8.133312\), with target \(\pi\sqrt{15}/2\). No new full benchmark lower rate, enlarged original-index equality region, or interior counterexample is established. The [source record](../work/eighth-source.md) maps the exact hypotheses and unresolved signed contributions.
