# Quantitative limit of the Macdonald corner estimate

Date: 2026-10-28. Third analytic batch; the unit entry was reread in full. Status: completed bounds on two proposed upper-estimation methods, awaiting independent review. No improved upper rate for the original signed coefficients, and no entropy counterexample, is claimed. No numerical calculation was used.

The auxiliary Macdonald parameter cannot improve a physical coefficient estimate once the exact occupation terms are replaced by their absolute values. The infimum over all positive real references is exactly the original gauge-integrand modulus estimator, at every finite rank and every complex physical fugacity tuple. At the double-facet radii, that estimator has a positive pressure floor on an explicit phase box, while the desired gravitational surplus tends to zero. A complementary bound shows that every disjoint scalar-pair Koszul estimator retains an \(\epsilon\log(1/\epsilon)\) loss even after its matching and all physical radii are optimized.

These are quantitative restrictions on the proposed routes. They leave the full signed thermal contraction as the missing operation, rather than supplying another positive reference identity as an entropy estimate.

## Coefficient target

For fixed physical radii \((Q,U,R,V)\), let

\[
Z_N(Q,U,R,V)
=\sum_{a\in\mathbb Z^4}|c_N(a)|Q^{a_1}U^{a_2}R^{a_3}V^{a_4},
\qquad
\mathcal P=\limsup_N N^{-2}\log(1+Z_N).
\tag{1}
\]

This is the coefficient norm after the physical signs and gauge singlet projection have been assembled. The old [fixed-radius corner criterion](../../n4-sym-index-dressed-entropy/work/corner-positive-pressure-criterion.md) uses

\[
\eta=\theta^{-\kappa},\quad \kappa>1,\qquad
Q=U=e^{-\eta/2},\quad V=e^{-\theta},\quad
H=e^{-c/\theta},\quad R=\frac{VH}{QU},\qquad 0<c<\pi^2.
\tag{2}
\]

For appropriate fixed \(a>0\), it constructs a core on the exact prescribed sheet whose entropy exceeds the chemical cost by

\[
G(\theta,\eta)
=\frac{4a^2\sqrt c}{\theta}
\left(\frac\pi{\sqrt{1+4a}}-\sqrt c\right)
o(\theta^{-1})>0.
\tag{3}
\]

An actual bound \(\mathcal P=o(\theta^{-1})\) would therefore give a counterexample at one sufficiently large but fixed \(\theta\). In every use of this criterion, \(\theta\), the physical radii, and the resulting interior charge are fixed before \(N\to\infty\). The question is whether the positive-reference or scalar-Koszul routes can prove such a bound.

## Exact reference optimization

At a fixed physical fugacity tuple, write \(f_m=f(X^m)\) and \(X_m(U)=|\operatorname{Tr}U^m|^2\). Define the original modulus estimator

\[
\mathcal V_N(f)
=e^{-\sum_m\operatorname{Re}f_m/m}
\int_{U(N)}\exp\left(\sum_m\frac{\operatorname{Re}f_m}{m}X_m\right)dU.
\tag{4}
\]

The integrand is central invariant, so this is also the normalized \(SU(N)\) modulus integral, including the original singlet subtraction.

Choose any real Macdonald reference

\[
b_m=\frac{t^m-s^m}{1-s^m},\qquad
-1<t<1,\quad 0<s<1,
\qquad g_m=f_m-b_m.
\tag{5}
\]

The reference scalar \(t\) may be independent of every physical scalar. Its gauge measure is positive. The exact finite-rank occupations in [cohomological-assembly.md](cohomological-assembly.md) are consequently nonnegative. Let \(\mathcal M_N(b;f)\) be the result of taking the absolute value of each complete occupation term, retaining its exact coefficient rather than replacing it by an operator bound.

Expanding the source exponential and summing the resulting nonnegative series gives the identity

\[
\boxed{
\mathcal M_N(b;f)
=e^{-\sum_m\operatorname{Re}f_m/m}
\int_{U(N)}\exp\left[
\sum_m\frac{b_m+|f_m-b_m|}{m}X_m\right]dU.
}
\tag{6}
\]

At fixed finite rank this series converges also when some normalized activities exceed one: the original moments are at most \(N^{2\ell(\nu)}\), and their factorial denominators remain in the occupation coefficients. A divergent geometric upper bound is not used to define (6).

