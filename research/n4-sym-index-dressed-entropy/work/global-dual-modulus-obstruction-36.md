# Macroscopic obstruction to absolute Fredholm-sector summation

Date: 2026-10-23. The exploration entry was reread in full. The exact double-unitary representation from batch 35 has a positive contour envelope with strictly positive quadratic pressure at an actual physical point in the outer rational disk. This holds for every fixed admissible circular contour ratio. In particular, the exact envelope in sector \(m=20N\) grows faster than \(e^{(7/2)N^2}\) on the logarithmic asymptotic scale. Thus an absolute interchange of the sector sum and those contour integrals is impossible; a sharper estimate of the same positive envelope cannot repair the route.

This is an obstruction for the modulus integral of the actual complete sector representation. It is not a lower bound for the signed sector, its absolute value after integration, or the physical index. Cancellations within and between sectors remain available. No conclusion about the original coefficient-window equality follows.

## Actual physical point and exact envelope

Fix

\[
p=9/10-i/4,\qquad w_*=99i/100,
\qquad x=(2/7)w_*=99i/350,\qquad q=x^3/p.
\tag{1}
\]

Retain the complete residual covariance

\[
\delta_k=(1-p^k)\left[\frac{1-q^k}{(1-x^k)^3}-1\right].
\tag{2}
\]

Write \(s=|p|\), and choose a fixed contour ratio

\[
|x|<\rho<s.
\tag{3}
\]

Here \(|q|<|x|\), so this is inside the complete residual annulus. Using the definitions of \(W_{m,p}\), \(L_\rho\), and \(E_\delta\) in [the exact sector formula](global-fredholm-pure-vector-subtraction-35.md), define

\[
\boxed{
\mathcal A_{N,m}(\rho)
=s^{m^2}\rho^{mN}
\int_{U(m)^2}
\left|W_{m,p}(U)W_{m,p}(V)
\prod_{i,j}L_\rho(v_j/u_i)
E_\delta(U,V;\rho)\right|\,dU\,dV.
}
\tag{4}
\]

This is exactly the absolute integral of that sector's complete contour integrand, including its prefactor. The determinant-charge insertion has modulus one and therefore disappears from (4). In particular,

\[
|G_N^{(m)}|\le\mathcal A_{N,m}(\rho),
\]

but a lower bound for \(\mathcal A_{N,m}\) need not be a lower bound for \(|G_N^{(m)}|\).

All scalar kernels in (4) are nonzero and analytic on the two unit circles under (3). No finite-mode truncation is introduced below.

## Exact variational formula

Let \(\mu,\nu\) be probability measures on the unit circle, and write their Fourier moments as \(u_k=\int z^k\,d\mu(z)\), \(v_k=\int z^k\,d\nu(z)\). Define

\[
a_k=p^k-\delta_k,\qquad
b_k=\rho^k(\delta_k+2-p^k-p^{-k}),
\qquad c_k=\rho^{-k}\delta_k.
\tag{5}
\]

The logarithm of the integrand in (4), divided by \(m^2\), is exactly

\[
\Phi_\rho(\mu,\nu)
=\sum_{k\ge1}\frac1k\Re\left[
a_k(|u_k|^2+|v_k|^2)
b_kv_k\overline{u_k}
c_ku_k\overline{v_k}\right].
\tag{6}
\]

The series is uniformly convergent on the space of probability measures. Indeed, its coefficients are controlled by geometric scales \(|p|\), \(\rho/|p|\), and \(|x|/\rho\), all strictly below one. Thus \(\Phi_\rho\) is a bounded continuous functional. This supplies the continuity needed for the complete infinite-mode problem, not just a polynomial approximation.

For Haar \(U(m)\), the empirical eigenvalue measure has speed \(m^2\) and rate

\[
\mathcal I(\mu)=\sum_{k\ge1}\frac{|u_k|^2}{k},
\tag{7}
\]

