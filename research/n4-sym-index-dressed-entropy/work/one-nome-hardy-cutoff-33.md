# Quantitative Hardy cutoff and phase bandwidth

Date: 2026-10-23. A positive restriction kernel approaches its multiplication limit on Laurent polynomials after a determinant shift proportional to the gauge rank. The estimate is quantitative in quadratic form and keeps the source degree at order $N^2$. The complete complex phase of the Whittaker density also admits an approximation with coordinate Fourier bandwidth proportional to $N$. These two facts do not yet prove growth of the damped physical operator: a weighted tail estimate linking them remains missing. The entry was read in full; the new derivation awaits separate review.

The actual operator, its bottom-part norm factor, and its positive power-sum norm are those of [the complete norm obstruction](one-nome-whittaker-norm-obstruction-32.md). No unweighted operator argument is repeated here, and no signed-index pressure is inferred from a norm estimate.

## Positive restriction kernel

Let $c_m\ge0$, with $\sum_m c_m\rho^{2m}/m<\infty$ for some $\rho>1$. On Haar class functions set

$$
K=\sum_\nu\frac{c_\nu}{z_\nu}M_\nu P_+M_\nu^*,
\qquad
b(U)=\exp\!\left[\sum_{m\ge1}\frac{c_m}{m}|p_m(U)|^2\right],
\tag{1}
$$

where $M_\nu$ multiplies by $p_\nu$, and $P_+$ projects onto polynomial Schur characters. The series is norm convergent at each fixed $N$. Put $S F=(\det U)F$ and $K_k=S^{-k}KS^k$. Positivity gives

$$
0\le K_k\le M_b.
\tag{2}
$$

Suppose $F$ is a symmetric Laurent polynomial whose exponent in each individual eigenvalue is at least $-L$. Then

$$
\boxed{
\langle F,(M_b-K_k)F\rangle
\le \varepsilon_{N,k,L}(\rho)\int b|F|^2dU,
}
\tag{3}
$$

where

$$
\varepsilon_{N,k,L}(\rho)
=N\rho^{-2(k-L)}\exp B_N(\rho),
$$
$$
\boxed{
B_N(\rho)=\sum_{m\ge1}\frac{c_m}{m}
\left[2(N-1)(\rho^m-\rho^{-m})+(\rho^{2m}-1)\right].
}
\tag{4}
$$

In particular, if $L\le\beta N+O(1)$ and $k\ge\chi N+O(\log N)$, the error decays exponentially in $N$ whenever

$$
\chi>\beta+
\frac{\sum_m c_m(\rho^m-\rho^{-m})/m}{\log\rho}.
\tag{5}
$$

As $\rho\downarrow1$, the added threshold tends to $2\sum_m c_m$. Thus a total-degree tail bound, which can demand a shift of order $N^2$, is unnecessary for this quadratic-form approximation.

## Coordinate proof

Multiply $F$ by the ordinary Vandermonde $\Delta(z)=\det[z_i^{N-j}]$. This identifies Haar class functions with antisymmetric functions in flat torus measure. Under this identification, $P_+$ is the coordinate Hardy projection onto Fourier exponents nonnegative in every variable. After determinant translation it projects onto exponents at least $-k$ in every variable.

The complementary coordinate projections commute and are orthogonal in flat torus measure. Their union is bounded by their sum. For one coordinate, a negative Fourier tail below $-k$ is bounded by radial continuation $z_j\mapsto z_j/\rho$, at cost $\rho^{-2k}$. Applying this to $p_\nu(z^{-1})\Delta(z)F(z)$ and summing the positive coefficients $c_\nu/z_\nu$ gives the continued Gaussian factor. Its ratio to $b(U)$ is at most

$$
\exp\sum_m\frac{c_m}{m}
\left[2(N-1)(\rho^m-1)+(\rho^{2m}-1)\right].
\tag{6}
$$

For fixed remaining eigenvalues, the dependence of $b$ on $z_j$ has an analytic outer factor

$$
a_j(z)=\exp\sum_m\frac{c_m}{m}z^m
\overline{\sum_{i\ne j}z_i^m},
\qquad b(U)=\text{constant}\,|a_j(z_j)|^2.
$$

The function $z_j^L\Delta F$ is analytic in that coordinate. Hardy radial contraction applied to $a_j(z)z^L\Delta F(z)$, and the elementary ratio bound

$$
\left|\frac{a_j(z)}{a_j(z/\rho)}\right|^2
\le\exp\left[2(N-1)\sum_m\frac{c_m}{m}(1-\rho^{-m})\right],
\tag{7}
$$

bound its continued weighted norm by $\rho^{2L}$ times (7). Combining (6) and (7), then summing the $N$ coordinate tails, proves (3)–(4). The argument retains the complete kernel; it does not truncate a partition sum.

## Full phase at finite bandwidth

For the physical reference put $a_m=p^m/(1-p^m)$. Up to a constant unit phase,

$$
\frac{W_{N,p}(U)}{|W_{N,p}(U)|}
=\exp\!\left[i\sum_{i<j}V(\theta_i-\theta_j)\right],
\quad
V(t)=-2\sum_{m\ge1}\frac{\Im a_m}{m}\cos(mt),
\tag{8}
$$

where $z_j=e^{i\theta_j}$. Either half-phase is obtained by replacing $V$ by $V/2$. Fix $s>0$ with $2s<-\log|p|$ and define the finite strip constant

