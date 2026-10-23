# Scalar unit principal part carries no entropy

Date: 2026-10-23. The complete principal part of the exact index at one scalar fugacity equal to one has zero \(N^2\) coefficient-window rate. This includes every Laurent order, not only the leading residue. Deleting this entire component preserves both local rates in the specified question. The proof uses an exact oriented Hall–Littlewood functional and the physical factor \(1-u^m\) in every residual Adams mode.

The [entry](../ENTRY.md) was reread in full for batch 31. The [specified input](../input/81-n4-sym-index-dressed-entropy.md) fixes the signed coefficients and order of limits. The leading scalar residue and the vanishing of the normalized numerator at \(u=1\) were already known from [scalar-boundary.md](scalar-boundary.md) and [scalar-module.md](scalar-module.md). The result here controls the entire principal part at intensive transverse charges. It supplies a precise obstruction to obtaining positive entropy from the generic unit-root scalar component; it does not establish dressing monotonicity.

## Exact oriented functional

Let \(z=(z_1,\ldots,z_N)\) be gauge eigenvalues and

\[
\chi_N(z)=\sum_{i,j=1}^Nz_i/z_j-1,\qquad
D_N(u)=\prod_{d=2}^N(1-u^d).
\]

For a permutation-invariant finite Laurent polynomial \(F(z)\) of total weight zero, define

\[
\mathfrak M_N(u;F)
=D_N(u)\int_{SU(N)}
\operatorname{PE}[u\chi_N]F\,dU.
\tag{1}
\]

Then the following is an exact polynomial identity:

\[
\boxed{
\mathfrak M_N(u;F)
=\operatorname{CT}_z
F(z)\prod_{i<j}
\frac{1-z_i/z_j}{1-uz_i/z_j}.}
\tag{2}
\]

The oriented factors on the right are expanded as

\[
\frac{1-Z}{1-uZ}
=1+(u-1)\sum_{n\ge1}u^{n-1}Z^n.
\tag{3}
\]

The constant term is finite for every monomial of \(F\): the directed edges \(i\to j\), \(i<j\), have no cycles, and their total positive-root height is fixed by that monomial's weight.

Here is a direct derivation of the normalization. Weyl integration turns (1) into

\[
\frac{[N]_u!}{N!}\operatorname{CT}_z
F(z)\prod_{i\ne j}
\frac{1-z_i/z_j}{1-uz_i/z_j},
\qquad [N]_u!=\prod_{d=1}^N(1+u+\cdots+u^{d-1}).
\]

The elementary symmetrization identity

\[
\sum_{\sigma\in S_N}
\prod_{i<j}
\frac{1-uz_{\sigma(i)}/z_{\sigma(j)}}
{1-z_{\sigma(i)}/z_{\sigma(j)}}=[N]_u!
\tag{4}
\]

follows because the apparent diagonal poles cancel in pairs, leaving a symmetric homogeneous polynomial of degree zero; an ordered-ratio limit evaluates the constant as \(\sum_\sigma u^{\operatorname{inv}\sigma}\). Multiply (4) by the product over all roots. Each summand leaves one oriented product. Permutation invariance of \(F\) makes their constant terms equal, proving (2). This argument starts in the original scalar expansion chamber and is then a polynomial identity. No contour is silently continued through a collision.

## Sparse flow bound

Consider

\[
F_{\boldsymbol m}(z)=
\prod_{a=1}^{\ell}\chi_N(z^{m_a}),\qquad
m_a\ge1,\quad \sum_am_a\le K.
\tag{5}
\]

Its Laurent coefficients are nonnegative, and their sum is \((N^2-1)^\ell\). Every weight has absolute root height at most \((N-1)K\). Put \(s=u-1\). From (2)–(3), a nonzero flow on exactly \(r\) oriented edges contributes

\[
s^r(1+s)^{\sum_e(n_e-1)}.
\tag{6}
\]

