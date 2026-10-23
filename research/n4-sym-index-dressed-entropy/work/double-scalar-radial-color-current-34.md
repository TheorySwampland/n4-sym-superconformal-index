# Radial color current and its connected boundary

Date: 2026-10-23. The regular part of the all-pair antipodal pinch has an explicit finite-color physical period. Each pair carries a radial nome split, its exact rank-two residue activity, the full interaction with every other pair, and the original collective filter. Its normalization reduces to the known closed polygon coefficient only when every color is central and its anchor cycle is the corresponding closed torus.

This formula is a local residue identity on the disjoint matching stratum. Its anchor cycle has a nontrivial boundary at connected scalar contacts. The equal-row family of batch 33 lies on that boundary and has order \(N-1\). Consequently the colored matching period cannot be declared the complete highest coefficient before these contacts and their actual contour incidence are completed.

## Physical pair color

Keep the original physical kernel and Cartan factor

\[
\mathfrak K(z;t,u)=
\frac{\Gamma(tz)\Gamma(t/z)\Gamma(uz)\Gamma(u/z)}
{\Gamma(z)\Gamma(1/z)\Gamma(tuz)\Gamma(tu/z)},
\qquad
\mathfrak c(t,u)=
\varkappa\frac{\Gamma(t)\Gamma(u)}{\Gamma(tu)},
\tag{1}
\]

with \(\Gamma=\Gamma_e(\,\cdot\,;p,q)\), \(\varkappa=(p;p)_\infty(q;q)_\infty\), and \(w=pq/(tu)\). Use

\[
t_0=-p^{-a},\qquad
h=1-p^{2a}t^2,\qquad
N=2m,\qquad a\ge1.
\tag{2}
\]

The nome and flavor parameters are generic away from additional scalar divisor coincidences. All statements below retain the continued cycle of the original index; no new pole-incidence coefficient is assigned.

At a two-root pinch, the incoming nome layer \(a+j\) meets the outgoing layer \(a-j\), where

\[
-a\le j\le a,\qquad
\chi_j=-p^j.
\tag{3}
\]

The pair alphabet at the wall is

\[
\mathcal O_j(v)=\{v,\chi_jv\}.
\tag{4}
\]

Define the physical gamma residue and internal regular factor

\[
\mathfrak r_\ell=
\frac1{\varkappa\prod_{s=1}^{\ell}\theta(p^{-s};q)},
\qquad
F(z;t,u)=
\frac{\Gamma(uz)\Gamma(u/z)}
{\Gamma(z)\Gamma(1/z)\Gamma(tuz)\Gamma(tu/z)}.
\tag{5}
\]

The exact pair activity, with its two original Cartan factors included, is

\[
\boxed{
\mathcal A_j=
\mathfrak c(t_0,u)^2
\mathfrak r_{a+j}\mathfrak r_{a-j}
F(\chi_j;t_0,u).
}
\tag{6}
\]

The [actual rank-two aggregate](double-scalar-antipodal-aggregate-33.md) is

\[
\widehat H_2=\frac12\sum_{j=-a}^{a}\mathcal A_j,
\tag{7}
\]

whereas the fixed-unit-root closed coefficient is \(H_2=\mathcal A_0/2\). The equality of these two quantities is not assumed.

## Exact colored cross interaction

For two pairs of colors \(j,k\), let \(z=v/w\). Their complete interaction is the literal product over the four original cross pairs:

\[
\boxed{
\mathcal C_{jk}(z)=
\mathfrak K(z;t_0,u)
\mathfrak K(-p^jz;t_0,u)
\mathfrak K(-p^{-k}z;t_0,u)
\mathfrak K(p^{j-k}z;t_0,u).
}
\tag{8}
\]

All cancellations are understood meromorphically before evaluating a contact. In particular,

\[
\mathcal C_{00}(z)
=\mathfrak K(z;t_0,u)^2\mathfrak K(-z;t_0,u)^2
=K_2(z^2)^2,
\tag{9}
\]

where \(K_2\) is the complete physical polygon kernel used in the closed-contact calculation.

Every other cross interaction is an explicit finite theta deformation of (9). For an integer \(\ell\), define

