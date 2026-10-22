# Cyclotomic theta contact on the physical torus

Date: 2026-10-23. A forced non-diagonal nome contact of the full physical pair kernel has a completed Cauchy-cycle current. At a primitive \(d\)-th root of unity, only permutation cycles whose length is divisible by \(d\) produce a normal pole. The closed \(N\)-root current therefore has pole order at most \(\lfloor N/d\rfloor\), even though its pointwise product has many simultaneous theta denominators.

The highest coefficient is an explicit physical period on regular \(d\)-gons and fewer than \(d\) unfused roots. Gamma multiplication identifies its full cross interaction: it is a kernel with nomes \(p^d,q^d\) and flavors \(t_0^d,u^d\), raised to the \(d\)-th power between polygon anchors. This retains the signed physical marginal and every original slot. It is not a new independent index of reduced rank.

This resolves a genuine closed non-diagonal contact operation. It does not estimate the new powered-kernel period, replace a restricted root chart by a closed torus, or prove the full Abel-tail pressure. The deduction awaits independent review.

The prior diagonal cycle current is [complete diagonal nome contact](double-scalar-nome-cycle-contact.md). The physical antipodal contact at \(d=2\) is [even nome depth](double-scalar-even-nome-depth-pinch.md). The full gamma normalization is [physical row at the first nome wall](double-scalar-first-nome-row.md).

## Forced physical divisor

Fix \(a\ge1\), \(d\ge2\), and a primitive \(d\)-th root \(\omega\). Let

$$
t_0=\omega p^{-a},\qquad
t=t_0(1-h)^{1/d},\qquad
\lambda=\omega(1-h)^{1/d},\qquad
h=1-p^{ad}t^d.
\tag{1}
$$

Use the branch with \((1-h)^{1/d}=1\) at \(h=0\). The nomes \(p,q\) are fixed and \(w=pq/(tu)\). The full physical pair and Cartan factors are

$$
\mathfrak K(z;t,u)=
\frac{\Gamma(tz)\Gamma(uz)\Gamma(t/z)\Gamma(u/z)}
{\Gamma(z)\Gamma(tuz)\Gamma(1/z)\Gamma(tu/z)},
\qquad
\mathfrak c(t,u)=
\kappa\frac{\Gamma(t)\Gamma(u)}{\Gamma(tu)}.
\tag{2}
$$

Assume generic remaining parameters so that the only moving pair poles meeting the unit ratio circle in this local patch are the forced sheets near \(z=\omega,\omega^{-1}\). For example, irrational \(\log|p|/\log|q|\), together with a generic compact \(u\)-patch, excludes the other finite set of resonances meeting a fixed annulus. This is an isolation hypothesis for the other physical divisors; there is **no gap** at the forced contact treated below.

The simple gamma pole at \(p^{-a}\) and the vector zero at \(z=1\) give the exact factorization

$$
\boxed{
\mathfrak K(z;t,u)
=U(z,h)\,Q_\lambda(z),\qquad
Q_\lambda(z)=
\frac{(1-z)(1-z^{-1})}
{(1-\lambda z)(1-\lambda/z)}.
}
\tag{3}
$$

The canceled function \(U\) is holomorphic and nonzero on an annular neighborhood of the unit ratio circle and a neighborhood of \(h=0\). At \(d=2\), its two forced sheets meet at the antipode; their paired pole is included in (3). For \(d>2\), the two orientations meet different angular points. No physical heavy source has been removed: it is entirely in \(U\), \(\mathfrak c\), and the unchanged insertion.

Consider the actual closed fixed-root period on the approach sheet \(|\lambda|<1\),

$$
\mathcal I_N^{\mathrm{cl}}(h)
=\frac1{N!}\int_{\mathbb T^N}
F_N(Z;h)\prod_{i<j}Q_\lambda(z_i/z_j)\,d\mu(Z),
\tag{4}
$$

where the physical source is literally

$$
F_N(Z;h)=
\mathfrak c(t,u)^N
\prod_{i<j}U(z_i/z_j,h)\,B_N(Z).
\tag{5}
$$