$$
M_s=\sup_{|\Im t|\le2s}|V'(t)|,
\qquad C_s=\frac{2}{1-e^{-s}}.
\tag{9}
$$

Let $P_k^{(j)}$ retain Fourier exponents between $-k$ and $k$ in coordinate $j$. If $\Phi_N$ denotes the phase in (8), then

$$
\boxed{
\left\|\Phi_N-\prod_{j=1}^N P_k^{(j)}\Phi_N\right\|_\infty
\le\left[1+C_s e^{-s\{k-(N-1)M_s\}}\right]^N-1.
}
\tag{10}
$$

To prove this, expand the difference by inclusion–exclusion in the complementary Fourier tails. For a subset $J$ of coordinates, shift each of their Fourier contours to imaginary part $s$ or $-s$, according to the sign of its tail. Moving one coordinate changes at most $N-1$ pair terms in (8). Along the simultaneous shifts, every pair difference stays in the strip $|\Im t|\le2s$, so the modulus of the continued phase is at most $\exp[s|J|(N-1)M_s]$. The geometric Fourier tail gives $C_s e^{-sk}$ per shifted coordinate. Summing over nonempty $J$ proves (10).

Thus $k=(M_s+\eta)N+O(\log N)$, with any fixed $\eta>0$, gives an exponentially accurate approximation in $N$. Equal coordinate cutoffs preserve permutation symmetry and total central charge zero. The approximant is consequently a symmetric Laurent polynomial of zero central charge and minimum coordinate exponent at least $-k$. This estimate keeps the full density phase and is independent of a choice of Bethe residue prescription.

## A positive trial quotient

For the physical positive-kernel comparison use

$$
g_m=|1-p^m|,\quad
c_m^+=\max(g_m^{-1}-1,0),\quad
f_m^{(0)}=-\frac{p^m}{1-p^m},\quad
b_+(U)=\exp\sum_m\frac{c_m^+}{m}|p_m(U)|^2.
$$

The limiting quotient with $F=1$ and a perfectly compensating phase would be

$$
\mathcal Q_N=
\frac{\int b_+^2|W_{N,p}|\,dU}{\int b_+\,dU}.
\tag{11}
$$

It has a direct positive quadratic lower bound. Put $C_0=\sum_m c_m^+/m$ and $\gamma_m=2c_m^++\Re f_m^{(0)}$. The denominator of (11) is at most $e^{C_0N^2}$. In the numerator, use independent eigenangles drawn from the Poisson density with Fourier moments $t^m$, $0<t<1$, and apply Jensen's inequality to the Weyl integral. Its logarithmic interaction is $\log(1-t^2)$, while $\mathbb E|p_m|^2=N+N(N-1)t^{2m}$. This gives

$$
\boxed{
\liminf_{N\to\infty}\frac1{N^2}\log\mathcal Q_N
\ge L(t):=
\sum_{m\ge1}\frac{\gamma_m t^{2m}}m
+\log(1-t^2)-C_0.
}
\tag{12}
$$

The omitted finite-rank terms are $O(N\log N)$: they include $\log N!$, the relative entropy of the fixed Poisson density, and the diagonal part of the pair sum. The constant $|(p;p)_\infty|^{-1}$ in $|W_{N,p}|$ has zero quadratic rate.

At $\theta=13/10$ and $t=97/100$, the [interval author calculation](one-nome-hardy-cutoff-33.py) certifies

$$
0.4940031<L(97/100)<0.4940032.
\tag{13}
$$

This is a statement about the positive quotient (11), not yet a lower bound for the damped physical operator.

## Remaining weighted bridge

The estimates (3) and (10) do not by themselves justify replacing both copies of $K_k$ in the actual complex Gram form by $M_b$. In ordinary norm, using (3) and the global supremum of $b|W|$ can lose an $e^{O(N^2)}$ factor, which an error of size $e^{-cN}$ does not overcome.

For a positive kernel there is a useful exact reduction. Write $E_k=M_b-K_k=\sum_\nu(c_\nu/z_\nu)M_\nu Q_kM_\nu^*$. Pointwise Cauchy–Schwarz gives

$$
\boxed{
\bigl\||W|^{1/2}E_kF\bigr\|_2^2
\le\sum_\nu\frac{c_\nu}{z_\nu}
\bigl\|Q_k(M_\nu^*F)\bigr\|_{L^2(b|W|\,dU)}^2.
}
\tag{14}
$$

A bound of the right-hand side by $\varepsilon\int b^2|W||F|^2dU$ would make the Gram-form error relative to the localized main integral. The orthogonality used in the coordinate proof is for flat torus measure after fermionization; it cannot simply be reused for the weighted tail in (14). No such weighted estimate is established here.

There is also a metric cost. The auxiliary positive kernel uses $g_m'=\min(g_m,1)$, whereas the physical norm uses $g_m$. If

$$
\eta_0=\sup_m\max(g_m,1)^{1/(2m)},
$$

then transferring a degree-$d$ lower bound from its finite Gram matrix to the physical operator can lose $\eta_0^{2d}$. At the target $\eta_0=1.0072214\ldots$; the corresponding degree base is therefore multiplied by $\eta_0^2$. This cost must be retained together with $(7/6)^d$ when testing the physical damped target. Neither (12) nor the order-$N$ bandwidth statement removes it.

The proved advance is an explicit order-$N$ determinant cutoff in quadratic form, an order-$N$ approximation of the full phase, and a positive trial quotient with a certified quadratic margin. A complete lower bound for $(6/7)^{\mathsf D}D_N$ remains open.