\[
S_\ell(x)=\frac{\Gamma(p^\ell x)}{\Gamma(x)}
=
\begin{cases}
\displaystyle\prod_{r=0}^{\ell-1}\theta(p^rx;q),&\ell>0,\\[1mm]
1,&\ell=0,\\[1mm]
\displaystyle\prod_{r=1}^{-\ell}\theta(p^{-r}x;q)^{-1},&\ell<0.
\end{cases}
\tag{10}
\]

Then the exact physical shift ratio is

\[
\begin{aligned}
\mathcal V_\ell(z)
:={}&\frac{\mathfrak K(p^\ell z;t_0,u)}
{\mathfrak K(z;t_0,u)}\\
={}&
\frac{S_\ell(t_0z)S_\ell(uz)}
{S_\ell(z)S_\ell(t_0uz)}
\frac{S_{-\ell}(t_0/z)S_{-\ell}(u/z)}
{S_{-\ell}(1/z)S_{-\ell}(t_0u/z)}.
\end{aligned}
\tag{11}
\]

Consequently

\[
\boxed{
\frac{\mathcal C_{jk}(z)}{\mathcal C_{00}(z)}
=\mathcal V_j(-z)\mathcal V_{-k}(-z)\mathcal V_{j-k}(z).
}
\tag{12}
\]

There are only \(2a+1\) colors, and every shift in (12) has length at most \(2a\). At \(q=0\), \(\theta(x;0)=1-x\), so the deformation is a finite rational function. It can have poles on the inherited anchor continuation; it is not automatically a holomorphic multiplier on a common closed torus.

## Matching-stratum residue identity

Restrict the actual transported root cycle to a region in which the \(m\) paired pinches are disjoint, transverse, and separated from every cross-pair scalar contact. On this region, the \(m\) normal coordinates are independent. Taking their incoming residues commutes, and each gives (6) times \(h^{-1}\).

Let \(\mathcal C^{\mathrm{reg}}_{\mathbf j}\) denote the oriented anchor chain inherited after this operation, including the original local contour incidence and the excision of cross contacts. It is a relative chain in general, rather than a newly selected product torus. Summing over the labeled matchings and using the original \(1/N!\) Weyl normalization gives the exact local coefficient

\[
\boxed{
\begin{aligned}
\mathcal H_{2m}^{\mathrm{match,reg}}[B]
={}&\frac1{2^m m!}
\sum_{\mathbf j\in\{-a,\ldots,a\}^m}
\int_{\mathcal C^{\mathrm{reg}}_{\mathbf j}}
\left(\prod_{\nu=1}^m\mathcal A_{j_\nu}\right)
\left(\prod_{\nu<\mu}
\mathcal C_{j_\nu j_\mu}(v_\nu/v_\mu)\right)\\
&\hspace{38mm}\times
B_N\!\left(\bigsqcup_{\nu=1}^m\mathcal O_{j_\nu}(v_\nu)\right)
\prod_{\nu=1}^m\frac{dv_\nu}{2\pi iv_\nu}.
\end{aligned}
}
\tag{13}
\]

There are \(N!/(2^m m!)\) unordered perfect matchings. Reversing an oriented pair sends \(j\) to \(-j\) and changes its anchor; the full color sum accounts for this without adding another orientation factorial. For \(m=1\), the inherited anchor circle has normalized mass one and (13) reduces to (7). For central color only, the factor \(2^{-m}\mathcal A_0^m\) is exactly \(H_2^m\), recovering the normalization of the closed polygon formula on its original closed anchor torus.

Equation (13) is not a complete scalar principal part. It is the residue current on the regular matching stratum of the actual cycle. The excised connected contacts supply its boundary and can contribute other pole orders. Replacing \(\mathcal C^{\mathrm{reg}}_{\mathbf j}\) by independent full tori would change the continuation unless their missing boundary and residue currents were added.

## Original filter and abelian division

For the alphabet in (13), the exact original-slot moments are

\[
p_1(Z)=\sum_{\nu=1}^m(1-p^{j_\nu})v_\nu,
\qquad
p_{-1}(Z)=\sum_{\nu=1}^m(1-p^{-j_\nu})v_\nu^{-1}.
\tag{14}
\]

Therefore the unchanged collective statistic is