with value \(+\infty\) when the logarithmic energy diverges. This is the Haar specialization of the [Hiai–Petz unitary large-deviation theorem, pp. 73–74](https://www.numdam.org/item/AIHPB_2000__36_1_71_0.pdf). Independence adds the two rates. Applying its lower bound to neighborhoods of a fixed finite-energy pair already gives every lower estimate below; the full Laplace principle additionally gives the exact pressure formula

\[
\boxed{
\lim_{m\to\infty}\frac1{m^2}
\log\mathcal A_{N_m,m}(\rho)
=\log s+\alpha\log\rho
+\sup_{\mu,\nu}
\{\Phi_\rho(\mu,\nu)-\mathcal I(\mu)-\mathcal I(\nu)\},
}
\tag{8}
\]

whenever \(N_m/m\to\alpha\ge0\). The rank \(N_m\) occurs only in the explicit prefactor of (4).

## Opposite full-support density

Choose the two strictly positive densities

\[
d\mu_\pm(e^{i\theta})
=\frac{1\pm(4/5)\cos\theta}{2\pi}\,d\theta.
\tag{9}
\]

Their first moments are \(u_1=2/5\), \(v_1=-2/5\), and every moment of positive order at least two is zero. Their total rate cost is \(8/25\). Substitution into the complete functional (6), including that cost, gives

\[
\Phi_\rho(\mu_+,\mu_-)
-\mathcal I(\mu_+)-\mathcal I(\mu_-)
=\frac4{25}C(\rho),
\tag{10}
\]

where

\[
C(\rho)=\Re\left[
2p-2-\rho(2-p-p^{-1})
-(2+\rho+\rho^{-1})\delta_1\right].
\tag{11}
\]

The higher modes vanish at the selected measures; they have not been dropped from the actual integral or from its variational formula. In particular, the lower bound does not assume that a first-mode truncation approximates the full index.

At (1), exact rational-complex arithmetic gives

\[
\delta_1=-0.207962531532573345\ldots
-0.037437016602621187\ldots i.
\]

Set

\[
d=-\Re\delta_1>0,
\qquad e=\Re(2-p-p^{-1})
=0.068481375358166189\ldots>0.
\]

Then

\[
C(\rho)=-\frac15+2d+(d-e)\rho+\frac d\rho,
\qquad C'(\rho)=d-e-\frac d{\rho^2}<0
\quad(0<\rho\le1).
\tag{12}
\]

Consequently \(C(\rho)\ge C(1)=0.563368750772127191\ldots\) throughout (3).

## Strict quadratic growth on the whole deformed annulus

The nome satisfies \(s^2=349/400\). For \(t=51/400\), the elementary logarithmic estimate

\[
\log s=\tfrac12\log(1-t)
\ge-\frac12\left[t+\frac{t^2}{2(1-t)}\right]
\tag{13}
\]

follows by bounding every denominator in the series after the linear term by two. Combining (12) and (13), the exact rational certificate proves

\[
\boxed{
\log s+\frac4{25}C(\rho)
>0.021731048834142069\ldots>\frac1{50}
\quad(|x|<\rho<s).
}
\tag{14}
\]

For each fixed gauge rank \(N\), equations (8), (10), and (14) imply

\[
\boxed{
\liminf_{m\to\infty}\frac1{m^2}
\log\mathcal A_{N,m}(\rho)>\frac1{50}.
}
\tag{15}
\]

In particular,

\[
\sum_{m\ge1}\mathcal A_{N,m}(\rho)=+\infty
\quad\text{for every fixed }N
\text{ and every fixed }|x|<\rho<|p|.
\tag{16}
\]

Thus changing the circular ratio within this entire deformed annulus cannot produce a summable absolute sector-integrand bound at the physical point (1).

There is a stronger concrete statement on the same ratio \(\rho=1/2\) used in batch 35. The certificate gives

\[
\log s+\frac4{25}C(1/2)
>0.043846561385401232\ldots>\frac7{160}.
\tag{17}
\]

Take \(m=20N\). Since \(\log2<7/10\), equations (8) and (17) yield

\[
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log\mathcal A_{N,20N}(1/2)
>400\frac7{160}-20\frac7{10}
=\frac72.
}
\tag{18}
\]

