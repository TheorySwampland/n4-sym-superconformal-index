# Exact index zero count as an entropy falsification mechanism

Date: 2026-10-23. This batch reread the [entry](../ENTRY.md) in full and retains the [specified all-rank signed coefficient window](../input/81-n4-sym-index-dressed-entropy.md). The new mechanism is a zero count of the full holomorphic index, rather than a selected saddle or another reconstruction from canonical data.

The result is an explicit one-variable disk on which quadratic zero growth would disprove the proposed coefficient equality at a fixed interior charge. It also proves that subquadratic zero growth on every compact subdisk is equivalent to zero upper pressure throughout that disk. No required quadratic zero count is established here, so the original question remains unresolved.

## Open spin wedge

The sharp geometric inequality in [spin-pressure-wedge-30.md](spin-pressure-wedge-30.md) is

\[
S(\alpha)\leq\tau_*\min(U,U+3v),\qquad
\tau_*=\pi\sqrt{2/\sqrt3-1},\quad
U=\alpha_1+\alpha_2+\alpha_3,\quad v=\alpha_4,
\tag{1}
\]

where \(S=\widehat s_{\rm dress}\). Its zero-pressure implication extends immediately to independent scalar costs. If

\[
\beta_i>\tau_*\ (i=1,2,3),\qquad
\beta_4>0,\qquad
\beta_1+\beta_2+\beta_3-\beta_4>0,
\tag{2}
\]

then

\[
S(\alpha)\leq\beta\cdot\alpha\qquad(\alpha\in C).
\tag{3}
\]

For \(v\geq0\), use \(\alpha_i\geq0\) and the first term of (1). For \(v\leq0\), use \(\alpha_i+v\geq0\) and

\[
\beta\cdot\alpha
=\sum_{i=1}^3\beta_i(\alpha_i+v)
 +(\beta_1+\beta_2+\beta_3-\beta_4)(-v).
\]

Thus (2) is an open four-dimensional set of convergent radii with gravitational pressure zero. The exact support-facet zero-rate theorem from [macdonald-cycle.md](macdonald-cycle.md), the uniform absolute-coefficient tail bound, and finite compact charge covers imply the following consequence of the proposed universal equality:

\[
\lim_{N\to\infty}\frac1{N^2}
\log\sum_a|c_N(a)|e^{-\beta\cdot a}=0
\qquad\text{at every fixed \(\beta\) satisfying (2).}
\tag{4}
\]

This is the same justified local-to-global passage as in the spin-wedge note, now with independent scalar costs. The already-signed coefficients remain inside the absolute values. Equation (4) is used only as a necessary consequence of the target, not assumed as a theorem about the index.

## An explicit holomorphic disk

Choose positive constants \(R_i<e^{-\tau_*}\) and a fixed complex number \(p\) such that

\[
R_1R_2R_3<|p|<1.
\tag{5}
\]

Define the exact full-index restriction

\[
g_N(w)=\mathcal I_N(R_1w,R_2w,R_3w,p),\qquad |w|<1,
\tag{6}
\]

so its other angular fugacity is

\[
q(w)=R_1R_2R_3w^3/p.
\]

Every nonzero point of this disk lies in the geometric zero-pressure wedge (2):

\[
\beta_i(w)=-\log R_i-\log|w|>\tau_*,\qquad
\beta_4=-\log|p|>0,
\]

and \(-\log|q(w)|>0\). The origin is a regular analytic limit of the exact integral, although it is not a finite chemical-potential point.

For every \(r<1\), the letter functions on \(|w|\leq r\) decay exponentially with Adams degree, uniformly in \(w\). Therefore the original integral gives the unconditional bound

\[
\max_{|w|\leq r}|g_N(w)|\leq \exp\{(N^2-1)M_r\},\qquad M_r<\infty.
\tag{7}
\]

For example, one may take \(M_r=\sum_{m\geq1}\sup_{|w|\leq r}|f(w^m)|/m\), where the notation means the physical Adams operation on all fugacities in (6). This establishes local holomorphy and an order-\(N^2\) upper bound before any asymptotic saddle analysis.

At the center,

\[
f_m(0)=-\frac{p^m}{1-p^m},\qquad
\Re f_m(0)<\frac12.
\tag{8}
\]

The inequality follows from \(\Re(1/(1-z))>1/2\) for \(|z|<1\). Exponential decay makes the strict confinement criterion stable on a sufficiently small complex neighborhood of \(w=0\). The exact moment and uniform-integrability argument in [one-nome-bethe-cancellation-30.md](one-nome-bethe-cancellation-30.md) therefore gives locally uniform convergence

\[
g_N(w)\longrightarrow
g_\infty(w)=\exp\left(-\sum_{m\geq1}\frac{f_m(w)}m\right)
\prod_{m\geq1}(1-f_m(w))^{-1}\ne0
\tag{9}
\]