\[
\boxed{
Q_N(Z)=
1-\frac1{N^2}
\left[\sum_\nu(1-p^{j_\nu})v_\nu\right]
\left[\sum_\nu(1-p^{-j_\nu})v_\nu^{-1}\right].
}
\tag{15}
\]

The original \(C_{K_N}(Q_N)\) and \(D_{K_N}(Q_N)\) must be evaluated at (15), with their original degree and threshold. Only the central-color alphabet has both moments identically zero before integrating the anchors. The noncentral radial colors are not automatically assigned diffuse filter one; their continued polynomial values can lie outside the original real interval.

All Cartan factors are already present in \(\prod\mathcal A_{j_\nu}\). The original abelian scalar is divided out once after the complete \(U(N)\) current has been assembled, or equivalently retained as one common external factor in (13). It is not divided separately for every pair or color. The determinant-one trace and any original Fourier marks likewise remain on the inherited anchor chain.

## Finite resonance graph at the Macdonald face

At \(q=0\), the physical pair is

\[
\mathfrak K(z;t,u)=
\prod_{r\ge0}
\frac{(1-p^rz)(1-p^r/z)
(1-tu p^rz)(1-tu p^r/z)}
{(1-tp^rz)(1-tp^r/z)
(1-up^rz)(1-up^r/z)}.
\tag{16}
\]

The actual denominator divisors are therefore the directed pole sheets

\[
z_i=t p^r z_j
\quad\hbox{or}\quad
z_i=u p^r z_j,\qquad r\ge0.
\tag{17}
\]

For generic \(u\), a directed cycle pinching at the pure-\(t\) wall (2) cannot contain a positive number of \(u\)-edges. A cycle of length \(L\) made entirely of \(t\)-edges has scalar equation

\[
t^L p^{r_1+\cdots+r_L}=1.
\tag{18}
\]

At \(t=t_0\), multiplicative independence gives

\[
\boxed{
L\ \hbox{even},\qquad
r_1+\cdots+r_L=aL.
}
\tag{19}
\]

For a simple cycle \(L\le N\), every resonant color satisfies \(0\le r_i\le aN\). Thus the pure-wall resonant cycle types form a finite graph class at every rank. The two-cycle colors in (3) are exactly the \(L=2\) case of (19). Longer directed cycles and unions of intersecting cycles also satisfy the same physical wall equation and are not eliminated by enumerating perfect matchings.

The finite color statement concerns resonant cycles, not every nonresonant attached tree or every analytic source factor in a global contour expansion. Those factors remain in the original physical current. It does not supply their contour incidence or justify replacing the completed aggregate by a finite sum of independently integrated graph weights.

## The equal-row ladder is a connected boundary

The batch-33 equal-row stratum has the alphabet

\[
\{t^jv,-t^jv:0\le j<m\}.
\tag{20}
\]

At the wall, regard each opposite pair at level \(j\) as a central matching pair, with anchor \(v_j=t_0^jv\). Neighboring levels differ by

\[
v_{j+1}/v_j=t_0=-p^{-a}.
\tag{21}
\]

This relation uses the endpoint radial colors \(0\) and \(2a\) in the two opposite pole orientations, while each rung uses central color \(a\). A square of the resulting ladder has four colors summing to \(4a\), exactly as in (19).

The same contact is visible directly in the cross interaction. At \(q=0\),

\[
K_2(A)=u^{4a}
\prod_{\ell=1}^{a}
\frac{(1-p^{2\ell}A/u^2)
(1-p^{2\ell}/(u^2A))}
{(1-p^{2\ell}A)(1-p^{2\ell}/A)}.
\tag{22}
\]

Thus \(K_2(A)\) has a generic pole at \(A=p^{2a}\), and
\(\mathcal C_{00}(z)=K_2(z^2)^2\) has a double cross pole at \(z=-p^a\), the reciprocal of (21). The disjoint matching chain therefore meets an actual connected cross-contact divisor when these anchors form a ladder.

The [complete equal-row calculation](double-scalar-two-row-antipodal-top-33.md) retains this connected operation before taking its normal limit. Its two row activities have order \(2\lfloor m/2\rfloor\), its anchor pinch has order \(2\lceil m/2\rceil-1\), and its full period has nonzero order

\[
2\lfloor m/2\rfloor+2\lceil m/2\rceil-1=2m-1.
\tag{23}
\]

