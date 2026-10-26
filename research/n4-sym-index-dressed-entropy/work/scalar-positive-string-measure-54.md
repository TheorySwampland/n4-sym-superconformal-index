# Positive scalar string measure and a small-phase bound

Date: 2026-10-27. Batch 54. At a real exterior scalar fugacity, simultaneous midpoint contours make every term of the complete scalar-string assembly nonnegative. With the exact vacuum normalization, these terms form a probability measure. For the full real physical source this gives an actual relative comparison after both gauge projection and composition assembly, including deletion of the long-string source factor.

The same exact cycle formula also bounds the actual index in a shrinking complex scalar-phase arc, with all three other physical phases retained. At scalar radius \(e^{-\kappa/N^2}\), its logarithm is at most \(C N^2|\theta_1|+O(N\log N)\), uniformly on the remaining transverse phase torus. Hence scalar phases tending to zero cannot carry positive quadratic pressure. This is a phase restriction, not an original-charge capture theorem. It does not cover the fifth-root scalar phase of the finite-beta benchmark.

The [entry](../ENTRY.md) was reread in full. The Markdown style skill is used. The sole continuation input is the exact [complete scalar-string formula](scalar-chain-continuation.md), with the SU normalization fixed in [the exterior current](scalar-exterior-reciprocal-current-51.md). The [one-string paired-core reduction](scalar-one-string-paired-core-54.md) supplies a complementary restricted observable at general complex fugacities. No unsigned coefficient sector is substituted for the physical source below.

## Midpoint contour

Write \(x=x_1\), \(u=x_2\), \(v=x_3\), \(p=y\), \(q=xuv/p\), and

\[
h=\frac{u+v-uv-p-q+pq}{(1-p)(1-q)},
\qquad g=(1-x)h.
\tag{1}
\]

The complete physical residual source on a gauge configuration \(\mathcal O\) is

\[
\mathcal A(\mathcal O)
=\exp\!\left[
\sum_{m\ge1}\frac{(1-x^m)h_m}{m}
\left(P_m(\mathcal O)P_{-m}(\mathcal O)-1\right)
\right],
\tag{2}
\]

where \(h_m=h(u^m,v^m,p^m,q^m)\). The subtraction \(-1\) is the SU adjoint subtraction and is retained throughout.

Let \(x=R>1\) be real, and let \(\ell_1+\cdots+\ell_k=N\). In the exterior string integral, move the center of string \(a\) from \(|z_a|=1\) to

\[
z_a=R^{-(\ell_a-1)/2}w_a,
\qquad |w_a|=1.
\tag{3}
\]

The resulting string is centered radially:

\[
\mathcal O_\ell^{\rm mid}
=\bigcup_a\left\{R^{j-(\ell_a-1)/2}w_a:
0\le j<\ell_a\right\}.
\tag{4}
\]

Suppose \(|u|,|v|,|p|,|q|\le\rho<1\) and \(\rho R^N<1\). These conditions hold uniformly at \(R=e^{\kappa/N^2}\), for fixed \(\kappa\) and transverse radii in a fixed strict compact set, once \(N\) is large. The residual source is holomorphic throughout (3). During the simultaneous interpolation with parameter \(s\in[0,1]\), the radial exponent in the scalar denominator is

\[
\ell_a+\frac{s}{2}(\ell_b-\ell_a)>0.
\]

Thus no scalar denominator crosses zero either. The complete integrals may therefore be evaluated on (3), without a discarded residue.

The center matrix becomes

\[
K_{ab}^{\rm mid}
=\frac1{1-R^{(\ell_a+\ell_b)/2}w_a/w_b}.
\tag{5}
\]

Its negative is a Gram matrix:

\[
-K_{ab}^{\rm mid}
=\sum_{m\ge1}
\left(R^{-m\ell_a/2}w_a^{-m}\right)
\overline{\left(R^{-m\ell_b/2}w_b^{-m}\right)}.
\tag{6}
\]