on that neighborhood. The convergence is locally uniform because the same exponential-moment bound is uniform on a sufficiently small closed disk; alternatively, local boundedness and pointwise convergence give the holomorphic normal-family conclusion.

At \(w=0\), the two products cancel:

\[
\exp\left(\sum_{m\geq1}\frac{p^m}{m(1-p^m)}\right)
=\prod_{k\geq1}(1-p^k)^{-1},\qquad
\prod_{m\geq1}(1-f_m(0))^{-1}=\prod_{m\geq1}(1-p^m).
\]

In particular,

\[
\boxed{g_N(0)\longrightarrow1,\qquad
N^{-2}\log|g_N(w)|\longrightarrow0
\text{ uniformly on a center neighborhood}.}
\tag{10}
\]

The off-center limit in (9) is not generally the constant one. No exact finite-rank formula for \(g_N(0)\) is needed.

## Quadratic zero count forces a fixed-charge violation

Let \(\nu_N(r)\) count the zeros of the full function \(g_N\) in \(|w|\leq r\), with multiplicity. For any \(0<r_0<r_1<1\), Jensen's formula and (10) imply

\[
\log\max_{|w|=r_1}|g_N(w)|
\geq \log|g_N(0)|+\nu_N(r_0)\log\frac{r_1}{r_0}.
\tag{11}
\]

One may initially choose \(r_1\) avoiding zeros on the contour; continuity gives the inequality at any desired radius. Hence

\[
\boxed{
\limsup_N\frac{\nu_N(r_0)}{N^2}=\delta>0
\quad\Longrightarrow\quad
\limsup_N\frac1{N^2}\log\max_{|w|=r_1}|g_N(w)|
\geq\delta\log\frac{r_1}{r_0}>0.
}
\tag{12}
\]

Every point on the outer circle has the same admissible radii

\[
\beta_i=-\log(R_i r_1),\qquad\beta_4=-\log|p|.
\]

The circle is a subset of that fixed four-fugacity torus, so

\[
\max_{|w|=r_1}|g_N(w)|
\leq\sum_a|c_N(a)|e^{-\beta\cdot a}.
\tag{13}
\]

Equations (12) and (13) directly contradict the necessary condition (4). This is a lower bound on the full signed index, obtained topologically; it does not take the modulus before gauge integration.

The contradiction also produces a fixed intensive-charge witness, rather than only a moving charge sequence. Put \(c=\delta\log(r_1/r_0)>0\), reducing \(c\) slightly if desired. The absolute-coefficient tail estimate at \(\beta/2\) allows restriction to \(h(a)\leq RN^2\) with an exponentially negligible error. This truncated region has only \(O(N^8)\) lattice points. Along a subsequence realizing (12), choose a coefficient whose weighted magnitude is at least \(\exp\{N^2(c-o(1))\}\). Pass to a further subsequence on which \(a_N/N^2\to\alpha_*\). The definition of every fixed window then gives

\[
s_+(\alpha_*)\geq\beta\cdot\alpha_*+c
\geq S(\alpha_*)+c.
\tag{14}
\]

The existing zero-rate theorem on every support facet rules out \(\alpha_*\in\partial C\). Therefore \(\alpha_*\in\mathscr D\). This construction respects the order of limits in the question: every fixed window around \(\alpha_*\) contains the selected coefficients for all sufficiently large ranks in that subsequence. A positive limsup zero density is sufficient; no all-rank zero-count limit is required for a counterexample.

## Zero density and pressure are equivalent on this disk

The zero count is not merely a one-way sufficient test. For this family,

\[
\boxed{
\nu_N(r)=o(N^2)\text{ for every }r<1
\quad\Longleftrightarrow\quad
\limsup_N\frac1{N^2}\log\max_{|w|\leq r}|g_N(w)|=0
\text{ for every }r<1.
}
\tag{15}
\]

The right side is bounded below by zero because \(g_N(0)\to1\). Its implication to the left follows immediately from (11), using a larger outer radius.

Here is a direct proof of the converse that also explains why the stable center neighborhood matters. Set \(n=N^2\), fix \(r<R<1\), and choose \(R\) avoiding zeros of all the countably many \(g_N\) on its boundary. Let \(B_N\) be the finite disk Blaschke product containing exactly the zeros in \(|w|<R\):

\[
B_N(w)=\prod_{|a_{j,N}|<R}
\frac{R(w-a_{j,N})}{R^2-\overline{a_{j,N}}w},
\]

up to irrelevant constant unit phases. Then \(|B_N|=1\) on \(|w|=R\), \(|B_N|\leq1\) inside, and \(h_N=g_N/B_N\) is holomorphic and zero-free on \(|w|<R\). Thus

\[
u_N(w)=n^{-1}\log|h_N(w)|
\]