The filter is diffuse one on (20), so the boundary is not removed by the original diffuse localization. Equation (23) explains why (13) cannot be closed by simply assigning independent anchor tori: connected radial contacts carry higher normal orders and must be completed with their original incidence.

## Aggregate interface

The useful result of (13) is a completely specified physical matching integrand, with finite radial colors and exact normalization. Equations (16)–(23) identify the additional resonance types and a nonzero connected boundary already known at every even rank.

A full aggregate identity must sum the matching chains, their connected contact boundaries, and the remaining transported-cycle pieces before selecting a scalar Laurent coefficient. An exact meromorphic evaluation of the original index can determine that sum without assigning a separate positive weight to each geometric piece. Such an evaluation can therefore prove cancellation of the higher-order terms in (23), while (13) records which physical colored factors are being recombined. No termwise cancellation or equality of separate cycles is claimed here.

## Exact Macdonald completion at coefficient level

The companion [Macdonald aggregate factorization](macdonald-antipodal-aggregate-factorization-34.md) supplies precisely such an evaluation at \(q=0\), with generic remaining scalar \(u\). Write

\[
R_a=\widehat H_2(p,0,u)
=\frac12\sum_{j=-a}^{a}\mathcal A_j\big|_{q=0},
\qquad
I_1=\frac{(p;p)_\infty(t_0u;p)_\infty}
{(t_0;p)_\infty(u;p)_\infty}.
\tag{24}
\]

That theorem concerns the complete analytically continued physical index and proves generic pole order \(\lfloor N/2\rfloor\), with

\[
\boxed{
\begin{aligned}
\operatorname{Top}_{2m}^{U}
&=\frac{u^{2am(m-1)}}{m!}R_a^m,\\
\operatorname{Top}_{2m+1}^{U}
&=I_1\,\frac{u^{2am^2}}{m!}R_a^m.
\end{aligned}
}
\tag{25}
\]

Its contour incidence comes from the exact original Macdonald integral and meromorphic continuation, not from assigning new coefficients to (13).

For even rank, equation (25) is equivalently the finite-color identity

\[
\boxed{
\operatorname{Top}_{2m}^{U}
=\frac1{2^m m!}
\sum_{\mathbf j\in\{-a,\ldots,a\}^m}
\left(\prod_{\nu=1}^m\mathcal A_{j_\nu}\right)
\left(\prod_{\nu<\mu}u^{4a}\right)
\quad(q=0).
}
\tag{26}
\]

Thus, after the actual meromorphic completion and at the top coefficient, the colored matching activity sums recombine into the actual rank-two aggregate, and the completed cross interaction has the scalar value \(u^{4a}\) per pair. The odd-rank identity additionally has one scalar \(I_1\) and a factor \(u^{2a}\) for each pair interacting with that singleton.

Equation (26) does not state that the geometric kernel (8) equals \(u^{4a}\), or that each anchor contour can be replaced by a point. Its content is the equality of the complete aggregate coefficient after the connected boundary and all other transported pieces have been included. In particular, the raw central cross interaction in (9) is \(K_2(z^2)^2\), with a nonconstant physical theta quotient; that source is present before completion.

The original abelian division remains exactly one factor:

\[
\operatorname{Top}_{2m}^{SU}
=\operatorname{Top}_{2m}^{U}/I_1,\qquad
\operatorname{Top}_{2m+1}^{SU}
=u^{2am^2}R_a^m/m!.
\tag{27}
\]

The factorization theorem is unfiltered. Formula (13) continues to retain the separate original central and diffuse filters, but their separate completed top coefficients are not identified by (25). Their sum, using the exact identity \(C_K+D_K=1\) before continuation, has the aggregate (25).

Finally, the [Macdonald-axis aggregate](double-scalar-macdonald-axis-aggregate-34.md) evaluates the further physical specialization \(u=0\). There the even-rank aggregate pole is only simple and the odd-rank pole is absent. The generic top coefficient in (25) vanishes at this specialization for every even \(N>2\), and lower normal coefficients must be retained to obtain that simple pole. This is compatible with, and sharper on the axis than, the generic order statement. It provides an exact physical cancellation of the higher matching and captured-stratum poles, without deleting those strata from the continuation.
