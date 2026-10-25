# Signed Gaussian stability on the complete center profile

Date: 2026-10-25. Batch 46, baseline `91b79cd`. The exploration entry was reread in full. The actual physical quadratic form after the global conformal-center transport has a signed Gaussian contraction that is uniformly stable on the entire prescribed center profile. Its complete-mode determinant and action reduce to one scalar, and a new interval certificate proves

$$
|a(c(r))|>\frac18,\qquad
\operatorname{Re}\frac{c(r)^2}{a(c(r))}>\frac45r^2,
\qquad 0<r\le1.
\tag{1}
$$

Including the coarea polynomial makes the Gaussian radial form an exact derivative. Its integral up to any fixed radius $r_0<1$ is $1+O_{r_0}(e^{-4r_0^2N^2/5})$, with an explicit endpoint term below. This is a signed contraction of the actual complete quadratic form. It is not a bound on the exact centered Haar shape integral or on the retained finite bath operator. The Gaussian replacement has a fixed-rank boundary divergence, while the actual boundary is controlled independently by the new center suppression estimate. The remaining comparison concerns the rank-wall correction on a compact middle annulus. The derivation awaits separate review.

## Physical scalar and profile

Use the physical parameters

$$
p=e^{-13/170-5\pi i/102},\qquad q=p^{50},\qquad
\xi=ie^{-13/10},\qquad
f_m=1-\frac{(1-\xi^m)^3}{(1-p^m)(1-q^m)},
\qquad C_*=\prod_{m\ge1}(1-f_m).
\tag{2}
$$

They agree with the native curve because $\xi=\omega^2p^{17}$ and $\xi^3=pq$. Put $g_*=f_1$ and

$$
\psi_0=-\frac12\arg(1-g_*),\qquad Y=\frac{49}{100},
$$
$$
\sin\psi(r)=
\frac{\sin\psi_0(1-r^2)}
{\sqrt{(1-r^2)^2+(2r\sin\psi_0/Y)^2}},
\qquad c(r)=re^{i\psi(r)},\qquad 0\le r\le1.
\tag{3}
$$

The cosine in (3) is positive. This is exactly the profile of [the global center transport](one-nome-global-center-transport-45.md), not a collection of selected admissible circles. Its image height is less than $Y$ for $r<1$, so the already proved nesting and complete-product continuation apply.

Define

$$
\begin{aligned}
a(c)
&=(1-c^2)^2\sum_{m\ge1}\frac{m c^{2m-2}}{1-f_m}\\
&=1+(1-c^2)^2\sum_{m\ge1}m h_m c^{2m-2},\qquad
h_m=\frac{(1-p^m)(1-q^m)}{(1-\xi^m)^3}-1.
\end{aligned}
\tag{4}
$$

The second expression continues to the closed unit disk and defines $a(1)=1$. In particular, $a(0)=(1-g_*)^{-1}$, and neither endpoint requires a limiting quotient in the computation below.

## Exact phase-preserving contraction

The [Dirichlet calculation](conformal-dirichlet-signed-gaussian-46.md) supplies the complete identity. Write

$$
M_c(w)^m=c^m+\sum_{k\ge1}C_{mk}(c)w^k,\qquad
U_{mk}(c)=\sqrt{\frac{k}{m}}C_{mk}(c),
$$
$$
Q=U^T\operatorname{diag}(f_m)U,\qquad
B=I-Q,\qquad R=\{2,3,\ldots\}.
\tag{5}
$$

The transpose is bilinear, with no complex conjugation. The nested complete-product domain makes the weighted kernels trace class even though $U(c)$ itself is unbounded on the Hilbert Dirichlet space for nonreal $c$. Analytic continuation of the weighted operators gives

$$
\det B=C_*,\qquad
\det B_R=C_*a(c).
\tag{6}
$$

