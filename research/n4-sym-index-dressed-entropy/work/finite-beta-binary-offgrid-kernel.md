# Off-grid binary kernel and Bethe root transport

Date: 2026-10-22. The actual binary kernel has an exact \(p\)-difference primitive at every folded core configuration near the midpoint grid. All \(3K\) roots of its outlier Bethe denominator continue analytically under perturbations of size \(N^{-5}\), with displacement \(O(N^{-5})\) and logarithmic derivative comparable to \(K=N-1\). The positive-circle residues admit a uniform relative perturbation bound, including the nontrivial core Bethe factors. A division-free first-variation formula also applies to the negative-circle residues, even when their binary numerator vanishes.

These statements provide the kernel input for [transporting the combined period and integrating the core box](finite-beta-binary-offgrid-period.md). They do not by themselves compare the signed full-angle period with its exact-grid value, estimate the negative residue sum, or identify the naive period with the contact-completed physical current. The new deductions await independent review.

## Actual off-grid source

Retain the complete physical \(W,R\), the regulator \(\delta=\beta/N^2\), and the fixed logarithm

$$
L=-\beta-\frac{\pi i}{5}=2\pi i\tau,
\qquad p=e^L,
\qquad \tau=-\frac1{10}+\frac{i}{2\sqrt{15}}.
\tag{1}
$$

Write additive kernels

$$
\mathsf W(x)=W(p^x),\qquad
\mathsf R(x)=R(p^x),\qquad
\kappa(x)=\partial_x\log\mathsf R(x).
\tag{2}
$$

Thus \(\mathsf W(x+1)=\mathsf R(x)\mathsf W(x)\), while \(\mathsf R\) and \(\kappa\) are one-periodic. Also \(\kappa(-x)=\kappa(x)\). Put

$$
s_j=\frac{j+1/2}{K},\qquad q_j=s_j+d_j,
\qquad \|\mathbf d\|_\infty\le\eta,
\qquad K=N-1.
\tag{3}
$$

The core weight and its actual Bethe factors are

$$
\mathcal C(\mathbf d)=\prod_{j<\ell}\mathsf W(q_j-q_\ell),
\qquad
A_j^{\rm core}(\mathbf d)=\prod_{\ell\ne j}\mathsf R(q_j-q_\ell),
\qquad a_j=\log A_j^{\rm core}.
\tag{4}
$$

Choose the logarithms near \(a_j(0)=0\). The paired inversion identity gives \(\prod_jA_j^{\rm core}=1\). Define

$$
g_a(x)=\mathsf W(x)+e^{-a}\mathsf W(x+1),
$$
$$
H_{\mathbf d}(u)=\prod_jg_{a_j}(u-q_j),
\qquad
\mathcal B_{\mathbf d}(u)=\mathcal C(\mathbf d)H_{\mathbf d}(u).
\tag{5}
$$

Equation (5) is the exact complete binary sum from [contact completion](finite-beta-binary-core-contact-completion.md), including the core-core lift multipliers. No expansion into \(2^K\) separate absolute contributions is used.

## Exact period primitive and cyclic connection

For arbitrary \(\mathbf d\), set

$$
A_{\mathbf d}(u)=\prod_j\mathsf R(u-q_j),
\qquad
\mathcal G_{\mathbf d}(u)=
\frac{\mathcal B_{\mathbf d}(u)}{A_{\mathbf d}(u)-1}.
\tag{6}
$$

The two terms of each \(g_a\) acquire the same multiplier under \(u\mapsto u+1\). Consequently

$$
\mathcal B_{\mathbf d}(u+1)=A_{\mathbf d}(u)\mathcal B_{\mathbf d}(u),
\qquad A_{\mathbf d}(u+1)=A_{\mathbf d}(u),
$$
$$
\boxed{\mathcal G_{\mathbf d}(u+1)-\mathcal G_{\mathbf d}(u)
=\mathcal B_{\mathbf d}(u).}
\tag{7}
$$

This is an identity of meromorphic functions. It does not need midpoint orbit closure. In particular, a \(1/K\)-difference primitive also exists:

$$
\mathcal G_{\rho,\mathbf d}(u)
=\sum_{\ell=0}^{K-1}\mathcal G_{\mathbf d}(u+\ell/K),
\qquad
\mathcal G_{\rho,\mathbf d}(u+1/K)-\mathcal G_{\rho,\mathbf d}(u)
=\mathcal B_{\mathbf d}(u).
\tag{8}
$$

At the grid, all denominators in (8) coincide and recover the finite primitive of [the grid period reduction](finite-beta-binary-grid-period-reduction.md). Off the grid those denominators differ; their common three-torsion compression is the property that is lost.

There is a second useful exact identity. Let \(h=1/K\), let \(S(d_0,\ldots,d_{K-1})=(d_1,\ldots,d_{K-1},d_0)\), and put \(r(u)=\mathsf R(u+h/2)\). Reindexing the midpoint factors, with the wrapped core point shifted by one period, gives

$$
H_{\mathbf d}(u+h)=r(u-d_0)H_{S\mathbf d}(u),
\qquad
\mathcal C(S\mathbf d)=A_0^{\rm core}(\mathbf d)\mathcal C(\mathbf d),
$$
$$
\boxed{
\mathcal B_{\mathbf d}(u+h)
=r(u-d_0)e^{-a_0(\mathbf d)}\mathcal B_{S\mathbf d}(u).
}
\tag{9}
$$

The core factor in (9) is essential. A symmetric core box is invariant under \(S\), but that invariance alone does not remove the variable multiplier in (9).

To describe its first variation, define the core Laplacian

$$
(\mathcal L\mathbf d)_j
=\sum_{\ell\ne j}\kappa(s_j-s_\ell)(d_j-d_\ell).
\tag{10}
$$

Then \(a_j(t\mathbf d)=t(\mathcal L\mathbf d)_j+O(Kt^2\eta^2)\), and \(\|\mathcal L\mathbf d\|_\infty\le CK\eta\). If \(\dot{\mathcal B}[\mathbf d]=\left.\partial_t\mathcal B_{t\mathbf d}\right|_{t=0}\), differentiating (9) yields