Consequently every coefficient of \(\mathfrak M_N(1+s;F_{\boldsymbol m})\) is nonnegative. More importantly, its order-\(j\) coefficient uses at most \(j\) active edges.

Set \(E=N(N-1)/2\) and \(T=(N-1)K\). For a fixed weight, a flow uses positive integers \(n_e\) with \(\sum_en_e\le T\). Choosing \(r\) edges and their values costs at most \(\binom Er(T+1)^r\); the remaining coefficient in (6) is bounded by \((T+1)^{j-r}\). Thus

\[
\boxed{
0\le[s^j]\mathfrak M_N(1+s;F_{\boldsymbol m})
\le (N^2-1)^\ell(j+1)
\bigl[(E+1)(T+1)\bigr]^j.}
\tag{7}
\]

This bound remains useful for large Adams weights. Its cost depends exponentially on the number of inserted cycles and the Taylor order, rather than on the total tensor degree \(\sum_am_a\).

## Physical jet bound

Retain all original coefficient labels by using

\[
x_1=u,\quad x_2=tr,\quad x_3=t/r,\quad y=tw,
\qquad K=a_2+a_3+a_4.
\tag{8}
\]

Write \(f=u+g\) and

\[
P_N(u,t,r,w)
=D_N(u)\mathcal I_N(u,tr,t/r,tw).
\]

The map \(a\mapsto(a_1,K,a_2-a_3,a_4)\) is injective. At fixed \(K\), \(P_N\) is polynomial in \(u\) and a finite Laurent polynomial in \(r,w\). The exact letter formula in [scalar-harmonic-cap-30.md](scalar-harmonic-cap-30.md), equation (3), gives

\[
g=\sum_{k\ge1}t^kg_k,\qquad
g_k(1,r,w)=0,\qquad
\deg_ug_k\le k+1,\qquad
\|g_k\|_1=6k+2\le8k.
\tag{9}
\]

The norm in (9) includes \(u,r,w\). The plethystic expansion is

\[
P_N=
\sum_{\ell\ge0}\frac1{\ell!}
\sum_{m_1,\ldots,m_\ell\ge1}
\left(\prod_{a=1}^\ell
\frac{g(u^{m_a},t^{m_a},r^{m_a},w^{m_a})}{m_a}\right)
\mathfrak M_N(u;F_{\boldsymbol m}).
\tag{10}
\]

This is finite after fixing transverse degree \(K\). Every residual factor vanishes at \(u=1\), so a Taylor coefficient of order \(j\) uses only \(\ell\le j\) factors, regardless of how large \(K\) is.

For \(N\ge2\), \(K\ge1\), and \(j\ge1\), the following sufficient explicit bound holds:

\[
\boxed{
\left\|[s^jt^K]P_N(1+s,t,r,w)\right\|_{r,w,1}
\le(j+1)^3
\left[8N^5(K+1)^4\right]^j.}
\tag{11}
\]

At \(j=0,K\ge1\), this coefficient is exactly zero.

To verify (11), fix \(\ell\) and choose the positive transverse degrees \(k_a\) with \(\sum_am_ak_a=K\). There are at most \(K^{2\ell}\) choices of the pairs \((m_a,k_a)\). Each substituted \(g_{k_a}\) has scalar degree at most \(2K\) and coefficient norm at most \(8K\). Its Taylor coefficient of order \(q_a\ge1\) is bounded by \(8K(2K)^{q_a}\). After distributing total letter Taylor order \(q\), their product is bounded by

\[
(8K)^\ell(4K)^q.
\]

Use (7) for the remaining order \(j-q\), with \((N^2-1)^\ell\le N^{2\ell}\) and \((E+1)(T+1)\le N^3(K+1)\). Since \(4K\le N^3(K+1)\), the total is bounded by

\[
(j+1)
\left(8N^2K^3\right)^\ell
\left[N^3(K+1)\right]^j.
\]

Summing \(\ell\le q\le j\), and dropping the harmless factors \(1/\ell!\) and \(1/m_a\), proves (11). In particular, for fixed \(A,C>0\),