In particular \(G_\ell=-K^{\rm mid}\) is positive semidefinite and \(\det K^{\rm mid}=(-1)^k\det G_\ell\).

## Completed probability measure

Put \(E_N=N(N-1)/2\). The normalized complete physical numerator is

\[
P_N=D_N(R)\mathcal I_{SU(N)},
\qquad D_N(R)=\prod_{j=2}^N(1-R^j).
\]

The coefficient of a composition in the exact string formula is

\[
\frac{(-1)^{N-k}}{k!}(R;R)_N R^{-E_N}\det K^{\rm mid}.
\]

Since \((R;R)_N=(-1)^N\prod_{j=1}^N(R^j-1)\), the three signs cancel. Define the nonnegative measure

\[
d\mu_{N,R}(\ell,w)
=\frac{R^{-E_N}}{k!}
\prod_{j=1}^N(R^j-1)\,
\det G_\ell(w)\prod_{a=1}^k\frac{d\theta_a}{2\pi},
\tag{7}
\]

and sum it over all ordered compositions, including the all-singleton term. Applying the exact formula to the scalar vacuum gives

\[
\boxed{\sum_\ell\int d\mu_{N,R}=1,\qquad
P_N(R;u,v,p)=\mathbb E_{\mu_{N,R}}
\mathcal A(\mathcal O_\ell^{\rm mid}).}
\tag{8}
\]

This is the complete signed assembly rewritten on contours where its signs cancel, not an isolated positive residue sector.

For real positive \(u,v,p,q\), all \(h_m\) are real. The midpoint symmetry gives

\[
P_{-m}(\mathcal O_\ell^{\rm mid})
=\overline{P_m(\mathcal O_\ell^{\rm mid})}.
\]

Thus the source (2) is real and strictly positive on every configuration. The same holds if the long-string source is deleted, retaining the source from the short strings and the SU subtraction.

Let \(\mathcal A_{\ell,\rm short}\) be that exact short source and \(\mathcal E_{\ell,L}=\mathcal A/\mathcal A_{\ell,\rm short}\) the [complete long-string factor](scalar-long-string-source-factor-52.md). Define its completed short-source value by

\[
\widetilde P_{N,L}
=\mathbb E_{\mu_{N,R}}\mathcal A_{\ell,\rm short}.
\tag{9}
\]

This value is a specified deformed composition packet; it is not identified with a new ordinary index.

On a fixed strict transverse compact set, \(|h_m|\le C_\rho\rho^m\). At \(R=e^{\kappa/N^2}\), the elementary bounds

\[
|P_m|,|P_{-m}|\le N R^{m(N-1)/2},
\qquad
R^m-1\le m(R-1)R^{m-1}
\]

give, uniformly in every composition and midpoint configuration,

\[
|\log\mathcal A|\le C_\rho N^2(R-1)\le C_{\rho,\kappa}\kappa.
\tag{10}
\]

The same estimate applies to the short source and to their logarithmic difference, with a changed constant. Consequently, for the real positive physical fugacities,

\[
\boxed{
e^{-C_{\rho,\kappa}\kappa}\widetilde P_{N,L}
\le P_N\le
e^{C_{\rho,\kappa}\kappa}\widetilde P_{N,L},
\qquad
e^{-C_{\rho,\kappa}\kappa}\le P_N\le
e^{C_{\rho,\kappa}\kappa}.
}
\tag{11}
\]

This comparison is after gauge integration and complete composition assembly. It is uniform in the length cutoff \(L\). It uses positivity of this particular real-source restriction and does not assert a corresponding coefficient-norm inequality. For arbitrary transverse phases at the same moduli, (8) and (10) still give the upper bound \(|P_N|\le e^{C_{\rho,\kappa}\kappa}\), but the two-sided relative comparison is not implied.

## Complex scalar phase near one

There is also a direct upper estimate on the actual continued cycle when