For the scalar and linear terms $S,L_k$ in the exact center exponent, put $t_k=\sqrt{k}L_k$ and $w_k=(-c)^k/\sqrt{k}$. The same calculation gives $t=Bw$, $S=-w^TBw$, and therefore

$$
\boxed{S+t_R^TB_R^{-1}t_R=-\frac{c^2}{a(c)}.}
\tag{7}
$$

Thus the normalized signed Gaussian contraction, before the coarea polynomial and center Jacobian are inserted, is

$$
\boxed{
\mathfrak G_N(c)
=\frac1{(1-c^2)^2a(c)}
\exp\left[-N^2\frac{c^2}{a(c)}\right].
}
\tag{8}
$$

Here the physical normalization $C_*$ cancels the determinant factor in (6). The Gaussian contraction is understood by continuation of the Gaussian determinant and completion formula on its nonsingular domain. It need not equal an absolutely convergent integral over the original real Gaussian cycle when the Hermitian part of $Q$ is unstable.

Combining (1) and (8) yields the explicit complete-profile bound

$$
\boxed{
|\mathfrak G_N(c(r))|
\le\frac{8}{|1-c(r)^2|^2}
e^{-4N^2r^2/5},\qquad 0\le r<1.
}
\tag{9}
$$

Consequently the positive eigenvalue tests for the Hermitian shape matrix do not obstruct this signed Gaussian contraction. All of the source phases are used before taking the modulus in (9).

## Complete Gaussian center contraction

Write $x=c^2$ and regard $a$ as the analytic function of $x$ given by (4). Define

