# A fixed-region continuum collar comparison

The one-oscillator result in [harmonic-collar-comparison.md](harmonic-collar-comparison.md) extends to uniform trace-class control of the covariance correction on an entire fixed physical inner interval. It also gives actual fixed-order comparison on each full commuting field or momentum algebra. The full noncommutative Rényi estimate remains unresolved: the missing estimate must align the signed correction with the local reference state's increasingly pure modular modes. Neither a proof of that estimate nor an actual counterexample to sandwiched finiteness is established in this batch.

There is nevertheless a sharper reduction than a mode-count estimate. The relative covariance and its positive lower bound are controlled uniformly, which removes the extensive Gaussian normalization cost. An exact normalized determinant leaves only a spectral-margin and positive-trace condition in the local modular metric. High-precision full-region calculations support a nonzero order window but do not prove the limit.

## Fixed geometry and actual states

Fix $m,\beta,R,\delta>0$, let $I=(-R,R)$, and choose the outer Dirichlet interval $J=(-L,L)$ with $L\geq R+\delta$. The target $\rho$ is the infinite-line thermal state of the massive scalar restricted to the full CCR algebra of $I$. The reference $\sigma$ is the normalized thermal state of the Dirichlet theory on $J$, restricted to the same inner Cauchy data. Both the field and momentum are retained. The two states have the same local commutation relations and the same vacuum singularity in the interior; the reference includes its correlations with the collar.

Write their physical quadrature covariances as

\[
V_\chi=\begin{pmatrix}X_\chi&0\\0&P_\chi\end{pmatrix},
\qquad\chi\in\{\rho,\sigma\},
\]

with vacuum covariance $I/2$ for a unit oscillator. In a lattice regulator use the physical canonical variables of [harmonic-boundary-resolvent.md](harmonic-boundary-resolvent.md), retain every site in $I$, and hold $m,\beta,R,\delta$ fixed while the spacing $a$ decreases. The number of inner modes then grows as $2R/a$. No one-mode lower bound on reference mixing is imposed on this family.

## What the boundary resolvent proves

Set $\nu_n=2\pi n/\beta$ and $\kappa_n=(m^2+\nu_n^2)^{1/2}$. The exact resolvent difference on the inner interval is

\[
D_\kappa(x,y)
=\frac{\cosh(\kappa x)\cosh(\kappa y)}{\kappa(e^{2\kappa L}+1)}
+\frac{\sinh(\kappa x)\sinh(\kappa y)}{\kappa(e^{2\kappa L}-1)}.
\tag{1}
\]

It is positive and has rank at most two. The Matsubara sums give

\[
X_\rho-X_\sigma=\frac1\beta\sum_nD_{\kappa_n}\geq0,
\qquad
P_\sigma-P_\rho=\frac1\beta\sum_n\nu_n^2D_{\kappa_n}\geq0.
\tag{2}
\]

The opposite signs are essential. The full correction is not classical displacement noise added to the reference.

Let $d_L=1-e^{-2mL}$. The elementary trace estimate

\[
\operatorname{Tr}_I D_\kappa
\leq\frac{e^{-2\delta\kappa}}{2d_L\kappa^2}
\tag{3}
\]

controls the ordinary momentum correction. A smooth extension through the collar controls the inverse position-covariance form. Together they prove, for

\[
B=V_\sigma^{-1/2}V_\rho V_\sigma^{-1/2}=I+\mathcal R,
\]

the explicit continuum bound

\[
\boxed{
\|\mathcal R\|_1\leq K_0:=
\frac1{\beta d_L}\sum_{n\in\mathbb Z}
\left[
\frac{2+4/(\delta^2\kappa_n^2)}{\kappa_n}e^{-\delta\kappa_n}
+\frac{\nu_n^2}{m\kappa_n^2}e^{-2\delta\kappa_n}
\right]<\infty.
}
\tag{4}
\]

The companion [resolvent note](harmonic-boundary-resolvent.md) proves the domain assertions, a summable lattice majorant uniform in $a$, and exponential relative singular-value tails

