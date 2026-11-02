# Caloron residue weight

## Measure result

Restoring the standard one-instanton measure and the complete fixed-modulus fermion partition factor leaves a square-root rank prefactor. In the collective-coordinate convention of the preceding caloron notes, define

\[
x=\frac{\pi\rho}{\beta},\qquad y=x^2,
\qquad
K_N=\frac{20\pi^{27/2}}9
\frac{\Gamma(N-\tfrac12)}{\Gamma(N-1)}.
\tag{1}
\]

For one caloron of positive topological charge, the leading Gaussian weight, before an insertion or the thermal normalization subtraction, is

\[
\boxed{
d\mathcal W_N
=e^{-8\pi^2/g_{\rm YM}^2+i\theta_{\rm YM}}
K_N\,\rho^{11}\beta^{-16}\,d^4a\,d\rho\,
\frac{e^{4[B_a(x)-B_p(x)]}}
{(1+y/2)^4(1+2y)^4}
e^{-N\mathfrak F(y)},
\qquad
\mathfrak F(y)=4y-2\log(1+2y).
}
\tag{2}
\]

The functions $B_a,B_p$ are the rank-independent determinant functions in [caloron-determinant.md](caloron-determinant.md). For real $y\geq0$, the logarithm in (2) is real. At integer rank, the combination $(1+2y)^{-4}e^{-N\mathfrak F(y)}=e^{-4Ny}(1+2y)^{2N-4}$ is single-valued; a logarithm branch used in a saddle analysis does not create an additional physical branch of this factor.

All explicit powers of $g_{\rm YM}$ cancel between the physical measure and the saturated fermion partition factor. The classical instanton exponential remains. The formula uses the established thermal quartic action, the one-loop nonzero-mode determinant and the zero-mode Gram factors. It is not an exact finite-coupling Gibbs measure. In particular, it does not give a uniform semiclassical remainder along $g_{\rm YM}^2=N^{-1/2}$, where the 't Hooft coupling increases.

## Physical one-instanton normalization