$$
F(x)=\frac{x}{a(x)},\qquad
H(x)=\frac{1+x}{1-x}+x\frac{a'(x)}{a(x)}.
\tag{10}
$$

The Gaussian contraction of the coarea factor $N^2-|P_2|^2$ is $N^2(1-2\mu_2^2)-2v_{22}$, where the Gaussian mean of each normalized second trace is $N\mu_2$ and its bilinear covariance is $v_{22}$. The explicit inverse in the Dirichlet note gives

$$
\mu_2=\frac{x}{\sqrt2}\left[1+(1-x)\frac{a'}a\right],
$$
$$
v_{22}=a+\frac{(1-x)^2}{2}(a'+xa'')
-\frac{x(1-x)^2(a')^2}{2a}.
\tag{11}
$$

Direct differentiation shows

$$
1-2\mu_2^2=(1-x)^2aF'H,\qquad
2v_{22}=(1-x)^2aH'.
\tag{12}
$$

The Gaussian density of the constrained first trace is $1/\pi$. Integrating the common phase gives $2\pi$, and the center form becomes $2c\,dc=dx$. After multiplying (8) by the coarea factor, the complete normalized radial form is consequently

$$
\boxed{
[N^2F'(x)H(x)-H'(x)]e^{-N^2F(x)}\,dx
=-d\left[H(x)e^{-N^2F(x)}\right].
}
\tag{13}
$$

Since $H(0)=1$ and $F(0)=0$, the Gaussian model integrated along the entire prescribed profile from $0$ to a fixed $r_0<1$ equals

$$
\boxed{
\mathfrak I_N^{\mathrm G}(r_0)
=1-H(c(r_0)^2)e^{-N^2F(c(r_0)^2)}.
}
\tag{14}
$$

It includes every centered Gaussian mode, the physical normalization, the coarea polynomial, the transition of the center profile, and its Jacobian. No absolute-value bound is taken before this contraction. By (1),

$$
\boxed{
|\mathfrak I_N^{\mathrm G}(r_0)-1|
\le |H(c(r_0)^2)|e^{-4r_0^2N^2/5}.
}
\tag{15}
$$

The endpoint coefficient is finite and independent of $N$. Formula (15) is an actual signed evaluation of this Gaussian benchmark, rather than a conditional determinant criterion. Replacing the constrained Haar shape integral by that benchmark remains unjustified.

## Complete-mode interval certificate

The new [certificate](centered_gaussian_profile_certificate_46.py) and [saved output](centered-gaussian-profile-certificate-46.json) use 192-bit Arb/Acb arithmetic. They evaluate the first 512 coefficients in (4) with ball arithmetic and enclose every remaining coefficient analytically.

Let $s=|p|=e^{-13/170}$, $v=|\xi|=e^{-13/10}$, and $L=513$. Since $\xi^3=pq$,

$$
|h_m|\le
\frac{s^m+s^{50m}+2s^{51m}+3v^m+3v^{2m}}
{(1-v^L)^3},\qquad m\ge L.
\tag{16}
$$

For $0<b<1$, set

$$
T_L(b)=\sum_{m\ge L}mb^m
=\frac{b^L[L-(L-1)b]}{(1-b)^2}.
$$

Because $|c|\le1$ and $|1-c^2|^2\le4$, the entire omitted part of $a(c)$ has modulus at most

$$
\eta=
\frac{4\{T_L(s)+T_L(s^{50})+2T_L(s^{51})
+3T_L(v)+3T_L(v^2)\}}{(1-v^L)^3}
<2.622\times10^{-13}.
\tag{17}
$$

The certificate adds a rectangular complex ball containing this disk to the finite Horner evaluation. It subdivides the full interval $0\le r\le1$ adaptively and, on each accepted interval, proves both $|a|>1/8$ and

$$
\operatorname{Re}\frac{e^{2i\psi(r)}}{a(c(r))}>\frac45.
\tag{18}
$$

No division by $r$ occurs, so the interval containing zero is included directly. Multiplication by $r^2$ proves the second inequality in (1). The exhaustive subdivision accepted 275 intervals after 549 tests; its maximum dyadic depth was 10. There is no angular grid, mode-tail sampling, rank scan, or omitted boundary interval.

## Boundary and finite-operator limitation

The prefactor in (9) cannot be discarded. Along (3),

$$
1-c(r)^2=2(1-iY)(1-r)+O((1-r)^2),
\qquad a(c(r))\longrightarrow1.
\tag{19}
$$

Thus at fixed $N$, (8) has a nonzero constant times $(1-r)^{-2}e^{-N^2}$ as its boundary asymptotic. The center Jacobian has a finite nonzero limit, and the limiting coarea multiplier in (11)--(12) is $-2$. Equivalently, the endpoint term in (14) diverges because $H(x)\sim2/(1-x)$ and $F(x)\to1$. The resulting signed improper center integral fails to exist. An arbitrarily small coefficient $e^{-N^2}$ cannot make a nonintegrable fixed-rank boundary term integrable.

The exact transported Haar integral is integrable by the positive comparison and boundary argument of batch 45. The new [center boundary estimate](one-nome-center-boundary-suppression-46.md) strengthens this: for each prescribed suppression rate, a fixed sufficiently small $\delta>0$ removes $1-\delta<r<1$ from the actual transported integral with exponential accuracy in $N^2$. Its proof retains the positive shape constraints; it does not use the Gaussian model. The first rank-wall defect is already visible at bath degree $N+1$, well inside the retained range $d<72N^2$ of [the finite operator](frozen-first-mode-degree-exclusion-45.md). Neither the finite degree cutoff nor the $(N+1)$-dimensional Bessel module supplies an exact Gaussian replacement.

The new result establishes a uniform signed determinant gap, a strictly decreasing Gaussian center action, and the exact contracted value (14) for the actual source. After the independent actual boundary exclusion, the unresolved step is control of the constrained centered-shape integral relative to this Gaussian contraction on a compact middle annulus. The physical value of $\widetilde{\mathcal Y}_N(g_*,0)$ and its zero gap remain unresolved. The [finite heat-functional obstruction](finite-heat-functional-norm-obstruction-46.md) separately shows why generic norms on the retained polynomial class cannot supply the missing estimate: they lose source-specific phase information even when the complete Bessel seed envelope is preserved.
