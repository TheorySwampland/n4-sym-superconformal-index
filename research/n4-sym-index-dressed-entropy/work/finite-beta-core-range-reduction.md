# Exact range reduction of the full strip population

Date: 2026-10-22. The complete signed pair integral over an unrestricted strip population admits a compact rank reduction obtained by integrating its common translation. Its second derivative with respect to strip length is an integral with two fixed, distinctly marked endpoints and two fewer moving particles. Integrating this identity twice gives the entire full-strip population, including every binary lift, without imposing a trace-zero slice or introducing an infinite center contour. The full gamma source and the original regulator remain in every term.

This is an exact global-domain reduction. It does not prove that its remaining marked integral is nonzero, control the physical populations containing caps, or establish the complete index pressure. In particular, the vector zero at integer strip lengths makes two length derivatives vanish; it does not make the strip integral itself vanish. These deductions await independent review.

## Full-source population

Fix the ambient physical rank \(N\) and retain

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\gamma=\frac{\pi}{5},\qquad
L=-\beta-i\gamma,\qquad p=e^L,\qquad
\delta=\frac{\beta}{N^2},
$$
$$
t=e^{-\delta+2i\gamma},\qquad
v=pe^{\delta/2+4i\gamma},\qquad tv^2=p^2.
\tag{1}
$$

Use the complete physical \(W_\delta\) and \(R_\delta\), with
\(W_\delta(px)=R_\delta(x)W_\delta(x)\),
\(R_\delta(px)=R_\delta(x)\), and \(R_\delta(1)=-1\).
For \(K\geq2\), define

$$
\boxed{
Z_{K,N}(a)=\frac1{K!}
\int_{[0,a]^K}
\prod_{i<j}W_\delta(p^{x_i-x_j})\,d^Kx,
\qquad a\geq0.
}
\tag{2}
$$

The subscript \(N\) is retained because changing the number of moving particles below does not change \(\delta\), \(t\), or \(v\). The factor \(1/K!\) in (2) is a convenient label normalization. It is not a new lower-rank physical Weyl factor.

The source depends only on differences. Consequently (2) equals the integral over \([-a/2,a/2]^K\) with the same measure. At \(a=2\), it is the entire population on the strip from \(p\) to \(p^{-1}\), after restoring its constant oriented measure. Each physical strip measure is \(-L\,dx/(2\pi i)\) when the integral in (2) is written with increasing \(x\).

Splitting \([-1,1]\) into its two unit intervals shows that \(Z_{K,N}(2)\) includes all binary lift assignments and the complete folded domain. No shrinking neighborhood of a grid is used. The coupled correction vanishes when every coordinate is on this legal strip. A separately marked outlier or an external source must be retained as an insertion; it cannot be silently absorbed into the difference-only definition (2).

## Regularity on the real strip

For the physical sequence and sufficiently large \(N\), the pair \(W_\delta(p^u)\) has no pole for real \(u\). This can be checked directly without discarding the full flavors.

The scalar pole condition \(tp^{\pm u}=p^{-n}\), \(n\geq0\), after comparing modulus and phase, would require

$$
2+\frac{\delta}{\beta}\in10\mathbb Z.
\tag{3}
$$

The doubled-flavor condition \(vp^{\pm u}=p^{-n}\) would require

$$
4-\frac{\delta}{2\beta}\in10\mathbb Z.
\tag{4}
$$

Neither is possible, for example when \(0<\delta\leq\beta/100\). The same comparison excludes zeros of these flavor factors on the real line. The paired vector factor is entire on the multiplicative punctured plane:

$$
\frac1{\Gamma_e(x;p,p)\Gamma_e(x^{-1};p,p)}
=-x^{-1}\theta(x;p)^2.
\tag{5}
$$

Thus the only real-strip zeros are the quadratic vector zeros at integer \(u\). On every bounded real interval, all source factors extend holomorphically to a common complex neighborhood. The finite integrals and differentiations below are therefore ordinary compact holomorphic operations; no collision residue is omitted.

## Integrating the common translation

By permutation symmetry, (2) is the same integral over the ordered chamber

$$
0\leq x_1\leq\cdots\leq x_K\leq a.
$$

Use the minimum \(m=x_1\), range \(r=x_K-x_1\), and interior coordinates \(y_i=x_{i+1}-x_1\). Their Jacobian is one, and the source is independent of \(m\). Its allowed interval has length \(a-r\). Therefore

$$
\boxed{
\begin{aligned}
Z_{K,N}(a)
={}&\int_0^a(a-r)W_\delta(p^r)\,
\mathcal J_{K-2,N}(r)\,dr,\\
\mathcal J_{K-2,N}(r)
={}&\frac1{(K-2)!}\int_{[0,r]^{K-2}}
\prod_{i<j}W_\delta(p^{y_i-y_j})\\
&\hspace{13mm}\times
\prod_{i=1}^{K-2}W_\delta(p^{y_i})
W_\delta(p^{r-y_i})\,d^{K-2}y .
\end{aligned}
}
\tag{6}
$$

For \(K=2\), the empty marked integral is one. To obtain the factorial in (6), the ordered interior chamber was replaced by its full cube. The two endpoints remain distinctly marked as the minimum and maximum; they have not been divided by a further factor of two.

Differentiating (6) gives the exact signed identities

$$
\boxed{
Z'_{K,N}(a)=
\int_0^aW_\delta(p^r)\mathcal J_{K-2,N}(r)\,dr,
\qquad
Z''_{K,N}(a)=W_\delta(p^a)\mathcal J_{K-2,N}(a).
}
\tag{7}
$$