An additional original scalar filter or a supplied analytic source component can remain in (5). The original abelian division is applied once outside (4).

Equation (4) is a real closed component of the physical continuation. It is not asserted to equal the complete analytically continued index after all earlier scalar walls. If it occurs inside a larger Abel-current identity, its companion terms and their actual source remain in that identity.

## Completed cycle formula

For \(\sigma\in S_N\), let its cycles have lengths \(l_C\). Define

$$
\mathcal P_{C,\lambda}
=(1-\lambda^{l_C})
\prod_{i\in C}\frac1{1-\lambda z_i/z_{\sigma(i)}}.
\tag{6}
$$

The Cauchy double alternant gives the exact completed current

$$
\boxed{
\mathcal I_N^{\mathrm{cl}}(h)
=
\frac{\lambda^{-\binom N2}(1-\lambda)^N}{N!}
\sum_{\sigma\in S_N}
\operatorname{sgn}(\sigma)
\prod_{C\in\sigma}\frac1{1-\lambda^{l_C}}\,
\left\langle\prod_C\mathcal P_{C,\lambda},F_N(h)\right\rangle.
}
\tag{7}
$$

Each normalized cycle has the explicit Fourier action from the diagonal note. On a monomial with exponents \(\alpha_i\), its pairing vanishes unless \(\sum_{i\in C}\alpha_i=0\); otherwise it equals \(\lambda^{L_C(\alpha)}\), where

$$
L_C(\alpha)=
\sum_{b=1}^{l_C}(s_b-\min_c s_c),\qquad
s_b=-\sum_{a=1}^b\alpha_{i_a},\qquad
0\le L_C(\alpha)\le
\frac{l_C}{2}\sum_{i\in C}|\alpha_i|.
\tag{8}
$$

This proves analytic continuation of the normalized current through \(\lambda=\omega\) on an analytic source. The denominator remaining in (7) is resonant exactly when \(d\mid l_C\). If \(l_C=ds\), then

$$
1-\lambda^{l_C}
=1-(1-h)^s=h[s]_{1-h}.
\tag{9}
$$

Thus, with \(m=\lfloor N/d\rfloor\),

$$
\boxed{
h^m\mathcal I_N^{\mathrm{cl}}(h)
\quad\text{is holomorphic at }h=0
}
\tag{10}
$$

whenever the stated regular physical source is holomorphic there. This is a cancellation within the complete signed current; a product of pointwise denominator bounds would not prove (10).

A resonant cycle of length \(ds\) has limiting support

$$
z_{i_b}=\omega^{b-1}v_C,\qquad 1\le b\le ds.
\tag{11}
$$

It therefore retains \(s\) copies of a regular \(d\)-gon. Equation (11) follows from (8): the term \(\omega^{-l_C\min s_c}\) is one, and the remaining Fourier phase is precisely evaluation on the displayed polygon.

## Highest coefficient

Write \(N=md+r\), \(0\le r<d\). To have \(m\) resonant cycles, every one must have length exactly \(d\); the remaining \(r\) labels form arbitrary nonresonant cycles. Their complete permutation sum restores the original \(r\)-variable \(Q_\omega\) density. No residual permutation is omitted.

Let

$$
\mathcal O_d(v)=\{v,\omega v,\ldots,\omega^{d-1}v\},
\qquad
Z_{\mathrm{pol}}=
\bigsqcup_{b=1}^m\mathcal O_d(v_b)\sqcup Y,
\qquad |Y|=r.
\tag{12}
$$

The exact leading current is

$$
\boxed{
\begin{aligned}
\lim_{h\to0}h^m\mathcal I_N^{\mathrm{cl}}(h)
={}&
\frac{(1-\omega)^{md}}{d^m m!\,r!}\\
&\times
\int_{\mathbb T^{m+r}}
F_N(Z_{\mathrm{pol}};0)
\prod_{i<j\le r}Q_\omega(y_i/y_j)
\,d\mu(V,Y).
\end{aligned}
}
\tag{13}
$$