\[
\max_{\substack{K\le CN^2\\0\le j\le AN}}
\log\left(
1+\left\|[s^jt^K]P_N(1+s)\right\|_1\right)
=O_{A,C}(N\log N).
\tag{12}
\]

The case \(K=0\) uses \(P_{N,0}=1\).

## Complete principal part

For every fixed transverse label, take the complete Laurent principal part of the rational scalar row at \(u=1\). Assemble these coefficientwise into

\[
\mathcal U_N(u,t,r,w)
=\sum_{m=1}^{N-1}\frac{A_{N,m}(t,r,w)}{(1-u)^m}.
\tag{13}
\]

This prescription is algebraic and unambiguous; other scalar poles and the polynomial quotient are excluded from \(\mathcal U_N\). Write

\[
\mathcal U_N(u,t,r,w)
=\sum_{L,K,d,v}b_N(L,K,d,v)u^Lt^Kr^dw^v.
\]

For every fixed \(A,C<\infty\),

\[
\boxed{
\sum_{\substack{0\le L\le AN^2\\0\le K\le CN^2\\d,v\in\mathbb Z}}
|b_N(L,K,d,v)|
\le\exp[O_{A,C}(N\log N)].}
\tag{14}
\]

To prove this, factor

\[
D_N(u)=(1-u)^{N-1}B_N(u),\qquad
B_N(u)=\prod_{d=2}^N(1+u+\cdots+u^{d-1}).
\]

All coefficients \(A_{N,m}\) depend only on Taylor orders at most \(N-2\) of \(P_N/B_N\) at one. On \(|s|\le1/(4N)\),

\[
|B_N(1+s)|\ge N!/2^{N-1},
\]

because each individual geometric sum differs from its value \(d\) by less than \(d/2\). Cauchy's estimate therefore gives

\[
|[s^q]B_N(1+s)^{-1}|
\le\frac{2^{N-1}}{N!}(4N)^q.
\tag{15}
\]

Combine (11) with (15) for all \(j+q\le N-2\). Their total logarithmic cost is \(O_C(N\log N)\) when \(K\le CN^2\). Finally,

\[
[u^L](1-u)^{-m}=\binom{L+m-1}{m-1}
\le(L+N)^N
\]

has the same type of cost for \(L\le AN^2\). Summing the \(O(N)\) Laurent orders and \(O(N^4)\) pairs \(L,K\) proves (14). The Laurent-label norm was already included in (11), so no unsigned cancellation assumption enters this step.

## Exact entropy reduction

Use the injective map (8) to regard \(b_N\) as an array on the original four-charge lattice, setting it to zero on incompatible parities. Define

\[
\widetilde c_N(a)=c_N(a)-b_N(a).
\]

The auxiliary array need not be integral. Its two local rates are nevertheless exactly those of the physical index:

\[
\boxed{\widetilde s_-(\alpha)=s_-(\alpha),
\qquad \widetilde s_+(\alpha)=s_+(\alpha)}
\tag{16}
\]

at every fixed finite charge point in the support cone. Indeed, in any fixed intensive window the norm of \(b_N\) is bounded by (14). For nonnegative \(X,Y,R\) with \(|X-Y|\le R\),

\[
|\log(1+X)-\log(1+Y)|\le\log(1+R).
\]

Apply this to the absolute coefficient sums in the window. The normalized difference tends to zero before the window shrinks, proving both lower- and upper-limit statements.

Thus the complete scalar unit-root component is exponentially negligible relative to any established positive core entropy. A localized generic scalar contribution at this root cannot by itself propagate that entropy to a dressed window. A successful scalar lower bound must survive in the remaining exact sum of nontrivial root contributions and the polynomial quotient. The result does not estimate cancellation between those remaining components, and supplies neither a new dressed open phase nor failure of the proposed equality.

## Why a nontrivial root differs

The proof does not extend merely by replacing one by a primitive \(d\)-th root \(\zeta\), \(d>1\). The step \(\ell\le j\) in (10) uses