The boundary data \(Z_{K,N}(0)=Z'_{K,N}(0)=0\) hold for \(K\geq2\). Hence (6) and (7) are equivalent. All displayed equations are complex equalities before taking an absolute value.

This removes the common translation exactly. In particular, it does not replace the full cube by the section \(\sum_i x_i=0\). Such a section would need its own center integral and its center-dependent domain boundaries. Here those boundaries are accounted for by the geometric factor \(a-r\).

## Integer-length vector zero

Let

$$
W_\delta(e^z)=w_{2,\delta}z^2+O(z^4),
\qquad w_{2,\delta}\ne0,
\tag{8}
$$

be the complete pair's local vector coefficient. At a positive integer \(m\), the exact multiplier gives

$$
W_\delta(p^{m+h})
=(-1)^m w_{2,\delta}L^2h^2+O(h^3).
\tag{9}
$$

The marked integral in (7) is holomorphic near \(a=m\). Consequently

$$
\boxed{
Z''_{K,N}(m)=Z'''_{K,N}(m)=0,
\qquad
Z^{(4)}_{K,N}(m)
=2(-1)^m w_{2,\delta}L^2
\mathcal J_{K-2,N}(m).
}
\tag{10}
$$

Its external source can be written without moving either mark:

$$
\mathcal J_{K-2,N}(m)=
\frac1{(K-2)!}\int_{[0,m]^{K-2}}
\prod_{i<j}W_\delta(p^{y_i-y_j})
\prod_i\frac{W_\delta(p^{y_i})^2}
{R_\delta(p^{y_i})^m}\,d^{K-2}y.
\tag{11}
$$

For the full strip length \(m=2\), this simplifies to

$$
\boxed{
\mathcal J_{K-2,N}(2)=
\frac1{(K-2)!}\int_{[0,2]^{K-2}}
\prod_{i<j}W_\delta(p^{y_i-y_j})
\prod_iW_\delta(p^{y_i-1})^2\,d^{K-2}y.
}
\tag{12}
$$

The two endpoint marks are equivalent modulo a double \(p\)-shift, and the external source is a complete charge-two insertion at the strip midpoint. It is a vector-collision insertion, distinct from the scalar-fused source \(W(y)W(y/t)\) arising at the physical outer fusion face. The coefficient in (10) retains the original two labeled endpoint particles.

## Complete-source moment interface

The marked integral in (6) is directly covered by [the complete affine-source moment operator](finite-beta-affine-source-moment-operator.md). Its number of moving particles is \(K-2\), and its exact one-body insertion is

$$
\varphi_r(x)=W_\delta(p^x)W_\delta(p^{r-x}).
\tag{13}
$$

The scalar factor \(W_\delta(p^r)\) stays outside that moving-particle integral. No endpoint particle is lost from the Gaussian part of the source: for the full configuration \((0,y_1,\ldots,y_{K-2},r)\),

$$
\boxed{
\sum_{i<j}(x_i-x_j)^2
=K\sum_{i=1}^{K-2}y_i^2
-\left(\sum_{i=1}^{K-2}y_i\right)^2
-2r\sum_{i=1}^{K-2}y_i+(K-1)r^2.
}
\tag{14}
$$

Thus the quadratic one-body coefficient in the moment matrix is the original \(K\), after the two endpoint sources are included. An auxiliary Gaussian used to decouple the remaining square in (14) is an algebraic representation of a shape interaction; it is not a replacement of the already integrated common translation by a trace-zero section.

The regularity established above also makes the [absolute full-source transfer estimate](finite-beta-full-strip-source-transfer.md) applicable uniformly to these insertions. Specifically,

$$
M_W=\sup_{\substack{0\leq\delta\leq\beta/100\\|x|\leq2}}
|W_\delta(p^x)|<\infty.
$$

The absolute weight of the two endpoint insertions and their mutual interaction is at most \(M_W^{2K-3}\). The remaining interval can be translated inside \([-1,1]\), and \(\int_0^2(2-r)\,dr=2\). Hence an absolute core-mode truncation estimate transfers through (6) with at most the additional factor \(2M_W^{2K-3}\). The endpoint factors themselves may be kept exact. This is a uniform \(e^{O(K)}\) addition to that note's budget, not a new quadratic loss or an unsigned substitute for the marked integral.

## What remains to be integrated

At \(a=2\), equation (6) is a compact signed representation of the complete \(K\)-particle strip population. Its remaining variables are one range \(r\in[0,2]\) and \(K-2\) interior particles with two fixed endpoint interactions. It has no remaining common-center integration, no artificial faces between adjacent core cells, and no omitted binary population.

It does retain the complete complex phase of the marked integral. Neither its sign nor its nonvanishing follows from the positive geometric factor \(2-r\). The zeros in (10) concern the response to changing strip length, not the value of \(Z_{K,N}(2)\).

For the complete physical index, populations with one or more cap coordinates still have to be included, with their outer strip boundaries and fusion marks. [Ordered core-cell gluing](finite-beta-ordered-core-cell-gluing.md) removes the artificial internal faces, while [the outer-fold population identity](finite-beta-outer-fold-seam-population.md) retains the genuine boundary and higher-cap populations. The full-angle boxed-current theorem does not authorize deleting those faces. Formula (6) instead provides a full-domain core integral to which a moment determinant or a signed marked-source estimate may be applied while preserving both the actual source and the center geometry.
