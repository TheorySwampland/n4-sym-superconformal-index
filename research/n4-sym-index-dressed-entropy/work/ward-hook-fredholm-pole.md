# Column pole obstruction to a single Fredholm determinant

The exact column Lambert series in [ward-hook-resummation.md](ward-hook-resummation.md), equation (12), rules out a restricted Fredholm architecture for the full hook trace. The restriction includes a uniformity hypothesis on a fixed source contour. A determinant ratio, or an equivalent resolvent trace, remains available. This note proves the pole obstruction and records that allowed representation; it makes no strict-radius character bound claim.

## Column specialization

At \(q=u=0\), put

\[
\mathcal C(w;\xi)
=1+\sum_{d\geq1}w^dX_{(1^d)}(\xi;0,0).
\]

For \(0<w<1\), the exact Lambert formula is

\[
\mathcal C(w;\xi)
=1+(1-\xi)\sum_{r\geq1}\frac{a_r(w)}{1-\xi k_r(w)},
\qquad
a_r(w)=\frac{w^{r^2}}{(w^2;w^2)_r},
\qquad
k_r(w)=(-w)^r.
\tag{1}
\]

Here \((w^2;w^2)_r=\prod_{j=1}^r(1-w^{2j})\). Initially, equation (1) is an identity for \(|\xi|<1\); it also supplies the continuation below.

## Meromorphic continuation

For fixed \(0<w<1\), define

\[
\xi_r=k_r(w)^{-1}=(-w)^{-r},\qquad r\geq1.
\]

The points \(\xi_r\) are distinct and have no finite accumulation point. Also,

\[
0<a_r(w)
\leq\frac{w^{r^2}}{(w^2;w^2)_\infty},
\qquad
(w^2;w^2)_\infty>0.
\tag{2}
\]

On any compact set of \(\xi\) avoiding every \(\xi_r\), the large-\(r\) denominators in (1) tend uniformly to \(1\). The remaining finitely many denominators are bounded away from zero, while (2) is summable. Hence (1) converges normally there and defines a meromorphic function on \(\mathbb C\).

At \(\xi=\xi_r\), only the \(r\)-th summand is singular. Its residue is

\[
\boxed{
\operatorname*{Res}_{\xi=\xi_r}\mathcal C(w;\xi)
=\xi_r(\xi_r-1)\frac{w^{r^2}}{(w^2;w^2)_r}
\ne0.
}
\tag{3}
\]

Indeed, \(1-\xi k_r=-k_r(\xi-\xi_r)\), and \(|\xi_r|>1\). Every listed singularity is therefore a genuine simple pole; none is removed by \(1-\xi\).

## Fixed contour extraction

Write the complete hook trace as

\[
\mathcal F(h,z;\xi)
=\operatorname{Tr}_{\Lambda}(\Psi_A\mathsf R_\xi)
=1+(1+z)\sum_{d\geq1}\sum_{b=0}^{d-1}
h^dz^bX_{d,b}(\xi;0,0),
\qquad
A_m=h^m\bigl(1-(-z)^m\bigr).
\tag{4}
\]

Choose \(R>w/(1-w)\) and set \(H=w/R\). Then \(H(1+R)<1\), so the fixed source contour \(h=w/z,\ |z|=R\) lies strictly inside the elementary source domain. For \(w<1/2\), one can also choose \(R<1\). The hook degree restriction \(b\leq d-1\) gives

\[
\boxed{
\mathcal C(w;\xi)
=\operatorname{CT}_z\mathcal F(w/z,z;\xi)
=\frac{1}{2\pi i}\oint_{|z|=R}
\mathcal F(w/z,z;\xi)\,\frac{dz}{z}.
}
\tag{5}
\]

In fact, the positive-degree summands have powers \(z^{b-d}\) and \(z^{b+1-d}\), and only \(b=d-1\) in the second term survives.