The count is \(N!/(d^m m!r!)\). The permutation sign and the Cauchy monomial phase cancel:
\(\omega^{-\binom N2+\binom r2}(-1)^{m(d-1)}=1\).
This accounts for every factor in (13), including the original \(1/N!\).

For \(r\ge2\), the residual \(Q_\omega\) product in (13) means its inherited closed Cauchy current, defined by the nonresonant permutation sum. Its individual pair denominators can meet the unit torus even though no permutation cycle of length divisible by \(d\) fits in \(r<d\) variables. It is not an ordinary absolute integral of those denominators.

For \(d=2,N=2\), (13) gives the antipodal delta coefficient with its original \(1/2!\). At general \(N\), it also proves why a naive connected graph count overestimates the closed physical pole order: the determinant sums the incompatible contact histories before the normal limit.

## The exact physical marginal

Put

$$
P=p^d,\qquad Q=q^d,\qquad
T=t_0^d=p^{-ad}=P^{-a},\qquad U_f=u^d,
\tag{14}
$$

and let \(\mathfrak K_d(X)\) be the same full pair formula (2), with nomes \(P,Q\) and flavors \(T,U_f\). Its third flavor is \(w^d=PQ/(TU_f)\).

Directly from the infinite product,

$$
\prod_{j=0}^{d-1}\Gamma_e(\omega^j z;p,q)
=\Gamma_e(z^d;p^d,q^d).
\tag{15}
$$

Also, after algebraic cancellation,

$$
\prod_{j=0}^{d-1}Q_\omega(\omega^j z)=1.
\tag{16}
$$

Hence the complete regular physical interaction obeys

$$
\prod_{j=0}^{d-1}U(\omega^j z,0)
=\mathfrak K_d(z^d).
\tag{17}
$$

Define the finite internal polygon factor

$$
\Omega_d=
\prod_{0\le i<j<d}U(\omega^{i-j},0),
\qquad
\mathfrak a_d=
\frac{(1-\omega)^d}{d}\,
\mathfrak c(t_0,u)^d\Omega_d.
\tag{18}
$$

The coincident factors in (18) mean the canceled holomorphic values from (3). They are not separate divergent gamma evaluations.

Change the polygon anchor variables to \(A_b=v_b^d\). Normalized Haar measure is preserved by this finite covering. Equations (13)–(18) give

$$
\boxed{
\begin{aligned}
\lim_{h\to0}h^m\mathcal I_N^{\mathrm{cl}}(h)
={}&
\frac{\mathfrak a_d^{\,m}\mathfrak c(t_0,u)^r}{m!\,r!}
\int_{\mathbb T^{m+r}}
\prod_{b<c}\mathfrak K_d(A_b/A_c)^d\\
&\times
\prod_{b,j}\mathfrak K_d(A_b/y_j^d)
\prod_{i<j\le r}\mathfrak K(y_i/y_j;t_0,u)
B_N(Z_{\mathrm{pol}})\,
d\mu(A,Y).
\end{aligned}
}
\tag{19}
$$

This is the actual signed marginal produced by the completed non-diagonal current. Polygon–polygon interactions have power \(d\), polygon–singleton interactions have power one, and every original physical slot remains in the insertion. Calling it an independent rank-\(m\) index would discard these features.

The residual \(r\)-root physical pair product in (19) retains precisely the nonresonant Cauchy prescription just specified after (13). For \(r=0\) or \(1\) there is no such residual pair factor.

The kernel \(\mathfrak K_d\) is regular at \(A_b=A_c\) at generic parameters: its two nome gamma poles cancel its vector zero. Consequently no automatic squared Vandermonde may be assigned to the polygon anchors. This is a substantive difference from an ordinary retained physical core.

The original moments are exactly

$$
p_\ell(Z_{\mathrm{pol}})
=
\begin{cases}
d\sum_b A_b^{\,\ell/d}+p_\ell(Y),&d\mid\ell,\\
p_\ell(Y),&d\nmid\ell.
\end{cases}
\tag{20}
$$