\[
g_m(1)=0
\quad\text{for every mode and every gauge configuration}.
\]

At \(\zeta\), only the modes divisible by \(d\) vanish in this way. A completed \(d\)-polygon annihilates the remaining power sums, so its source decouples. The gauge variables outside that polygon remain arbitrary, however. Their modes not divisible by \(d\) carry the complete physical source at normal order zero.

This obstruction has an exact algebraic expression. With the polynomial grand coefficients \(Q_r\) and \(A_{N,r}\) defined in [scalar-pole-rank.md](scalar-pole-rank.md), the unitary index obeys

\[
I_N^U(u)=\sum_{r=0}^N
\frac{u^{-A_{N,r}}Q_r(u)}{(u;u)_{N-r}}.
\tag{17}
\]

The \(r=N-d\) term has the following local principal part at \(\zeta\):

\[
\boxed{
\operatorname{PP}_{\zeta}
\frac{u^{-A_{N,N-d}}Q_{N-d}(u)}{(u;u)_d}
=\operatorname{PP}_{\zeta}
\frac{\zeta^{-A_{N,N-d}}Q_{N-d}(\zeta)}
{d(1-u^d)}.}
\tag{18}
\]

It has no derivative cost and retains rank \(N-d\). The remaining terms are still needed in the complete principal part; (18) is not asserted to be uncanceled in general. It suffices to identify why a bound based on only \(O(N)\) source insertions is unavailable: \(Q_{N-d}(\zeta)\) contains arbitrarily many residual insertions at normal order zero. Removing the abelian factor for \(SU(N)\) multiplies by an analytic nonzero function near \(\zeta\), and does not restore the vanishing in (9).

This is consistent with the existing high-density theorem in [scalar-retained-residue.md](scalar-retained-residue.md) and [scalar-window-filter.md](scalar-window-filter.md): on its stated parameter region, a complete fixed-order nontrivial scalar-root contribution does carry positive \(N^2\) entropy. A universal analogue of (14) for every fixed \(d>1\) would contradict that result. The zero-rate statement here is specific to the unit root.

## Balanced Taylor positivity

There is an additional exact positivity statement for the balanced specialization

\[
J_N(z,t)=\mathcal I_N(z^2,t,t,zt),\qquad
\mathcal P_N(z,t)=\prod_{d=2}^N(1-z^{2d})J_N(z,t).
\]

For all \(j,K\ge0\),

\[
\boxed{[s^jt^K]\mathcal P_N(1+s,t)\ge0.}
\tag{19}
\]

This is positivity in a Taylor basis around the scalar endpoint, not positivity of the index coefficients. To prove it, its residual single-letter coefficient is

\[
[t^k](f-z^2)
=(1-z)(1-z^2)z^{k-2}
\bigl[(k+1)z-(k-1)\bigr].
\tag{20}
\]

At \(z=1+s\), every coefficient is nonnegative; for \(k=1\), cancel \(z^{-1}\) against the bracket \(2z\). Adams substitution preserves this property. Equation (7), with \(u=z^2\), also has nonnegative Taylor coefficients, since \(z^2-1=2s+s^2\). Formula (10) now proves (19).

Equation (19) does not remove scalar-charge cancellation: conversion from powers of \(z-1\) to powers of \(z\) is an alternating binomial transform. In particular, this positivity supplies no inequality between \(|[z^L]J_N|\) at different scalar charges. It does make the complete endpoint expansion, and the mechanism behind (12), explicit.

The [exact check program](scalar_unit_principal_part_31.py), executed through uv, evaluates 12 oriented moments at ranks two and three and verifies their nonnegative Taylor coefficients. It also verifies (19) for all 30 completed balanced numerator rows from batch 30 and computes their full unit-root principal parts over rational numbers. The [output](scalar-unit-principal-part-31.json) records these checks. The proof of the large-rank statement is (7)–(15), independent of the finite data.
