# Coupled source boundary projection

Date: 2026-10-20. The complete collision lift in [the source recursion](ward-node-source-recursion.md) is a conjugated positive-mode projection applied to a simultaneous translation of both source alphabets. Its boundary matrix has exact hook-Schur entries. This formulation retains the inverse Cauchy factor and the two-source correlation before any estimate. It gives an exact finite-rank Hankel description at finite alphabet size, but no degree-uniform matrix norm estimate. The derivation below awaits independent review.

## Complete packet

Keep the notation

\[
\Phi_N(F,G)=\operatorname{Exp}[-FG]P_N(F,G),
\qquad
C_x(G)=\operatorname{Exp}[-xG]=\prod_{j=1}^n(1-xg_j).
\]

Here \(x\) is one additional ordinary letter and \(F\) is the alphabet with that letter deleted. Let \(\Pi_{>0}\) and \(\Pi_{\le0}\) extract the indicated powers of the auxiliary variable \(x\). Define

\[
\begin{aligned}
\mathsf D_x H(F,G)
&=H[F+qx,\ G+(u-1)/x]\\
&=\operatorname{Exp}[(u-1)G/x]^\perp
\operatorname{Exp}[qxF]^\perp H(F,G),\\
\mathsf P_x
&=M_{C_x}\Pi_{>0}M_{C_x^{-1}}.
\end{aligned}
\tag{1}
\]

All alphabet operations in (1) are plethystic; in particular,
\(p_m[(u-1)/x]=(u^m-1)x^{-m}\).
The symbol \(M_f\) means multiplication by \(f\). The projections in \(x\) are applied coefficientwise in source degree.

Equation (22) of the source recursion is precisely

\[
\boxed{
\Phi_N(F+x,G)
=C_x(G)\Phi_N(F,G)
+\mathsf P_x\mathsf D_x\Phi_{N-1}(F,G).
}
\tag{2}
\]

Indeed, the generating vertex appearing there is
\[
\operatorname{Exp}[xG]\,
\operatorname{Exp}[(u-1)G/x]^\perp
\operatorname{Exp}[qxF]^\perp
=C_x^{-1}\mathsf D_x.
\]
The sum over strictly positive \(x\)-degrees gives (2).

The creation field cancels completely before the boundary projection is separated:

\[
\boxed{
\mathsf P_x\mathsf D_xH
=\mathsf D_xH
-C_x\Pi_{\le0}\!\left(C_x^{-1}\mathsf D_xH\right).
}
\tag{3}
\]

Thus the only creation term left after full Cauchy cancellation is a boundary correction. Omitting this correction would change the recursion.

## Projection and Hankel form

As a conjugate of a projection,

\[
\mathsf P_x^2=\mathsf P_x.
\tag{4}
\]

Its range is the strictly positive-power subspace: multiplication by \(C_x\), which has constant term one and only nonnegative powers, preserves that subspace. Relative to the ordinary positive-power projection,

\[
\boxed{
\mathsf P_x-\Pi_{>0}
=-\Pi_{>0}M_{C_x}\Pi_{\le0}M_{C_x^{-1}}.
}
\tag{5}
\]

For a finite \(G\)-alphabet of size \(n\), the middle Hankel map
\(\Pi_{>0}M_{C_x}\Pi_{\le0}\) has rank at most \(n\) over the symmetric-polynomial coefficient ring. Explicitly,

\[
\Pi_{>0}M_{C_x}\Pi_{\le0}
=
\sum_{\ell=1}^n
\sum_{j=0}^{n-\ell}
(-1)^{\ell+j}e_{\ell+j}(G)
\,|x^\ell\rangle\langle x^{-j}|.
\tag{6}
\]

The rank in (6) concerns the auxiliary Laurent modes. Its entries remain multiplication operators on symmetric functions; finite auxiliary rank alone does not bound their Hall norms uniformly in source degree.

## Hook boundary matrix

The complete projection has a particularly simple action on nonpositive Laurent monomials. For \(j\ge0\),