This is an actual macroscopic-sector obstruction. Batch 35 controls the complete sectors through \(m\le N/10\); the exact positive envelope at \(m=20N\) instead has strictly positive quadratic pressure. The change in regime is not an artifact of the earlier coarse upper bound.

## Completion to every fixed circular ratio

The obstruction also holds for \(s<\rho<1\). In that range, use

\[
\log|1-(\rho/p)y|
=\log(\rho/s)+\log|1-(p/\rho)y^{-1}|.
\tag{19}
\]

The constant in the pressure changes from \(\log s\) to \(\log\rho\). For the same two densities (9), put \(a=9/10+d\in(1,6/5)\). Their trial pressure is now

\[
\widetilde c(\rho)
=\log\rho+\frac4{25}
\left[2a-2+(a-2)\rho+\frac a\rho\right].
\tag{20}
\]

Since \(\rho>s>93/100\),

\[
\widetilde c'(\rho)
=\rho^{-1}-\frac4{25}\left[2-a+a\rho^{-2}\right]
\ge1-\frac4{25}\left[1+\frac65(100/93)^2\right]>0.
\tag{21}
\]

Equation (20) matches the inner trial pressure at \(\rho=s\). Therefore it too is strictly above \(1/50\). The kernels have no zeros on their integration circles for \(\rho>s\), so the same bounded-potential large-deviation argument applies.

At the single boundary radius \(\rho=s\), the numerator in (19) has a cross-species zero. The lower bound still follows directly from quantile configurations for (9). The densities are continuous and bounded above and below. Choose their quantile points and shift the second configuration by an angle of magnitude at most \(1/m\) avoiding cross distances below \(m^{-4}\); the excluded shifts occupy at most \(O(m^{-2})\) of an interval of length \(1/m\). The empirical measures are unchanged in the limit. For either species, the number of cross pairs at angular distance below \(\varepsilon\) is \(O(m^2\varepsilon+m)\), so the logarithmic pair sums converge to their integrals, with the possible near-zero contribution bounded by \(O(\varepsilon|\log\varepsilon|+(\log m)/m)\) after division by \(m^2\). Around these configurations choose angular boxes of width \(m^{-6}\). The kernel variation is subquadratic, and the box volumes and Weyl factorials cost only \(O(m\log m)\). The Weyl-density lower bound consequently has the same trial pressure as the continuous limit of (14) and (20).

It follows that the fixed-rank divergence statement extends to the complete circular annulus:

\[
\boxed{
\liminf_{m\to\infty}m^{-2}\log\mathcal A_{N,m}(\rho)>\frac1{50},
\qquad
\sum_{m\ge1}\mathcal A_{N,m}(\rho)=+\infty,
\quad |x|<\rho<1.
}
\tag{22}
\]

This statement allows any fixed circular ratio. It does not address arbitrary noncircular cycles or a singular rank-dependent contour deformation.

## What remains possible

The signed integrand in (9) of the batch-35 note includes the determinant charge, the phase of \(p^{m^2}\), and the complete complex Fourier couplings. Those phases are precisely what (4) removes. Equations (15)–(18) therefore show that an argument based on absolute sector/contour interchange loses indispensable information. They do not show divergence of \(\sum_m|G_N^{(m)}|\), because cancellation inside each double-unitary integral can be exponentially strong.

The complete Gaussian determinant from the separate batch-35 continuation remains well-defined at its physical target. Its existence is consistent with failure of the absolute minor-envelope sum. A useful next mechanism must control the signed macroscopic double-unitary integral, resum minors before taking the modulus, or transport to a genuinely different contour. The universal signed coefficient-window equality remains unresolved.

## Author certificate

Run

```sh
uv run python research/n4-sym-index-dressed-entropy/work/global_dual_modulus_obstruction_36.py
```

The [script](global_dual_modulus_obstruction_36.py) uses exact rational complex arithmetic and rational logarithmic bounds. It verifies the two strict pressure margins and the macroscopic conclusion, with [output](global-dual-modulus-obstruction-36.json). The infinite-mode continuity and large-deviation derivation are given above; no small-rank numerical test is used.