\[
\sum_{j>2(N+1)}s_j(\mathcal R_a)
\leq C\widehat\rho^{-2N},\qquad\widehat\rho>1,
\tag{5}
\]

with constants independent of the number of inner sites and the exterior volume. Its polynomial approximation is performed before applying the inverse covariance forms, avoiding a hidden zero-extension singularity.

There is also a uniform positive lower bound for $B$. Put $K_P=P_\sigma-P_\rho\geq0$. Since $P_\rho\geq mI/2$,

\[
P_\sigma=P_\rho+K_P
\leq\left(1+\frac{2\|K_P\|}{m}\right)P_\rho.
\]

Therefore

\[
\boxed{
B\geq bI,\qquad
b=\left(1+\frac{2U_P}{m}\right)^{-1}>0,
\qquad
U_P\geq\sup\|K_P\|.
}
\tag{6}
\]

In the continuum one may take

\[
U_P=\frac1{2\beta d_L}\sum_n
\frac{\nu_n^2}{\kappa_n^2}e^{-2\delta\kappa_n}.
\tag{7}
\]

For the lattice family, use the corresponding uniform unweighted momentum trace majorant from the resolvent note; the same argument applies because $P_{\rho,a}\geq mI/2$. The position block of $B$ is at least $I$ by (2). Hence (6) does not require uniform lower bounds on the symplectic excesses $\nu_j-1/2$.