[Dorey et al., hep-th/9901128v3, equations (4.4)–(4.5)](https://arxiv.org/pdf/hep-th/9901128) gives the physical measure after the global gauge orientation has been integrated. Combining the two equations gives

\[
\boxed{
d\mu_{1,0}
=\frac{2^{-34}\pi^{-4N-2}g_{\rm YM}^{4N}}
{(N-1)!(N-2)!}
\rho^{4N-13}\,d^4a\,d\rho\,
d^{16}\zeta\,d^{8(N-2)}\nu.
}
\tag{3}
\]

Here $d^{16}\zeta$ denotes the eight $\xi$ and eight $\bar\eta$ coordinates, with $\mathcal M'=4\xi$ and $\mu_{\rm core}=4\rho\bar\eta$ as in the source's equation (4.3). The barred orientation variables are included in $d^{8(N-2)}\nu$. The source's fermion-integration convention is retained, including the convention comment in its footnote following equation (4.5). The numerical constant in (3) should not be combined with a measure using a differently normalized Weyl or collective-coordinate basis.

The zero-temperature spectator integral, without integrating the core variables, gives

\[
d\mu_{1,0}\,Z_\nu(a_\nu(0))
=\frac{2^{-2N-31}\pi^{-10}g_{\rm YM}^8(2N-2)!}
{(N-1)!(N-2)!}
\frac{d^4a\,d\rho}{\rho^5}\,d^{16}\zeta.
\tag{4}
\]

This also follows directly from the source's equations (5.2)–(5.3), after its $S^5$ integration. Thus the factorial and overall powers in (3) are consistent with the independently displayed gauge-invariant one-instanton formula.

## Saturation factor

The preceding calculations fix

\[
Z_{\rm core}=1\,474\,560\,a_c^4,
\qquad
Z_\nu=\frac{(2N-2)!}{2}\,a_\nu^{2N-4},
\tag{5}
\]

where

\[
a_c=-\frac{32\pi^6}{3g_{\rm YM}^2}\frac{\rho^4}{\beta^4},
\qquad
a_\nu=\frac{\pi^2}{2g_{\rm YM}^2\rho^2}(1+2y).
\tag{6}
\]

The core coefficient includes the exponential factor $1/4!$; the spectator coefficient includes the corresponding exponential factorial through the exact moment formula. Neither factorial is to be inserted a second time. Their derivations are in [caloron-lifting.md](caloron-lifting.md) and [caloron-rank-moment.md](caloron-rank-moment.md).

Multiplying (3), (5) and (6) gives

\[
d\mu_{1,0}\,Z_{\rm core}Z_\nu
=K_N\rho^{11}\beta^{-16}(1+2y)^{2N-4}\,d^4a\,d\rho,
\tag{7}
\]

because the coupling powers are $g^{4N}g^{-8}g^{-4N+8}=1$ and the size powers are $\rho^{4N-13}\rho^{16}\rho^{-4N+8}=\rho^{11}$. Explicitly,

\[
\begin{aligned}
K_N
&=\frac{5\pi^{14}}9\,2^{4-2N}
\frac{(2N-2)!}{(N-1)!(N-2)!}\\
&=\frac{20\pi^{27/2}}9
\frac{\Gamma(N-\tfrac12)}{\Gamma(N-1)}.
\end{aligned}
\tag{8}
\]

The equality is the duplication identity for the Gamma function. Stirling expansion gives

\[
\boxed{
K_N=\frac{20\pi^{27/2}}9\sqrt N
\left[1-\frac5{8N}+O(N^{-2})\right].
}
\tag{9}
\]

Thus no factorial exponential or $N^{O(N)}$ factor remains outside the explicit size weight.

## Core Gram factor

The spectator Jacobian ratios are one by [caloron-gram.md](caloron-gram.md). The remaining finite core block can be computed in the same ADHM coordinates by the periodic Corrigan overlap, including its antiperiodic replica version: [Kraan, hep-th/9811179, equations (48), (59), and (67)](https://arxiv.org/pdf/hep-th/9811179), and [García Pérez et al., 0905.0645, equations (7.3) and (7.6)](https://arxiv.org/pdf/0905.0645).

For one Weyl flavor, the diagonal $4s_i\xi$ data and off-diagonal $\bar\eta$ data have no cross term in the trace per cell. The latter add

\[
16\rho^4\sum_{n\ne0}
\frac{[1-(-1)^n]^2}{n^2\beta^2}
=\frac{16\pi^2\rho^4}{\beta^2}
\tag{10}
\]

to the zero-temperature $\bar\eta$ norm coefficient $32\rho^2$. Overall common overlap normalizations cancel in the ratio. The two superconformal-type components therefore acquire the Gram factor

\[
v_\rho=1+\frac{\pi^2\rho^2}{2\beta^2}=1+\frac y2,
\tag{11}
\]

while the two supersymmetry-type components retain their norm. As a check using an explicit caloron basis, [0807.2285, equations (36)–(38)](https://arxiv.org/pdf/0807.2285), at Harrington–Shepard holonomy, has a two-CP-pair Gram determinant proportional to $1+\pi^2\rho^2/2$ for period one.

If a two-component Grassmann basis has common norm ratio $v_\rho$, conversion from orthonormal coefficients contributes $v_\rho^{-1}$ to its Berezin measure. Four Weyl species consequently give

\[
J_{{\rm F},{\rm core}}(\rho,\beta)/J_{{\rm F},{\rm core}}(\rho,\infty)
=v_\rho^{-4}.
\tag{12}
\]

The periodic bosonic core metric has ratio one. Its translation variation is constant diagonal lower ADHM data, while its size and global $SU(2)$ variations are constant upper data. They satisfy the linearized constraint and horizontal condition; for the orientation variation the required spin trace vanishes. Their periodic Corrigan norm per cell is the same weighted norm as for the isolated instanton. Hence there is no compensating bosonic factor in (12). The temporal position is integrated over one period rather than over the real line, as already represented by $d^4a$ in (2).

Combining (7), (12) and the exact one-loop nonzero-mode factor $\exp\{4(B_a-B_p)-4Ny\}$ proves (2).

## Dimensionless weight

Set $A=a/\beta$ and $y=\pi^2\rho^2/\beta^2$. Since $\rho^{11}d\rho=\beta^{12}y^5dy/(2\pi^{12})$, the measure becomes

\[
\boxed{
d\mathcal W_N
=e^{-8\pi^2/g_{\rm YM}^2+i\theta_{\rm YM}}
\mathcal M_N(y)e^{-N\mathfrak F(y)}\,d^4A\,dy,
}
\tag{13}
\]

with

\[
\boxed{
\mathcal M_N(y)
=\frac{10\pi^{3/2}}9
\frac{\Gamma(N-\tfrac12)}{\Gamma(N-1)}
\frac{y^5\exp\{4[B_a(\sqrt y)-B_p(\sqrt y)]\}}
{(1+y/2)^4(1+2y)^4}.
}
\tag{14}
\]

The determinant functions in (14) have a holomorphic continuation to the slit $y$-plane. In the integral representation of [1406.6911v2, equation (36)](https://arxiv.org/pdf/1406.6911), the size dependence enters through $\Pi=1+yf$, with $f>0$ on the real thermal cylinder and the remaining kernel independent of $y$. On any compact subset of $\mathbb C\setminus(-\infty,0]$, $|1+yf|\geq c_K(1+f)$. The core integrand is bounded by $O(|u|^{-2})$ in four dimensions and its large-spatial-distance behavior by $O(r^{-7})$, so these estimates also justify parameter differentiation. Thus $B_a(\sqrt y)-B_p(\sqrt y)$ is holomorphic there, and its exponential is nonzero. The paired endpoint has $\operatorname{Im}y_0>0$. The rational factors in (14) are also finite and nonzero there. The separate collective-coordinate cycle is not fixed by this analyticity argument.

The normalized charged insertion coefficient in [caloron-wick-pole.md](caloron-wick-pole.md) is proportional to $N/[(N+2)(N^2-1)]$. Restoring (1) therefore changes its algebraic rank factor to

\[
\frac{\Gamma(N-\tfrac12)}{\Gamma(N-1)}
\frac{N}{(N+2)(N^2-1)}=N^{-3/2}[1+O(N^{-1})].
\tag{15}
\]

This is the coefficient before the normal derivatives considered below. The anti-caloron sector and the two charged orderings of the Hermitian probe have not been silently included in the one-caloron weight (2).

## Joint rank and pole grading

The lower Laurent coefficients cannot be estimated independently of their orientation degree. After restoring the common factor (2), use normalized core and spectator Grassmann moments for the insertion. Let $r\in\{0,1,2,3\}$ be the number of scalar contractions. A surviving monomial has $4j$ external core coordinates and $4k$ external spectator coordinates, where

\[
j+k=3-r.
\tag{16}
\]

The normalized core moment is a fixed coefficient times $a_c^{-j}$. The spectator moment has rank degree at most $k$ and a factor $a_\nu^{-k}$, by [caloron-rank-moment.md](caloron-rank-moment.md). Its exact coefficient is a polynomial in $N-2$ of degree at most $k$; the bound and the same-degree bounds for any fixed number of moduli derivatives hold on compact sets away from $a_c a_\nu=0$.

The canonical profile/contraction conversion supplies $g^{2r-6}$. Since $a_c,a_\nu\propto g^{-2}$, equation (16) gives

\[
g^{2r-6}a_c^{-j}a_\nu^{-k}
\propto g^{2r-6+2j+2k}=1.
\tag{17}
\]

This cancellation holds term by term before choosing a rank-dependent coupling. In particular, $g^2=N^{-1/2}$ supplies no extra algebraic rank factor to this leading insertion. It does not make higher-loop errors uniform in the growing 't Hooft coupling.

The squared vacuum normalization is $\nu_N^2=O(N^{-3})$. Write $\ell$ for the number of explicit spectator identity loops left by color contraction, including any inverse powers of $N$ from traceless projectors. A coefficient therefore has rank degree at most

\[
k+\ell-3.
\tag{18}
\]

Here the color-loop bounds are obtained before estimating the orientation moments:

* For $r=0$, every spectator matrix is a $\nu\bar\nu$ dyad. Each closed chain is reduced to a product of the flavor matrices $Q^{AB}=\sum_u\bar\nu_u^A\nu_u^B$; no identity spectator loop remains, so $\ell=0$.
* For $r=1$, ordinary completeness gives $\sum_a\operatorname{tr}(H^2T^a)\operatorname{tr}(K^2T^a)=\tfrac12[\operatorname{tr}(H^2K^2)-N^{-1}\operatorname{tr}H^2\operatorname{tr}K^2]$. Every color face is marked by remaining profiles. A marked spectator chain reduces to $Q$; a core projector has fixed rank two. The nonfree triplet propagator has only core support, and the nonfree doublet propagator closes spectator endpoints already attached to dyads. Thus $\ell=0$ for the actual kernel, not just its free part.
* For $r=2$, there are at most two cross-ribbon color faces, and at least one is marked by a remaining profile. Hence at most one unmarked spectator identity loop remains: $\ell\leq1$. The one-trace-projector term reduces to a multiple of $\operatorname{tr}(HK)/N$, while the two-projector term vanishes by tracelessness; neither can evade this count.
* For $r=3$, no profiles remain, and at most three identity faces occur: $\ell\leq3$. The free contraction $d^{abc}d^{abc}=O(N^3)$ realizes this maximal degree.

These statements can also be implemented by repeated fundamental completeness. The $-\delta_{ij}\delta_{kl}/N$ part of the traceless propagator can split a color face, but its explicit $1/N$ compensates the possible extra loop. It cannot increase the bounds above. The embedded triplet and doublet projectors only restrict free spectator sums. There is no spectator identity term in a scalar profile: its spectator block is a dyad matrix $Y$, not a multiple of the unrestricted identity. Its trace and products are therefore covered by the $Q$-moment theorem, rather than counted again as free color loops.

For $r=0$, each profile component with $n_\nu$ spectator coordinates has endpoint pole weight $2-n_\nu/2$. Consequently the two cubics with total spectator degree $4k$ have total pole order at most $12-2k$. The $k=0$ cubic vanishes because a pure embedded-$SU(2)$ cubic trace is zero. For $r>0$, the actual color-dependent profile/propagator weights give the maximal orders $8,6,4$ derived in [caloron-wick-pole.md](caloron-wick-pole.md).

If a joint Laurent term is $A_{pq,N}\Pi_x^{-p}\Pi_y^{-q}$, its transverse torus residue takes at most $p+q-2$ derivatives of the exponential. This gives the following combined grading before the common $\sqrt N$ measure factor:

| Wick/profile term | Coefficient rank degree | Total pole order | Residue rank degree |
| --- | ---: | ---: | ---: |
| $r=0,k=1$, highest joint pole | $-2$ | $10$ | $6$ |
| Lower Laurent coefficients with $r=0,k=1$ | $\leq-2$ | $\leq9$ | $\leq5$ |
| $r=0,k=2$ | $\leq-1$ | $\leq8$ | $\leq5$ |
| $r=0,k=3$ | $\leq0$ | $\leq6$ | $\leq4$ |
| $r=1$ | $\leq-1$ | $\leq8$ | $\leq5$ |
| $r=2$ | $\leq-1$ | $\leq6$ | $\leq3$ |
| $r=3$ | $\leq0$ | $\leq4$ | $\leq2$ |

Thus the potentially dangerous mechanism in which a lower pole acquires an additional power of rank does not tie the leading degree. In particular, a $(4,5)$ Laurent term cannot use the $k=2$ spectator moment: that moment already lowers the total pole order to at most eight. Jets of the highest coefficient itself have the same rank degree and lose at least one exponential derivative. These facts exclude cancellation of the leading local $N^6$ transverse-residue coefficient by the other Laurent or Wick terms.

## Local normal coefficient

This leading coefficient can be obtained without the unknown off-axis numerator jets. Use dimensionless temporal center $u=a_0/\beta$, external separation $z=\tau/\beta$, and $y=\pi^2\rho^2/\beta^2$. On the spatial axis,

\[
\Pi_x=1+y\csc^2[\pi(z-u)],
\qquad
\Pi_y=1+y\csc^2(\pi u).
\tag{19}
\]

At the paired point put

\[
u_0=z/2,\quad c=\cos(\pi z),\quad
y_0=(c-1)/2,\quad h=\csc^2(\pi z/2).
\]

The normal-coordinate Jacobian and inverse derivatives are

\[
J=\det\frac{\partial(\Pi_x,\Pi_y)}{\partial(u,y)}
=4\pi y_0h^2\cot(\pi z/2),
\qquad
\frac{\partial y}{\partial\Pi_x}
=\frac{\partial y}{\partial\Pi_y}=\frac1{2h}.
\tag{20}
\]

These are nonzero and regular at $z_b$. Furthermore

\[
\mathfrak F'(y_0)=\frac{4(c-1)}c,
\qquad
\frac{\mathfrak F'(y_0)}{2h}
=-\frac{(c-1)^2}{c}\ne0.
\tag{21}
\]

Let $Q_N(u,y)$ be the regular numerator, including any common analytic multiplier, with its $(5,5)$ coefficient fixed by $\mathcal P_{N,+-}$ from the Wick-pole note. With the convention that the normalized two-dimensional residue is $(2\pi i)^{-2}\oint du\oint dy$, its leading term is

\[
\boxed{
\operatorname{Res}_{\Pi_x=\Pi_y=0}
\frac{Q_Ne^{-N\mathfrak F(y)}\,du\,dy}
{\Pi_x^5\Pi_y^5}
=\frac{N^8}{(4!)^2}
\frac{Q_N(u_0,y_0)}{J}
\frac{(c-1)^{16}}{c^8}
e^{-N\mathfrak F(y_0)}
\bigl[1+O(N^{-1})\bigr].
}
\tag{22}
\]

The leading term comes from putting all eight derivatives on the exponential and selecting first derivatives of its exponent. Every numerator jet or higher derivative of the exponent lowers the power of $N$. The rank table ensures that summing the complete leading Gaussian insertion does not restore that lost power. Formula (22) concerns the local normal residue; it does not assert that this torus occurs with nonzero coefficient in the continued physical integration cycle.

For comparison with a normalized angular center variable $\theta=2\pi u$, put $q=-i\sin(\pi z)$. Removing the $(2\pi i)^{-2}$ residue normalization, (22) gives the local oriented jump factor

\[
-\frac{\pi i}{1152q}\,
\frac{(1-c)^{18}}{c^8}
N^8 Q_N(u_0,y_0)e^{-N\mathfrak F(y_0)}
\bigl[1+O(N^{-1})\bigr],
\tag{23}
\]

up to reversal of the torus orientation. This matches using $d\theta/(2\pi)=du$.

## Radial conversion and remaining contour scope

Let $a=2\pi|\mathbf A|$ and $\theta=2\pi A_0$. Integrating the spatial directions gives

\[
d^4A=\frac{a^2\,da}{2\pi^2}\frac{d\theta}{2\pi}.
\tag{24}
\]

Thus the common multiplier used with $a^2da\,d\theta/(2\pi)\,dy$ is $\mathcal M_N(y)/(2\pi^2)$. Its factorial part is exactly $[5/(9\sqrt\pi)]\Gamma(N-1/2)/\Gamma(N-1)$. If the inherited cycle contains the nondegenerate radial saddle treated in the contour analysis, its $a^2da$ integral contributes $N^{-3/2}$. The actual highest-pole term then has algebraic scale

\[
N^{-2}\,N^8\,N^{1/2}\,N^{-3/2}=N^5,
\tag{25}
\]

and every lower Laurent or Wick term is at most $N^4$ on that same local saddle. The classical factor is $e^{-8\pi^2/g^2}$; along the requested formal substitution it is $e^{-8\pi^2\sqrt N}$, without another coupling-power contribution.

Equation (25) restores the known measure and excludes a local cancellation of the leading rank power within this semiclassical insertion. It does not establish the coefficient of that saddle in the prescribed global continuation, rule out competing cycles, complete infrared screening, or control the weak-'t Hooft expansion when $\lambda_N=\sqrt N$. Those are separate requirements before an endpoint asymptotic or a counterexample to the research proposition can be asserted.