In particular \(Q_N=1-p_1(Y)p_{-1}(Y)/N^2\). When \(r=0\), the leading polygon current lies at \(Q_N=1\); the central binomial filter vanishes there and its diffuse companion equals one. This statement concerns the highest coefficient. Lower normal coefficients include nonlocal cycle-current derivatives and do not vanish merely because their leading diagonal evaluation does.

## Normal coefficient bound

For an analytic Banach-valued source, use the full angular Wiener norm with width \(\rho>0\), and set \(\rho_*=\min(1,\rho)\). Let \(g_d=\min_{1\le j<d}|1-\omega^j|>0\). Suppose the source is holomorphic for \(|h|<r_h\). Choose

$$
a_*=
c\min\left(
r_h,\frac{d\rho_*}{N},\frac{dg_d}{N}
\right).
\tag{21}
$$

On \(|h|=a_*\), normalized cycle operators in (7) have bounded analytic-source norm by (8). Nonresonant denominators are at least \(g_d/2\), and resonant denominators after extracting \(h^{-1}\) have reciprocal bounded by \(2/s\). The \(N!\) in (4) cancels the crude absolute permutation count. Also

$$
|\lambda|^{-\binom N2}\le e^{C N^2 a_*/d}\le e^{C_\rho N}.
$$

It follows that

$$
\boxed{
\left\|[h^j]\left(h^m\mathcal I_N^{\mathrm{cl}}(h)\right)\right\|
\le e^{C_{d,\rho}N}\,
a_*^{-j}
\sup_{|h|\le2a_*}\|F_N(h)\|_\rho.
}
\tag{22}
$$

This is an estimate for the completed forced-contact operator, with its canonical Weyl normalization. At fixed \(d\), polynomially small supplied analytic radii give an \(O(N+j\log N)\) normal-operation allowance. The physical source norm on the right remains a signed analytic-source problem. Taking its arbitrary pointwise \(N\)-body supremum would not prove a sharp pressure estimate.

For the actual scalar polar coefficient,

$$
\frac{dt}{t}=-\frac{dh}{d(1-h)},\qquad
\operatorname*{Res}_{t=t_0}\mathcal I_N^{\mathrm{cl}}(t)\frac{dt}{t}
=-\frac1d[h^{m-1}]
\frac{h^m\mathcal I_N^{\mathrm{cl}}(h)}{1-h}.
\tag{23}
$$

Every coefficient required in (23) is included by (7) and (22). No product of independent simple-contact residues is substituted.

## Mark and remaining obligation

A polygon retains its \(d\) original marks. On additive lifts its trace is
\(d\xi_v+\sum_{j=0}^{d-1}j\,\arg\omega/(2\pi)\), with the original branch incidence. The finite covering \(A=v^d\) retains that multiplicity and the exact coarea normalization. The compact trace projection and the single abelian division can be performed on the completed current. An individual real-Fourier chart still requires its own original endpoints and all trace branches.

The reduction treats the forced cyclotomic pair sheets in an actual closed physical period, including their signed recombination and physical source. It does not identify this component with the entire preceding scalar-wall completion. Captured Young states can have additional theta contacts in their state–core and state–state factors; the even-depth two-row kernel is an explicit example. Those factors cannot be inserted into \(F_N\) as if they were regular without a further completed-current identity.

Equation (19) is a concrete next target: bound the powered full-kernel polygon marginal, or retain it as a signed operator while assembling its surrounding Abel family. The generic local isolation hypothesis must also be replaced by a joint treatment when additional nome sheets coincide. Neither an individual diagram bound nor the old diagonal cycle theorem supplies those steps.

The fresh finite-rank calculation [cyclotomic_theta_current.py](cyclotomic_theta_current.py), with output [cyclotomic-theta-current.json](cyclotomic-theta-current.json), evaluates six \((d,N)\) cases at two approach parameters for the constant source and the two power-sum sources \(p_1p_{-1}\), \(p_dp_{-d}\). It supports the cycle normalization and the highest polygon coefficient; it does not test the powered physical marginal's pressure.