For every real \(b_m\),

\[
b_m+|f_m-b_m|-\operatorname{Re}f_m
=|g_m|-\operatorname{Re}g_m\ge0.
\]

Therefore \(\mathcal M_N(b;f)\ge\mathcal V_N(f)\). This lower bound on the estimator is sharp within the Macdonald family. Take \(t=0\) and then \(s\uparrow1\), so

\[
b_m(s)=-\frac{s^m}{1-s^m}.
\]

With \(c_m=s^m/(1-s^m)\), put

\[
D_s(f)=\sum_{m\ge1}\frac{
|f_m+c_m|-\operatorname{Re}(f_m+c_m)}m.
\]

Each summand decreases to zero, and it is bounded by \(2|f_m|/m\). The latter series converges uniformly on every compact physical fugacity torus inside the original chamber. Thus \(D_s\downarrow0\), uniformly there, and \(X_m\le N^2\) gives

\[
\boxed{
1\le\frac{\mathcal M_N(b(s);f)}{\mathcal V_N(f)}
\le e^{N^2D_s(f)},\qquad
\inf_{b\ \mathrm{as\ in}\ (5)}\mathcal M_N(b;f)=\mathcal V_N(f).
}
\tag{7}
\]

The proof and the exact finite-rank normalization are written in [macdonald-corner-constant.md](macdonald-corner-constant.md). Equation (7) is stronger than an asymptotic comparison. It allows the reference to depend on the physical phases or on rank. Uniformity on each physical torus also gives the same infimum for a phase supremum or a phase-integrated modulus estimator. An additional uniform upper bound on the occupation kernel can only increase the resulting estimate.

Consequently this route cannot bypass the previously recorded common-moment modulus obstruction. Choosing a better positive reference changes how that modulus estimate is represented; it cannot make it smaller. This statement applies to taking absolute occupations. It does not apply to the completed signed trace, where cancellations between occupations remain available.

## A positive corner floor

The obstruction in (7) has an explicit physical witness on the radii (2):

\[
x_1=-Q,\qquad x_2=iU,\qquad
x_3=R e^{i\pi/6},\qquad p=V,\qquad
q=H e^{-i\pi/3}.
\tag{8}
\]

The dependent angular fugacity satisfies \(q=x_1x_2x_3/p\) exactly. At this point,

\[
\operatorname{Re}(f_1-1)
=\sqrt3-1+O_{c,\kappa}(\theta^{-1}).
\tag{9}
\]

Indeed, the fraction multiplying \(x_1-1\) tends to

\[
\frac{1-i}{1-e^{-i\pi/3}}
=\frac{1-\sqrt3}{2}-i\frac{1+\sqrt3}{2}.
\]

There is a direct finite-rank lower estimate for (4). Apply Jensen's inequality to its Weyl integral with product eigenangle density \(1+\cos\varphi\), relative to normalized flat circle measure. Its only positive Fourier moment is \(\mu_1=1/2\). The logarithmic Haar energy contributes \(-N(N-1)/4\); the density change costs at most \(N\log2\). Keeping the complete source and the original singlet factor yields

\[
\log\mathcal V_N(f)
\ge\frac{N(N-1)}4\bigl(\operatorname{Re}f_1-1\bigr)
+(N-1)\sum_m\frac{\operatorname{Re}f_m}{m}
-N\log2-\log N!.
\tag{10}
\]

For each fixed \(\theta\), the source sum is finite and independent of rank. Hence any positive real reference sequence satisfies at (8)

\[
\liminf_N N^{-2}\log\mathcal M_N
\ge\frac{\sqrt3-1}{4}+O_{c,\kappa}(\theta^{-1}).
\tag{11}
\]

This is not an isolated phase effect. The linked note proves that the fixed box of half-width \(1/4096\) in the four independent physical phases has

\[
\operatorname{Re}(f_1-1)>\frac14
\]

for every sufficiently large \(\theta\). Its positive phase volume is independent of gauge rank. Thus, also for phase-dependent and rank-dependent references,

\[
\boxed{
\liminf_N N^{-2}\log
\int_{\mathbb T^4}\mathcal M_N(b_N(\varphi);f_\varphi)
\frac{d^4\varphi}{(2\pi)^4}\ge\frac1{16}.
}
\tag{12}
\]