These bounds also provide local quasiequivalence. In the reference covariance Hilbert space, the two complex two-point forms are represented by $I+d$ and $B+d$, where $d$ is the fixed self-adjoint symplectic polarizer. Their difference is the trace-class operator $\mathcal R$, their real covariance topologies are equivalent by (4) and (6), and the positive square-root difference is Hilbert–Schmidt by the square-root trace inequality. These are the two conditions of [Araki and Yamagami, *On Quasi-equivalence of Quasifree States of the Canonical Commutation Relations*](https://doi.org/10.2977/prims/1195183576). Thus the comparison concerns normal states on the actual inner CCR algebra. Quasiequivalence alone is not an above-one Rényi estimate.

## Completed comparison on the commuting component

The preceding estimates already prove a full-region result for every finite collection of field measurements, and then for the commuting algebra generated by all inner field smearings. Let

\[
\mathcal R_X=X_\sigma^{-1/2}(X_\rho-X_\sigma)X_\sigma^{-1/2}\geq0.
\]

For $q=1+\epsilon>1$ with $\epsilon\|\mathcal R_X\|<1$, the centered Gaussian likelihood calculation gives

\[
D_q^{\mathrm{cl}}(\rho_\phi\Vert\sigma_\phi)
=-\frac12\operatorname{Tr}\log(I+\mathcal R_X)
-\frac1{2\epsilon}\operatorname{Tr}\log(I-\epsilon\mathcal R_X).
\tag{8}
\]

The linear trace terms cancel. The scalar inequalities
$\log(1+x)\geq x-x^2/2$ and
$-\log(1-y)\leq y+y^2/[2(1-\|y\|)]$
give

\[
\boxed{
D_q^{\mathrm{cl}}(\rho_\phi\Vert\sigma_\phi)
\leq\frac{q\operatorname{Tr}\mathcal R_X^2}
{4(1-\epsilon\|\mathcal R_X\|)}.
}
\tag{9}
\]

For example, if $\operatorname{Tr}\mathcal R_X\leq K_X$ uniformly, every fixed $0<\epsilon<(2K_X)^{-1}$ works uniformly, with a finite bound independent of the number of measured field modes. Formula (8) may be obtained first on finite sets of smearings; the uniform bound and increasing-algebra convergence give the continuum commuting result. This avoids treating the unsmeared field as an $L^2$ random function.

For the momentum algebra, put

\[
\mathcal R_P=P_\sigma^{-1/2}(P_\rho-P_\sigma)P_\sigma^{-1/2}.
\]

Here $-1+b\leq\mathcal R_P\leq0$. The same Gaussian formula has no upper-order domain restriction, since $I-\epsilon\mathcal R_P\geq I$. Taylor's theorem on $[-1+b,0]$ yields, for every fixed $q>1$,

\[
\boxed{
D_q^{\mathrm{cl}}(\rho_\pi\Vert\sigma_\pi)
\leq\frac{q}{4b^2}\operatorname{Tr}\mathcal R_P^2<\infty.
}
\tag{10}
\]

These are statements about two separate commuting subalgebras. The field and momentum cannot be combined into a classical joint measurement to obtain an upper bound on the full quantum divergence. Data processing places the divergences in (9)–(10) below the full one.

## The normalized quantum determinant

For an actual finite symplectic restriction of the two states, let $V_\chi(u)$ denote the covariance of $\chi^u/\operatorname{Tr}\chi^u$. Fix $1<q\leq2$ and put

\[
M_q=V_\sigma(q-1)-V_\sigma(q),\qquad
T_q=M_q^{-1/2}[V_\rho(q)-V_\sigma(q)]M_q^{-1/2}.
\tag{11}
\]

When $I-T_q>0$, the inverse-Gaussian formula gives the exact normalized identity

\[
\boxed{
\operatorname{Tr}\rho^q\sigma^{1-q}
=\frac{\operatorname{Tr}\rho^q}{\operatorname{Tr}\sigma^q}
\det(I-T_q)^{-1/2}.
}
\tag{12}
\]

The matched-reference determinant has been divided out before taking any limit. The [signed Gaussian criterion](signed-gaussian-renyi.md) derives from the primary Gaussian trace formula the dimension-independent estimate

\[
\left|\log\frac{\operatorname{Tr}\rho^q}
{\operatorname{Tr}\sigma^q}\right|
\leq\frac{q}{4b}\|\mathcal R\|_1.
\tag{13}
\]

Thus (4) and (6) close the normalization part of the quantum problem. They do not multiply a fixed one-oscillator constant by a number of modes that tends to infinity.

The remaining sufficient estimate is concrete. For all actual finite CCR restrictions, or for a regulator family with a justified passage to those restrictions, prove at some fixed $q>1$

\[
\boxed{
\lambda_{\max}(T_q)\leq\eta<1,
\qquad
\operatorname{Tr}(T_q)_+\leq L_q<\infty,
}
\tag{14}
\]

uniformly in the ultraviolet cutoff and exterior volume. Equations (12)–(14) would give

\[
\boxed{
\widetilde D_q(\rho\Vert\sigma)
\leq\frac1{q-1}
\left[\frac{qK_0}{4b}+\frac{L_q}{2(1-\eta)}\right].
}
\tag{15}
\]

The passage to the full algebra uses the actual restrictions and [Hiai and Mosonyi, arXiv:2110.07320v2, Theorem 3.1](https://arxiv.org/html/2110.07320#S3.SS1). A formal infinite matrix determinant without (14) is not that passage. Independent species preserve the spectral margin and add the trace budgets, so a one-species proof of (14) would have the desired extensive species scaling.

## Why the modular weight is the remaining problem

In the reference covariance metric, write its polarizer as $d$, with $|d|<1$ on finite modes, and define

\[
f_u(d)=d\coth(u\operatorname{artanh}d),\qquad
m_q(d)=f_{q-1}(d)-f_q(d).
\tag{16}
\]

For a reference Williamson mode with thermal parameter $t$, $|d|=\tanh(t/2)$ and

\[
m_q(d)\sim2e^{-(q-1)t}\quad(t\to\infty).
\tag{17}
\]

This is the inverse weight in (11). The local reference's smallest mixing margins vanish extremely fast as the full inner region is resolved. Singular-value decay of $\mathcal R$ without information on its eigenvectors does not control multiplication by $m_q(d)^{-1/2}$.

One useful sufficient domain test from the signed criterion is

\[
\mathcal R\leq\zeta\,[f_{q-1}(d)-I],\qquad\zeta<1.
\tag{18}
\]

It gives a uniform spectral margin in (14), including under actual finite symplectic compression. It still does not give the positive trace bound: the crude domain estimate contains a multiple of the identity. A successful proof must retain trace cancellation when passing from the raw covariance to its normalized power.

The generic modular nuclearity result does not remove this requirement. [Lechner and Sanders, arXiv:1511.09027, Proposition 5.3 and Corollary 5.5](https://arxiv.org/html/1511.09027#S5.SS1) relate local modular nuclearity to positive powers of the purity-gap operator $1-d^2$ on nested spatial supports. The needed comparison instead multiplies a particular boundary perturbation by inverse fractional powers. The cited theorem does not provide that inverse-domain estimate. A promising precise target is a form or factorization estimate placing the actual boundary profiles in a positive fractional local-gap range, together with a trace estimate for their powered-covariance contribution.

## Diagnostics and excluded shortcuts

The [arbitrary-precision spectrum calculation](harmonic-region-spectrum.md) uses $m=R=1$, $\beta=4$, and a physical collar approaching $\delta=1/4$. It retains every inner oscillator:

| Inner modes | Lattice spacing | $D_{1.25}^{\mathrm P}$ | Smallest eigenvalue of $I-T_{1.25}$ |
| ---: | ---: | ---: | ---: |
| 9 | $1/4$ | 0.127481 | 0.858042 |
| 17 | $1/8$ | 0.202808 | 0.815825 |
| 33 | $1/16$ | 0.267251 | 0.782308 |
| 65 | $1/32$ | 0.312072 | 0.762262 |

The 65-mode reference has a smallest symplectic excess of order $10^{-108}$, so ordinary floating-point clipping would change the question. The calculations used up to 240 decimal digits. They are not interval-certified bounds, and four lattice spacings do not prove (14).

Two proposed bypasses fail for the actual geometry.

* A common block-diagonal pure covariance below both states would require $X_\sigma\geq(4P_\rho)^{-1}$. The high-precision matrices violate this condition by a macroscopic margin. Thus one cannot generally turn the full comparison into two positive classical displacement mixtures of one common pure state.
* The actual rank-one boundary profile $\cosh(mx)$ cannot lie in the range of compressed positive Dirichlet heat at any positive time. Such a heat-range function extends analytically through $J$ and vanishes at the Dirichlet walls, whereas the unique analytic continuation of $\cosh(mx)$ does not vanish there. [dirichlet-heat-margin-obstruction.md](dirichlet-heat-margin-obstruction.md) combines this observation with Douglas factorization to rule out domination of the boundary correction by compressed global Dirichlet heat. The local modular mixing cannot be replaced by that global heat margin.

At $q=1.5$, the Petz sufficient covariance condition fails in the tested matrices, while the sandwiched sufficient covariance condition still holds. The primary inverse-Gaussian theorem states its covariance test as sufficient, and a Petz failure would in any event not imply divergence of the smaller sandwiched quantity. No actual full-region collar counterexample follows from these tests.

## Relation to a massless field in three spatial dimensions

The proof above uses $m>0$: it bounds inverse momentum covariance by $2/m$ and controls the zero Matsubara mode through $\kappa_0=m$. The massless one-dimensional scalar field has a separate infrared obstruction for unrestricted field smearings. Sending $m$ to zero in these bounds is therefore not a valid route to the four-dimensional conformal scalar.

In three spatial dimensions, the local massless thermal field covariance is infrared finite: its low-momentum integrand contains $d^3k\,n_\beta(|k|)/|k|$, which is locally integrable. Thus the one-dimensional infrared loss does not establish an obstruction in the problem's dimension. A three-dimensional positive collar also moves the boundary-induced singularities away from the inner region, but its boundary resolvent is no longer rank two; angular and boundary modes must be estimated with their multiplicities. Most importantly, the modular-weighted condition analogous to (14) remains necessary for this determinant route.

The existing [free local thermal-versus-vacuum theorem](free-local-renyi-upper.md) concerns the actual Minkowski vacuum reference, whose ball modular flow is geometric. It does not identify the modular operator of a finite Dirichlet-collar thermal reference. No transfer to that different reference, to a massless three-dimensional full collar, or to interacting SYM is asserted here.

The current result is a full-region normalization and covariance theorem, completed commuting-component comparison, and a precise unresolved quantum modular estimate with supporting numerical evidence. All new derivations remain subject to independent mathematical review.