is harmonic and bounded above by the fixed constant \(M_R\), by (7) and the maximum principle.

By (9), all sufficiently large \(N\) have no zeros in some fixed center disk \(|w|<\rho\). On \(|w|\leq\rho/2\), each Blaschke factor belonging to a zero with \(|a_{j,N}|\geq\rho\) has modulus at least

\[
\frac{\rho/2}{R+\rho/2}>0.
\]

Consequently \(\log|B_N|/n\to0\) uniformly there when \(\nu_N(R)=o(n)\). Equation (10) gives \(u_N\to0\) on this center disk. Harnack's inequality applied to the positive harmonic functions \(M_R+1-u_N\) makes \(u_N\) locally bounded on the whole disk. Harmonic compactness and unique continuation then imply \(u_N\to0\) uniformly on every compact subset: every subsequential harmonic limit vanishes on the center disk, hence everywhere. Finally,

\[
n^{-1}\log|g_N|=u_N+n^{-1}\log|B_N|\leq u_N
\]

proves the required upper pressure bound on \(|w|\leq r\).

Thus positive full-index pressure anywhere on (6) necessarily creates order-\(N^2\) Lee–Yang zeros on some compact subdisk. Conversely, an order-\(N^2\) zero count forces positive pressure and, by (14), a fixed-charge violation of the conjecture. The harmonic part of a zero-free holomorphic family cannot hide an extensive contribution here, because its normalized logarithm already vanishes on an open center neighborhood.

This equivalence would be false with only the condition \(g_N(0)=1\): the zero-free family \(e^{N^2w}\) has positive pressure. The proved complex neighborhood in (10), rather than one normalization value, is essential.

## Concrete contour and finite-rank certificate

The disk can contain the spin-wedge modulus-instability point without leaving the wedge. Take

\[
R_1=R_2=R_3=e^{-31/25},\qquad
r_*=e^{-5/4},\qquad \epsilon=10^{-3},
\]

\[
A_* =\frac{1-3r_*^2-3r_*^4+r_*^6}{1+r_*^6},\qquad
B_* =\frac{3r_*(1-r_*^4)}{1+r_*^6},\qquad
k=2A_*/B_*,\qquad p=e^{-\epsilon(1+ik)}.
\tag{16}
\]

Then \(31/25=1.24>\tau_*=1.2356508869\ldots\),

\[
R_i=0.2893842179\ldots,\qquad
k=1.7197246022\ldots,\qquad
\sup_{|w|<1}|q(w)|=e^{-3.719}=0.0242582139\ldots.
\]

The point \(x_1=x_2=x_3=ir_*\) occurs at \(w=i e^{-1/100}\), of modulus \(0.9900498337\ldots\). No signed growth at this point is claimed. As one concrete zero-count target, set

\[
r_0=e^{-1/200},\qquad r_1=e^{-1/400}.
\]

If \(\limsup\nu_N(r_0)/N^2=\delta>0\), the resulting entropy gap in (14) can be taken arbitrarily close to \(\delta/400\).

The count itself has the argument-principle form

\[
\nu_N(r)=\frac1{2\pi i}\oint_{|w|=r}\frac{g_N'(w)}{g_N(w)}\,dw,
\tag{17}
\]

whenever the contour contains no zero. This requires the complete index, not the Cartan prefactor or one saddle summand. A finite-rank winding estimate alone does not establish a nonzero limiting zero density.

For a rigorous numerical count one may instead use a Taylor polynomial \(P_{N,K}\) and Rouché's theorem. If \(r<\rho<1\), Cauchy's estimate and (7) give the explicit tail bound

\[
\max_{|w|=r}|g_N(w)-P_{N,K}(w)|
\leq
e^{(N^2-1)M_\rho}
\frac{(r/\rho)^{K+1}}{1-r/\rho}.
\tag{18}
\]

A certified lower bound for \(|P_{N,K}|\) on the contour larger than (18) transfers its root count to the exact index. In principle a truncation \(K=O(N^2)\) can make (18) exponentially small; the needed constant depends on the fixed radii and can be large. This is a concrete exact-coefficient/contour program, not a claim that its required rank-asymptotic root count is presently available.

## Status

The useful new reduction is topological: on an explicit disk entirely inside the predicted confinement wedge, the full signed pressure is zero exactly when compact zero counts are subquadratic. A quadratic zero count would yield a strict entropy mismatch at a fixed interior charge through (14). This circumvents the need to select and sum individual large-rank saddles for the final implication, while retaining their cancellations in the zeros of the complete index.

The missing theorem is a quadratic lower bound or a subquadratic upper bound for these exact zero counts. Current elliptic and torsion explorations have not produced the former; zeros of a rank-\(O(N)\) Cartan prefactor would not suffice. The original universal coefficient equality is not decided by this batch.