The same bound holds for the modulus estimator itself and for the corresponding phase supremum. The positive floor in (12) is incompatible with the small upper-estimator pressure required by (3). It is not a lower bound on \(Z_N\) in (1), since the physical coefficient integrals still retain the phases discarded by (4) and (6).

## Optimized Koszul floor

The other natural route is to cancel actual scalar–fermion blocks before taking an ordinary dimension majorant. The old regular quantum-plane construction permits any disjoint pairing of scalar derivative generators with available odd relations. The new [cohomological-corner-bound.md](cohomological-corner-bound.md) treats all such pairings simultaneously.

At positive physical radii \((t,u,z,p,q)\), with \(pq=tuz\), let \(B\) be the sum of scalar-letter weights, \(F\) the sum of negative-letter weights, and \(D\) the sum of the selected pair products. Disjointness gives

\[
2D\le\sum_i b_i^2\le B.
\]

The resulting positive model therefore has first mode

\[
a_1^{\mathrm{res}}=B+F-2D\ge F\ge tu+p+q,
\]

and the same one-mode trial density gives its pressure bound

\[
P_{\mathrm{res}}\ge\frac14(tu+p+q-1)_+.
\tag{13}
\]

At \(\alpha_\epsilon=(a,b,\epsilon,k\epsilon)\), \(a,b>0\), \(k>-1\), the exact chemical cost is

\[
\ell(\alpha_\epsilon)
=(a-\epsilon)\log(1/t)+(b-\epsilon)\log(1/u)
+\epsilon\bigl((1+k)\log(1/p)+\log(1/q)\bigr).
\]

Set \(\gamma=\min(a/2,b/2,1/4)>0\). For sufficiently small \(\epsilon\), (13) and \(-\log(tu)\ge1-tu\) imply

\[
\ell(\alpha_\epsilon)+P_{\mathrm{res}}
\ge\gamma(p+q)
+\epsilon\bigl((1+k)\log(1/p)+\log(1/q)\bigr).
\]

Minimizing this expression over independent \(p,q\in(0,1)\) proves the bound on the fully optimized estimator:

\[
\boxed{
\inf_{\mathrm{matching,\ radii}}
\{\ell(\alpha_\epsilon)+P_{\mathrm{res}}\}
\ge(2+k)\epsilon\log(1/\epsilon)
+\epsilon\left[(2+k)(1+\log\gamma)
-(1+k)\log(1+k)\right].
}
\tag{14}
\]

The prescribed gravitational comparison is at most \(2\pi\epsilon\sqrt{1+k}\), and attains that value to leading order. Thus (14) exceeds it for sufficiently small fixed \(\epsilon\). Changing the disjoint derivative pairing, changing the radii, or applying an auxiliary positive occupation estimate afterwards cannot remove this logarithmic loss.

The same note isolates a broader obstruction: any scalar-only Koszul differential leaving all scalar generators closed cannot map a pure vector letter to a scalar polynomial at the same four charges. Its untouched vector tower has ordinary invariant pressure at least

\[
\frac14\left(\frac q{1-q}-1\right)_+.
\]

Along \(q=e^{-c/\theta}\), this grows as \(\theta/(4c)\), whereas the signed pure-vector integral is exactly one. The necessary cancellation therefore involves the vector/current sector, not only a more efficient scalar pairing.

## Remaining signed target

The old normalized full-bath conjecture and the near-row character estimate are not ruled out by these bounds. They combine source, endpoint, and thermal sums before the coefficient norm, whereas (6) loses their occupation phases and the scalar-only model loses the vector/current cancellation. The previously known critical \(\pi^2\) cost for separate Pieri pairs therefore remains a different obstruction; the new reference theorem shows that keeping complete positive occupation kernels but optimizing the reference still does not bypass it.

The original index could have a much smaller coefficient pressure than every estimator bounded below here. Proving that requires a bound for the completed signed thermal coefficients, such as the old criterion's \(A_{\theta,N}C_\theta^r\binom{N^2+r-1}{r}\) estimate with polynomial \(C_\theta\), or a signed contour estimate beyond the gauge modulus. No such bound, and no contributing nonreal pressure asymptotic, was obtained in this batch.