The analytic identity near \(\xi=0\) is uniform on this contour. Indeed, the origin formula \(\mathsf R_\xi=(1-\xi)(1-\xi B_0)^{-1}\), after the Hall-unitary conjugation used in the cited note, has \(\|B_0\|\leq1\): its nonzero Schur images form a signed partial permutation. For \(|\xi|\leq s<1\), the character trace therefore satisfies

\[
|X_{d,b}(\xi;0,0)|
\leq \frac{1+s}{1-s}\,p(d)\binom{d-1}{b}.
\]

Summing over \(b\) bounds the absolute source series by a constant times \(\sum_{d\geq1}p(d)[H(1+R)]^d\), which converges. This justifies the contour extraction in (5) on a common \(\xi\) neighborhood.

## Excluded architecture

A Fredholm determinant \(\det(I+\xi K)\) is entire in \(\xi\) when \(K\) is trace class and independent of \(\xi\). Finite sums and products of such determinants remain entire, as do their products with the known source-independent background factor, which at \(q=u=0\) is \(1-\xi\). An entire vacuum correction does not change this conclusion.

Suppose a proposed representation of \(\mathcal F\) by this architecture satisfies both of the following conditions on the fixed source contour in (5):

* For each source point, the represented function is entire in \(\xi\) and agrees with the exact trace near \(\xi=0\).
* This family is locally uniformly bounded on the contour for every compact \(\xi\) set, with the source regularity needed for contour integration.

The contour integral of the represented function is then entire in \(\xi\). By (5), it agrees with \(\mathcal C(w;\xi)\) near zero. Analytic continuation on the connected complement of the discrete pole set would identify the meromorphic function (1) with that entire function, contradicting (3). Thus no representation satisfying these hypotheses exists. Trace-norm continuous kernels on the compact source contour provide, for example, the required local uniform determinant bound.

Pointwise entirety at each fixed source is insufficient by itself: the local uniformity required to pass the contour integral must be proved. The obstruction does not exclude source-dependent scalar denominators, determinant ratios, \(\xi\)-dependent kernels, or determinant expectations lacking this locally uniform convergence.

There is also a direct endpoint version. With independent letters \(x,y\), the source \(A_m=x^m-y^m\) at \(x=0,\ y=-w\) satisfies \(\Psi_A=w^L\omega\), where \(\omega p_m=(-1)^{m-1}p_m\). Its trace is precisely \(\mathcal C(w;\xi)\). Therefore the same entire determinant architecture is impossible if its source dependence analytically continues the identity through that endpoint while retaining trace-class kernels there. This endpoint condition is separate from the contour criterion: \(x=h,\ y=-hz\) cannot reach \(x=0,\ y=-w\) while \(z\) stays bounded.

## Allowed resolvent representation

On \(\ell^2(\mathbb N_{\geq1})\), let

\[
K_w=\operatorname{diag}\bigl((-w)^r\bigr)_{r\geq1},
\qquad
D_w=\operatorname{diag}\left(\frac{w^{r^2}}{(w^2;w^2)_r}\right)_{r\geq1}.
\tag{6}
\]

Both operators are trace class: \(\|K_w\|_1=w/(1-w)\), and (2) bounds \(\|D_w\|_1\) by a convergent series. Away from the pole set, equation (1) is exactly

\[
\boxed{
\mathcal C(w;\xi)
=1+(1-\xi)\operatorname{Tr}\left[D_w(I-\xi K_w)^{-1}\right].
}
\tag{7}
\]

Equivalently, differentiating the Fredholm determinant in the trace-class direction \(D_w\) gives

\[
\mathcal C(w;\xi)
=1+(1-\xi)
\frac{
\left.\partial_s\det(I-\xi K_w+sD_w)\right|_{s=0}
}{\det(I-\xi K_w)}.
\tag{8}
\]

The denominator is

\[
\det(I-\xi K_w)=\prod_{r\geq1}\bigl(1-\xi(-w)^r\bigr).
\tag{9}
\]

Its source-dependent zero set supplies exactly the poles absent from the excluded architecture. A Fredholm minor divided by a source-dependent determinant is therefore compatible with the exact column specialization.