\[
x=e^{\kappa/N^2+i\theta},\qquad \kappa>0,
\tag{12}
\]

with the transverse phases unrestricted and the four nonscalar moduli in the same strict compact set. Gram positivity is not used for (12).

On the original exterior center circles, every physical residual source satisfies

\[
|\log\mathcal A(\mathcal O_\ell)|
\le C_\rho N^2|1-x|.
\tag{13}
\]

Indeed \(|1-x^m|\le m|1-x|R^{m-1}\), and the string power-sum product is at most \(N^2R^{m(N-1)}\). The remaining mode sum is bounded by a geometric series with ratio \(\rho R^N<1\). This estimate keeps the exact factor \(1-x^m\) before taking an absolute value.

For the scalar determinant,

\[
|\det K^\ell|
\le k!\prod_{a=1}^k(R^{\ell_a}-1)^{-1}
\le k!\left(\frac{N^2}{\kappa}\right)^k
\prod_a\ell_a^{-1}.
\tag{14}
\]

Moreover \(|(x;x)_N x^{-E_N}|\le2^N R^N\). The \(k!\) cancels the composition coefficient; there are only \(2^{N-1}\) compositions. Equations (13)–(14), applied to the exact complete cycle, yield

\[
\boxed{
\sup_{\theta_2,\theta_3,\theta_p}
\log|P_N(e^{\kappa/N^2+i\theta};u,v,p)|
\le C_\rho N^2|1-x|+O_\kappa(N\log N).
}
\tag{15}
\]

In particular \(x=e^{(\kappa+it)/N^2}\), with bounded \(t\), gives the actual upper bound \(e^{O_\kappa(N\log N)+O_\rho(\kappa+|t|)}\). This follows from the already-controlled exterior cycle; it is not a continuation of the real Gram argument to complex \(x\).

The interior boundary radius has the analogous estimate. For

\[
x=e^{-\kappa/N^2+i\theta},
\]

use the original all-singleton Cauchy determinant for the physical gauge integral. Its entries have absolute value at most \((1-|x|)^{-1}\), and the original \(1/N!\) cancels its permutation count. The normalized scalar prefactor and the residual source then give the same right side as (15), with a changed \(O_\kappa(N\log N)\) term. Dividing by \(D_N\) costs only \(e^{O_\kappa(N\log N)}\), uniformly in the scalar phase. Hence for the original unnormalized index,

\[
\boxed{
\sup_{\theta_2,\theta_3,\theta_p}
\log|\mathcal I_N(e^{-\kappa/N^2+i\theta};u,v,p)|
\le C_\rho N^2|1-x|+O_\kappa(N\log N).
}
\tag{16}
\]

No gauge marks or source components have been added in (15)–(16).

## Scope for the four-phase target

Let \(Z_N^{\rm arc}\) be the actual four-phase integral of \(|\mathcal I_N|^2\) restricted only by \(|\theta_1|\le\epsilon_N\), at the interior scalar radius and fixed strict transverse moduli. If \(\epsilon_N\to0\), (16) gives

\[
\limsup_{N\to\infty}\frac1{2N^2}\log Z_N^{\rm arc}\le0.
\tag{17}
\]

More generally the corresponding upper rate on a fixed small arc is at most \(C_\rho\epsilon\). Thus the identity scalar phase has vanishing limiting quadratic pressure even when the other three phases vary freely. This is an actual restriction on the four-phase norm, but it does not control its nonzero scalar phases.

For generic complex scalar phase, \(-K^{\rm mid}\) is not the Gram matrix (6), the midpoint source is not a positive real exponential, and (11) has no proved replacement. The fifth-root phase lies outside the shrinking arc in (17). The [paired-core defect](scalar-one-string-paired-core-54.md) identifies a concrete additional observable needed there, together with its surviving angular-pole residues. Neither record supplies the original scalar-charge projection or excludes superquadratic scalar escape at that phase. The interior pressure-capture problem remains unresolved.