$$
\boxed{
\dot{\mathcal B}[\mathbf d](u+h)-r(u)\dot{\mathcal B}[\mathbf d](u)
=r(u)\dot{\mathcal B}[S\mathbf d-\mathbf d](u)
-\bigl[d_0r'(u)+r(u)(\mathcal L\mathbf d)_0\bigr]\mathcal B_0(u).
}
\tag{11}
$$

Thus the first defect consists of a core directional derivative and explicit connection terms. It is not a scalar small error relative to an unspecified signed period.

## All Bethe roots remain simple

The grid roots of \(A_0=1\), on the original elliptic curve \(E_p\), are

$$
z_m^+=p^{m/K},\quad 0\le m<K,
\qquad
z_n^-=-p^{n/(2K)},\quad 0\le n<2K.
\tag{12}
$$

These are the three quotient torsion classes with all their \(K\) original lifts. The positive and negative period circles stay a fixed distance from the chiral divisor of \(R\), including in a small complex tube and throughout the regulator sequence. The Fourier means from the [actual vertical spectrum](finite-beta-vertical-packet-soft-spectrum.md) are exactly

$$
\int_0^1\kappa(t)\,dt=2\pi i,
\qquad
\int_0^1\kappa(t+u_-)\,dt=-4\pi i,
\qquad p^{u_-}=-1.
\tag{13}
$$

The means are winding numbers and have no regulator error. Exponential decay of the remaining Fourier coefficients, followed by midpoint sampling, gives at every root in (12)

$$
\lambda_b:=\partial_u\log A_0(u_b)
=
\begin{cases}
2\pi iK[1+O(e^{-cK})],&z_b=z_m^+,\\
-4\pi iK[1+O(e^{-cK})],&z_b=z_n^-.
\end{cases}
\tag{14}
$$

Here and below a local lift \(p^{u_b}=z_b\) is fixed. The constants are uniform over all \(3K\) roots and over the actual regulator sequence. All fixed derivatives of \(\kappa\) are bounded on the two tubes.

For \(\eta\le c_0/K^2\), each root therefore has a unique analytic continuation \(u_b(\mathbf d)\), with

$$
\boxed{
u_b(\mathbf d)=u_b+
\frac{\sum_jd_j\kappa(u_b-s_j)}{\lambda_b}
+O(\eta^2),
\qquad
|u_b(\mathbf d)-u_b|\le C\eta.
}
\tag{15}
$$

The constants in (15) are independent of \(b,K\). To see this directly, use a local logarithm of \(A_{\mathbf d}\) near \(u_b\). Its change at the original root is \(-\sum_jd_j\kappa(u_b-s_j)+O(K\eta^2)\). Its \(u\)-derivative is \(\lambda_b+O(K\eta)\), and its second directional derivatives have size \(O(K)\) when the direction has unit supremum norm. The implicit-function expansion, divided by \(|\lambda_b|\asymp K\), gives (15) with the stated uniform quadratic remainder. A Rouché argument on disjoint circles of radius \(c/K\) gives the same root labeling.

The logarithmic derivative at the continued root satisfies

$$
S_b(\mathbf d):=
\left.\partial_u\log A_{\mathbf d}(u)\right|_{u=u_b(\mathbf d)},
\qquad
\frac{S_b(\mathbf d)}{\lambda_b}=1+O(\eta),
\qquad |S_b(\mathbf d)|\asymp K.
\tag{16}
$$

Since \(A_{\mathbf d}\) is a product of \(K\) degree-three elliptic functions, it has degree at most \(3K\). The \(3K\) distinct simple roots just continued exhaust its solutions of \(A_{\mathbf d}=1\). There are no additional Bethe roots or collisions. At \(\eta=N^{-5}\), the displacements are much smaller than the separation \(c/K\).

## Cleared numerator and first residue variation

Write \(R(x)=n(x)/m(x)\), with the actual theta numerator and denominator

$$
n(x)=-x\theta(tx;p)\theta(vx;p)^2,
\qquad
m(x)=\theta(t/x;p)\theta(v/x;p)^2.
\tag{17}
$$

For \(x_j=z/p^{q_j}\), the primitive (6) is exactly

$$
\boxed{
\mathcal G_{\mathbf d}(z)=
\frac{\mathcal C(\mathbf d)\prod_jW(x_j)
\prod_j[A_j^{\rm core}(\mathbf d)m(x_j)+n(x_j)]}
{\prod_jn(x_j)-\prod_jm(x_j)}.
}
\tag{18}
$$

Here \(\prod_jA_j^{\rm core}=1\) has been used. This clears the multiplier denominators and never divides by a binary zero. The physical gamma-source poles remain meromorphic data and must still be retained in a contour transport.

Define the full core-weighted Bethe residue by

$$
\mathfrak r_b(\mathbf d)
=\operatorname*{Res}_{z=p^{u_b(\mathbf d)}}
\mathcal G_{\mathbf d}(z)\frac{dz}{z}
=\frac{L\mathcal C(\mathbf d)
H_{\mathbf d}(u_b(\mathbf d))}{S_b(\mathbf d)}.
\tag{19}
$$

For a direction \(\mathbf d\), put

$$
x_{bj}=u_b-s_j,\qquad
v_b=\frac{\sum_jd_j\kappa(x_{bj})}{\lambda_b},
\qquad \alpha_j=(\mathcal L\mathbf d)_j,
$$
$$
c_{\mathbf d}=
\sum_{j<\ell}\psi(s_j-s_\ell)(d_j-d_\ell),
\qquad \psi(x)=\partial_x\log\mathsf W(x).
\tag{20}
$$

All core differences in (20) are nonzero modulo one. Set \(g_j=g_0(x_{bj})\) and \(H_b=\prod_jg_j\). Differentiating (19) before dividing by any \(g_j\) gives

$$
\boxed{
\begin{aligned}
D\mathfrak r_b(0)[\mathbf d]
={}&\frac{L\mathcal C(0)}{\lambda_b}
\Bigg[
c_{\mathbf d}H_b
+\sum_j\left((v_b-d_j)g_0'(x_{bj})
-\alpha_j\mathsf W(x_{bj}+1)\right)
\prod_{\ell\ne j}g_\ell\\
&\hspace{25mm}
-\frac{H_b}{\lambda_b}
\sum_j(v_b-d_j)\kappa'(x_{bj})
\Bigg].
\end{aligned}
}
\tag{21}
$$

The term with \(\alpha_j\) is the variation of the actual core Bethe factor. Formula (21) remains meaningful when one or several binary factors vanish. Root simplicity alone does not give a relative bound at such a zero; the formula does not claim one.

## Positive residue relative estimate

For a positive root \(u_m=m/K\), the differences obey

$$
\operatorname{dist}(u_m-s_j,\mathbb Z)\ge\frac1{2K},
$$
$$
\sum_j\operatorname{dist}(u_m-s_j,\mathbb Z)^{-1}
\le CK\log(2K),
\qquad
\sum_j\operatorname{dist}(u_m-s_j,\mathbb Z)^{-2}
\le CK^2.
\tag{22}
$$

Use the complete-source analytic division proved in [the strip kernel calculation](finite-beta-binary-core-strip-saddle.md): on a fixed tube of the real line,

$$
\mathsf W(x)=E_N(x)(2\sin\pi x)^2,
$$
$$
1+e^{-a}\mathsf R(x)
=\left[1-e^{2\pi i(x-\chi_N(a))}\right]
J_{N,a}(e^{2\pi ix}).
\tag{23}
$$

Here \(E_N\) and \(J_{N,a}\) are analytic and nonzero, with uniformly bounded fixed logarithmic derivatives on the relevant compact lift interval; \(\chi_N(a)=O(a)\), and \(\log J_{N,a}-\log J_{N,0}=O(a)\). This retains all source modes. Since \(a_j=O(K\eta)\), the three zeros in (23) move by at most \(CK\eta\), while the outlier Bethe root moves only by \(C\eta\).

For \(K^2\eta\) sufficiently small, no factor at a continued positive root vanishes. Equations (22)–(23) give

$$
\left|\log
\frac{H_{\mathbf d}(u_m(\mathbf d))}{H_0(u_m)}\right|
\le CK^2\eta\log(2K).
\tag{24}
$$

The core factor satisfies the same sufficient bound:

$$
\left|\log\frac{\mathcal C(\mathbf d)}{\mathcal C(0)}\right|
\le CK^2\eta\log(2K).
\tag{25}
$$

Indeed, its possible small distances are the vector distances \(\operatorname{dist}(s_j-s_\ell,\mathbb Z)\), whose inverse sum over pairs is \(O(K^2\log(2K))\). The remaining source factors are uniformly analytic and nonzero near these real differences.

Combining (16), (19), (24), and (25), one obtains, uniformly over \(0\le m<K\),

$$
\boxed{
\left|\log\frac{\mathfrak r_m^+(\mathbf d)}{\mathfrak r_m^+(0)}\right|
\le CK^2\eta\log(2K).
}
\tag{26}
$$

The grid residues in (26) are nonzero. At \(\eta=N^{-5}\), this is a relative \(O(N^{-3}\log N)\) bound for each positive residue, with the complete core factor included.

A second-order bound is also available for a centered box calculation. Along \(t\mathbf d\), the second logarithmic derivative of the binary zero product is at most \(CK^4\eta^2\): its root velocities are \(O(K\eta)\), and the second inverse-distance sum is the one in (22). The core logarithmic second derivative is at most \(CK^3\eta^2\); the analytic nonzero factors and (16) are smaller. Squaring the first logarithmic derivative when returning to the residue therefore gives

$$
\boxed{
\left|\mathfrak r_m^+(\mathbf d)-\mathfrak r_m^+(0)
-D\mathfrak r_m^+(0)[\mathbf d]\right|
\le C|\mathfrak r_m^+(0)|
K^4\eta^2[\log(2K)]^2.
}
\tag{27}
$$

The same estimate is uniform along the segment joining zero to \(\mathbf d\). Integrating its linear term against a centered symmetric box gives zero. The right side at width \(N^{-5}\) is \(O(N^{-6}(\log N)^2)|\mathfrak r_m^+(0)|\).

Passing (26) or (27) through the signed positive sum requires its actual ratio of the absolute residue sum to the signed residue sum. Passing them through the final full-angle period additionally requires the negative and source residues, the scalar fusion current, and the contacted-core boundary terms. None of those comparisons follows merely from analytic root transport, and no absolute cap envelope is substituted for them here.