\[
\begin{aligned}
\mathsf P_x(x^{-j})
&=C_x\sum_{k\ge j+1}h_k(G)x^{k-j}\\
&=\sum_{d\ge1}x^d
\sum_{\ell=0}^{d-1}(-1)^\ell
e_\ell(G)h_{d+j-\ell}(G).
\end{aligned}
\]

The inner sum is the hook Jacobi–Trudi identity. Therefore

\[
\boxed{
\mathsf P_x(x^{-j})
=
\sum_{d\ge1}
(-1)^{d-1}s_{(j+1,1^{d-1})}(G)x^d,
\qquad j\ge0.
}
\tag{7}
\]

At \(|G|=n\), the sum stops at \(d=n\). On a strictly positive monomial, \(\mathsf P_x(x^d)=x^d\).

Write the coupled translation as
\[
\mathsf D_xH=\sum_{s\in\mathbb Z}x^sK_s(H).
\]
Its coefficients are explicitly

\[
K_s(H)
=
\sum_{\substack{a,k\ge0\\a-k=s}}
q^a h_a^{\perp,F}\tau_k^{(u),G}H,
\qquad
\tau_k^{(u),G}
=[z^k]\operatorname{Exp}[(u-1)zG]^\perp.
\tag{8}
\]

Combining the positive modes and the hook boundary gives the full collision coefficient:

\[
\boxed{
[x^d]\mathsf P_x\mathsf D_xH
=K_d(H)
+(-1)^{d-1}
\sum_{j\ge0}
s_{(j+1,1^{d-1})}(G)K_{-j}(H),
\qquad d\ge1.
}
\tag{9}
\]

Equation (9) is a grouped two-source identity. It includes the complete outer inverse Cauchy factor, rather than a single Hall–Littlewood mode extracted before that factor is combined.

The bidegree bookkeeping is exact. If \(H\) has bidegree \((r,r)\), a summand of \(K_s\) indexed by \(a,k\) has bidegree \((r-a,r-k)\). In the first term of (9), \(a-k=d\); after adjoining \(x^d\), both source degrees are \(r-k\). In a boundary term, \(k=a+j\), and the hook has size \(j+d\); both source degrees become \(r-a+d\). The internal boundary index \(j\) can therefore be large even when the net source-degree change \(d-a\) is small. Net degree alone does not charge for that internal boundary excursion.

## Vacuum correlation

The actual rank-zero input is the correlated kernel
\(\Phi_0(F,G)=C(F,G)=\operatorname{Exp}[-FG]\).
For this input, the two translations in (1) contract exactly:

\[
\boxed{
\mathsf D_x C(F,G)
=
\frac{1-qu}{1-q}\,
C(F,G)\,
\operatorname{Exp}[(1-u)F/x-qxG].
}
\tag{10}
\]

The scalar comes from
\(\operatorname{Exp}[q(1-u)]=(1-qu)/(1-q)\).
Consequently the complete first-rank collision packet is

\[
\mathsf P_x\mathsf D_x C
=
\frac{1-qu}{1-q}\,
C(F,G)C_x(G)\,
\Pi_{>0}\!\left(
\operatorname{Exp}[(1-q)xG+(1-u)F/x]
\right).
\tag{11}
\]

This cancellation depends on the exact \(F,G\) correlation in the input. Replacing the input by a general tensor product does not retain (10). Higher rank requires an estimate that preserves the analogous correlated boundary packets.

## Scope

Equations (3), (5), and (9) isolate the full coupled boundary operation without apparent Lagrange poles. They do not provide a bounded projection in the required Hall or Schur norm: the conjugation in (1) is not unitary, and the entries in (6) or (7) need not be estimated separately without loss.

The outstanding quantitative problem is to control the accumulated hook boundary packets on the actual sequence \(\Phi_{N-1}\), including the simultaneous \(F\)-annihilation and \(G\)-translation in (8). A bound based only on the net source degree does not account for \(j\), and an isolated Hall–Littlewood mode estimate already fails as explained in the source recursion note. The separate [complete length-packet obstruction](ward-node-length-packet-obstruction.md) rules out one further polynomial packet shortcut. Neither obstruction decides a bound for the complete recursion with a subquadratic rank prefactor, nor rules out a universal exponential source-degree base.
